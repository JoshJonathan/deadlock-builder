from __future__ import annotations

import argparse
import concurrent.futures
import itertools
import json
import random
import time
from pathlib import Path
from typing import Any

from heroes.base import BuildMetrics, Checkpoint, HeroCombatModel
from heroes.billy import BillyCombatModel
from items_v4 import (
    EXPLICITLY_MODELED_PASSIVES,
    ShopItem,
    aggregate_build_stats,
    compute_analytical_cultist_dividend,
    load_shop_and_hero as _load_v4,
)
from timing import StageTimer

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
AUDIT_PATH = DATA_DIR / "billy_empirical_audit.json"
V7_CAL_PATH = DATA_DIR / "v7_train_calibration.json"
DOSSIER_PATH = DATA_DIR / "billy_decision_dossier.md"

_CULTIST_ITEM_CACHE: ShopItem | None = None
_TRANSITIVE_COMPS_BY_CLS: dict[str, frozenset[str]] = {}
_PROF: dict[str, float | int] = {"evals": 0, "cache_hits": 0, "restarts_s": 0.0, "polish_s": 0.0}


def _build_transitive_component_map(shop_by_id: dict[int, ShopItem]) -> dict[str, frozenset[str]]:
    """Transitive closure of all direct + multi-hop ancestor component class_names (e.g. Sprint Boots -> Enduring Speed -> Juggernaut)."""
    direct = {it.class_name: list(it.component_classes) for it in shop_by_id.values()}
    memo: dict[str, frozenset[str]] = {}

    def ancestors(cls_name: str, visiting: set[str]) -> frozenset[str]:
        if cls_name in memo:
            return memo[cls_name]
        if cls_name in visiting:
            return frozenset()
        visiting.add(cls_name)
        acc: set[str] = set()
        for c in direct.get(cls_name, ()):
            acc.add(c)
            acc.update(ancestors(c, visiting))
        visiting.remove(cls_name)
        res = frozenset(acc)
        memo[cls_name] = res
        return res

    for cls_name in direct:
        ancestors(cls_name, set())
    return memo


def all_component_classes(it: ShopItem) -> frozenset[str]:
    return _TRANSITIVE_COMPS_BY_CLS.get(it.class_name, frozenset(it.component_classes))


def load_shop_and_hero(hero_id: int):
    global _CULTIST_ITEM_CACHE, _TRANSITIVE_COMPS_BY_CLS
    res = _load_v4(ASSETS_DIR, AUDIT_PATH, hero_id)
    _CULTIST_ITEM_CACHE = res[1].get("Cultist Sacrifice")
    _TRANSITIVE_COMPS_BY_CLS = _build_transitive_component_map(res[0])
    return res


def load_calibrated_checkpoints(use_empirical_cal: bool = True, include_ultra: bool = True) -> list[Checkpoint]:
    """
    Completely leak-free calibration loader: reads ONLY Train-only v7_train_calibration.json
    (zero dependency on v4_calibration.json which touched Vault).
    """
    tcal = (
        json.loads(V7_CAL_PATH.read_text(encoding="utf-8"))["checkpoints"]
        if (use_empirical_cal and V7_CAL_PATH.exists())
        else {}
    )

    def g(cp_name: str, key: str, day0_default: float) -> float:
        return float(tcal.get(cp_name, {}).get(key, day0_default))

    def hps(cp_name: str, key: str, day0_default: float) -> float:
        raw = tcal.get(cp_name, {}).get(key)
        return round(float(raw) * 3.2, 1) if raw is not None else day0_default

    cps = [
        Checkpoint(
            "early_4.8k", 4800, 10, 9,
            g("early_4.8k", "enemy_bullet_resist_mean", 0.025),
            g("early_4.8k", "enemy_spirit_resist_mean", 0.010),
            0.90, 0.45, 320.0,
            g("early_4.8k", "enemy_hp_p50", 1100), g("early_4.8k", "enemy_sp_p50", 16),
            hps("early_4.8k", "enemy_tot_hps_mean", 7.7),
            g("early_4.8k", "enemy_b_shred", 0.020), g("early_4.8k", "enemy_s_shred", 0.015),
            hps("early_4.8k", "enemy_tot_hps_p75", 12.5),
        ),
        Checkpoint(
            "mid_14.4k", 14400, 19, 10,
            g("mid_14.4k", "enemy_bullet_resist_mean", 0.080),
            g("mid_14.4k", "enemy_spirit_resist_mean", 0.060),
            0.65, 0.45, 620.0,
            g("mid_14.4k", "enemy_hp_p50", 1680), g("mid_14.4k", "enemy_sp_p50", 45),
            hps("mid_14.4k", "enemy_tot_hps_mean", 8.3),
            g("mid_14.4k", "enemy_b_shred", 0.076), g("mid_14.4k", "enemy_s_shred", 0.060),
            hps("mid_14.4k", "enemy_tot_hps_p75", 12.2),
        ),
        Checkpoint(
            "late_25.6k", 25600, 27, 10,
            g("late_25.6k", "enemy_bullet_resist_mean", 0.125),
            g("late_25.6k", "enemy_spirit_resist_mean", 0.149),
            0.52, 0.45, 920.0,
            g("late_25.6k", "enemy_hp_p50", 2630), g("late_25.6k", "enemy_sp_p50", 85),
            hps("late_25.6k", "enemy_tot_hps_mean", 31.7),
            g("late_25.6k", "enemy_b_shred", 0.124), g("late_25.6k", "enemy_s_shred", 0.115),
            hps("late_25.6k", "enemy_tot_hps_p75", 43.2),
        ),
        Checkpoint(
            "end_38.4k", 38400, 32, 12,
            g("end_38.4k", "enemy_bullet_resist_mean", 0.160),
            g("end_38.4k", "enemy_spirit_resist_mean", 0.241),
            0.48, 0.45, 1250.0,
            g("end_38.4k", "enemy_hp_p50", 3300), g("end_38.4k", "enemy_sp_p50", 114),
            hps("end_38.4k", "enemy_tot_hps_mean", 46.7),
            g("end_38.4k", "enemy_b_shred", 0.134), g("end_38.4k", "enemy_s_shred", 0.155),
            hps("end_38.4k", "enemy_tot_hps_p75", 61.8),
        ),
    ]
    if include_ultra:
        end_cp = cps[-1]
        cps.append(
            Checkpoint(
                "ultra_51.2k", 51200, 35, 12,
                min(0.22, end_cp.enemy_bullet_resist * 1.15),
                min(0.32, end_cp.enemy_spirit_resist * 1.15),
                0.46, 0.45, 1480.0,
                round(end_cp.enemy_hp * 1.10, 0), round(end_cp.enemy_sp * 1.12, 1),
                round(end_cp.enemy_target_hps * 1.15, 1),
                min(0.20, end_cp.enemy_bullet_shred * 1.10),
                min(0.24, end_cp.enemy_spirit_shred * 1.10),
                round(end_cp.enemy_target_hps_p75 * 1.15, 1),
            )
        )
    return cps


PHANTOM_CHECKPOINTS = load_calibrated_checkpoints(use_empirical_cal=True, include_ultra=False)


def cultist_budget_dividend(cp_name: str, owns_now: bool, prev_stage: int) -> tuple[int, int]:
    return compute_analytical_cultist_dividend(_CULTIST_ITEM_CACHE, cp_name, owns_now, prev_stage)


BINARY_UTILITY_CATALOG: list[tuple[str, str | None, str]] = [
    ("Dispel Magic",          None,           "Cleanse silences/roots/anti-heal + 250 heal + 2m/s"),
    ("Unstoppable",           None,           "5.5s preemptive CC/silence immunity during Chain Gang engage"),
    ("Indomitable",           None,           "Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res"),
    ("Debuff Reducer",        None,           "Cheap passive 25% status/CC resistance"),
    ("Cursed Relic",          None,           "3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg"),
    ("Focus Lens",            "spirit_heavy", "4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP"),
    ("Ethereal Shift",        None,           "4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff"),
    ("Divine Barrier",        None,           "Cleanse + 600 combat barrier + 2.75m/s + 10% range"),
    ("Slowing Hex",           None,           "Active dash/movement-ability mute to trap targets in Chain Gang"),
    ("Knockdown",             None,           "Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven)"),
    ("Phantom Strike",        None,           "25m teleport + anti-air pull-down + 3s Disarm & 40% slow"),
    ("Majestic Leap",         None,           "Macro flank engage + high-ground LoS holding + barrier"),
    ("Warp Stone",            "gun_heavy",    "11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!)"),
    ("Greater Expansion",     None,           "Global +30% range/radius across all abilities + 10% TechResist"),
    ("Stamina Mastery",       None,           "+2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion"),
    ("Silencer",              "spirit_heavy", "4s on-hit bullet Silence vs caster hyper-carries"),
    ("Inhibitor",             "gun_heavy",    "-30% ALL outgoing enemy damage & -40% anti-heal"),
    ("Refresher",             None,           "Double Chain Gang + double Rising Ram/Bashdown full reset"),
    ("Transcendent Cooldown", None,           "Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar)"),
    ("Superior Duration",     None,           "Global +28% ability/item duration + 8% Bullet Resist"),
    ("Healbane",              "high_sustain", "Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls"),
    ("Decay",                 "high_sustain", "-55% targeted anti-heal + 1.95%/s current-HP bleed"),
    ("Toxic Bullets",         "high_sustain", "-40% gun anti-heal + % max-HP bleed vs tanks"),
    ("Crippling Headshot",    "high_sustain", "-16% Bullet/Spirit shred + -40% anti-heal on headshot"),
    ("Plated Armor",          "gun_heavy",    "30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets)"),
    ("Spellbreaker",          "spirit_heavy", "18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD)"),
    ("Witchmail",             "spirit_heavy", "22% Spirit Resist + -4s ability CD per >=75 spirit hit"),
    ("Scourge",               "spirit_heavy", "Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura"),
    ("Return Fire",           "gun_heavy",    "6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist"),
    ("Metal Skin",            "gun_heavy",    "5s bullet immunity (with -1.5m/s move & -20% dash penalty)"),
    ("Counterspell",          "spirit_heavy", "Skill-check parry cleanse"),
]

