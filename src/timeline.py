from __future__ import annotations

import bisect
import json
import math
import time
from dataclasses import dataclass, field, replace as dc_replace
from pathlib import Path
from typing import Any

from heroes.base import Checkpoint, HeroCombatModel
from items_v4 import ShopItem, aggregate_build_stats

TIME_CURVE_PATH = Path("data/v9_train_time_curve.json")


@dataclass(frozen=True, slots=True)
class ShopVisit:
    """One physical trip to a shop: optional sells + one or more buys/upgrades bundled together."""
    buy_ids: tuple[int, ...]
    sell_ids: tuple[int, ...] = ()


@dataclass
class TimelineConfig:
    """Physical parameters for the continuous-time match simulator (all ablatable).

    Expected marginal detour seconds discount for opportunistic buys (~50% on respawn / passing shops):
      - Lane (<=8m): 1.5s (shop right beside wave)
      - Mid (~16m):  5.5s
      - Late (>=28m): 7.5s
    """
    tau_lane_s: float = 1.5
    tau_mid_s: float = 5.5
    tau_late_s: float = 7.5
    tau_scale: float = 1.0
    beta_tempo: float = 0.20
    beta_down_lane: float = 1.00
    beta_down_late: float = 0.35
    td_neg_floor: float = -0.50
    presence_weight: float = 1.0
    flex_soft_pen: float = 0.04

    def detour_seconds(self, t_min: float) -> float:
        if t_min <= 8.0:
            base = self.tau_lane_s
        elif t_min <= 16.0:
            f = (t_min - 8.0) / 8.0
            base = self.tau_lane_s + f * (self.tau_mid_s - self.tau_lane_s)
        elif t_min <= 28.0:
            f = (t_min - 16.0) / 12.0
            base = self.tau_mid_s + f * (self.tau_late_s - self.tau_mid_s)
        else:
            base = self.tau_late_s
        return base * self.tau_scale


@dataclass
class _MinuteState:
    """Exact simulation state at the START of minute `m_idx` (enables 100%-lossless prefix resume)."""
    m_idx: int
    v_idx: int
    owned_ids: tuple[int, ...]
    owned_mask: int
    cum_earned: float
    cum_spent_gross: float
    cum_sell_loss: int
    cum_farm_loss: float
    cum_cultist_div: float
    sold_mask: int
    rebuy_count: int
    true_sells: int
    total_score: float
    raw_power_int: float
    presence_loss_int: float
    prev_rc: float
    trips_phase: tuple[int, int, int, int]
    first_48k: tuple[float | None, float | None, float | None]


@dataclass
class TimelineEval:
    total_score: float
    raw_power_integral: float
    presence_loss: float
    farm_loss_souls: float
    total_sell_loss: int
    total_trips: int
    trips_by_phase: tuple[int, int, int, int]
    true_sells: int
    rebuy_count: int
    cultist_dividend_total: float
    visit_log: list[dict[str, Any]]
    minute_scores: list[float]
    minute_nws: list[float]
    final_items: list[ShopItem]
    first_48k_nws: tuple[float | None, float | None, float | None]
    minute_eff_terms: list[float] = field(default_factory=list)


def _item_pve_clear_equiv(it: ShopItem) -> float:
    """First-principles PvE wave/camp clear power equivalent to NonPlayerBonusWeaponPower (0.0..0.35).

    Covers both explicit NPC weapon-power items (Monster Rounds / Cultist Sacrifice) and AoE wave/camp
    clear items derived strictly from Patch 5044 .vdata properties.
    """
    nwp = it.innate("NonPlayerBonusWeaponPower") / 100.0
    if nwp > 0.0:
        return nwp
    nm = it.name
    if nm in ("Cold Front", "Arctic Blast"):
        dmg = it.prop("Damage") * max(0.5, it.prop("NPCDamageMult") or 1.0)
        cd = max(10.0, it.prop("AbilityCooldown"))
        return min(0.28, ((3.0 * dmg) / max(18.0, cd)) / 180.0)
    if nm in ("Tesla Bullets", "Capacitor"):
        p_ch = (it.prop("ProcChance") / 100.0) * 6.0
        eff_procs_s = min(p_ch, 1.0 / max(0.15, it.prop("ProcCooldown") or 0.2))
        return min(0.32, (eff_procs_s * it.prop("DamagePerChain") * 2.0) / 180.0)
    if nm == "Torment Pulse":
        cd = max(0.5, it.prop("AbilityCooldown") or 1.4)
        return min(0.28, ((2.0 * it.prop("DamagePulseAmount")) / cd) / 180.0)
    if nm == "Alchemical Fire":
        cd = max(15.0, it.prop("AbilityCooldown") or 30.0)
        dur = max(1.0, it.prop("AbilityDuration") or 5.0)
        end_dps = min(it.prop("DPSMax"), it.prop("DPS") + it.prop("DPSIncrease") * dur)
        avg_dps = 0.5 * (it.prop("DPS") + end_dps)
        npc_mult = max(0.0, 1.0 - it.prop("NonHeroReductionPercent") / 100.0)
        return min(0.30, ((3.0 * avg_dps * dur * npc_mult) / cd) / 180.0)
    if nm == "Ricochet":
        return min(0.35, 0.30 * (it.prop("RicochetDamagePercent") / 65.0))
    return 0.0