META_BENCHMARKS = {
    "Phantom_Cluster0_Bashdown": {
        "early_4.8k":  ["Close Quarters", "Melee Lifesteal", "Monster Rounds", "Stalker", "Extra Charge"],
        "mid_14.4k":   ["Cultist Sacrifice", "Stalker", "Lifestrike", "Spirit Snatch", "Battle Vest", "Close Quarters", "Extra Charge"],
        "late_25.6k":  ["Cultist Sacrifice", "Stalker", "Lifestrike", "Spirit Snatch", "Battle Vest", "Spirit Resilience", "Rapid Recharge", "Crushing Fists"],
        "end_38.4k":   ["Cultist Sacrifice", "Stalker", "Lifestrike", "Spirit Snatch", "Battle Vest", "Spirit Resilience", "Rapid Recharge", "Crushing Fists", "Greater Expansion", "Plated Armor", "Dispel Magic"],
    },
    "Phantom_Cluster1_Brawler": {
        "early_4.8k":  ["Close Quarters", "Melee Lifesteal", "Stalker", "Battle Vest"],
        "mid_14.4k":   ["Point Blank", "Stalker", "Lifestrike", "Spirit Snatch", "Battle Vest", "Bullet Resist Shredder"],
        "late_25.6k":  ["Point Blank", "Stalker", "Lifestrike", "Spirit Snatch", "Battle Vest", "Spirit Resilience", "Crushing Fists", "Berserker"],
        "end_38.4k":   ["Point Blank", "Lifestrike", "Spirit Snatch", "Battle Vest", "Spirit Resilience", "Crushing Fists", "Berserker", "Juggernaut", "Colossus", "Dispel Magic"],
    },
}


def has_redundant_component(build: list[ShopItem]) -> bool:
    classes = {it.class_name for it in build}
    for it in build:
        comps = all_component_classes(it)
        if comps and not comps.isdisjoint(classes):
            return True
    return False


def compute_sell_loss(prev_build: list[ShopItem] | None, new_build: list[ShopItem]) -> int:
    if not prev_build:
        return 0
    new_ids = {it.id for it in new_build}
    consumed_components: set[str] | None = None
    loss = 0
    for old in prev_build:
        if old.id in new_ids:
            continue
        if consumed_components is None:
            consumed_components = set()
            for it in new_build:
                comps = all_component_classes(it)
                if comps:
                    consumed_components.update(comps)
        if old.class_name not in consumed_components:
            loss += old.cost // 2
    return loss


def compute_save_float_factor(prev_build: list[ShopItem] | None, new_build: list[ShopItem], cp: Checkpoint) -> float:
    """Softened T4 cash-float tempo friction calibrated to NW-fixed 22m data (wt=0.20 at 25.6k, 0.08 at >=38.4k)."""
    if cp.budget <= 4800:
        return 1.0
    prev_ids = {x.id for x in (prev_build or [])}
    prev_by_cls = {x.class_name: x.cost for x in (prev_build or [])}
    float_frac = 0.0
    for it in new_build:
        if it.tier == 4 and it.id not in prev_ids:
            comp_credit = sum(prev_by_cls.get(c, 0) for c in all_component_classes(it))
            jump = max(0, it.cost - comp_credit)
            float_frac += (0.5 * jump) / max(cp.budget, 1)
    wt = 0.20 if cp.budget <= 26000 else 0.08
    return max(0.90, 1.0 - wt * float_frac)


def build_candidate_pool(shop_by_id: dict[int, ShopItem]) -> list[ShopItem]:
    pool = []
    for it in shop_by_id.values():
        if it.name in EXPLICITLY_MODELED_PASSIVES:
            pool.append(it)
        elif any(
            it.innate(k) > 0
            for k in (
                "BonusHealth", "BonusBaseHealth", "BulletResist", "TechResist",
                "BonusMeleeDamagePercent", "BonusMoveSpeed", "BonusAbilityCharges",
                "TechRangeMultiplier", "BaseAttackDamagePercent", "BonusFireRate",
                "Stamina", "CooldownReduction", "TechPower", "SpiritPower",
            )
        ):
            pool.append(it)
    return sorted(pool, key=lambda x: (x.tier, x.name))


def optimize_checkpoint(
    model: HeroCombatModel,
    pool: list[ShopItem],
    cp: Checkpoint,
    archetype: str,
    prev_build: list[ShopItem] | None = None,
    prior_cum_loss: int = 0,
    prev_cultist_stage: int = 0,
    restarts: int = 75,
    steps: int = 190,
    rng_seed: int = 42,
    eval_cache: dict[tuple[frozenset[int], int], tuple[BuildMetrics, int]] | None = None,
    polish_seeds: int = 2,
    ability_levels: tuple[int, int, int, int] | None = None,
    enable_2x2: bool = False,
) -> list[tuple[list[ShopItem], BuildMetrics, int, int, int, float]]:
    rng = random.Random(rng_seed)
    prev_ids = {it.id for it in (prev_build or [])}
    prev_by_cls = {it.class_name: it.cost for it in (prev_build or [])}
    prev_pairs = [(it.id, it.class_name, it.cost // 2) for it in (prev_build or [])]
    has_prev = bool(prev_pairs)

    eligible: list[ShopItem] = []
    for it in pool:
        if it.cost > cp.budget + 1200:
            continue
        if cp.budget <= 4800 and it.tier > 2:
            continue
        if cp.budget <= 14400 and it.tier > 3:
            continue
        if cp.budget >= 25600 and it.tier == 1 and it.id not in prev_ids:
            continue
        if cp.budget >= 25600 and it.name == "Trophy Collector" and it.id not in prev_ids:
            continue
        if cp.budget >= 51200 and it.tier <= 2 and it.id not in prev_ids:
            continue
        eligible.append(it)

    comp_sets: dict[int, frozenset[str]] = {it.id: all_component_classes(it) for it in eligible}
    for it in (prev_build or []):
        if it.id not in comp_sets:
            comp_sets[it.id] = all_component_classes(it)

    t34_eligible = [it for it in eligible if it.cost >= 3200]
    cultist_id = _CULTIST_ITEM_CACHE.id if _CULTIST_ITEM_CACHE is not None else -1
    div_yes, stage_yes = cultist_budget_dividend(cp.name, True, prev_cultist_stage)
    div_no, stage_no = cultist_budget_dividend(cp.name, False, prev_cultist_stage)
    max_div = div_yes if div_yes >= div_no else div_no
    max_eff_budget = cp.budget + max_div - prior_cum_loss
    max_slots = cp.max_slots
    cp_budget = cp.budget
    save_wt = 0.0 if cp_budget <= 4800 else (0.20 if cp_budget <= 26000 else 0.08)

    seen_builds: dict[frozenset[int], tuple[list[ShopItem], BuildMetrics, int, int, int, float]] = {}

    def is_valid(b: list[ShopItem]) -> tuple[bool, int, int, int, frozenset[int]]:
        n = len(b)
        if n == 0 or n > max_slots:
            return False, 0, 0, prev_cultist_stage, frozenset()
        cost = 0
        actives = 0
        owns_cultist = False
        for x in b:
            cost += x.cost
            if x.is_active:
                actives += 1
            if x.id == cultist_id:
                owns_cultist = True
        if cost > max_eff_budget or actives > 4:
            return False, 0, 0, prev_cultist_stage, frozenset()

        key = frozenset(x.id for x in b)
        if len(key) != n:
            return False, 0, 0, prev_cultist_stage, key

        classes = {x.class_name for x in b}
        for x in b:
            cs = comp_sets[x.id]
            if cs and not cs.isdisjoint(classes):
                return False, 0, 0, prev_cultist_stage, key

        div, next_stage = (div_yes, stage_yes) if owns_cultist else (div_no, stage_no)
        if cost + prior_cum_loss > cp_budget + div:
            return False, prior_cum_loss, div, next_stage, key

        step_loss = 0
        if has_prev:
            consumed: set[str] | None = None
            for pid, pcls, ploss in prev_pairs:
                if pid in key:
                    continue
                if consumed is None:
                    consumed = set()
                    for x in b:
                        cs = comp_sets[x.id]
                        if cs:
                            consumed.update(cs)
                if pcls not in consumed:
                    step_loss += ploss
        cum_loss = prior_cum_loss + step_loss
        if cost + cum_loss > cp_budget + div:
            return False, cum_loss, div, next_stage, key
        return True, cum_loss, div, next_stage, key

    def score_build(
        b: list[ShopItem],
        cum_loss: int,
        div: int,
        next_stage: int,
        key: frozenset[int],
    ) -> tuple[BuildMetrics, float]:
        cached_local = seen_builds.get(key)
        if cached_local is not None:
            _PROF["cache_hits"] += 1
            return cached_local[1], cached_local[5]

        shared_key = (key, div)
        shared = eval_cache.get(shared_key) if eval_cache is not None else None
        if shared is not None:
            _PROF["cache_hits"] += 1
            m, cost = shared
        else:
            _PROF["evals"] += 1
            st, cost, _ = aggregate_build_stats(b)
            m = model.evaluate_build(st, {x.name for x in b}, cp, archetype, total_souls=cp_budget + div, ability_levels=ability_levels)
            if eval_cache is not None:
                eval_cache[shared_key] = (m, cost)

        unspent_div = (cp_budget + div) - (cost + cum_loss)
        if unspent_div < 0:
            unspent_div = 0
        elif unspent_div > div:
            unspent_div = div
        div_carry = 1.0 + 0.55 * (unspent_div / max(cp_budget, 1))

        save_fac = 1.0
        if save_wt > 0.0:
            float_frac = 0.0
            for x in b:
                if x.tier == 4 and x.id not in prev_ids:
                    comp_credit = 0
                    for c in comp_sets[x.id]:
                        comp_credit += prev_by_cls.get(c, 0)
                    jump = x.cost - comp_credit
                    if jump > 0:
                        float_frac += (0.5 * jump) / cp_budget
            if float_frac > 0.0:
                sf = 1.0 - save_wt * float_frac
                save_fac = 0.90 if sf < 0.90 else sf

        eff_sc = m.objective_score * save_fac * div_carry
        seen_builds[key] = (list(b), m, cum_loss, div, next_stage, eff_sc)
        return m, eff_sc

    _t_rst = time.perf_counter()
    eligible_ids = {it.id for it in eligible}
    for r in range(restarts):
        cur: list[ShopItem] = []
        if prev_build and r < int(restarts * 0.80):
            cur = [it for it in prev_build if it.id in eligible_ids]
            ok, cl, div, nst, key = is_valid(cur)
            while cur and not ok:
                cur.pop()
                ok, cl, div, nst, key = is_valid(cur)
        shuffled = eligible[:]
        rng.shuffle(shuffled)
        for cand in shuffled:
            if cand in cur:
                continue
            cs = comp_sets[cand.id]
            trial = ([x for x in cur if x.class_name not in cs] if cs else cur[:]) + [cand]
            ok, _, _, _, _ = is_valid(trial)
            if ok:
                cur = trial

        ok, cl, div, nst, key = is_valid(cur)
        if not ok:
            continue
        cur_m, cur_eff = score_build(cur, cl, div, nst, key)

        for _ in range(steps):
            move = rng.random()
            trial = cur[:]
            if move < 0.45 and trial:
                idx = rng.randrange(len(trial))
                cand = rng.choice(eligible)
                if cand in trial:
                    continue
                cs = comp_sets[cand.id]
                trial[idx] = cand
                if cs:
                    trial = [x for x in trial if x.id == cand.id or x.class_name not in cs]
            elif move < 0.72 and len(trial) >= 2:
                i1, i2 = rng.sample(range(len(trial)), 2)
                rem_ids = {trial[i1].id, trial[i2].id}
                cs = comp_sets[(cand := rng.choice(eligible)).id]
                if cand.id not in rem_ids and cand in trial:
                    continue
                trial = [x for x in trial if x.id not in rem_ids and (not cs or x.class_name not in cs)] + [cand]
            elif move < 0.88:
                cand = rng.choice(eligible)
                if cand in trial:
                    continue
                cs = comp_sets[cand.id]
                trial = ([x for x in trial if x.class_name not in cs] if cs else trial) + [cand]
            else:
                if not trial:
                    continue
                trial.pop(rng.randrange(len(trial)))
                for _k in range(2):
                    cand = rng.choice(eligible)
                    if cand not in trial:
                        ok2, _, _, _, _ = is_valid(trial + [cand])
                        if ok2:
                            trial.append(cand)

            ok, cl, div, nst, key = is_valid(trial)
            if not ok:
                continue
            tm, teff = score_build(trial, cl, div, nst, key)
            if teff > cur_eff:
                cur, cur_m, cur_eff = trial, tm, teff

    _PROF["restarts_s"] += time.perf_counter() - _t_rst

    def polish_local(
        start_entry: tuple[list[ShopItem], BuildMetrics, int, int, int, float],
        enable_2x2: bool = False,
    ) -> tuple[list[ShopItem], BuildMetrics, int, int, int, float]:
        """Lossless Variable Neighborhood Descent: 0/1-drop -> 2-drop/1-add -> 1-drop/2-add & targeted 2-for-2 breakpoint swaps."""
        cur_b, cur_m, cur_cl, cur_div, cur_st, cur_eff = start_entry
        for _outer in range(4):
            # Phase 1: Exhaustive 0-drop add + 1-drop swap steepest ascent (also tracks top candidate single-swap deltas)
            cand_best_sc: dict[int, float] = {}
            while True:
                best_entry = (cur_b, cur_m, cur_cl, cur_div, cur_st, cur_eff)
                cur_ids = {x.id for x in cur_b}
                cur_classes = {x.class_name for x in cur_b}
                cur_cost = sum(x.cost for x in cur_b)
                cur_len = len(cur_b)

                for cand in eligible:
                    cid = cand.id
                    if cid in cur_ids:
                        continue
                    cs = comp_sets[cid]
                    has_comp = bool(cs) and not cs.isdisjoint(cur_classes)
                    upg_save = sum(x.cost for x in cur_b if x.class_name in cs) if has_comp else 0
                    c_cost = cand.cost

                    # 0-drop add
                    if (cur_len < max_slots or has_comp) and (cur_cost - upg_save + c_cost <= max_eff_budget):
                        trial = ([x for x in cur_b if x.class_name not in cs] if has_comp else cur_b[:]) + [cand]
                        ok, cl, div, nst, key = is_valid(trial)
                        if ok:
                            tm, teff = score_build(trial, cl, div, nst, key)
                            if teff > cand_best_sc.get(cid, -1.0):
                                cand_best_sc[cid] = teff
                            if teff > best_entry[5] + 1e-6:
                                best_entry = (trial, tm, cl, div, nst, teff)

                    # 1-drop swap
                    for idx in range(cur_len):
                        dropped = cur_b[idx]
                        d_save = 0 if (has_comp and dropped.class_name in cs) else dropped.cost
                        if cur_cost - upg_save - d_save + c_cost > max_eff_budget:
                            continue
                        if has_comp:
                            rem_id = dropped.id
                            trial = [x for x in cur_b if x.id != rem_id and x.class_name not in cs] + [cand]
                        else:
                            trial = cur_b[:idx] + cur_b[idx + 1:] + [cand]
                        ok, cl, div, nst, key = is_valid(trial)
                        if ok:
                            tm, teff = score_build(trial, cl, div, nst, key)
                            if teff > cand_best_sc.get(cid, -1.0):
                                cand_best_sc[cid] = teff
                            if teff > best_entry[5] + 1e-6:
                                best_entry = (trial, tm, cl, div, nst, teff)

                if best_entry[5] > cur_eff + 1e-6:
                    cur_b, cur_m, cur_cl, cur_div, cur_st, cur_eff = best_entry
                else:
                    break

            # Phase 2: 2-drop upgrade into T3/T4 (entered only after Phase 1 converges)
            n_cur = len(cur_b)
            if n_cur < 2:
                break
            best_entry = (cur_b, cur_m, cur_cl, cur_div, cur_st, cur_eff)
            cur_ids = {x.id for x in cur_b}
            cur_classes = {x.class_name for x in cur_b}
            cur_cost = sum(x.cost for x in cur_b)
            cand_has_comp = {
                c.id: (bool(comp_sets[c.id]) and not comp_sets[c.id].isdisjoint(cur_classes))
                for c in t34_eligible
                if c.id not in cur_ids
            }

            for i1 in range(n_cur - 1):
                d1 = cur_b[i1]
                d1_id, d1_cost = d1.id, d1.cost
                for i2 in range(i1 + 1, n_cur):
                    d2 = cur_b[i2]
                    d2_id = d2.id
                    rem_cost_base = cur_cost - d1_cost - d2.cost
                    base_rem: list[ShopItem] | None = None
                    for cand in t34_eligible:
                        cid = cand.id
                        if cid in cur_ids:
                            continue
                        has_comp = cand_has_comp[cid]
                        if not has_comp and rem_cost_base + cand.cost > max_eff_budget:
                            continue
                        if base_rem is None:
                            base_rem = [x for x in cur_b if x.id != d1_id and x.id != d2_id]
                        if has_comp:
                            cs = comp_sets[cid]
                            trial = [x for x in base_rem if x.class_name not in cs] + [cand]
                        else:
                            trial = base_rem + [cand]
                        ok, cl, div, nst, key = is_valid(trial)
                        if ok:
                            tm, teff = score_build(trial, cl, div, nst, key)
                            if teff > best_entry[5] + 1e-6:
                                best_entry = (trial, tm, cl, div, nst, teff)

            if best_entry[5] > cur_eff + 1e-6:
                cur_b, cur_m, cur_cl, cur_div, cur_st, cur_eff = best_entry
                continue

            # Phase 3 (on primary seed): 1-drop -> 2-add & targeted 2-for-2 category-breakpoint swaps
            if enable_2x2 and cand_best_sc:
                top_pool = [
                    it for it in eligible
                    if it.id not in cur_ids and it.id in cand_best_sc
                ]
                top_pool.sort(key=lambda x: cand_best_sc[x.id], reverse=True)
                top_pool = top_pool[:12]
                n_top = len(top_pool)

                # 3a. 1-drop -> 2-add (e.g., splitting a T3/T4 into two T2s/T3s that hit an investment breakpoint)
                if n_cur < max_slots:
                    for idx in range(n_cur):
                        d1 = cur_b[idx]
                        if d1.cost < 3200:
                            continue
                        base1 = cur_b[:idx] + cur_b[idx + 1:]
                        rem_c = cur_cost - d1.cost
                        for j1 in range(n_top - 1):
                            c1 = top_pool[j1]
                            for j2 in range(j1 + 1, n_top):
                                c2 = top_pool[j2]
                                if rem_c + c1.cost + c2.cost > max_eff_budget:
                                    continue
                                cs12 = comp_sets[c1.id] | comp_sets[c2.id]
                                trial = ([x for x in base1 if x.class_name not in cs12] if cs12 else base1) + [c1, c2]
                                ok, cl, div, nst, key = is_valid(trial)
                                if ok:
                                    tm, teff = score_build(trial, cl, div, nst, key)
                                    if teff > best_entry[5] + 1e-6:
                                        best_entry = (trial, tm, cl, div, nst, teff)

                # 3b. Targeted 2-for-2 swaps across category-investment breakpoints
                if best_entry[5] <= cur_eff + 1e-6 and n_cur >= 2:
                    top_2x2 = top_pool[:8]
                    n_t2 = len(top_2x2)
                    for i1 in range(n_cur - 1):
                        d1 = cur_b[i1]
                        for i2 in range(i1 + 1, n_cur):
                            d2 = cur_b[i2]
                            rem_c = cur_cost - d1.cost - d2.cost
                            base2 = [x for x in cur_b if x.id != d1.id and x.id != d2.id]
                            for j1 in range(n_t2 - 1):
                                c1 = top_2x2[j1]
                                for j2 in range(j1 + 1, n_t2):
                                    c2 = top_2x2[j2]
                                    if rem_c + c1.cost + c2.cost > max_eff_budget:
                                        continue
                                    # Only test pairs that actually alter category spend distribution or total cost
                                    if {d1.slot, d2.slot} == {c1.slot, c2.slot} and (c1.cost + c2.cost) <= (d1.cost + d2.cost):
                                        continue
                                    cs12 = comp_sets[c1.id] | comp_sets[c2.id]
                                    trial = ([x for x in base2 if x.class_name not in cs12] if cs12 else base2) + [c1, c2]
                                    ok, cl, div, nst, key = is_valid(trial)
                                    if ok:
                                        tm, teff = score_build(trial, cl, div, nst, key)
                                        if teff > best_entry[5] + 1e-6:
                                            best_entry = (trial, tm, cl, div, nst, teff)

                if best_entry[5] > cur_eff + 1e-6:
                    cur_b, cur_m, cur_cl, cur_div, cur_st, cur_eff = best_entry
                    continue
            break
        return cur_b, cur_m, cur_cl, cur_div, cur_st, cur_eff

    _t_pol = time.perf_counter()
    ranked = sorted(seen_builds.values(), key=lambda x: x[5], reverse=True)
    seeds: list[tuple[list[ShopItem], BuildMetrics, int, int, int, float]] = []
    for cand in ranked:
        c_ids = {x.id for x in cand[0]}
        if all(len(c_ids ^ {x.id for x in prev[0]}) >= 2 for prev in seeds):
            seeds.append(cand)
        if len(seeds) >= polish_seeds:
            break
    polished = [polish_local(s, enable_2x2=(enable_2x2 and idx == 0)) for idx, s in enumerate(seeds)]
    _PROF["polish_s"] += time.perf_counter() - _t_pol

    all_cands = sorted(polished + list(seen_builds.values()), key=lambda x: x[5], reverse=True)
    diverse: list[tuple[list[ShopItem], BuildMetrics, int, int, int, float]] = []
    for cand in all_cands:
        c_ids = {x.id for x in cand[0]}
        if all(len(c_ids ^ {x.id for x in prev[0]}) >= 2 for prev in diverse):
            diverse.append(cand)
        if len(diverse) >= 8:
            break
    # Ensure at least 2 zero-additional-sell-loss diverse builds are preserved when transitioning from prev_build
    if has_prev:
        zero_add_kept = sum(1 for c in diverse if c[2] == prior_cum_loss)
        if zero_add_kept < 2:
            for cand in all_cands:
                if cand[2] != prior_cum_loss:
                    continue
                c_ids = {x.id for x in cand[0]}
                if all(len(c_ids ^ {x.id for x in prev[0]}) >= 2 for prev in diverse):
                    diverse.append(cand)
                    zero_add_kept += 1
                if zero_add_kept >= 2 or len(diverse) >= 10:
                    break
    return diverse


TRAJECTORY_CP_WEIGHTS: dict[str, float] = {
    # Grounded in non-outcome Train match reach (100% / 99.6% / 91.4% / 43.5% / 8.5%)
    # and time-in-phase (35.3% / 25.7% / 24.7% / 11.9% / 2.5%), replacing arbitrary 42% >=38.4k weighting.
    "early_4.8k": 0.14,
    "mid_14.4k": 0.27,
    "late_25.6k": 0.34,
    "end_38.4k": 0.20,
    "ultra_51.2k": 0.05,
}

DRAFT_BRANCH_SPECS: list[tuple[str, str, str]] = [
    ("bashdown_tempo", "spirit_skew", "Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)"),
    ("bashdown_tempo", "gun_skew",    "Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)"),
]

INVESTMENT_MAJOR_BREAKPOINTS: tuple[int, ...] = (4800, 8000, 11200, 16000, 22400, 28800)


class _LobbyScopedModel:
    """Zero-physics-change adapter that evaluates BillyCombatModel under a fixed draft lobby."""

    def __init__(self, base_model: BillyCombatModel, lobby_override: str) -> None:
        self.base_model = base_model
        self.lobby_override = lobby_override
        self.level_curve = base_model.level_curve
        self.archetypes = base_model.archetypes

    def evaluate_build(
        self,
        stats: dict[str, Any],
        item_names: set[str],
        cp: Checkpoint,
        archetype: str,
        total_souls: float | None = None,
        lobby_override: str | None = None,
        hps_override: float | None = None,
        ability_levels: tuple[int, int, int, int] | None = None,
    ) -> BuildMetrics:
        return self.base_model.evaluate_build(
            stats,
            item_names,
            cp,
            archetype,
            total_souls=total_souls,
            lobby_override=(lobby_override if lobby_override is not None else self.lobby_override),
            hps_override=hps_override,
            ability_levels=ability_levels,
        )


def beam_search_trajectory(
    model: HeroCombatModel,
    pool: list[ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    beam_width: int = 5,
    ability_levels_by_cp: dict[str, tuple[int, int, int, int]] | None = None,
    restarts_scale: float = 1.0,
) -> tuple[
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None,
]:
    """5-checkpoint backward-seeded beam search with upgrade-prefix retention & sell-loss stratification."""
    cp_weight = TRAJECTORY_CP_WEIGHTS
    cp_eval_caches: dict[str, dict[tuple[frozenset[int], int], tuple[BuildMetrics, int]]] = {
        cp.name: {} for cp in checkpoints
    }

    # Backward lookahead: discover unconstrained mid/late/end targets to identify zero-dead-end upgrade prefixes
    mid_late_end_cls: set[str] = set()
    late_end_cls: set[str] = set()
    for target_idx in (1, 2, 3):
        if target_idx >= len(checkpoints):
            continue
        tcp = checkpoints[target_idx]
        t_cands = optimize_checkpoint(
            model=model,
            pool=pool,
            cp=tcp,
            archetype=archetype,
            prev_build=None,
            prior_cum_loss=0,
            prev_cultist_stage=0,
            restarts=max(14, int(24 * restarts_scale)),
            steps=150,
            rng_seed=9100 + target_idx * 37,
            eval_cache=cp_eval_caches[tcp.name],
            polish_seeds=1,
            ability_levels=(ability_levels_by_cp.get(tcp.name) if ability_levels_by_cp else None),
        )
        for items, _, _, _, _, _ in t_cands[:6]:
            for it in items:
                mid_late_end_cls.add(it.class_name)
                mid_late_end_cls.update(all_component_classes(it))
                if target_idx >= 2:
                    late_end_cls.add(it.class_name)
                    late_end_cls.update(all_component_classes(it))

    early_prefix_pool = [it for it in pool if it.class_name in mid_late_end_cls]
    mid_clean_pool = [it for it in pool if it.class_name in late_end_cls]
    beams: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]]]] = [(0.0, [])]

    for cp_idx, cp in enumerate(checkpoints):
        cp_eval_cache = cp_eval_caches[cp.name]
        raw_expansions: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], float]] = []
        for b_idx, (traj_sc, path) in enumerate(beams):
            prev_items = path[-1][1] if path else None
            prev_loss = path[-1][3] if path else 0
            prev_cstage = path[-1][5] if path else 0
            cands = optimize_checkpoint(
                model=model,
                pool=pool,
                cp=cp,
                archetype=archetype,
                prev_build=prev_items,
                prior_cum_loss=prev_loss,
                prev_cultist_stage=prev_cstage,
                restarts=max(18, int((65 if cp_idx == 0 else (45 if cp.name == "ultra_51.2k" else 52)) * restarts_scale)),
                steps=170,
                rng_seed=500 + cp_idx * 43 + b_idx * 17,
                eval_cache=cp_eval_cache,
                polish_seeds=3 if cp_idx == 0 else 2,
                ability_levels=(ability_levels_by_cp.get(cp.name) if ability_levels_by_cp else None),
                enable_2x2=(restarts_scale >= 0.75 and b_idx < 3 and cp_idx >= 1),
            )
            take_w = max(beam_width, 6) if cp_idx == 0 else max(beam_width, 5)
            chosen_keys: set[frozenset[int]] = set()
            for items, m, cum_loss, cdiv, cstage, eff_sc in cands[:take_w]:
                k_it = frozenset(x.id for x in items)
                if k_it not in chosen_keys:
                    chosen_keys.add(k_it)
                    raw_expansions.append((traj_sc, path + [(cp, items, m, cum_loss, cdiv, cstage)], eff_sc))
            # Include any extra zero-additional-sell-loss builds returned past take_w
            for items, m, cum_loss, cdiv, cstage, eff_sc in cands[take_w:]:
                if cum_loss == prev_loss:
                    k_it = frozenset(x.id for x in items)
                    if k_it not in chosen_keys:
                        chosen_keys.add(k_it)
                        raw_expansions.append((traj_sc, path + [(cp, items, m, cum_loss, cdiv, cstage)], eff_sc))

            # Backward-guided zero-dead-end prefix expansions at early_4.8k & mid_14.4k
            if cp_idx == 0 and len(early_prefix_pool) >= 6:
                p_cands = optimize_checkpoint(
                    model=model,
                    pool=early_prefix_pool,
                    cp=cp,
                    archetype=archetype,
                    prev_build=None,
                    prior_cum_loss=0,
                    prev_cultist_stage=0,
                    restarts=max(18, int(45 * restarts_scale)),
                    steps=160,
                    rng_seed=7100 + b_idx * 17,
                    eval_cache=cp_eval_cache,
                    polish_seeds=3,
                    ability_levels=(ability_levels_by_cp.get(cp.name) if ability_levels_by_cp else None),
                )
                for items, m, cum_loss, cdiv, cstage, eff_sc in p_cands[:6]:
                    k_it = frozenset(x.id for x in items)
                    if k_it not in chosen_keys:
                        chosen_keys.add(k_it)
                        raw_expansions.append((traj_sc, path + [(cp, items, m, cum_loss, cdiv, cstage)], eff_sc))
            elif cp_idx == 1 and b_idx < 4 and len(mid_clean_pool) >= 8:
                prev_id_set = {x.id for x in (prev_items or [])}
                clean_sub = list({x.id: x for x in (mid_clean_pool + list(prev_items or []))}.values())
                p_cands = optimize_checkpoint(
                    model=model,
                    pool=clean_sub,
                    cp=cp,
                    archetype=archetype,
                    prev_build=prev_items,
                    prior_cum_loss=prev_loss,
                    prev_cultist_stage=prev_cstage,
                    restarts=max(14, int(25 * restarts_scale)),
                    steps=150,
                    rng_seed=7200 + b_idx * 17,
                    eval_cache=cp_eval_cache,
                    polish_seeds=1,
                    ability_levels=(ability_levels_by_cp.get(cp.name) if ability_levels_by_cp else None),
                )
                for items, m, cum_loss, cdiv, cstage, eff_sc in p_cands[:3]:
                    k_it = frozenset(x.id for x in items)
                    if k_it not in chosen_keys:
                        chosen_keys.add(k_it)
                        raw_expansions.append((traj_sc, path + [(cp, items, m, cum_loss, cdiv, cstage)], eff_sc))

        max_cp_sc = max(x[2] for x in raw_expansions) if raw_expansions else 1.0
        next_beams = [
            (traj_sc + cp_weight[cp.name] * (eff_sc / max(max_cp_sc, 1e-6)), new_path)
            for traj_sc, new_path, eff_sc in raw_expansions
        ]
        next_beams.sort(key=lambda x: x[0], reverse=True)

        pruned: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]]]] = []
        keep_w = max(beam_width, 12) if cp_idx == 0 else max(beam_width, 6)
        if cp_idx == 0:
            # Keep balanced mix: top overall + top upgrade-clean prefix openers
            prefix_id_set = {x.id for x in early_prefix_pool}
            for cand in next_beams:
                c_ids = {x.id for x in cand[1][-1][1]}
                if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                    pruned.append(cand)
                if len(pruned) >= keep_w // 2:
                    break
            for cand in next_beams:
                c_ids = {x.id for x in cand[1][-1][1]}
                if not c_ids.issubset(prefix_id_set):
                    continue
                if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                    pruned.append(cand)
                if len(pruned) >= keep_w:
                    break
            for cand in next_beams:
                if len(pruned) >= keep_w:
                    break
                c_ids = {x.id for x in cand[1][-1][1]}
                if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                    pruned.append(cand)
        else:
            # Reserve 2 beam slots for lowest-sell-loss trajectories at mid/late so myopic sell-loss openers cannot crowd out clean lines
            reserve_clean = 2 if cp_idx in (1, 2) else 0
            for cand in next_beams:
                c_ids = {x.id for x in cand[1][-1][1]}
                if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                    pruned.append(cand)
                if len(pruned) >= keep_w - reserve_clean:
                    break
            if reserve_clean > 0 and next_beams:
                min_loss = min(c[1][-1][3] for c in next_beams)
                for cand in next_beams:
                    if len(pruned) >= keep_w:
                        break
                    if cand[1][-1][3] > min_loss + 400:
                        continue
                    c_ids = {x.id for x in cand[1][-1][1]}
                    if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                        pruned.append(cand)
            for cand in next_beams:
                if len(pruned) >= keep_w:
                    break
                c_ids = {x.id for x in cand[1][-1][1]}
                if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                    pruned.append(cand)
        pruned.sort(key=lambda x: x[0], reverse=True)
        beams = pruned

    best_path = beams[0][1]
    alt_path = None
    best_end = {x.id for x in best_path[-2][1]}
    for _, p in beams[1:]:
        if len(best_end ^ {x.id for x in p[-2][1]}) >= 3:
            alt_path = p
            break
    if alt_path is None and len(beams) > 1:
        alt_path = beams[1][1]
    return best_path, alt_path