class ContinuousTimelineEvaluator:
    """Checkpoint-free 1..42m continuous-time evaluator with lossless bitmask caching & prefix resumption."""

    def __init__(
        self,
        model: HeroCombatModel,
        shop_by_id: dict[int, ShopItem],
        checkpoints: list[Checkpoint],
        archetype: str,
        ability_steps: list[tuple[str, int, int, int]] | None = None,
        config: TimelineConfig | None = None,
        all_comp_fn: Any = None,
        interp_cp_fn: Any = None,
        ab_at_souls_fn: Any = None,
        time_curve_path: Path = TIME_CURVE_PATH,
        soul_bucket_g: int = 200,
    ) -> None:
        from solver import ability_levels_at_souls, all_component_classes, interpolate_checkpoint

        self.model = model
        self.shop_by_id = shop_by_id
        self.checkpoints = checkpoints
        self.archetype = archetype
        self.ability_steps = ability_steps
        self.cfg = config or TimelineConfig()
        self._all_comps = all_comp_fn or all_component_classes
        self._interp_cp = interp_cp_fn or interpolate_checkpoint
        self._ab_at_souls = ab_at_souls_fn or ability_levels_at_souls
        self.level_curve = getattr(model, "level_curve", [])
        self._lc_golds: list[float] = [float(r[0]) for r in self.level_curve]
        self.soul_bucket_g: int = int(soul_bucket_g)

        # Precompute O(1) integer bitmasks for every shop item & its transitive ancestor/descendant masks
        self._id_to_bit: dict[int, int] = {}
        self._cls_to_id: dict[str, int] = {}
        for idx_i, (iid, it) in enumerate(sorted(shop_by_id.items())):
            self._id_to_bit[iid] = 1 << idx_i
            self._cls_to_id[it.class_name] = iid

        self._comp_mask: dict[int, int] = {}
        self._desc_mask: dict[int, int] = {iid: 0 for iid in shop_by_id}
        self._item_cost: dict[int, int] = {}
        self._item_is_act: dict[int, int] = {}
        self._item_slot_idx: dict[int, int] = {}
        self._item_npc_wp: dict[int, float] = {}
        self._item_npc_res: dict[int, float] = {}
        self._active_mask = 0
        self._npc_wp_mask = 0
        self._npc_res_mask = 0
        slot_map = {"weapon": 0, "vitality": 1, "spirit": 2}
        for iid, it in shop_by_id.items():
            bit_i = self._id_to_bit[iid]
            self._item_cost[iid] = it.cost
            is_a = 1 if it.is_active else 0
            self._item_is_act[iid] = is_a
            if is_a:
                self._active_mask |= bit_i
            self._item_slot_idx[iid] = slot_map.get(it.slot, 0)
            nwp = _item_pve_clear_equiv(it)
            nres = it.innate("NonPlayerBulletResist") / 100.0
            self._item_npc_wp[iid] = nwp
            self._item_npc_res[iid] = nres
            if nwp > 0.0:
                self._npc_wp_mask |= bit_i
            if nres > 0.0:
                self._npc_res_mask |= bit_i
            cm = 0
            for c_cls in self._all_comps(it):
                cid = self._cls_to_id.get(c_cls)
                if cid is not None:
                    cm |= self._id_to_bit[cid]
                    self._desc_mask[cid] |= self._id_to_bit[iid]
            self._comp_mask[iid] = cm

        raw = json.loads(time_curve_path.read_text(encoding="utf-8"))
        mins_raw = raw["minutes"]
        self.n_mins = len(mins_raw)
        self.p_reach = [float(r["p_reach"]) for r in mins_raw]
        # Match-stakes curve: minute 1 (0 items) carries minimal fight weight; 2v2 lane (2..7m) ramps into
        # full 6v6 Walker/Mid-Boss/Shrine objective leverage (14..32m), weighted by empirical P(reach).
        self.fight_stakes: list[float] = []
        for idx_m in range(self.n_mins):
            m_n = idx_m + 1
            if m_n == 1:
                st_w = 0.15
            elif m_n <= 7:
                st_w = 0.55
            elif m_n <= 15:
                st_w = 0.55 + 0.45 * ((m_n - 7) / 8.0)
            elif m_n <= 30:
                st_w = 1.00 + 0.12 * min(1.0, (m_n - 15) / 5.0)
            else:
                st_w = 1.05
            self.fight_stakes.append(st_w)
        raw_w = [p * s for p, s in zip(self.p_reach, self.fight_stakes)]
        w_sum = sum(raw_w)
        self.min_weights = [w / w_sum for w in raw_w]
        self.med_nw = [float(r["med_nw"]) for r in mins_raw]

        raw_spm = [float(r["spm"]) for r in mins_raw]
        self.base_spm: list[float] = [
            sum(raw_spm[max(0, i - 1):min(self.n_mins, i + 2)]) / (min(self.n_mins, i + 2) - max(0, i - 1))
            for i in range(self.n_mins)
        ]
        self.slot_probs = [
            (float(r["p_s9"]), float(r["p_s10"]), float(r["p_s11"]), float(r["p_s12"]))
            for r in mins_raw
        ]
        self.max_slots_at_m: list[int] = [
            8 if (i + 1) < 18 else (9 if (i + 1) < 23 else (10 if (i + 1) < 28 else (11 if (i + 1) < 34 else 12)))
            for i in range(self.n_mins)
        ]
        self.cp_at_m = [
            self._interp_cp(checkpoints, int(round(self.med_nw[i])), max_slots_override=self.max_slots_at_m[i])
            for i in range(self.n_mins)
        ]
        self.detour_at_m = [self.cfg.detour_seconds(float(i + 1)) for i in range(self.n_mins)]
        # Asymmetric downside lane-collapse SPM slope: strong 2v2 denial/kill pressure (m<=8) tapering to mid/late (m>=16)
        self._beta_down_at_m: list[float] = [
            self.cfg.beta_down_lane if (i + 1) <= 8 else (
                self.cfg.beta_down_late if (i + 1) >= 16 else
                self.cfg.beta_down_lane + ((i + 1 - 8.0) / 8.0) * (self.cfg.beta_down_late - self.cfg.beta_down_lane)
            )
            for i in range(self.n_mins)
        ]

        self.cultist_id = next((it.id for it in shop_by_id.values() if it.name == "Cultist Sacrifice"), -1)
        self.cultist_bit = self._id_to_bit.get(self.cultist_id, 0)
        cult_it = shop_by_id.get(self.cultist_id)
        if cult_it is not None and cult_it.prop("BonusSoulsPct") > 0:
            rate_scale = (cult_it.prop("BonusSoulsPct") / 170.0) * (270.0 / max(60.0, cult_it.prop("AbilityCooldown")))
        else:
            rate_scale = 1.0
        # First-principles Cultist Sacrifice net soul rate (g/min while owned, >=8m when T3 camps spawn):
        # growing T3 creep bounty * 1.70 / effective_cd with decaying late uncontested T3 uptime,
        # explicit 2x unsecured-soul death-drop swing + passive-play tax, and net clear time saved after detour.
        self.cultist_rate_at_m = []
        for i in range(self.n_mins):
            m_n = i + 1
            if m_n < 8:
                self.cultist_rate_at_m.append(0.0)
            else:
                t3_bounty = 155.0 + 6.5 * max(0.0, m_n - 8.0)
                if m_n <= 16:
                    avail = 0.78
                elif m_n <= 24:
                    avail = 0.78 - 0.38 * ((m_n - 16.0) / 8.0)
                elif m_n <= 32:
                    avail = 0.40 - 0.24 * ((m_n - 24.0) / 8.0)
                else:
                    avail = 0.12
                eff_cd_min = (270.0 / 60.0) / avail
                gross_gpm = (1.70 * t3_bounty) / eff_cd_min
                clear_s = max(1.2, 5.0 - 0.16 * (m_n - 8.0))
                clear_gpm = ((clear_s / 60.0) * (0.80 * self.base_spm[i])) / eff_cd_min
                p_drop = min(0.18, 0.09 + 0.004 * max(0.0, m_n - 8.0))
                net_mult = max(0.45, 1.0 - (2.0 * p_drop + 0.05))
                net_gpm = (gross_gpm * net_mult + clear_gpm) * rate_scale
                self.cultist_rate_at_m.append(net_gpm)

        # 100%-lossless owned_mask stat cache + exact level_curve ab cache + configurable boon-bucket eval cache
        self._stat_cache: dict[int, tuple[dict[str, Any], set[str]]] = {}
        self._ab_cache: dict[int, tuple[int, int, int, int] | None] = {}
        self._eval_cache: dict[tuple[int, int, Any, tuple[int, int, int, int] | None], float] = {}
        self._plan_score_cache: dict[tuple[tuple[ShopVisit, ...], bool], float] = {}
        self.baseline_power = [1.0] * self.n_mins
        self.eval_calls = 0
        self.cache_hits = 0
        self.plan_cache_hits = 0

    def set_ability_steps(self, ability_steps: list[tuple[str, int, int, int]] | None) -> None:
        """Swap active Unlock+AP schedule while preserving warm (owned_mask, m_idx, s_key, ab) caches."""
        self.ability_steps = ability_steps
        self._ab_cache.clear()
        self._plan_score_cache.clear()

    def _ab_at_exact_souls(self, avail_souls: float) -> tuple[int, int, int, int] | None:
        if not self.ability_steps:
            return None
        lc_g = self._lc_golds
        if lc_g:
            lvl_i = bisect.bisect_right(lc_g, avail_souls + 1e-6) - 1
            if lvl_i < 0:
                lvl_i = 0
            ab = self._ab_cache.get(lvl_i)
            if ab is None and lvl_i not in self._ab_cache:
                ab = self._ab_at_souls(self.level_curve, self.ability_steps, avail_souls)
                self._ab_cache[lvl_i] = ab
            return ab
        return self._ab_at_souls(self.level_curve, self.ability_steps, avail_souls)

    def _eval_mask_at_min(self, owned_ids: tuple[int, ...], owned_mask: int, m_idx: int, avail_souls: float) -> float:
        ab = self._ab_at_exact_souls(avail_souls)
        sb_g = self.soul_bucket_g
        if sb_g > 0:
            s_key: Any = int(round(avail_souls / float(sb_g))) * sb_g
            s_eval = float(s_key)
        else:
            s_key = round(avail_souls, 4)
            s_eval = float(avail_souls)
        key = (owned_mask, m_idx, s_key, ab)
        hit = self._eval_cache.get(key)
        if hit is not None:
            self.cache_hits += 1
            return hit
        self.eval_calls += 1

        st_hit = self._stat_cache.get(owned_mask)
        if st_hit is None:
            items = [self.shop_by_id[i] for i in owned_ids]
            st, _, _ = aggregate_build_stats(items)
            nms = {x.name for x in items}
            st_hit = (st, nms)
            self._stat_cache[owned_mask] = st_hit
        else:
            st, nms = st_hit

        cp_m = self.cp_at_m[m_idx]
        m = self.model.evaluate_build(
            st, nms, cp_m, self.archetype,
            total_souls=s_eval, ability_levels=ab, need_details=False,
        )
        sc = m.objective_score
        m_num_ev = m_idx + 1
        if m_num_ev <= 11 and (owned_mask & (self._npc_res_mask | self._npc_wp_mask)):
            npc_res = 0.0
            if owned_mask & self._npc_res_mask:
                nr_map = self._item_npc_res
                for i in owned_ids:
                    v = nr_map[i]
                    if v > npc_res:
                        npc_res = v
            npc_wp = 0.0
            if owned_mask & self._npc_wp_mask:
                nw_map = self._item_npc_wp
                for i in owned_ids:
                    v = nw_map[i]
                    if v > npc_wp:
                        npc_wp = v
            if npc_res > 0.0 or npc_wp > 0.0:
                lane_decay = 1.0 if m_num_ev <= 7 else ((12.0 - m_num_ev) / 5.0 if m_num_ev < 12 else 0.0)
                sc *= 1.0 + lane_decay * (0.07 * (0.35 if npc_res > 0.35 else npc_res) + 0.07 * (0.35 if npc_wp > 0.35 else npc_wp))
        self._eval_cache[key] = sc
        return sc

    def calibrate_baseline(self, ref_plans: list[list[ShopVisit]]) -> None:
        saved_beta = self.cfg.beta_tempo
        self.cfg.beta_tempo = 0.0
        try:
            max_m = [1e-6] * self.n_mins
            for pl in ref_plans:
                res = self.evaluate_plan(pl)
                for i, sc in enumerate(res.minute_scores):
                    if sc > max_m[i]:
                        max_m[i] = sc
            self.baseline_power = max_m
            self._plan_score_cache.clear()
        finally:
            self.cfg.beta_tempo = saved_beta

    def _preview_visit_fast(
        self,
        owned_ids: tuple[int, ...],
        owned_mask: int,
        visit: ShopVisit,
        slot_cap: int,
    ) -> tuple[bool, bool, tuple[int, ...], int, int, int, int]:
        """Ultra-fast O(1) bitmask visit transition.

        Returns: (ok, slot_blocked_only, next_ids, next_mask, cash_delta, sell_loss, n_true_sells)
        """
        id_to_bit = self._id_to_bit
        item_cost = self._item_cost
        comp_mask = self._comp_mask
        desc_mask = self._desc_mask
        active_mask = self._active_mask

        sells = visit.sell_ids
        buys = visit.buy_ids
        # Fast path: single buy, no sells (most visits)
        if not sells and len(buys) == 1:
            bid = buys[0]
            bbit = id_to_bit.get(bid)
            if bbit is None or (owned_mask & bbit) or (owned_mask & desc_mask[bid]):
                return False, False, owned_ids, owned_mask, 0, 0, 0
            cm = comp_mask[bid]
            if not (owned_mask & cm):
                if len(owned_ids) + 1 > slot_cap:
                    return False, (slot_cap < 12), owned_ids, owned_mask, 0, 0, 0
                nxt_mask = owned_mask | bbit
                if (nxt_mask & active_mask).bit_count() > 4:
                    return False, False, owned_ids, owned_mask, 0, 0, 0
                return True, False, owned_ids + (bid,), nxt_mask, item_cost[bid], 0, 0

        cur_ids = list(owned_ids)
        cur_mask = owned_mask
        sell_loss = 0
        cash_delta = 0
        n_sells = 0

        for sid in sells:
            sbit = id_to_bit.get(sid, 0)
            if cur_mask & sbit:
                cur_mask ^= sbit
                cur_ids.remove(sid)
                half = item_cost[sid] >> 1
                sell_loss += half
                cash_delta -= half
                n_sells += 1

        for bid in buys:
            bbit = id_to_bit.get(bid)
            if bbit is None or (cur_mask & bbit) or (cur_mask & desc_mask[bid]):
                return False, False, owned_ids, owned_mask, 0, 0, 0
            cm = comp_mask[bid]
            comp_credit = 0
            if cur_mask & cm:
                kept: list[int] = []
                for xid in cur_ids:
                    xbit = id_to_bit[xid]
                    if cm & xbit:
                        comp_credit += item_cost[xid]
                        cur_mask ^= xbit
                    else:
                        kept.append(xid)
                cur_ids = kept
            cur_ids.append(bid)
            cur_mask |= bbit
            diff = item_cost[bid] - comp_credit
            if diff > 0:
                cash_delta += diff

        if len(cur_ids) > slot_cap:
            return False, (slot_cap < 12), owned_ids, owned_mask, 0, 0, 0
        if (cur_mask & active_mask).bit_count() > 4:
            return False, False, owned_ids, owned_mask, 0, 0, 0
        return True, False, tuple(cur_ids), cur_mask, cash_delta, sell_loss, n_sells

    def evaluate_score_fast(
        self,
        visits: list[ShopVisit],
        prefix_state: _MinuteState | None = None,
        forbid_rebuy: bool = True,
    ) -> float:
        """Fast scalar objective evaluation with plan memoization & 100%-lossless prefix resumption."""
        plan_key = (tuple(visits), forbid_rebuy)
        p_hit = self._plan_score_cache.get(plan_key)
        if p_hit is not None:
            self.plan_cache_hits += 1
            return p_hit

        if prefix_state is None:
            m_start = 0
            v_idx = 0
            owned_ids: tuple[int, ...] = ()
            owned_mask = 0
            cum_earned = 0.0
            cum_spent_gross = 0.0
            cum_sell_loss = 0
            sold_mask = 0
            total_score = 0.0
            prev_rc = 1.0
        else:
            m_start = prefix_state.m_idx
            v_idx = prefix_state.v_idx
            owned_ids = prefix_state.owned_ids
            owned_mask = prefix_state.owned_mask
            cum_earned = prefix_state.cum_earned
            cum_spent_gross = prefix_state.cum_spent_gross
            cum_sell_loss = prefix_state.cum_sell_loss
            sold_mask = prefix_state.sold_mask
            total_score = prefix_state.total_score
            prev_rc = prefix_state.prev_rc

        n_vis = len(visits)
        n_mins = self.n_mins
        beta = self.cfg.beta_tempo
        td_neg_floor = self.cfg.td_neg_floor
        beta_down_at_m = self._beta_down_at_m
        pres_w = self.cfg.presence_weight
        flex_pen = self.cfg.flex_soft_pen
        cult_bit = self.cultist_bit
        npc_wp_mask = self._npc_wp_mask
        item_npc_wp = self._item_npc_wp
        item_cost = self._item_cost
        id_to_bit = self._id_to_bit
        max_slots_at_m = self.max_slots_at_m
        base_spm = self.base_spm
        cultist_rate_at_m = self.cultist_rate_at_m
        detour_at_m = self.detour_at_m
        baseline_power = self.baseline_power
        slot_probs = self.slot_probs
        min_weights = self.min_weights
        eval_mask_at_min = self._eval_mask_at_min
        preview_fn = self._preview_visit_fast

        # Cache pending visit preview across waiting minutes
        pend_vi = -1
        pend_cap = -1
        pend_ok = False
        pend_blk = False
        pend_nxt_ids: tuple[int, ...] = ()
        pend_nxt_mask = 0
        pend_cash = 0
        pend_sloss = 0

        for m_idx in range(m_start, n_mins):
            slot_cap = max_slots_at_m[m_idx]
            if beta <= 0.0:
                tempo_term = 0.0
            else:
                td = prev_rc - 1.0
                if td >= 0.0:
                    if td > 0.15:
                        td = 0.15
                    tempo_term = beta * td
                else:
                    if td < td_neg_floor:
                        td = td_neg_floor
                    tempo_term = beta_down_at_m[m_idx] * td
            pve_spm_mult = 0.0
            if owned_mask & npc_wp_mask:
                npc_wp_m = 0.0
                for xid in owned_ids:
                    nw_x = item_npc_wp[xid]
                    if nw_x > npc_wp_m:
                        npc_wp_m = nw_x
                if npc_wp_m > 0.0:
                    pve_k = 0.14 if m_idx < 14 else (0.06 if m_idx < 22 else 0.02)
                    pve_spm_mult = pve_k * (0.35 if npc_wp_m > 0.35 else npc_wp_m)
            spm_eff = base_spm[m_idx] * (1.0 + tempo_term + pve_spm_mult)

            if cult_bit and (owned_mask & cult_bit):
                cum_earned += cultist_rate_at_m[m_idx]
            cum_earned += spm_eff
            detour_s = 0.0

            while v_idx < n_vis:
                vis = visits[v_idx]
                if pend_vi != v_idx or (pend_blk and pend_cap != slot_cap):
                    pend_ok, pend_blk, pend_nxt_ids, pend_nxt_mask, pend_cash, pend_sloss, _ = preview_fn(
                        owned_ids, owned_mask, vis, slot_cap
                    )
                    pend_vi = v_idx
                    pend_cap = slot_cap
                if not pend_ok:
                    if pend_blk:
                        break
                    self._plan_score_cache[plan_key] = -1e9
                    return -1e9
                if (cum_earned - cum_spent_gross) + 1e-6 < pend_cash:
                    break
                if forbid_rebuy:
                    for bid in vis.buy_ids:
                        if sold_mask & id_to_bit[bid]:
                            self._plan_score_cache[plan_key] = -1e9
                            return -1e9
                for sid in vis.sell_ids:
                    sbit = id_to_bit.get(sid, 0)
                    if owned_mask & sbit:
                        sold_mask |= sbit

                tau_s = detour_at_m[m_idx]
                cum_earned -= (tau_s / 60.0) * spm_eff
                detour_s += tau_s
                owned_ids = pend_nxt_ids
                owned_mask = pend_nxt_mask
                cum_sell_loss += pend_sloss
                tot_c = 0
                for xid in owned_ids:
                    tot_c += item_cost[xid]
                cum_spent_gross = float(tot_c + cum_sell_loss)
                v_idx += 1
                pend_vi = -1

            sc_m = eval_mask_at_min(owned_ids, owned_mask, m_idx, 400.0 if cum_earned < 400.0 else cum_earned) if owned_mask else 0.01
            bp = baseline_power[m_idx]
            rc_m = sc_m / (bp if bp > 1e-6 else 1e-6)

            n_sl = len(owned_ids)
            flex_mult = 1.0
            if n_sl >= 9:
                p_av = slot_probs[m_idx][3 if n_sl >= 12 else (n_sl - 9)]
                if p_av < 0.70:
                    flex_mult = 1.0 - flex_pen * ((0.70 - p_av) / 0.70)

            pf = 1.0 - pres_w * (detour_s / 60.0)
            if pf < 0.35:
                pf = 0.35
            total_score += min_weights[m_idx] * rc_m * flex_mult * pf
            prev_rc = rc_m

        self._plan_score_cache[plan_key] = total_score
        return total_score

    def build_prefix_checkpoints(self, visits: list[ShopVisit]) -> tuple[TimelineEval, list[_MinuteState], list[int]]:
        """Full simulation returning TimelineEval + per-minute start states + visit->minute map for lossless resume."""
        owned_ids: tuple[int, ...] = ()
        owned_mask = 0
        v_idx = 0
        n_vis = len(visits)

        cum_earned = 0.0
        cum_spent_gross = 0.0
        cum_sell_loss = 0
        cum_farm_loss = 0.0
        cum_cultist_div = 0.0
        sold_mask = 0
        rebuy_count = 0
        true_sells = 0

        minute_scores: list[float] = []
        minute_nws: list[float] = []
        minute_eff_terms: list[float] = []
        visit_log: list[dict[str, Any]] = []
        trips_phase = [0, 0, 0, 0]
        first_48k: list[float | None] = [None, None, None]

        total_score = 0.0
        raw_power_int = 0.0
        presence_loss_int = 0.0
        prev_rc = 1.0

        states: list[_MinuteState] = []
        visit_exec_min: list[int] = [self.n_mins] * n_vis

        for m_idx in range(self.n_mins):
            states.append(_MinuteState(
                m_idx=m_idx, v_idx=v_idx, owned_ids=owned_ids, owned_mask=owned_mask,
                cum_earned=cum_earned, cum_spent_gross=cum_spent_gross, cum_sell_loss=cum_sell_loss,
                cum_farm_loss=cum_farm_loss, cum_cultist_div=cum_cultist_div, sold_mask=sold_mask,
                rebuy_count=rebuy_count, true_sells=true_sells, total_score=total_score,
                raw_power_int=raw_power_int, presence_loss_int=presence_loss_int, prev_rc=prev_rc,
                trips_phase=(trips_phase[0], trips_phase[1], trips_phase[2], trips_phase[3]),
                first_48k=(first_48k[0], first_48k[1], first_48k[2]),
            ))
            m_num = m_idx + 1
            slot_cap = self.max_slots_at_m[m_idx]

            if self.cfg.beta_tempo <= 0.0:
                tempo_term = 0.0
            else:
                td = prev_rc - 1.0
                if td >= 0.0:
                    tempo_term = self.cfg.beta_tempo * min(0.15, td)
                else:
                    tempo_term = self._beta_down_at_m[m_idx] * max(self.cfg.td_neg_floor, td)
            pve_spm_mult = 0.0
            if owned_ids:
                npc_wp_m = max((self._item_npc_wp[xid] for xid in owned_ids), default=0.0)
                if npc_wp_m > 0.0:
                    pve_k = 0.14 if m_idx < 14 else (0.06 if m_idx < 22 else 0.02)
                    pve_spm_mult = pve_k * min(0.35, npc_wp_m)
            spm_eff = self.base_spm[m_idx] * (1.0 + tempo_term + pve_spm_mult)
            if self.cultist_bit and (owned_mask & self.cultist_bit):
                c_div = self.cultist_rate_at_m[m_idx]
                cum_cultist_div += c_div
                cum_earned += c_div
            cum_earned += spm_eff
            detour_s = 0.0

            while v_idx < n_vis:
                vis = visits[v_idx]
                ok, slot_blk, nxt_ids, nxt_mask, cash_need, s_loss, n_s = self._preview_visit_fast(
                    owned_ids, owned_mask, vis, slot_cap
                )
                if not ok:
                    if slot_blk:
                        break
                    bad = TimelineEval(
                        total_score=-1e9, raw_power_integral=0.0, presence_loss=0.0,
                        farm_loss_souls=0.0, total_sell_loss=99999, total_trips=0,
                        trips_by_phase=(0, 0, 0, 0), true_sells=0, rebuy_count=0,
                        cultist_dividend_total=0.0, visit_log=[], minute_scores=[0.0] * self.n_mins,
                        minute_nws=list(self.med_nw), final_items=[self.shop_by_id[i] for i in owned_ids],
                        first_48k_nws=(None, None, None),
                        minute_eff_terms=[0.0] * self.n_mins,
                    )
                    return bad, states, visit_exec_min
                if (cum_earned - cum_spent_gross) + 1e-6 < cash_need:
                    break

                # Compute human-readable upgrade & sell names for visit_log
                sold_nms = [self.shop_by_id[sid].name for sid in vis.sell_ids if (owned_mask & self._id_to_bit.get(sid, 0))]
                upg_nms: list[str] = []
                for bid in vis.buy_ids:
                    cm = self._comp_mask[bid]
                    if owned_mask & cm:
                        for xid in owned_ids:
                            if cm & self._id_to_bit[xid]:
                                upg_nms.append(self.shop_by_id[xid].name)
                    if sold_mask & self._id_to_bit[bid]:
                        rebuy_count += 1
                for sid in vis.sell_ids:
                    sbit = self._id_to_bit.get(sid, 0)
                    if owned_mask & sbit:
                        sold_mask |= sbit

                tau_s = self.detour_at_m[m_idx]
                farm_lost = (tau_s / 60.0) * spm_eff
                cum_earned -= farm_lost
                cum_farm_loss += farm_lost
                detour_s += tau_s

                owned_ids = nxt_ids
                owned_mask = nxt_mask
                cum_sell_loss += s_loss
                cum_spent_gross = float(sum(self._item_cost[xid] for xid in owned_ids) + cum_sell_loss)
                true_sells += n_s

                nw_now = cum_earned
                ph_i = 0 if nw_now <= 5200 else (1 if nw_now <= 14800 else (2 if nw_now <= 26000 else 3))
                trips_phase[ph_i] += 1

                sp_cat = [0, 0, 0]
                for oi in owned_ids:
                    sp_cat[self._item_slot_idx[oi]] += self._item_cost[oi]
                n48 = (1 if sp_cat[0] >= 4800 else 0) + (1 if sp_cat[1] >= 4800 else 0) + (1 if sp_cat[2] >= 4800 else 0)
                for k_sp in range(3):
                    if n48 > k_sp and first_48k[k_sp] is None:
                        first_48k[k_sp] = round(nw_now, 0)

                visit_exec_min[v_idx] = m_idx
                visit_log.append({
                    "min": m_num,
                    "nw": int(round(nw_now)),
                    "spent": int(round(cum_spent_gross)),
                    "cash_jump": int(cash_need),
                    "tau_s": round(tau_s, 1),
                    "farm_lost": int(round(farm_lost)),
                    "buys": [self.shop_by_id[b].name for b in vis.buy_ids],
                    "upgrades": upg_nms,
                    "sells": sold_nms,
                    "slots": len(owned_ids),
                })
                v_idx += 1

            sc_m = self._eval_mask_at_min(owned_ids, owned_mask, m_idx, max(400.0, cum_earned)) if owned_mask else 0.01
            rc_m = sc_m / max(self.baseline_power[m_idx], 1e-6)
            n_sl = len(owned_ids)
            flex_mult = 1.0
            if n_sl >= 9:
                p_av = self.slot_probs[m_idx][min(3, n_sl - 9)]
                if p_av < 0.70:
                    flex_mult = 1.0 - self.cfg.flex_soft_pen * ((0.70 - p_av) / 0.70)

            pf = max(0.35, 1.0 - self.cfg.presence_weight * (detour_s / 60.0))
            raw_term = self.min_weights[m_idx] * rc_m * flex_mult
            eff_term = raw_term * pf
            raw_power_int += raw_term
            presence_loss_int += (raw_term - eff_term)
            total_score += eff_term
            minute_scores.append(sc_m)
            minute_nws.append(cum_earned)
            minute_eff_terms.append(eff_term)
            prev_rc = rc_m

        ev = TimelineEval(
            total_score=total_score,
            raw_power_integral=raw_power_int,
            presence_loss=presence_loss_int,
            farm_loss_souls=cum_farm_loss,
            total_sell_loss=cum_sell_loss,
            total_trips=len(visit_log),
            trips_by_phase=(trips_phase[0], trips_phase[1], trips_phase[2], trips_phase[3]),
            true_sells=true_sells,
            rebuy_count=rebuy_count,
            cultist_dividend_total=cum_cultist_div,
            visit_log=visit_log,
            minute_scores=minute_scores,
            minute_nws=minute_nws,
            final_items=[self.shop_by_id[i] for i in owned_ids],
            first_48k_nws=(first_48k[0], first_48k[1], first_48k[2]),
            minute_eff_terms=minute_eff_terms,
        )
        return ev, states, visit_exec_min

    def evaluate_plan(self, visits: list[ShopVisit]) -> TimelineEval:
        ev, _, _ = self.build_prefix_checkpoints(visits)
        return ev