ABILITY_NAMES = ("Bashdown", "Blasted", "Rising Ram", "Chain Gang")
ABILITY_SHORT = ("B", "Bl", "R", "CG")
TIER_CUM_AP = (0, 1, 3, 8)
TIER_STEP_AP = (0, 1, 2, 5)


def optimize_ability_order(
    model: BillyCombatModel,
    path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    archetype: str,
) -> tuple[
    list[tuple[str, int, int, int]],
    dict[str, tuple[int, int, int, int]],
    dict[str, int],
]:
    """Globally optimal 12-step AP-by-AP ability upgrade order via exact 256-state DAG DP.

    Models Deadlock's exact 1/2/5 AP saving mechanic: transitioning from state `s` to `s'`
    costing `d_ap` holds state `s` across AP levels `[ap(s), ap(s') - 1]` before unlocking `s'`.
    """
    from items_v4 import boons_and_ap_at_souls

    cp_weight = TRAJECTORY_CP_WEIGHTS
    all_states = [(b, bl, r, cg) for b in range(4) for bl in range(4) for r in range(4) for cg in range(4)]

    cp_aps: list[int] = []
    cp_souls: list[float] = []
    norm_scores_by_cp: list[dict[tuple[int, int, int, int], float]] = []
    for cp, items, _, _, cdiv, _ in path:
        souls = float(cp.budget + cdiv)
        cp_souls.append(souls)
        _, ap_i = boons_and_ap_at_souls(model.level_curve, souls)
        cp_aps.append(min(32, max(1, int(ap_i))))
        st_vec, _, _ = aggregate_build_stats(items)
        names = {x.name for x in items}
        raw_sc: dict[tuple[int, int, int, int], float] = {}
        best_sc = 1e-9
        for s in all_states:
            sc = model.evaluate_build(st_vec, names, cp, archetype, total_souls=souls, ability_levels=s).objective_score
            raw_sc[s] = sc
            if sc > best_sc:
                best_sc = sc
        norm_scores_by_cp.append({s: sc / best_sc for s, sc in raw_sc.items()})

    # Exact heroes.json level_curve soul threshold for each AP 1..32 -> linear soul-space interpolation
    # between bounding checkpoints (eliminates right-endpoint phase shift & late-AP overweighting).
    ap_soul_thr: dict[int, float] = {}
    for req_g, _, cum_ap in model.level_curve:
        if cum_ap > 0 and cum_ap not in ap_soul_thr:
            ap_soul_thr[cum_ap] = float(req_g)

    ap_interp: dict[int, list[tuple[int, float]]] = {}
    ap_w: dict[int, float] = {0: 0.0}
    for a in range(1, 33):
        s_a = ap_soul_thr.get(a, cp_souls[-1])
        if s_a <= cp_souls[0]:
            w_vec = [(0, 1.0)]
        elif s_a >= cp_souls[-1]:
            w_vec = [(len(path) - 1, 1.0)]
        else:
            w_vec = [(len(path) - 1, 1.0)]
            for idx in range(len(path) - 1):
                if cp_souls[idx] <= s_a <= cp_souls[idx + 1]:
                    frac = (s_a - cp_souls[idx]) / max(1.0, cp_souls[idx + 1] - cp_souls[idx])
                    w_vec = [(idx, 1.0 - frac), (idx + 1, frac)]
                    break
        ap_interp[a] = w_vec
        s_next = ap_soul_thr.get(a + 1, s_a + 2600.0)
        d_souls = max(400.0, s_next - s_a)
        ap_w[a] = sum(wt * cp_weight[path[idx][0].name] for idx, wt in w_vec) * (d_souls / 1000.0)
    tot_ap_w = sum(ap_w[a] for a in range(1, 33))
    if tot_ap_w > 0.0:
        for a in range(1, 33):
            ap_w[a] /= tot_ap_w

    # Exact DAG longest-path DP ordered by cumulative AP cost 0..32
    states_by_ap = sorted(all_states, key=lambda s: sum(TIER_CUM_AP[x] for x in s))
    dp: dict[tuple[int, int, int, int], float] = {(0, 0, 0, 0): 0.0}
    parent: dict[tuple[int, int, int, int], tuple[tuple[int, int, int, int], int, int]] = {}

    for s in states_by_ap:
        if s not in dp:
            continue
        cur_val = dp[s]
        c0 = sum(TIER_CUM_AP[x] for x in s)
        for ab_idx in range(4):
            lvl = s[ab_idx]
            if lvl >= 3:
                continue
            # Exact heroes.json level_info rule: 4th EAbilityUnlocks (Chain Gang) unlocks at lvl 8 (3,200g), after 4 AP
            if ab_idx == 3 and lvl == 0 and c0 < 4:
                continue
            nxt_lvl = lvl + 1
            c1 = c0 + TIER_STEP_AP[nxt_lvl]
            ns = s[:ab_idx] + (nxt_lvl,) + s[ab_idx + 1:]
            # Holding state `s` while saving AP across [c0, c1 - 1]
            edge_r = 0.0
            for a in range(max(1, c0), min(32, c1)):
                sc_a = sum(wt * norm_scores_by_cp[idx][s] for idx, wt in ap_interp[a])
                edge_r += ap_w[a] * sc_a
            if c1 == 32:
                sc_32 = sum(wt * norm_scores_by_cp[idx][ns] for idx, wt in ap_interp[32])
                edge_r += ap_w[32] * sc_32
            cand_val = cur_val + edge_r
            if ns not in dp or cand_val > dp[ns] + 1e-12:
                dp[ns] = cand_val
                parent[ns] = (s, ab_idx, nxt_lvl)

    # Backtrack optimal 12-step upgrade order from (3, 3, 3, 3)
    rev_steps: list[tuple[str, int, int, int, tuple[int, int, int, int]]] = []
    cur = (3, 3, 3, 3)
    while cur != (0, 0, 0, 0):
        prev_s, ab_idx, nxt_lvl = parent[cur]
        cum_ap = sum(TIER_CUM_AP[x] for x in cur)
        rev_steps.append((ABILITY_NAMES[ab_idx], nxt_lvl, TIER_STEP_AP[nxt_lvl], cum_ap, cur))
        cur = prev_s
    rev_steps.reverse()

    levels_by_cp: dict[str, tuple[int, int, int, int]] = {}
    ap_by_cp: dict[str, int] = {}
    for idx, (cp, _, _, _, _, _) in enumerate(path):
        cap = cp_aps[idx]
        ap_by_cp[cp.name] = cap
        active = (0, 0, 0, 0)
        for _, _, _, cum_ap, st_tuple in rev_steps:
            if cum_ap <= cap:
                active = st_tuple
            else:
                break
        levels_by_cp[cp.name] = active

    steps_out = [(nm, t, cost, cap) for nm, t, cost, cap, _ in rev_steps]
    return steps_out, levels_by_cp, ap_by_cp