def plan_from_buy_sequence(
    item_names_ordered: list[str],
    shop_by_name: dict[str, ShopItem],
    sell_schedule: dict[int, list[str]] | None = None,
) -> list[ShopVisit]:
    visits: list[ShopVisit] = []
    sells = sell_schedule or {}
    for idx, nm in enumerate(item_names_ordered):
        it = shop_by_name[nm]
        s_ids = tuple(shop_by_name[sn].id for sn in sells.get(idx, []) if sn in shop_by_name)
        visits.append(ShopVisit(buy_ids=(it.id,), sell_ids=s_ids))
    return visits


def optimize_action_plan(
    evaluator: ContinuousTimelineEvaluator,
    seed_plans: list[tuple[str, list[ShopVisit]]],
    pool: list[ShopItem],
    component_chain_fn: Any = None,
    all_comp_fn: Any = None,
    max_rounds: int = 3,
    m3_inner_top_k: int = 32,
    m4_top_k_r0: int = 10,
    m4_top_k_later: int = 6,
) -> tuple[list[ShopVisit], TimelineEval, list[str]]:
    """Fast, lossless-prefix-resumed full-horizon iterative optimizer on ContinuousTimelineEvaluator."""
    from solver import all_component_classes, component_chain

    _chain = component_chain_fn or component_chain
    _comps = all_comp_fn or all_component_classes
    sbid = evaluator.shop_by_id
    id_bit = evaluator._id_to_bit
    comp_mask = evaluator._comp_mask
    desc_mask = evaluator._desc_mask
    item_cost = evaluator._item_cost
    item_act = evaluator._item_is_act
    active_mask = evaluator._active_mask

    pool_ids = {it.id for it in pool}
    upgrade_chains: list[tuple[ShopItem, ...]] = []
    for it in pool:
        ch = _chain(it)
        if len(ch) >= 2 and all(x.id in pool_ids for x in ch):
            upgrade_chains.append(ch)

    def _strip_rebuys_and_legalize(vis_list: list[ShopVisit]) -> list[ShopVisit] | None:
        """Fast structural O(V) legalizer: removes stale sells/rebuys & attaches minimal dead-end sell only if >12 slots or >4 actives."""
        owned: list[int] = []
        owned_mask = 0
        sold_mask = 0
        n_v = len(vis_list)

        # Suffix future ancestor mask (don't sell items needed for future upgrades)
        fut_comp: list[int] = [0] * (n_v + 1)
        for idx in range(n_v - 1, -1, -1):
            cm = fut_comp[idx + 1]
            for b in vis_list[idx].buy_ids:
                cm |= comp_mask.get(b, 0)
            fut_comp[idx] = cm

        repaired: list[ShopVisit] = []
        for idx, v in enumerate(vis_list):
            v_buys = v.buy_ids
            v_sells = v.sell_ids
            valid_buys: list[int] = []
            buy_cm = 0
            buy_act = 0
            buys_changed = False
            for b in v_buys:
                bb = id_bit.get(b)
                if bb is None:
                    return None
                if (owned_mask & bb) or (owned_mask & desc_mask[b]) or (sold_mask & bb):
                    buys_changed = True
                    continue
                valid_buys.append(b)
                buy_cm |= comp_mask[b]
                buy_act += item_act[b]
            if not valid_buys:
                continue

            sells_changed = False
            sell_mask = 0
            if v_sells:
                sells_now: list[int] = []
                for s in v_sells:
                    sb = id_bit.get(s, 0)
                    if (owned_mask & sb) and not (buy_cm & sb):
                        sells_now.append(s)
                        sell_mask |= sb
                    else:
                        sells_changed = True
            else:
                sells_now = []

            drop_mask = sell_mask | buy_cm
            if owned_mask & drop_mask:
                cur_ids = [x for x in owned if not (drop_mask & id_bit[x])]
                cur_mask = owned_mask & ~drop_mask
            else:
                cur_ids = owned
                cur_mask = owned_mask

            cap_est = 8 if idx < 5 else 12
            need = len(cur_ids) + len(valid_buys)
            if need > cap_est:
                if cur_ids is owned:
                    cur_ids = list(owned)
                f_anc = fut_comp[idx + 1]
                while need > cap_est:
                    cands = [x for x in cur_ids if not (f_anc & id_bit[x])]
                    if not cands:
                        return None
                    cands.sort(key=lambda x: (sbid[x].tier, item_cost[x], sbid[x].name))
                    d = cands[0]
                    sells_now.append(d)
                    sells_changed = True
                    cur_ids.remove(d)
                    cur_mask ^= id_bit[d]
                    need -= 1

            act_cnt = (cur_mask & active_mask).bit_count() + buy_act
            if act_cnt > 4:
                if cur_ids is owned:
                    cur_ids = list(owned)
                f_anc = fut_comp[idx + 1]
                while act_cnt > 4:
                    cands = [x for x in cur_ids if item_act[x] and not (f_anc & id_bit[x])]
                    if not cands:
                        return None
                    cands.sort(key=lambda x: (sbid[x].tier, item_cost[x], sbid[x].name))
                    d = cands[0]
                    sells_now.append(d)
                    sells_changed = True
                    cur_ids.remove(d)
                    cur_mask ^= id_bit[d]
                    act_cnt -= 1

            if sells_now:
                for s in sells_now:
                    sold_mask |= id_bit[s]
            if cur_ids is owned:
                cur_ids = owned + valid_buys
            else:
                cur_ids.extend(valid_buys)
            for b in valid_buys:
                cur_mask |= id_bit[b]
            owned = cur_ids
            owned_mask = cur_mask
            if not buys_changed and not sells_changed:
                repaired.append(v)
            else:
                repaired.append(ShopVisit(buy_ids=tuple(valid_buys), sell_ids=tuple(sells_now)))
        return repaired if repaired else None

    def _replace_at_visit(vis_list: list[ShopVisit], target_vi: int, old_id: int, new_id: int | None) -> list[ShopVisit]:
        out: list[ShopVisit] = []
        for idx, v in enumerate(vis_list):
            if idx != target_vi and (not v.sell_ids or old_id not in v.sell_ids):
                out.append(v)
                continue
            if idx == target_vi:
                nb = tuple(
                    (new_id if (b == old_id and new_id is not None) else b)
                    for b in v.buy_ids
                    if not (b == old_id and new_id is None)
                )
            else:
                nb = v.buy_ids
            if not nb:
                continue
            if v.sell_ids and old_id in v.sell_ids:
                ns = tuple(
                    (new_id if (s == old_id and new_id is not None) else s)
                    for s in v.sell_ids
                    if not (s == old_id and new_id is None)
                )
            else:
                ns = v.sell_ids
            out.append(ShopVisit(buy_ids=nb, sell_ids=ns))
        return out

    # Score cleaned seeds
    scored_seeds: list[tuple[float, str, list[ShopVisit], TimelineEval]] = []
    for s_name, raw_vis in seed_plans:
        clean_vis = _strip_rebuys_and_legalize(raw_vis) or list(raw_vis)
        ev = evaluator.evaluate_plan(clean_vis)
        scored_seeds.append((ev.total_score, s_name, clean_vis, ev))
    scored_seeds.sort(key=lambda x: x[0], reverse=True)

    best_overall_vis = scored_seeds[0][2]
    best_overall_ev = scored_seeds[0][3]
    best_log: list[str] = [f"Seed '{scored_seeds[0][1]}': J={best_overall_ev.total_score:.5f}"]

    for seed_rank, (_, s_name, init_vis, init_ev) in enumerate(scored_seeds[:2]):
        cur_vis = list(init_vis)
        cur_ev, states, v_exec_min = evaluator.build_prefix_checkpoints(cur_vis)
        trace = [f"[Seed #{seed_rank+1} {s_name}] J={cur_ev.total_score:.5f} (trips={cur_ev.total_trips}, sells={cur_ev.true_sells})"]

        def _prefix_for(first_changed_vi: int) -> _MinuteState | None:
            if first_changed_vi <= 0 or (first_changed_vi - 1) >= len(v_exec_min):
                return None
            # Exact lossless resume: a modified visit i can fire as early as the minute visit i-1 fired.
            prev_vi = first_changed_vi - 1
            m_prev = v_exec_min[prev_vi]
            if m_prev <= 0 or m_prev >= len(states):
                return None
            st_idx = m_prev
            while st_idx > 0 and states[st_idx].v_idx > prev_vi:
                st_idx -= 1
            return states[st_idx] if st_idx > 0 else None

        def _commit(new_vis: list[ShopVisit], desc: str) -> None:
            nonlocal cur_vis, cur_ev, states, v_exec_min
            cur_vis = new_vis
            cur_ev, states, v_exec_min = evaluator.build_prefix_checkpoints(cur_vis)
            trace.append(f"  {desc} -> J={cur_ev.total_score:.5f}")

        for rnd in range(max_rounds):
            improved_rnd = False
            cand_m3_best: dict[int, float] = {}

            # --- MOVE 0: Cancel any unnecessary explicit sells ---
            for _ in range(3):
                best_cs = None
                for vi, v in enumerate(cur_vis):
                    if not v.sell_ids:
                        continue
                    p_st = _prefix_for(vi)
                    for sid in v.sell_ids:
                        ns = tuple(s for s in v.sell_ids if s != sid)
                        trial = cur_vis[:vi] + [ShopVisit(buy_ids=v.buy_ids, sell_ids=ns)] + cur_vis[vi + 1:]
                        sc = evaluator.evaluate_score_fast(trial, prefix_state=p_st)
                        if sc > cur_ev.total_score + 1e-6 and (best_cs is None or sc > best_cs[0]):
                            best_cs = (sc, trial, f"r{rnd} CancelSell {sbid[sid].name}@V{vi+1}")
                if best_cs is not None:
                    _commit(best_cs[1], best_cs[2])
                    improved_rnd = True
                else:
                    break

            # --- MOVE 0b (P3.6): Atomic paired temporary buy->sell cleanup ---
            for _ in range(3):
                best_pc = None
                for vi, v in enumerate(cur_vis):
                    for bi in v.buy_ids:
                        sell_vjs = [vj for vj in range(vi + 1, len(cur_vis)) if bi in cur_vis[vj].sell_ids]
                        if not sell_vjs:
                            continue
                        vj = sell_vjs[0]
                        p_st = _prefix_for(vi)
                        # Variant A: strip bi from vi.buy_ids and all later sell_ids
                        cand_trials: list[tuple[list[ShopVisit], str]] = [
                            (_replace_at_visit(cur_vis, vi, bi, None), f"r{rnd} PairClean {sbid[bi].name}@V{vi+1}->V{vj+1}")
                        ]
                        # Variants B/C: if vi also carried an explicit sell (e.g. bundled filler forced an early sell),
                        # test canceling it at vi or deferring it to vj where bi was sold.
                        if len(v.buy_ids) >= 2 and v.sell_ids:
                            nb_vi = tuple(b for b in v.buy_ids if b != bi)
                            for sid in v.sell_ids:
                                ns_vi = tuple(s for s in v.sell_ids if s != sid)
                                # Variant B: cancel co-sell at vi
                                t_can = list(cur_vis)
                                t_can[vi] = ShopVisit(buy_ids=nb_vi, sell_ids=ns_vi)
                                for k in sell_vjs:
                                    t_can[k] = ShopVisit(buy_ids=t_can[k].buy_ids, sell_ids=tuple(s for s in t_can[k].sell_ids if s != bi))
                                cand_trials.append((t_can, f"r{rnd} PairClean+Cancel {sbid[bi].name}/{sbid[sid].name}@V{vi+1}->V{vj+1}"))
                                # Variant C: defer co-sell from vi to vj
                                t_def = list(cur_vis)
                                t_def[vi] = ShopVisit(buy_ids=nb_vi, sell_ids=ns_vi)
                                for k in sell_vjs:
                                    ns_k = tuple(s for s in t_def[k].sell_ids if s != bi)
                                    if k == vj and sid not in ns_k:
                                        ns_k = ns_k + (sid,)
                                    t_def[k] = ShopVisit(buy_ids=t_def[k].buy_ids, sell_ids=ns_k)
                                cand_trials.append((t_def, f"r{rnd} PairClean+Defer {sbid[bi].name}/{sbid[sid].name}@V{vi+1}->V{vj+1}"))
                        for raw_t, desc in cand_trials:
                            rep = _strip_rebuys_and_legalize(raw_t)
                            if rep is None:
                                continue
                            use_p = p_st if (len(rep) >= vi and rep[:vi] == cur_vis[:vi]) else None
                            sc = evaluator.evaluate_score_fast(rep, prefix_state=use_p)
                            if sc > cur_ev.total_score + 1e-6 and (best_pc is None or sc > best_pc[0]):
                                best_pc = (sc, rep, desc)
                if best_pc is not None:
                    _commit(best_pc[1], best_pc[2])
                    improved_rnd = True
                else:
                    break

            # --- MOVE 1: Bundle / Split adjacent shop visits ---
            for _ in range(4):
                best_b = None
                for i in range(len(cur_vis) - 1):
                    v1, v2 = cur_vis[i], cur_vis[i + 1]
                    if len(v1.buy_ids) + len(v2.buy_ids) > 3:
                        continue
                    b2_cm = 0
                    for b2 in v2.buy_ids:
                        b2_cm |= comp_mask[b2]
                    if any(b2_cm & id_bit[b1] for b1 in v1.buy_ids):
                        continue
                    merged = ShopVisit(
                        buy_ids=v1.buy_ids + v2.buy_ids,
                        sell_ids=tuple(dict.fromkeys(v1.sell_ids + v2.sell_ids)),
                    )
                    trial = cur_vis[:i] + [merged] + cur_vis[i + 2:]
                    sc = evaluator.evaluate_score_fast(trial, prefix_state=_prefix_for(i))
                    if sc > cur_ev.total_score + 1e-6 and (best_b is None or sc > best_b[0]):
                        best_b = (sc, trial, f"r{rnd} Bundle {i}+{i+1}: {[sbid[b].name for b in merged.buy_ids]}")

                for i, v in enumerate(cur_vis):
                    if len(v.buy_ids) >= 2:
                        p_st_i = _prefix_for(i)
                        split_opts = [(v.sell_ids, ())]
                        if v.sell_ids:
                            split_opts.append(((), v.sell_ids))
                        for sa, sb in split_opts:
                            v_a = ShopVisit(buy_ids=(v.buy_ids[0],), sell_ids=sa)
                            v_b = ShopVisit(buy_ids=v.buy_ids[1:], sell_ids=sb)
                            trial = cur_vis[:i] + [v_a, v_b] + cur_vis[i + 1:]
                            sc = evaluator.evaluate_score_fast(trial, prefix_state=p_st_i)
                            if sc > cur_ev.total_score + 1e-6 and (best_b is None or sc > best_b[0]):
                                best_b = (sc, trial, f"r{rnd} Split {i}: {[sbid[b].name for b in v.buy_ids]}")

                if best_b is not None:
                    _commit(best_b[1], best_b[2])
                    improved_rnd = True
                else:
                    break

            # --- MOVE 2: Reorder visits (timing for 4.8k spikes & early tempo) ---
            for _ in range(4):
                best_o = None
                n_v = len(cur_vis)
                for i in range(n_v):
                    for j in range(max(0, i - 3), min(n_v, i + 4)):
                        if i == j:
                            continue
                        trial = list(cur_vis)
                        v_mv = trial.pop(i)
                        trial.insert(j, v_mv)
                        sc = evaluator.evaluate_score_fast(trial, prefix_state=_prefix_for(min(i, j)))
                        if sc > cur_ev.total_score + 1e-6 and (best_o is None or sc > best_o[0]):
                            best_o = (sc, trial, f"r{rnd} Move {[sbid[b].name for b in v_mv.buy_ids]} {i}->{j}")
                if best_o is not None:
                    _commit(best_o[1], best_o[2])
                    improved_rnd = True
                else:
                    break

            # --- MOVE 3: Lifespan single-item swap + drop (pass 0 exhaustive; inner passes top-K screened) ---
            for m3_it in range(4):
                best_s = None
                owned_all = {bid for v in cur_vis for bid in v.buy_ids}
                base_j = cur_ev.total_score
                if m3_it == 0 or not cand_m3_best or m3_inner_top_k <= 0 or m3_inner_top_k >= len(pool):
                    active_pool = pool
                else:
                    keep_ids = {
                        cid for cid, _ in sorted(cand_m3_best.items(), key=lambda kv: kv[1], reverse=True)[:m3_inner_top_k]
                    }
                    active_pool = [it for it in pool if it.id in keep_ids or it.id not in cand_m3_best]
                for vi, v in enumerate(cur_vis):
                    p_st = _prefix_for(vi)
                    later_cm = 0
                    for v_l in cur_vis[vi + 1:]:
                        for bl in v_l.buy_ids:
                            later_cm |= comp_mask[bl]
                    for bi in v.buy_ids:
                        if later_cm & id_bit[bi]:
                            continue
                        old_it = sbid[bi]

                        # 3a. Drop item completely
                        t_drop = _strip_rebuys_and_legalize(_replace_at_visit(cur_vis, vi, bi, None))
                        if t_drop:
                            sc_d = evaluator.evaluate_score_fast(t_drop, prefix_state=p_st)
                            if sc_d > base_j + 1e-6 and (best_s is None or sc_d > best_s[0]):
                                best_s = (sc_d, t_drop, f"r{rnd} Drop {old_it.name}")

                        # 3b. Swap item over entire lifespan
                        for cand in active_pool:
                            cid = cand.id
                            if cid in owned_all or abs(cand.tier - old_it.tier) > 1:
                                continue
                            if (vi < 4 and cand.tier > 2) or (vi < 8 and cand.tier > 3):
                                continue
                            rep = _strip_rebuys_and_legalize(_replace_at_visit(cur_vis, vi, bi, cid))
                            if rep is None:
                                continue
                            sc = evaluator.evaluate_score_fast(rep, prefix_state=p_st)
                            delta = sc - base_j
                            if delta > cand_m3_best.get(cid, -1e9):
                                cand_m3_best[cid] = delta
                            if sc > base_j + 1e-6 and (best_s is None or sc > best_s[0]):
                                best_s = (sc, rep, f"r{rnd} Swap {old_it.name} -> {cand.name}")
                if best_s is not None:
                    _commit(best_s[1], best_s[2])
                    improved_rnd = True
                else:
                    break

            # --- MOVE 4: Atomic Upgrade-Chain Swap (M3-screened top-K unowned chains; owned/Cultist/unscored unconditional) ---
            top_k_ch = m4_top_k_r0 if rnd == 0 else m4_top_k_later
            for _ in range(2):
                best_ch = None
                owned_all = {bid for v in cur_vis for bid in v.buy_ids}
                early_items = [(vi, bi) for vi, v in enumerate(cur_vis[:6]) for bi in v.buy_ids]
                mid_late_items = [(vi, bi) for vi, v in enumerate(cur_vis) if vi >= 4 for bi in v.buy_ids]

                if top_k_ch > 0 and top_k_ch < len(upgrade_chains) and cand_m3_best:
                    active_chains: list[tuple[ShopItem, ...]] = []
                    unowned_scored: list[tuple[float, tuple[ShopItem, ...]]] = []
                    for ch in upgrade_chains:
                        c_low, c_hi = ch[0], ch[-1]
                        if c_hi.id in owned_all:
                            continue
                        if c_low.id in owned_all or c_hi.id == evaluator.cultist_id or c_hi.id not in cand_m3_best:
                            active_chains.append(ch)
                        else:
                            unowned_scored.append((cand_m3_best[c_hi.id], ch))
                    unowned_scored.sort(key=lambda x: x[0], reverse=True)
                    active_chains.extend(ch for _, ch in unowned_scored[:top_k_ch])
                else:
                    active_chains = upgrade_chains

                for ch in active_chains:
                    c_low, c_hi = ch[0], ch[-1]
                    if c_hi.id in owned_all:
                        continue
                    if c_low.id not in owned_all:
                        for vi_e, bi_e in early_items:
                            if sbid[bi_e].tier > 2:
                                continue
                            p_st = _prefix_for(vi_e)
                            for vi_l, bi_l in mid_late_items:
                                if vi_l <= vi_e or bi_l == bi_e or abs(sbid[bi_l].tier - c_hi.tier) > 1:
                                    continue
                                t1 = _replace_at_visit(cur_vis, vi_e, bi_e, c_low.id)
                                t2 = _replace_at_visit(t1, vi_l, bi_l, c_hi.id)
                                rep = _strip_rebuys_and_legalize(t2)
                                if rep is None:
                                    continue
                                sc = evaluator.evaluate_score_fast(rep, prefix_state=p_st)
                                if sc > cur_ev.total_score + 1e-6 and (best_ch is None or sc > best_ch[0]):
                                    best_ch = (sc, rep, f"r{rnd} ChainSwap ({sbid[bi_e].name}+{sbid[bi_l].name})->({c_low.name}->{c_hi.name})")
                    else:
                        low_vi = next((vi for vi, v in enumerate(cur_vis) if c_low.id in v.buy_ids), -1)
                        for vi_l, bi_l in mid_late_items:
                            if vi_l <= low_vi or abs(sbid[bi_l].tier - c_hi.tier) > 1:
                                continue
                            t1 = _replace_at_visit(cur_vis, vi_l, bi_l, c_hi.id)
                            t2 = [ShopVisit(buy_ids=v.buy_ids, sell_ids=tuple(s for s in v.sell_ids if s != c_low.id)) for v in t1]
                            rep = _strip_rebuys_and_legalize(t2)
                            if rep is None:
                                continue
                            sc = evaluator.evaluate_score_fast(rep, prefix_state=_prefix_for(low_vi))
                            if sc > cur_ev.total_score + 1e-6 and (best_ch is None or sc > best_ch[0]):
                                best_ch = (sc, rep, f"r{rnd} ChainUpg {c_low.name}->{c_hi.name} over {sbid[bi_l].name}")
                        # Zero-slot-cost InsertUpg: insert upgrade of already-owned c_low -> c_hi without deleting a core item
                        base_no_sell = [
                            ShopVisit(buy_ids=v.buy_ids, sell_ids=tuple(s for s in v.sell_ids if s != c_low.id))
                            for v in cur_vis
                        ]
                        min_ins = max(low_vi + 1, 4 if c_hi.tier >= 3 else low_vi + 1)
                        p_ins = _prefix_for(low_vi + 1)
                        for ins_pos in range(min_ins, len(base_no_sell) + 1):
                            t_ins = base_no_sell[:ins_pos] + [ShopVisit(buy_ids=(c_hi.id,))] + base_no_sell[ins_pos:]
                            rep = _strip_rebuys_and_legalize(t_ins)
                            if rep is None:
                                continue
                            sc = evaluator.evaluate_score_fast(rep, prefix_state=p_ins)
                            if sc > cur_ev.total_score + 1e-6 and (best_ch is None or sc > best_ch[0]):
                                best_ch = (sc, rep, f"r{rnd} InsertUpg {c_low.name}->{c_hi.name}@{ins_pos}")
                    # Case C: Insert (c_low early, c_hi mid) while dropping a non-upgraded dead-end mid/late item
                    # (handles econ chains like Monster Rounds -> Cultist without breaking an existing 4.8k spike)
                    if c_low.id not in owned_all and c_low.tier == 1 and c_hi.tier == 3:
                        # Pick best early slot (after visit 0) & mid slot (~visit 5..8)
                        ins_e = min(2, len(cur_vis))
                        ins_m = min(6, len(cur_vis))
                        p_st_c = _prefix_for(ins_e)
                        # Test replacing one dead-end T1/T2 item in the plan with the (c_low -> c_hi) chain
                        for vi_d, v_d in enumerate(cur_vis):
                            if vi_d < 4:
                                continue
                            later_cm_d = 0
                            for v_l in cur_vis[vi_d + 1:]:
                                for bl in v_l.buy_ids:
                                    later_cm_d |= comp_mask[bl]
                            for bi_d in v_d.buy_ids:
                                if later_cm_d & id_bit[bi_d]:
                                    continue
                                if sbid[bi_d].tier > 3:
                                    continue
                                base_d = _replace_at_visit(cur_vis, vi_d, bi_d, None)
                                # Insert c_low early and c_hi at mid
                                t_ins = (
                                    base_d[:ins_e]
                                    + [ShopVisit(buy_ids=(c_low.id,))]
                                    + base_d[ins_e:ins_m]
                                    + [ShopVisit(buy_ids=(c_hi.id,))]
                                    + base_d[ins_m:]
                                )
                                rep = _strip_rebuys_and_legalize(t_ins)
                                if rep is None:
                                    continue
                                sc = evaluator.evaluate_score_fast(rep, prefix_state=p_st_c)
                                if sc > cur_ev.total_score + 1e-6 and (best_ch is None or sc > best_ch[0]):
                                    best_ch = (sc, rep, f"r{rnd} ChainIns ({c_low.name}->{c_hi.name}) drop {sbid[bi_d].name}")
                if best_ch is not None:
                    _commit(best_ch[1], best_ch[2])
                    improved_rnd = True
                else:
                    break

            # --- MOVE 5: Late-game append / upgrade when surplus gold remains by 42m ---
            for _ in range(2):
                end_unspent = (cur_ev.minute_nws[-1] - cur_ev.visit_log[-1]["spent"]) if cur_ev.visit_log else 0.0
                if end_unspent < 2400.0:
                    break
                best_ins = None
                owned_all = {bid for v in cur_vis for bid in v.buy_ids}
                p_end = _prefix_for(len(cur_vis) - 1) if cur_vis else None
                for cand in pool:
                    if cand.id in owned_all or cand.tier < 3:
                        continue
                    rep = _strip_rebuys_and_legalize(cur_vis + [ShopVisit(buy_ids=(cand.id,))])
                    if rep is None:
                        continue
                    sc = evaluator.evaluate_score_fast(rep, prefix_state=p_end)
                    if sc > cur_ev.total_score + 1e-6 and (best_ins is None or sc > best_ins[0]):
                        best_ins = (sc, rep, f"r{rnd} Append {cand.name}")
                if best_ins is not None:
                    _commit(best_ins[1], best_ins[2])
                    improved_rnd = True
                else:
                    break

            if not improved_rnd:
                break

        if cur_ev.total_score > best_overall_ev.total_score:
            best_overall_vis = cur_vis
            best_overall_ev = cur_ev
            best_log = trace

    return best_overall_vis, best_overall_ev, best_log


# === V9 SOLVER BRIDGE HELPERS ===

DEFAULT_V9_CONFIG = TimelineConfig(
    tau_lane_s=1.5,
    tau_mid_s=5.5,
    tau_late_s=7.5,
    tau_scale=1.0,
    beta_tempo=0.20,
    presence_weight=0.40,
)


def plan_from_solver_path(
    curves: list[dict[str, Any]],
    shop_by_name: dict[str, ShopItem],
    shop_by_id: dict[int, ShopItem],
) -> list[ShopVisit]:
    """Convert Stage-1 continuous-curve buy_steps into a deduplicated, legal list[ShopVisit] seed."""
    visits: list[ShopVisit] = []
    ever_bought: set[int] = set()
    owned: set[int] = set()
    for crv in curves:
        for step in crv.get("buy_steps", []):
            nm = step["item"]
            it = shop_by_name.get(nm)
            if it is None or it.id in ever_bought:
                continue
            sells: list[int] = []
            for s_nm in step.get("sold", []):
                s_it = shop_by_name.get(s_nm)
                if s_it is not None and s_it.id in owned:
                    sells.append(s_it.id)
                    owned.discard(s_it.id)
            for u_nm in step.get("upgraded_from", []):
                u_it = shop_by_name.get(u_nm)
                if u_it is not None:
                    owned.discard(u_it.id)
            visits.append(ShopVisit(buy_ids=(it.id,), sell_ids=tuple(sells)))
            ever_bought.add(it.id)
            owned.add(it.id)
    return visits