def format_skill_tag(levels: tuple[int, int, int, int], ap_val: int) -> str:
    return f"Skills[B{levels[0]}/Bl{levels[1]}/R{levels[2]}/CG{levels[3]} @{ap_val}AP]"


def format_ability_order(steps: list[tuple[str, int, int, int]]) -> str:
    return " -> ".join(f"{nm} T{t} ({cum} AP)" for nm, t, _, cum in steps)


def solve_joint_trajectory(
    model: BillyCombatModel,
    pool: list[ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    beam_width: int = 5,
) -> tuple[
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None,
    list[tuple[str, int, int, int]],
    dict[str, tuple[int, int, int, int]],
    dict[str, int],
]:
    """Coupled joint (ability_order, item_trajectory) coordinate ascent."""
    # Pass 1: warm-up item trajectory -> globally optimal 12-step ability order
    p1_best, _ = beam_search_trajectory(model, pool, checkpoints, archetype, beam_width=beam_width, restarts_scale=0.60)
    ab_steps, levels_by_cp, ap_by_cp = optimize_ability_order(model, p1_best, archetype)

    # Pass 2: full item trajectory conditioned on optimal ability order -> confirm fixed point
    best_path, alt_path = beam_search_trajectory(
        model, pool, checkpoints, archetype, beam_width=beam_width, ability_levels_by_cp=levels_by_cp, restarts_scale=1.0
    )
    ab_steps2, levels_by_cp2, ap_by_cp2 = optimize_ability_order(model, best_path, archetype)
    if levels_by_cp2 != levels_by_cp:
        # One additional fixed-point pass when ability order shifted after Pass 2
        best_path, alt_path = beam_search_trajectory(
            model, pool, checkpoints, archetype, beam_width=beam_width, ability_levels_by_cp=levels_by_cp2, restarts_scale=0.80
        )
        ab_steps2, levels_by_cp3, ap_by_cp2 = optimize_ability_order(model, best_path, archetype)
        if levels_by_cp3 != levels_by_cp2:
            levels_by_cp2 = levels_by_cp3
            refreshed: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] = []
            for cp, items, _, closs, cdiv, cstage in best_path:
                st, _, _ = aggregate_build_stats(items)
                m_new = model.evaluate_build(
                    st, {x.name for x in items}, cp, archetype, total_souls=cp.budget + cdiv, ability_levels=levels_by_cp2[cp.name]
                )
                refreshed.append((cp, items, m_new, closs, cdiv, cstage))
            best_path = refreshed
            if alt_path is not None:
                refreshed_alt: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] = []
                for cp, items, _, closs, cdiv, cstage in alt_path:
                    st, _, _ = aggregate_build_stats(items)
                    m_new = model.evaluate_build(
                        st, {x.name for x in items}, cp, archetype, total_souls=cp.budget + cdiv, ability_levels=levels_by_cp2[cp.name]
                    )
                    refreshed_alt.append((cp, items, m_new, closs, cdiv, cstage))
                alt_path = refreshed_alt
    return best_path, alt_path, ab_steps2, levels_by_cp2, ap_by_cp2