def build_cultist_seed(shop_by_name: dict[str, ShopItem]) -> list[ShopVisit]:
    """Diverse Monster Rounds -> Cultist Sacrifice seed so Stage 2 always explores the econ basin."""
    seq = [
        "Monster Rounds", "Extra Health", "Melee Lifesteal", "Sprint Boots", "Enduring Speed",
        "Battle Vest", "Cultist Sacrifice", "Enchanter's Emblem", "Spirit Strike", "Spirit Snatch",
        "Bullet Resist Shredder", "Bullet Resilience", "Spirit Resilience", "Hunter's Aura",
        "Scourge", "Juggernaut", "Spellbreaker", "Colossus",
    ]
    sells = {14: ["Melee Lifesteal"], 16: ["Bullet Resist Shredder"], 17: ["Battle Vest"]}
    return plan_from_buy_sequence(seq, shop_by_name, sell_schedule=sells)


def build_lane_anchor_plan(
    eval_model: Any,
    pool: list[ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    ability_steps: list[tuple[str, int, int, int]] | None = None,
    all_comp_fn: Any = None,
    interp_cp_fn: Any = None,
    ab_at_souls_fn: Any = None,
) -> list[ShopVisit]:
    """Fast (~0.3s) zero-float greedy spender used to anchor baseline_power in early/mid minutes."""
    from solver import ability_levels_at_souls, all_component_classes, interpolate_checkpoint

    _comps = all_comp_fn or all_component_classes
    _interp = interp_cp_fn or interpolate_checkpoint
    _ab_fn = ab_at_souls_fn or ability_levels_at_souls
    level_curve = getattr(eval_model, "level_curve", [])

    owned: list[ShopItem] = []
    owned_ids: set[int] = set()
    visits: list[ShopVisit] = []
    spent = 0
    milestones = (
        800, 1600, 2400, 3200, 4000, 4800,
        6400, 8000, 9600, 11200, 12800, 14400,
        17600, 20800, 24000, 27200, 30400, 33600, 38400, 44800, 51200,
    )
    for ms in milestones:
        max_slots = 8 if ms <= 14400 else (10 if ms <= 25600 else 12)
        cp_m = _interp(checkpoints, ms, max_slots_override=max_slots)
        ab_m = _ab_fn(level_curve, ability_steps, float(ms)) if ability_steps else None
        if owned:
            st0, _, _ = aggregate_build_stats(owned)
            base_sc = eval_model.evaluate_build(
                st0, {x.name for x in owned}, cp_m, archetype,
                total_souls=float(ms), ability_levels=ab_m, need_details=False,
            ).objective_score
        else:
            base_sc = 0.0
        best_choice: tuple[float, ShopItem, list[ShopItem], int, list[int]] | None = None
        for cand in pool:
            if cand.id in owned_ids:
                continue
            if ms <= 4800 and cand.tier > 2:
                continue
            if ms <= 12800 and cand.tier > 3:
                continue
            if ms >= 20800 and cand.tier == 1:
                continue
            if ms >= 33600 and cand.tier <= 2:
                continue
            cs = _comps(cand)
            if any(cand.class_name in _comps(x) for x in owned):
                continue
            comp_credit = sum(x.cost for x in owned if x.class_name in cs)
            net_cost = cand.cost - comp_credit
            if spent + net_cost > ms + (0 if ms <= 4800 else 800):
                continue
            trial = [x for x in owned if x.class_name not in cs] + [cand]
            sells: list[int] = []
            sell_loss = 0
            if len(trial) > max_slots:
                cands_s = sorted(owned, key=lambda x: (x.tier, x.cost, x.name))
                d = cands_s[0]
                if d.class_name in cs:
                    continue
                trial = [x for x in trial if x.id != d.id]
                sells.append(d.id)
                sell_loss = d.cost // 2
            if sum(1 for x in trial if x.is_active) > 4:
                continue
            st1, _, _ = aggregate_build_stats(trial)
            sc1 = eval_model.evaluate_build(
                st1, {x.name for x in trial}, cp_m, archetype,
                total_souls=float(ms), ability_levels=ab_m, need_details=False,
            ).objective_score
            gain = sc1 - base_sc
            eff_cost = max(800, net_cost + sell_loss)
            metric = gain / (eff_cost ** 0.80)
            if best_choice is None or metric > best_choice[0]:
                best_choice = (metric, cand, trial, net_cost + sell_loss, sells)
        if best_choice is not None and best_choice[0] > 0.0:
            _, cand, trial, delta_sp, sells = best_choice
            owned = trial
            owned_ids = {x.id for x in owned}
            spent += delta_sp
            visits.append(ShopVisit(buy_ids=(cand.id,), sell_ids=tuple(sells)))
    return visits


def project_timeline_to_checkpoints(
    evl: ContinuousTimelineEvaluator,
    eval_res: TimelineEval,
    checkpoints: list[Checkpoint],
    shop_by_name: dict[str, ShopItem],
    levels_by_cp: dict[str, tuple[int, int, int, int]] | None = None,
) -> list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]]:
    """
    Project a continuous-time TimelineEval onto the 5 discrete Checkpoints for Section 5
    utility swap matrices and legacy checkpoint summaries.
    """
    n_mins = len(eval_res.minute_nws)
    # Replay visit_log chronologically to get exact inventory & sell loss at the end of every minute 1..n_mins
    visits_by_min: dict[int, list[dict[str, Any]]] = {}
    for v in eval_res.visit_log:
        visits_by_min.setdefault(int(v["min"]), []).append(v)

    owned_by_min: list[list[ShopItem]] = []
    sell_loss_by_min: list[int] = []
    cult_div_by_min: list[float] = []
    cult_owned_by_min: list[bool] = []

    cur_owned: list[ShopItem] = []
    cur_sell_loss = 0
    cur_cult_div = 0.0
    for m_idx in range(n_mins):
        m_num = m_idx + 1
        if any(x.name == "Cultist Sacrifice" for x in cur_owned):
            cur_cult_div += evl.cultist_rate_at_m[m_idx]
        for v in visits_by_min.get(m_num, ()):
            for s_nm in v.get("sells", ()):
                s_it = shop_by_name.get(s_nm)
                if s_it is not None:
                    cur_owned = [x for x in cur_owned if x.id != s_it.id]
                    cur_sell_loss += s_it.cost // 2
            for u_nm in v.get("upgrades", ()):
                u_it = shop_by_name.get(u_nm)
                if u_it is not None:
                    cur_owned = [x for x in cur_owned if x.id != u_it.id]
            for b_nm in v.get("buys", ()):
                b_it = shop_by_name.get(b_nm)
                if b_it is not None and all(x.id != b_it.id for x in cur_owned):
                    cur_owned.append(b_it)
        owned_by_min.append(list(cur_owned))
        sell_loss_by_min.append(cur_sell_loss)
        cult_div_by_min.append(cur_cult_div)
        cult_owned_by_min.append(any(x.name == "Cultist Sacrifice" for x in cur_owned))

    # Slice each checkpoint at the last minute whose cumulative spend fits within cp.budget + cult_div
    projected: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] = []
    cult_stage = 0
    for cp in checkpoints:
        m_hit = 0
        for m_i in range(n_mins):
            spent_i = sum(x.cost for x in owned_by_min[m_i]) + sell_loss_by_min[m_i]
            if spent_i <= cp.budget + int(round(cult_div_by_min[m_i])):
                m_hit = m_i
            else:
                break
        items_cp = owned_by_min[m_hit]
        closs_cp = sell_loss_by_min[m_hit]
        cdiv_cp = int(round(cult_div_by_min[m_hit]))
        if cult_owned_by_min[m_hit]:
            cult_stage += 1
        st, _, _ = aggregate_build_stats(items_cp)
        ab_cp = (
            levels_by_cp.get(cp.name)
            if levels_by_cp is not None
            else evl._ab_at_souls(evl.level_curve, evl.ability_steps, float(cp.budget + cdiv_cp))
        )
        m_cp = evl.model.evaluate_build(
            st,
            {x.name for x in items_cp},
            cp,
            evl.archetype,
            total_souls=float(cp.budget + cdiv_cp),
            ability_levels=ab_cp,
        )
        projected.append((cp, items_cp, m_cp, closs_cp, cdiv_cp, cult_stage))
    return projected


def format_timeline_lines(eval_res: TimelineEval) -> list[str]:
    """Render concise chronological shop-visit lines for console & Decision Dossier."""
    out: list[str] = []
    for k, v in enumerate(eval_res.visit_log, 1):
        ex: list[str] = []
        if v["upgrades"]:
            ex.append("UPG:" + "+".join(v["upgrades"]))
        if v["sells"]:
            ex.append("SELL:" + "+".join(v["sells"]))
        ex_s = f" ({', '.join(ex)})" if ex else ""
        out.append(
            f"V{k:02d} @ {v['min']:2d}m ({v['nw']:5d}g, sl={v['slots']:2d}, +{v['cash_jump']:4d}g): "
            f"{' + '.join(v['buys'])}{ex_s}"
        )
    return out


def slice_visit_log_by_checkpoints(
    evl: ContinuousTimelineEvaluator,
    eval_res: TimelineEval,
    checkpoints: list[Checkpoint],
    shop_by_name: dict[str, ShopItem],
) -> tuple[list[list[dict[str, Any]]], list[dict[str, Any]]]:
    """Partition Stage 2 visit_log chronologically onto each checkpoint slice using exact project_timeline_to_checkpoints boundaries."""
    n_mins = len(eval_res.minute_nws)
    visits_by_min: dict[int, list[dict[str, Any]]] = {}
    for v in eval_res.visit_log:
        visits_by_min.setdefault(int(v["min"]), []).append(v)

    owned_by_min: list[list[ShopItem]] = []
    sell_loss_by_min: list[int] = []
    cult_div_by_min: list[float] = []
    cur_owned: list[ShopItem] = []
    cur_sell_loss = 0
    cur_cult_div = 0.0
    for m_idx in range(n_mins):
        m_num = m_idx + 1
        if any(x.name == "Cultist Sacrifice" for x in cur_owned):
            cur_cult_div += evl.cultist_rate_at_m[m_idx]
        for v in visits_by_min.get(m_num, ()):
            for s_nm in v.get("sells", ()):
                s_it = shop_by_name.get(s_nm)
                if s_it is not None:
                    cur_owned = [x for x in cur_owned if x.id != s_it.id]
                    cur_sell_loss += s_it.cost // 2
            for u_nm in v.get("upgrades", ()):
                u_it = shop_by_name.get(u_nm)
                if u_it is not None:
                    cur_owned = [x for x in cur_owned if x.id != u_it.id]
            for b_nm in v.get("buys", ()):
                b_it = shop_by_name.get(b_nm)
                if b_it is not None and all(x.id != b_it.id for x in cur_owned):
                    cur_owned.append(b_it)
        owned_by_min.append(list(cur_owned))
        sell_loss_by_min.append(cur_sell_loss)
        cult_div_by_min.append(cur_cult_div)

    slices: list[list[dict[str, Any]]] = []
    prev_m_num = 0
    for cp in checkpoints:
        m_hit = 0
        for m_i in range(n_mins):
            spent_i = sum(x.cost for x in owned_by_min[m_i]) + sell_loss_by_min[m_i]
            if spent_i <= cp.budget + int(round(cult_div_by_min[m_i])):
                m_hit = m_i
            else:
                break
        m_hit_num = m_hit + 1
        slices.append([v for v in eval_res.visit_log if prev_m_num < int(v["min"]) <= m_hit_num])
        if m_hit_num > prev_m_num:
            prev_m_num = m_hit_num

    overflow = [v for v in eval_res.visit_log if int(v["min"]) > prev_m_num]
    return slices, overflow