def _solve_archetype_worker(args: tuple[str, str | None, bool, int]) -> tuple[
    str,
    str | None,
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None,
    list[tuple[str, int, int, int]],
    dict[str, tuple[int, int, int, int]],
    dict[str, int],
    dict[str, float | int],
    float,
]:
    """Windows spawn-safe top-level worker for parallel joint ability+item beam search (core or draft-branch)."""
    arch, lobby_override, use_empirical_cal, beam_width = args
    t0 = time.perf_counter()
    for _k in _PROF:
        _PROF[_k] = 0 if isinstance(_PROF[_k], int) else 0.0
    shop_by_id, _, hero_json, kit_items = load_shop_and_hero(72)
    checkpoints = load_calibrated_checkpoints(use_empirical_cal=use_empirical_cal, include_ultra=True)
    base_model = BillyCombatModel(hero_json, kit_items)
    eff_model: Any = _LobbyScopedModel(base_model, lobby_override) if lobby_override else base_model
    pool = build_candidate_pool(shop_by_id)
    best_path, alt_path, ab_steps, levels_by_cp, ap_by_cp = solve_joint_trajectory(
        eff_model, pool, checkpoints, arch, beam_width=beam_width
    )
    return arch, lobby_override, best_path, alt_path, ab_steps, levels_by_cp, ap_by_cp, dict(_PROF), time.perf_counter() - t0


def _bp_tier(spend: int) -> int:
    tier = 0
    for bp in INVESTMENT_MAJOR_BREAKPOINTS:
        if spend >= bp:
            tier = bp
    return tier


def analyze_utility_swaps(
    model: HeroCombatModel,
    shop_by_name: dict[str, ShopItem],
    base_build: list[ShopItem],
    prev_build: list[ShopItem] | None,
    prior_cum_loss: int,
    prev_cultist_stage: int,
    cp: Checkpoint,
    archetype: str,
    ability_levels: tuple[int, int, int, int] | None = None,
) -> list[dict[str, Any]]:
    base_st, base_cost, _ = aggregate_build_stats(base_build)
    base_div, _ = cultist_budget_dividend(cp.name, any(x.name == "Cultist Sacrifice" for x in base_build), prev_cultist_stage)
    base_loss = prior_cum_loss + compute_sell_loss(prev_build, base_build)
    base_names = {x.name for x in base_build}
    base_m = model.evaluate_build(base_st, base_names, cp, archetype, total_souls=cp.budget + base_div, ability_levels=ability_levels)
    base_unspent_div = min(base_div, max(0, (cp.budget + base_div) - (base_cost + base_loss)))
    base_tempo_mult = compute_save_float_factor(prev_build, base_build, cp) * (1.0 + 0.55 * (base_unspent_div / max(cp.budget, 1)))
    base_eff = base_m.objective_score * base_tempo_mult
    base_bp = {
        "W": _bp_tier(base_st["spend_weapon"]),
        "V": _bp_tier(base_st["spend_vitality"]),
        "S": _bp_tier(base_st["spend_spirit"]),
    }

    high_sustain_hps = max(cp.enemy_target_hps_p75 * 1.45, 55.0)
    base_trig_scores = {
        "spirit_heavy": model.evaluate_build(base_st, base_names, cp, archetype, total_souls=cp.budget + base_div, lobby_override="spirit_skew", ability_levels=ability_levels).objective_score * base_tempo_mult,
        "gun_heavy":    model.evaluate_build(base_st, base_names, cp, archetype, total_souls=cp.budget + base_div, lobby_override="gun_skew", ability_levels=ability_levels).objective_score * base_tempo_mult,
        "high_sustain": model.evaluate_build(base_st, base_names, cp, archetype, total_souls=cp.budget + base_div, hps_override=high_sustain_hps, ability_levels=ability_levels).objective_score * base_tempo_mult,
    }

    filler_names = (
        "Extra Health", "Extended Magazine", "Close Quarters", "Melee Lifesteal", "Monster Rounds",
        "Enchanter's Emblem", "Battle Vest", "Bullet Resist Shredder", "Stalker", "Swift Striker",
        "Guardian Ward", "Enduring Speed", "Debuff Reducer", "Cold Front", "Compress Cooldown",
        "Lifestrike", "Point Blank", "Berserker", "Hunter's Aura", "Bullet Resilience",
        "Spirit Resilience", "Escalating Resilience", "Greater Expansion", "Dispel Magic",
    )
    fillers = [
        shop_by_name[n] for n in filler_names
        if n in shop_by_name and not (cp.budget >= 25600 and shop_by_name[n].tier == 1)
    ]

    rows: list[dict[str, Any]] = []
    for util_name, trig_key, role_desc in BINARY_UTILITY_CATALOG:
        u = shop_by_name.get(util_name)
        if not u or u.cost > cp.budget:
            continue
        if cp.budget <= 14400 and u.tier >= 4:
            continue

        wpa_str = f"{u.ctrl_wpa:+.2%} ({u.pick_rate:.1%})" if u.ctrl_wpa is not None else f"low-n ({u.pick_rate:.1%})"
        if util_name in base_names:
            rows.append({"item": util_name, "tier": u.tier, "slot": u.slot[:3], "role": role_desc, "status": "ALREADY_IN_CORE", "wpa_str": wpa_str, "trig_str": "CORE", "rank_delta": 999.0})
            continue

        best_swap: dict[str, Any] | None = None
        comp_set = set(all_component_classes(u))
        cand_drop_sets: list[tuple[ShopItem, ...]] = [()]
        cand_drop_sets.extend((x,) for x in base_build)
        if u.cost >= 1600:
            cand_drop_sets.extend(itertools.combinations(base_build, 2))

        for drops in cand_drop_sets:
            drop_ids = {d.id for d in drops}
            base_trial = [x for x in base_build if x.id not in drop_ids and x.class_name not in comp_set] + [u]
            if len(base_trial) > cp.max_slots:
                continue

            trial_variants: list[tuple[list[ShopItem], ShopItem | None]] = [(base_trial, None)]
            if len(base_trial) < cp.max_slots:
                bt_ids = {x.id for x in base_trial}
                bt_cls = {x.class_name for x in base_trial}
                bt_cost = sum(x.cost for x in base_trial)
                max_rem = cp.budget + 1200 - bt_cost
                for fl in fillers:
                    if fl.cost <= max_rem and fl.id not in bt_ids and fl.class_name not in bt_cls:
                        trial_variants.append((base_trial + [fl], fl))

            for trial, added_fill in trial_variants:
                if len(trial) > cp.max_slots or sum(1 for x in trial if x.is_active) > 4 or has_redundant_component(trial):
                    continue
                owns_cult = any(x.name == "Cultist Sacrifice" for x in trial)
                t_div, _ = cultist_budget_dividend(cp.name, owns_cult, prev_cultist_stage)
                trial_loss = prior_cum_loss + compute_sell_loss(prev_build, trial)
                trial_st, trial_cost, _ = aggregate_build_stats(trial)
                if trial_cost + trial_loss > cp.budget + t_div:
                    continue

                trial_names = {x.name for x in trial}
                t_unspent_div = min(t_div, max(0, (cp.budget + t_div) - (trial_cost + trial_loss)))
                t_tempo_mult = compute_save_float_factor(prev_build, trial, cp) * (1.0 + 0.55 * (t_unspent_div / max(cp.budget, 1)))

                # Optimize trigger-keyed counters directly on their trigger-lobby objective (fixes neutral-objective mismatch)
                trig_delta_pct: float | None = None
                trig_str = "binary"
                if trig_key == "spirit_heavy":
                    tm_tr = model.evaluate_build(trial_st, trial_names, cp, archetype, total_souls=cp.budget + t_div, lobby_override="spirit_skew", ability_levels=ability_levels).objective_score * t_tempo_mult
                    trig_delta_pct = ((tm_tr - base_trig_scores["spirit_heavy"]) / max(base_trig_scores["spirit_heavy"], 1e-6)) * 100.0
                    trig_str = f"Spi:{trig_delta_pct:+.1f}%"
                elif trig_key == "gun_heavy":
                    tm_tr = model.evaluate_build(trial_st, trial_names, cp, archetype, total_souls=cp.budget + t_div, lobby_override="gun_skew", ability_levels=ability_levels).objective_score * t_tempo_mult
                    trig_delta_pct = ((tm_tr - base_trig_scores["gun_heavy"]) / max(base_trig_scores["gun_heavy"], 1e-6)) * 100.0
                    trig_str = f"Gun:{trig_delta_pct:+.1f}%"
                elif trig_key == "high_sustain":
                    tm_tr = model.evaluate_build(trial_st, trial_names, cp, archetype, total_souls=cp.budget + t_div, hps_override=high_sustain_hps, ability_levels=ability_levels).objective_score * t_tempo_mult
                    trig_delta_pct = ((tm_tr - base_trig_scores["high_sustain"]) / max(base_trig_scores["high_sustain"], 1e-6)) * 100.0
                    trig_str = f"Sus:{trig_delta_pct:+.1f}%"

                trial_m = model.evaluate_build(trial_st, trial_names, cp, archetype, total_souls=cp.budget + t_div, ability_levels=ability_levels)
                trial_eff = trial_m.objective_score * t_tempo_mult
                score_delta_pct = ((trial_eff - base_eff) / max(base_eff, 1e-6)) * 100.0
                opt_key = (trig_delta_pct, score_delta_pct) if trig_delta_pct is not None else (score_delta_pct, score_delta_pct)

                if best_swap is None or opt_key > best_swap["_opt_key"]:
                    bp_notes = []
                    for cat_k, spend_k in (("W", "spend_weapon"), ("V", "spend_vitality"), ("S", "spend_spirit")):
                        old_t = base_bp[cat_k]
                        new_t = _bp_tier(trial_st[spend_k])
                        if new_t < old_t:
                            bp_notes.append(f"-{old_t / 1000:.1f}k {cat_k}")
                        elif new_t > old_t:
                            bp_notes.append(f"+{new_t / 1000:.1f}k {cat_k}")
                    dropped_names = [d.name for d in drops]
                    upgraded_comps = [x.name for x in base_build if x.class_name in comp_set and x.id not in drop_ids]
                    if upgraded_comps:
                        dropped_names.append(f"upg:{'+'.join(upgraded_comps)}")
                    drop_str = " + ".join(dropped_names) if dropped_names else "(open slot)"
                    if added_fill is not None:
                        drop_str += f" (+{added_fill.name})"

                    best_swap = {
                        "item": util_name,
                        "tier": u.tier,
                        "slot": u.slot[:3],
                        "role": role_desc,
                        "status": "SWAP",
                        "drop": drop_str,
                        "score_delta_pct": score_delta_pct,
                        "trig_delta_pct": trig_delta_pct,
                        "rank_delta": opt_key[0],
                        "_opt_key": opt_key,
                        "trig_str": trig_str,
                        "dps_delta_pct": ((trial_m.skirmish_dps - base_m.skirmish_dps) / max(base_m.skirmish_dps, 1e-6)) * 100.0,
                        "fehp_delta_pct": ((trial_m.effective_hp_focus - base_m.effective_hp_focus) / max(base_m.effective_hp_focus, 1e-6)) * 100.0,
                        "sehp_delta_pct": ((trial_m.effective_hp_sustained - base_m.effective_hp_sustained) / max(base_m.effective_hp_sustained, 1e-6)) * 100.0,
                        "extra_loss": max(0, trial_loss - base_loss),
                        "bp_impact": ", ".join(bp_notes) if bp_notes else "OK",
                        "wpa_str": wpa_str,
                    }
        if best_swap:
            best_swap.pop("_opt_key", None)
            rows.append(best_swap)

    rows.sort(key=lambda r: (0 if r["status"] == "ALREADY_IN_CORE" else 1, -(r.get("rank_delta", -999.0)), -(r.get("score_delta_pct", -999.0))))
    return rows