def format_phase_visits(visits_slice: list[dict[str, Any]]) -> str:
    """Format a chronological slice of Stage 2 visit_log entries onto one readable line."""
    if not visits_slice:
        return "(no shop visits in slice)"
    parts: list[str] = []
    for v in visits_slice:
        ex: list[str] = [f"@{v['min']}m/{v['nw']/1000.0:.1f}k", f"+{v['cash_jump']}g"]
        if v["upgrades"]:
            ex.append("upg:" + "+".join(v["upgrades"]))
        if v["sells"]:
            ex.append("sell:" + "+".join(v["sells"]))
        parts.append(f"{' + '.join(v['buys'])} ({', '.join(ex)})")
    return " -> ".join(parts)


_AB_NAMES = ("Bashdown", "Blasted", "Rising Ram", "Chain Gang")
_AB_NAME_TO_IDX = {nm: i for i, nm in enumerate(_AB_NAMES)}
_AB_TIER_STEP_AP = (0, 1, 2, 5)
_UNLOCK_PERMS_3 = ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))


def _parse_unlock_and_ap_orders(
    ab_steps: list[tuple[str, int, int, int]],
) -> tuple[tuple[int, int, int], list[int]]:
    unlocks = [_AB_NAME_TO_IDX[nm] for nm, t, _, _ in ab_steps if t == 0 and nm != "Chain Gang"]
    ap_seq = [_AB_NAME_TO_IDX[nm] for nm, t, _, _ in ab_steps if t > 0]
    if len(unlocks) != 3 or set(unlocks) != {0, 1, 2}:
        unlocks = [0, 1, 2]
    if len(ap_seq) != 12:
        ap_seq = [1, 2, 1, 3, 0, 0, 0, 2, 2, 1, 3, 3]
    return (unlocks[0], unlocks[1], unlocks[2]), ap_seq