def format_build_line(b: list[ShopItem], m: BuildMetrics, cum_loss: int = 0, cultist_div: int = 0) -> str:
    st, cost, actives = aggregate_build_stats(b)
    names = ", ".join(f"{x.name} (T{x.tier})" for x in sorted(b, key=lambda i: (i.tier, i.slot, i.name)))
    extra = []
    if cum_loss > 0:
        extra.append(f"+{cum_loss:,} loss")
    if cultist_div > 0:
        extra.append(f"+{cultist_div:,} CultistDiv")
    ex_txt = f" ({', '.join(extra)})" if extra else ""
    d = m.details
    return (
        f"Score={m.objective_score:.3f} (Spi={d['score_spirit']:.2f}/Gun={d['score_gun']:.2f}) | "
        f"Cost={cost:,}{ex_txt} | Sl={len(b)} (Act={actives}) | "
        f"W/V/S={st['spend_weapon']}/{st['spend_vitality']}/{st['spend_spirit']} | "
        f"DPS={m.skirmish_dps:.0f} (TeamShred={d['team_shred_dps']:.0f}) | 5s={m.burst_5s_dmg:.0f} | "
        f"FEHP={m.effective_hp_focus:.0f} [S:{d['fehp_spirit']:.0f}/B:{d['fehp_bal']:.0f}/G:{d['fehp_gun']:.0f}] | "
        f"SEHP={m.effective_hp_sustained:.0f} | UltR={d['ult_radius_m']}m | ShredB={d['bullet_shred']:.0%}\n"
        f"    Items: {names}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Deadlock v7.2 Fast 6v6 Physics Build Solver")
    parser.add_argument("--day0", action="store_true", help="Pure Patch-Day-0 mode (ignores match calibration JSON)")
    parser.add_argument("--serial", action="store_true", help="Disable multiprocessing (run archetypes serially)")
    args = parser.parse_args()

    timer = StageTimer("SOLVER v7.3 RUNTIME PROFILE")
    for _k in _PROF:
        _PROF[_k] = 0 if isinstance(_PROF[_k], int) else 0.0

    with timer.stage("0. Load assets & calibration"):
        shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(72)
        checkpoints = load_calibrated_checkpoints(use_empirical_cal=not args.day0, include_ultra=True)
        model = BillyCombatModel(hero_json, kit_items)
        pool = build_candidate_pool(shop_by_id)

    mode_tag = "v7.3 DAY-0 ANALYTICAL" if args.day0 else "v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE"
    d14, _ = cultist_budget_dividend("mid_14.4k", True, 0)
    d25, _ = cultist_budget_dividend("late_25.6k", True, 1)
    d38, _ = cultist_budget_dividend("end_38.4k", True, 2)
    print(f"Loaded {len(shop_by_id)} T1-T4 shop items ({mode_tag}); Modeled={len(EXPLICITLY_MODELED_PASSIVES)} | Pool={len(pool)} | Cultist Div=+{d14}/+{d25}/+{d38}.\n")

    lines: list[str] = [
        f"# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.2 — {mode_tag})",
        "",
        "## 1. v7.2 Physics Architecture (True 6v6 + CC-Lock + Shared-HP-Bar + Zero Vault Leakage)",
        "- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.",
        "- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and a low-weight `51.2k` 12-slot horizon.",
        "",
        "## 2. Phantom+ Meta Benchmarks Scored on Identical v7.2 Physics",
    ]

    _t_meta = time.perf_counter()
    print("=" * 98)
    print(f"A. BENCHMARKING REAL PHANTOM+ META CLUSTERS ({mode_tag})")
    print("=" * 98)
    for cp in checkpoints[:4]:
        print(f"\n--- Checkpoint: {cp.name} (Budget={cp.budget:,}, EnemyBRes={cp.enemy_bullet_resist:.1%}, EnemySRes={cp.enemy_spirit_resist:.1%}, InShred={cp.enemy_bullet_shred:.1%}/{cp.enemy_spirit_shred:.1%}) ---")
        lines.append(f"\n### Checkpoint: `{cp.name}` (Base Budget: {cp.budget:,} souls, max {cp.max_slots} slots)")
        for bname, cp_map in META_BENCHMARKS.items():
            b_items = [shop_by_name[n] for n in cp_map[cp.name] if n in shop_by_name]
            st, _, _ = aggregate_build_stats(b_items)
            cdiv = 0
            if "Cultist Sacrifice" in cp_map.get("mid_14.4k", []):
                p_st = 0 if cp.name == "mid_14.4k" else (1 if cp.name == "late_25.6k" else 2)
                cdiv, _ = cultist_budget_dividend(cp.name, "Cultist Sacrifice" in cp_map[cp.name], p_st)
            m = model.evaluate_build(st, {x.name for x in b_items}, cp, "bashdown_tempo", total_souls=cp.budget + cdiv)
            out = f"[META {bname}] " + format_build_line(b_items, m, 0, cdiv)
            print(out)
            lines.append(f"- **{bname} (`bashdown_tempo`):** {format_build_line(b_items, m, 0, cdiv)}")
    timer.add_time("1. Meta cluster benchmarks", time.perf_counter() - _t_meta)

    print("\n" + "=" * 98)
    exec_mode = "SERIAL" if args.serial else "PARALLEL 5-WORKER (3 CORE + 2 DRAFT BRANCHES)"
    print(f"B. RUNNING 5-CHECKPOINT BEAM SEARCH ACROSS 3 ARCHETYPES + 2 DRAFT BRANCHES ({exec_mode})")
    print("=" * 98)
    lines.append("\n## 3. Beam-Search Optimal Full-Game Trajectories by Archetype")

    best_paths: dict[str, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]]] = {}
    alt_paths: dict[str, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None] = {}
    best_ab_steps: dict[str, list[tuple[str, int, int, int]]] = {}
    best_ab_levels: dict[str, dict[str, tuple[int, int, int, int]]] = {}
    best_ab_aps: dict[str, dict[str, int]] = {}
    branch_results: dict[tuple[str, str], tuple[
        list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
        list[tuple[str, int, int, int]],
        dict[str, tuple[int, int, int, int]],
        dict[str, int],
    ]] = {}
    tot_evals = tot_hits = 0
    tot_rst_s = tot_pol_s = 0.0

    _t_beam_wall = time.perf_counter()
    if args.serial:
        for arch in model.archetypes:
            for _k in _PROF:
                _PROF[_k] = 0 if isinstance(_PROF[_k], int) else 0.0
            with timer.stage(f"2. Joint ability+item beam search: {arch}"):
                bp, ap, abs_s, abl_cp, abap_cp = solve_joint_trajectory(model, pool, checkpoints, arch, beam_width=5)
            best_paths[arch], alt_paths[arch] = bp, ap
            best_ab_steps[arch], best_ab_levels[arch], best_ab_aps[arch] = abs_s, abl_cp, abap_cp
            tot_evals += int(_PROF["evals"])
            tot_hits += int(_PROF["cache_hits"])
            tot_rst_s += float(_PROF["restarts_s"])
            tot_pol_s += float(_PROF["polish_s"])
        for br_arch, br_lob, _ in DRAFT_BRANCH_SPECS:
            for _k in _PROF:
                _PROF[_k] = 0 if isinstance(_PROF[_k], int) else 0.0
            scoped: Any = _LobbyScopedModel(model, br_lob)
            with timer.stage(f"2b. Draft branch search: {br_arch}@{br_lob}"):
                bp, _, abs_s, abl_cp, abap_cp = solve_joint_trajectory(scoped, pool, checkpoints, br_arch, beam_width=5)
            branch_results[(br_arch, br_lob)] = (bp, abs_s, abl_cp, abap_cp)
            tot_evals += int(_PROF["evals"])
            tot_hits += int(_PROF["cache_hits"])
            tot_rst_s += float(_PROF["restarts_s"])
            tot_pol_s += float(_PROF["polish_s"])
    else:
        worker_args: list[tuple[str, str | None, bool, int]] = [
            (arch, None, not args.day0, 5) for arch in model.archetypes
        ] + [
            (br_arch, br_lob, not args.day0, 5) for br_arch, br_lob, _ in DRAFT_BRANCH_SPECS
        ]
        with concurrent.futures.ProcessPoolExecutor(max_workers=len(worker_args)) as ex:
            results = list(ex.map(_solve_archetype_worker, worker_args))
        timer.add_time("2. Parallel joint ability+item beam search (5 workers wall)", time.perf_counter() - _t_beam_wall)
        for arch, lob_ov, bp, ap, abs_s, abl_cp, abap_cp, w_prof, w_dt in results:
            if lob_ov is None:
                best_paths[arch], alt_paths[arch] = bp, ap
                best_ab_steps[arch], best_ab_levels[arch], best_ab_aps[arch] = abs_s, abl_cp, abap_cp
                timer.add_time(f"  [worker CPU] {arch}", w_dt)
            else:
                branch_results[(arch, lob_ov)] = (bp, abs_s, abl_cp, abap_cp)
                timer.add_time(f"  [worker CPU] {arch}@{lob_ov}", w_dt)
            tot_evals += int(w_prof["evals"])
            tot_hits += int(w_prof["cache_hits"])
            tot_rst_s += float(w_prof["restarts_s"])
            tot_pol_s += float(w_prof["polish_s"])

    for arch in model.archetypes:
        ab_str = format_ability_order(best_ab_steps[arch])
        print(f"\n>>> ARCHETYPE: {arch.upper()} (JOINT ABILITY + ITEM BEAM SEARCH) <<<")
        print(f"  Optimal Ability Order (Exact 256-State AP DAG): {ab_str}")
        lines.append(f"\n### Archetype: `{arch}`")
        lines.append(f"- **Optimal Ability Order (Exact 256-State AP DAG):** {ab_str}")
        best_path = best_paths[arch]
        alt_path = alt_paths[arch]
        for idx, (cp, items, m, closs, cdiv, _) in enumerate(best_path):
            sk_tag = format_skill_tag(best_ab_levels[arch][cp.name], best_ab_aps[arch][cp.name])
            print(f"\n  [{cp.name}] TRAJ #1 ({sk_tag}):")
            print("   ", format_build_line(items, m, closs, cdiv))
            lines.append(f"- **`{cp.name}` Traj #1 ({sk_tag}):** {format_build_line(items, m, closs, cdiv)}")
            if alt_path and cp.name in ("late_25.6k", "end_38.4k"):
                _, a_items, a_m, a_closs, a_cdiv, _ = alt_path[idx]
                if len({x.name for x in items} ^ {x.name for x in a_items}) >= 2:
                    print(f"  [{cp.name}] TRAJ #2 (ALT):")
                    print("   ", format_build_line(a_items, a_m, a_closs, a_cdiv))
                    lines.append(f"- **`{cp.name}` Traj #2:** {format_build_line(a_items, a_m, a_closs, a_cdiv)}")

    print("\n" + "=" * 98)
    print("B2. DRAFT-AWARE CONDITIONAL TRAJECTORIES (0:00 ENEMY DRAFT ADAPTATION)")
    print("=" * 98)
    lines.append("\n## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)")
    lines.append("- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:")
    for br_arch, br_lob, br_desc in DRAFT_BRANCH_SPECS:
        br_path, br_ab_steps, br_ab_lvls, br_ab_aps = branch_results[(br_arch, br_lob)]
        blind_path = best_paths[br_arch]
        blind_ab_lvls = best_ab_levels[br_arch]
        ab_str = format_ability_order(br_ab_steps)
        print(f"\n>>> DRAFT BRANCH: {br_arch.upper()} @ {br_lob.upper()} ({br_desc}) <<<")
        print(f"  Optimal Ability Order: {ab_str}")
        lines.append(f"\n### Draft Branch: `{br_arch}` @ `{br_lob}`")
        lines.append(f"- **Trigger:** {br_desc}")
        lines.append(f"- **Optimal Ability Order:** {ab_str}")
        for idx, (cp, items, m, closs, cdiv, _) in enumerate(br_path):
            _, b_items, _, _, b_cdiv, _ = blind_path[idx]
            bst, _, _ = aggregate_build_stats(b_items)
            bm_lob = model.evaluate_build(
                bst, {x.name for x in b_items}, cp, br_arch,
                total_souls=cp.budget + b_cdiv, lobby_override=br_lob,
                ability_levels=blind_ab_lvls[cp.name],
            )
            gain_pct = ((m.objective_score - bm_lob.objective_score) / max(bm_lob.objective_score, 1e-6)) * 100.0
            sk_tag = format_skill_tag(br_ab_lvls[cp.name], br_ab_aps[cp.name])
            print(f"  [{cp.name}] BRANCH ({sk_tag}, {gain_pct:+.1f}% vs Blind in {br_lob}):")
            print("   ", format_build_line(items, m, closs, cdiv))
            lines.append(f"- **`{cp.name}` Branch ({sk_tag}, {gain_pct:+.1f}% vs Blind in `{br_lob}`):** {format_build_line(items, m, closs, cdiv)}")

    _t_swap = time.perf_counter()
    print("\n" + "=" * 116)
    print("C. PINNED DUAL-COLUMN BINARY UTILITY MATRIX (TRIGGER-OPTIMAL COUNTER SWAPS vs NEUTRAL TAX)")
    print("=" * 116)
    lines.append("\n## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix")

    swap_specs = [
        ("bashdown_tempo", 1),
        ("bashdown_tempo", 2),
        ("bashdown_tempo", 3),
        ("chain_gang_initiator", 3),
    ]
    for arch, cp_idx in swap_specs:
        cp, base_b, _, _, _, _ = best_paths[arch][cp_idx]
        prev_b = best_paths[arch][cp_idx - 1][1] if cp_idx > 0 else None
        prev_closs = best_paths[arch][cp_idx - 1][3] if cp_idx > 0 else 0
        prev_cstage = best_paths[arch][cp_idx - 1][5] if cp_idx > 0 else 0
        swap_rows = analyze_utility_swaps(model, shop_by_name, base_b, prev_b, prev_closs, prev_cstage, cp, arch, ability_levels=best_ab_levels[arch][cp.name])
        title = f"`{arch}` @ `{cp.name}` ({cp.budget:,} base souls)"
        print(f"\n--- Swap Costs into {title} ---")
        lines.append(f"\n### Swap Costs into {title}")
        lines.append("| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |")
        lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
        for r in swap_rows:
            if r["status"] == "ALREADY_IN_CORE":
                print(f"  {r['item']:<22} [ALREADY IN CORE] | {r['wpa_str']}")
                lines.append(f"| **{r['item']}** | T{r['tier']} {r['slot']} | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | {r['wpa_str']} | {r['role']} |")
            else:
                print(
                    f"  {r['item']:<22} (T{r['tier']} {r['slot']}) -> {r['drop']:<38} | "
                    f"Neut {r['score_delta_pct']:+5.1f}% | {r['trig_str']:<10} | DPS {r['dps_delta_pct']:+5.1f}% | "
                    f"FEHP {r['fehp_delta_pct']:+5.1f}% | BP:{r['bp_impact']:<12}"
                )
                lines.append(
                    f"| {r['item']} | T{r['tier']} {r['slot']} | {r['drop']} | "
                    f"{r['score_delta_pct']:+.1f}% | {r['trig_str']} | {r['dps_delta_pct']:+.1f}% | "
                    f"{r['fehp_delta_pct']:+.1f}% | {r['bp_impact']} | {r['extra_loss']} | {r['wpa_str']} | {r['role']} |"
                )

    timer.add_time("3. Section 5 pinned swap matrix", time.perf_counter() - _t_swap)
    timer.add_time("  [sub CPU] optimize_checkpoint: restarts", tot_rst_s)
    timer.add_time("  [sub CPU] optimize_checkpoint: polish_local", tot_pol_s)
    cpu_beam_s = max(1e-6, tot_rst_s + tot_pol_s)
    timer.note(
        f"Unique evals: {tot_evals:,} ({tot_evals / cpu_beam_s:,.0f} evals/CPU-s) | "
        f"Cache hits: {tot_hits:,} ({(100.0 * tot_hits / max(1, tot_evals + tot_hits)):.1f}%)"
    )

    DOSSIER_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nSaved v7.2 Gemini Pro Decision Dossier to {DOSSIER_PATH} ({DOSSIER_PATH.stat().st_size:,} bytes)")
    timer.report()


if __name__ == "__main__":
    main()