def compile_legal_ability_steps(
    level_curve: list[tuple[int, int, int]],
    unlock_order_3: tuple[int, int, int],
    ap_seq_12: list[int],
) -> list[tuple[str, int, int, int]]:
    """Compile (basic_unlock_order_3, ap_priority_order_12) into a legal 16-click Patch 5044 sequence."""
    full_unlocks = (unlock_order_3[0], unlock_order_3[1], unlock_order_3[2], 3)
    unlocked = [False, False, False, False]
    tier_of = [-1, -1, -1, -1]
    u_ptr = 0
    ap_ptr = 0
    ap_spent = 0
    prev_ap = -1
    out: list[tuple[str, int, int, int]] = []

    for idx_lc, (req_g, _, cum_ap) in enumerate(level_curve):
        if idx_lc == 0 or cum_ap == prev_ap:
            if u_ptr < 4:
                u_ab = full_unlocks[u_ptr]
                u_ptr += 1
                unlocked[u_ab] = True
                tier_of[u_ab] = 0
                out.append((_AB_NAMES[u_ab], 0, 0, int(req_g)))
        prev_ap = int(cum_ap)
        while ap_ptr < len(ap_seq_12):
            nxt_ab = ap_seq_12[ap_ptr]
            if not unlocked[nxt_ab]:
                break
            nxt_t = tier_of[nxt_ab] + 1
            cost = _AB_TIER_STEP_AP[nxt_t]
            if ap_spent + cost > cum_ap:
                break
            ap_spent += cost
            tier_of[nxt_ab] = nxt_t
            out.append((_AB_NAMES[nxt_ab], nxt_t, cost, ap_spent))
            ap_ptr += 1

    assert len(out) == 16, f"Incomplete Patch 5044 ability schedule ({len(out)}/16)"
    return out


def optimize_ability_order_continuous(
    eval_model: Any,
    shop_by_id: dict[int, ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    visits: list[ShopVisit],
    seed_ab_steps: list[tuple[str, int, int, int]],
    extra_ab_seeds: list[list[tuple[str, int, int, int]]] | None = None,
    config: TimelineConfig | None = None,
    soul_bucket_g: int = 200,
    all_comp_fn: Any = None,
    interp_cp_fn: Any = None,
    ab_at_souls_fn: Any = None,
) -> tuple[list[tuple[str, int, int, int]], int, int]:
    """Closed-loop 36-level Unlock+AP DAG coordinate ascent directly on Stage 2's 1..42m timeline.

    Optimizes unlock permutations, AP relocations, and 2-opt AP swaps directly under closed-loop
    beta_tempo / beta_down_lane feedback with warm (owned_mask, m_idx, s_key, ab) caching, then
    guards acceptance against seed_ab_steps under score_plans_shared_baseline.
    """
    cfg = config or DEFAULT_V9_CONFIG
    seed_list = [seed_ab_steps] + (extra_ab_seeds or [])
    evl = ContinuousTimelineEvaluator(
        eval_model, shop_by_id, checkpoints, archetype,
        ability_steps=seed_ab_steps, config=cfg, soul_bucket_g=soul_bucket_g,
        all_comp_fn=all_comp_fn, interp_cp_fn=interp_cp_fn, ab_at_souls_fn=ab_at_souls_fn,
    )
    cfg0 = dc_replace(cfg, beta_tempo=0.0)
    max_m = [1e-6] * evl.n_mins
    for ab_s in seed_list:
        ev0 = ContinuousTimelineEvaluator(
            eval_model, shop_by_id, checkpoints, archetype,
            ability_steps=ab_s, config=cfg0, soul_bucket_g=soul_bucket_g,
            all_comp_fn=all_comp_fn, interp_cp_fn=interp_cp_fn, ab_at_souls_fn=ab_at_souls_fn,
        )
        r0 = ev0.evaluate_plan(visits)
        for i, sc in enumerate(r0.minute_scores):
            if sc > max_m[i]:
                max_m[i] = sc
    evl.baseline_power = max_m
    lc = evl.level_curve

    u0, ap0 = _parse_unlock_and_ap_orders(seed_ab_steps)
    all_seeds: list[tuple[tuple[int, int, int], list[int]]] = [(u0, ap0)]
    for s_ab in (extra_ab_seeds or ()):
        all_seeds.append(_parse_unlock_and_ap_orders(s_ab))
    for dap in (
        [1, 1, 2, 3, 0, 0, 0, 2, 2, 1, 3, 3],
        [1, 2, 1, 3, 0, 0, 0, 2, 2, 3, 3, 1],
        [1, 1, 3, 2, 0, 0, 0, 3, 3, 2, 2, 1],
        [0, 0, 2, 3, 0, 1, 1, 2, 2, 1, 3, 3],
    ):
        all_seeds.append((u0, dap))

    seen: dict[tuple[tuple[str, int, int, int], ...], float] = {}

    def _score(steps: list[tuple[str, int, int, int]]) -> float:
        k = tuple(steps)
        hit = seen.get(k)
        if hit is not None:
            return hit
        evl.set_ability_steps(steps)
        sc = evl.evaluate_score_fast(visits)
        seen[k] = sc
        return sc

    best_u, best_ap = all_seeds[0]
    best_steps = compile_legal_ability_steps(lc, best_u, best_ap)
    best_sc = _score(best_steps)
    for u_s, ap_s in all_seeds[1:]:
        st = compile_legal_ability_steps(lc, u_s, ap_s)
        sc = _score(st)
        if sc > best_sc + 1e-7:
            best_sc, best_u, best_ap, best_steps = sc, u_s, list(ap_s), st

    for _rnd in range(6):
        cand_best: tuple[float, tuple[int, int, int], list[int], list[tuple[str, int, int, int]]] | None = None
        for u_p in _UNLOCK_PERMS_3:
            if u_p == best_u:
                continue
            st = compile_legal_ability_steps(lc, u_p, best_ap)
            sc = _score(st)
            if sc > best_sc + 1e-7 and (cand_best is None or sc > cand_best[0]):
                cand_best = (sc, u_p, list(best_ap), st)

        n_ap = len(best_ap)
        for i in range(n_ap):
            for j in range(n_ap):
                if i == j or best_ap[i] == best_ap[j]:
                    continue
                t_ap = list(best_ap)
                val = t_ap.pop(i)
                t_ap.insert(j, val)
                if t_ap == best_ap:
                    continue
                st = compile_legal_ability_steps(lc, best_u, t_ap)
                sc = _score(st)
                if sc > best_sc + 1e-7 and (cand_best is None or sc > cand_best[0]):
                    cand_best = (sc, best_u, t_ap, st)

        for i in range(n_ap - 1):
            for j in range(i + 1, n_ap):
                if best_ap[i] == best_ap[j]:
                    continue
                t_ap = list(best_ap)
                t_ap[i], t_ap[j] = t_ap[j], t_ap[i]
                st = compile_legal_ability_steps(lc, best_u, t_ap)
                sc = _score(st)
                if sc > best_sc + 1e-7 and (cand_best is None or sc > cand_best[0]):
                    cand_best = (sc, best_u, t_ap, st)

        if cand_best is not None:
            best_sc, best_u, best_ap, best_steps = cand_best
        else:
            break

    # Final apples-to-apples shared-baseline guard against seed_ab_steps
    if best_steps != seed_ab_steps:
        sh = score_plans_shared_baseline(
            eval_model, shop_by_id, checkpoints, archetype,
            [("seed", visits, seed_ab_steps), ("cand", visits, best_steps)],
            config=cfg, soul_bucket_g=0,
        )
        if sh["cand"]["J_42m"] <= sh["seed"]["J_42m"] + 1e-6:
            return seed_ab_steps, evl.eval_calls, evl.cache_hits
    return best_steps, evl.eval_calls, evl.cache_hits


def score_plans_shared_baseline(
    eval_model: Any,
    shop_by_id: dict[int, ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    plan_specs: list[tuple[str, list[ShopVisit], list[tuple[str, int, int, int]] | None]],
    config: TimelineConfig | None = None,
    horizon_32m: int = 32,
    soul_bucket_g: int = 0,
) -> dict[str, dict[str, Any]]:
    """Apples-to-apples continuous-time scoring on a single shared baseline_power denominator."""
    cfg_base = config or DEFAULT_V9_CONFIG
    evls: dict[str, ContinuousTimelineEvaluator] = {}
    max_m: list[float] | None = None

    for name, visits, ab_steps in plan_specs:
        cfg_i = dc_replace(cfg_base, beta_tempo=0.0)
        evl = ContinuousTimelineEvaluator(
            eval_model, shop_by_id, checkpoints, archetype,
            ability_steps=ab_steps, config=cfg_i, soul_bucket_g=soul_bucket_g,
        )
        cal_res = evl.evaluate_plan(visits)
        if max_m is None:
            max_m = [1e-6] * evl.n_mins
        for i, sc in enumerate(cal_res.minute_scores):
            if sc > max_m[i]:
                max_m[i] = sc
        evl.cfg.beta_tempo = cfg_base.beta_tempo
        evls[name] = evl

    assert max_m is not None
    out: dict[str, dict[str, Any]] = {}
    for name, visits, _ in plan_specs:
        evl = evls[name]
        evl.baseline_power = list(max_m)
        evl._plan_score_cache.clear()
        ev = evl.evaluate_plan(visits)
        h32 = min(horizon_32m, evl.n_mins)
        w32 = sum(evl.min_weights[:h32])
        j_32 = (sum(ev.minute_eff_terms[:h32]) / w32) if w32 > 0.0 else 0.0
        out[name] = {
            "eval": ev,
            "J_42m": ev.total_score,
            "J_32m": j_32,
        }
    return out
