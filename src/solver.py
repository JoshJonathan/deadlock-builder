from __future__ import annotations

import argparse
import concurrent.futures
import itertools
import json
import random
import sys
import time

if __name__ in ("__main__", "__mp_main__"):
    sys.modules.setdefault("solver", sys.modules[__name__])
from dataclasses import fields as dc_fields, replace as dc_replace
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
_SHOP_BY_CLS: dict[str, ShopItem] = {}
_SHOP_BY_NAME: dict[str, ShopItem] = {}
_COMPONENT_CHAIN_BY_CLS: dict[str, tuple[ShopItem, ...]] = {}
_PROF: dict[str, float | int] = {"evals": 0, "cache_hits": 0, "restarts_s": 0.0, "polish_s": 0.0, "curve_s": 0.0}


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


def _build_component_chains(shop_by_cls: dict[str, ShopItem]) -> dict[str, tuple[ShopItem, ...]]:
    """Ordered single-parent component upgrade chain [lowest_component, ..., item] for zero-sell-loss stepping."""
    chains: dict[str, tuple[ShopItem, ...]] = {}
    for cls_name, it in shop_by_cls.items():
        seq: list[ShopItem] = [it]
        cur = it
        seen = {cls_name}
        while len(cur.component_classes) == 1:
            parent_cls = cur.component_classes[0]
            if parent_cls in seen or parent_cls not in shop_by_cls:
                break
            parent = shop_by_cls[parent_cls]
            if parent.cost >= cur.cost:
                break
            seq.append(parent)
            seen.add(parent_cls)
            cur = parent
        seq.reverse()
        chains[cls_name] = tuple(seq)
    return chains


def all_component_classes(it: ShopItem) -> frozenset[str]:
    return _TRANSITIVE_COMPS_BY_CLS.get(it.class_name, frozenset(it.component_classes))


def component_chain(it: ShopItem) -> tuple[ShopItem, ...]:
    return _COMPONENT_CHAIN_BY_CLS.get(it.class_name, (it,))


def load_shop_and_hero(hero_id: int):
    global _CULTIST_ITEM_CACHE, _TRANSITIVE_COMPS_BY_CLS, _SHOP_BY_CLS, _SHOP_BY_NAME, _COMPONENT_CHAIN_BY_CLS
    res = _load_v4(ASSETS_DIR, AUDIT_PATH, hero_id)
    _CULTIST_ITEM_CACHE = res[1].get("Cultist Sacrifice")
    _TRANSITIVE_COMPS_BY_CLS = _build_transitive_component_map(res[0])
    _SHOP_BY_CLS = {it.class_name: it for it in res[0].values()}
    _SHOP_BY_NAME = dict(res[1])
    _COMPONENT_CHAIN_BY_CLS = _build_component_chains(_SHOP_BY_CLS)
    return res


def load_high_sustain_mult(cal_path: Path | str | None = None, cp_name: str | None = None) -> float:
    """Return high-sustain p75 multiplier from calibration JSON if present, else HIGH_SUSTAIN_P75_MULT."""
    p = Path(cal_path) if cal_path is not None else V7_CAL_PATH
    if not p.exists():
        return HIGH_SUSTAIN_P75_MULT
    raw = json.loads(p.read_text(encoding="utf-8-sig"))
    if cp_name is not None:
        cp_val = raw.get("checkpoints", {}).get(cp_name, {}).get("high_sustain_p75_mult")
        if cp_val is not None:
            return float(cp_val)
    if raw.get("high_sustain_p75_mult_mean") is not None:
        return float(raw["high_sustain_p75_mult_mean"])
    return HIGH_SUSTAIN_P75_MULT


def load_calibrated_checkpoints(
    use_empirical_cal: bool = True,
    include_ultra: bool = True,
    cal_path: Path | str | None = None,
) -> list[Checkpoint]:
    """
    Completely leak-free calibration loader: defaults to Train-only v7_train_calibration.json
    (exact legacy parity), or accepts an opt-in v11 calibration JSON via cal_path.
    When cal_json sets hps_already_active_fight=True, combat HPS fields are loaded directly
    without legacy * 3.2 scaling.
    """
    p_cal = Path(cal_path) if cal_path is not None else V7_CAL_PATH
    cal_doc = (
        json.loads(p_cal.read_text(encoding="utf-8-sig"))
        if (use_empirical_cal and p_cal.exists())
        else {}
    )
    tcal = cal_doc.get("checkpoints", {})
    hps_direct = bool(cal_doc.get("hps_already_active_fight", False))

    def g(cp_name: str, key: str, day0_default: float) -> float:
        return float(tcal.get(cp_name, {}).get(key, day0_default))

    def hps(cp_name: str, key: str, day0_default: float) -> float:
        cp_row = tcal.get(cp_name, {})
        if hps_direct:
            direct_key = "enemy_combat_hps_mean" if key == "enemy_tot_hps_mean" else "enemy_combat_hps_p75"
            raw_d = cp_row.get(direct_key)
            if raw_d is not None:
                return round(float(raw_d), 2)
        raw = cp_row.get(key)
        return round(float(raw) * 3.2, 1) if raw is not None else day0_default

    cps = [
        Checkpoint(
            "early_4.8k", 4800, 10, 8,
            g("early_4.8k", "enemy_bullet_resist_mean", 0.025),
            g("early_4.8k", "enemy_spirit_resist_mean", 0.010),
            0.90, 0.45, 320.0,
            g("early_4.8k", "enemy_hp_p50", 1100), g("early_4.8k", "enemy_sp_p50", 16),
            hps("early_4.8k", "enemy_tot_hps_mean", 7.7),
            g("early_4.8k", "enemy_b_shred", 0.020), g("early_4.8k", "enemy_s_shred", 0.015),
            hps("early_4.8k", "enemy_tot_hps_p75", 12.5),
        ),
        Checkpoint(
            "mid_14.4k", 14400, 19, 8,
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


_DEFAULT_PREV_BUDGET: dict[int, int] = {
    4800: 0,
    14400: 4800,
    25600: 14400,
    38400: 25600,
    51200: 38400,
}


def _default_prev_budget(cp_budget: int) -> int:
    return _DEFAULT_PREV_BUDGET.get(cp_budget, max(0, cp_budget - 11200))


def _item_purchase_jumps(
    it: ShopItem,
    prev_owned_and_anc: set[str],
    prev_by_cls: dict[str, int],
    can_step_new_slot: bool,
    allow_t1_step: bool = True,
) -> tuple[int, ...]:
    """Exact incremental cash jumps for buying/upgrading `it` (with zero-loss intermediate component stepping when slot-feasible)."""
    chain = component_chain(it)
    if len(chain) == 1:
        comp_credit = sum(prev_by_cls.get(c, 0) for c in all_component_classes(it))
        jump = max(0, it.cost - comp_credit)
        return (jump,) if jump > 0 else ()

    # Find highest-cost component in chain already owned in prev_build
    paid = 0
    rem_steps: list[ShopItem] = []
    for st_it in chain:
        if st_it.class_name in prev_owned_and_anc:
            c_val = prev_by_cls.get(st_it.class_name, 0)
            if c_val > paid:
                paid = c_val
        else:
            rem_steps.append(st_it)
    if not rem_steps:
        return ()
    if not allow_t1_step and len(rem_steps) > 1:
        # Past mid-game (>=25.6k), don't credit standalone 800g T1 shop detours
        rem_steps = [x for idx_r, x in enumerate(rem_steps) if idx_r == len(rem_steps) - 1 or x.cost > 800]
    if not can_step_new_slot and paid == 0:
        jump = max(0, it.cost - paid)
        return (jump,) if jump > 0 else ()
    jumps: list[int] = []
    cur_paid = paid
    for st_it in rem_steps:
        j = st_it.cost - cur_paid
        if j > 0:
            jumps.append(j)
            cur_paid = st_it.cost
    return tuple(jumps)


def compute_save_float_factor(
    prev_build: list[ShopItem] | None,
    new_build: list[ShopItem],
    cp: Checkpoint,
    prev_budget: int | None = None,
) -> float:
    """Universal sawtooth cash-float efficiency across ALL tiers (T1-T4) from exact unspent-soul integration:
    avg_float = sum(j_i^2) / (2 * sum(j_i)), penalized by excess unspent NW fraction above 800g shop granularity (400g).
    """
    prev_b = _default_prev_budget(cp.budget) if prev_budget is None else prev_budget
    prev_ids = {x.id for x in (prev_build or [])}
    prev_by_cls = {x.class_name: x.cost for x in (prev_build or [])}
    prev_owned_and_anc = set(prev_by_cls.keys())
    for x in (prev_build or []):
        prev_owned_and_anc.update(all_component_classes(x))

    can_step = len(new_build) <= cp.max_slots
    allow_t1_step = cp.budget <= 14400
    sum_j = 0
    sum_j2 = 0
    for it in new_build:
        if it.id in prev_ids:
            continue
        for j in _item_purchase_jumps(it, prev_owned_and_anc, prev_by_cls, can_step, allow_t1_step=allow_t1_step):
            sum_j += j
            sum_j2 += j * j
    if sum_j <= 0:
        return 1.0
    avg_float = sum_j2 / (2.0 * sum_j)
    avg_nw = 0.5 * (prev_b + cp.budget)
    excess_frac = max(0.0, (avg_float - 400.0) / max(avg_nw, 1.0))
    return max(0.90, 1.0 - 0.22 * excess_frac)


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
    prev_owned_and_anc = set(prev_by_cls.keys())
    for it in (prev_build or []):
        prev_owned_and_anc.update(all_component_classes(it))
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

    # Precompute integer bitmasks for O(1) allocation-free component-conflict & sell-loss checks in is_valid
    _cls_to_bit: dict[str, int] = {}
    def _bit_for(cls_name: str) -> int:
        b_val = _cls_to_bit.get(cls_name)
        if b_val is None:
            b_val = 1 << len(_cls_to_bit)
            _cls_to_bit[cls_name] = b_val
        return b_val

    item_cls_bit: dict[int, int] = {}
    item_comp_mask: dict[int, int] = {}
    for it in eligible:
        item_cls_bit[it.id] = _bit_for(it.class_name)
        cm = 0
        for c in comp_sets[it.id]:
            cm |= _bit_for(c)
        item_comp_mask[it.id] = cm
    for it in (prev_build or []):
        if it.id not in item_cls_bit:
            item_cls_bit[it.id] = _bit_for(it.class_name)
            cm = 0
            for c in comp_sets[it.id]:
                cm |= _bit_for(c)
            item_comp_mask[it.id] = cm
    prev_bit_pairs = [(pid, _bit_for(pcls), ploss) for pid, pcls, ploss in prev_pairs]

    t34_eligible = [it for it in eligible if it.cost >= 3200]
    cultist_id = _CULTIST_ITEM_CACHE.id if _CULTIST_ITEM_CACHE is not None else -1
    div_yes, stage_yes = cultist_budget_dividend(cp.name, True, prev_cultist_stage)
    div_no, stage_no = cultist_budget_dividend(cp.name, False, prev_cultist_stage)
    max_div = div_yes if div_yes >= div_no else div_no
    max_eff_budget = cp.budget + max_div - prior_cum_loss
    max_slots = cp.max_slots
    cp_budget = cp.budget
    prev_b_est = _default_prev_budget(cp_budget) if (has_prev or cp_budget <= 4800) else 0
    avg_phase_nw = max(1.0, 0.5 * (prev_b_est + cp_budget))
    # Precompute exact per-item sawtooth cash-float jump sums (sum_j, sum_j2) for fast inner scoring
    jump_stats_step: dict[int, tuple[int, int]] = {}
    jump_stats_nostep: dict[int, tuple[int, int]] = {}
    for it in eligible:
        if it.id in prev_ids:
            jump_stats_step[it.id] = (0, 0)
            jump_stats_nostep[it.id] = (0, 0)
        else:
            _allow_t1 = cp_budget <= 14400
            js1 = _item_purchase_jumps(it, prev_owned_and_anc, prev_by_cls, True, allow_t1_step=_allow_t1)
            js0 = _item_purchase_jumps(it, prev_owned_and_anc, prev_by_cls, False, allow_t1_step=_allow_t1)
            jump_stats_step[it.id] = (sum(js1), sum(j * j for j in js1))
            jump_stats_nostep[it.id] = (sum(js0), sum(j * j for j in js0))

    seen_builds: dict[frozenset[int], tuple[list[ShopItem], BuildMetrics, int, int, int, float]] = {}

    _empty_key: frozenset[int] = frozenset()

    def is_valid(b: list[ShopItem]) -> tuple[bool, int, int, int, frozenset[int]]:
        n = len(b)
        if n == 0 or n > max_slots:
            return False, 0, 0, prev_cultist_stage, _empty_key
        cost = 0
        actives = 0
        owns_cultist = False
        cls_mask = 0
        comp_union = 0
        for x in b:
            cost += x.cost
            if x.is_active:
                actives += 1
            xid = x.id
            if xid == cultist_id:
                owns_cultist = True
            cb = item_cls_bit[xid]
            if cls_mask & cb:
                return False, 0, 0, prev_cultist_stage, _empty_key
            cls_mask |= cb
            comp_union |= item_comp_mask[xid]
        if cost > max_eff_budget or actives > 4 or (cls_mask & comp_union):
            return False, 0, 0, prev_cultist_stage, _empty_key

        div, next_stage = (div_yes, stage_yes) if owns_cultist else (div_no, stage_no)
        if cost + prior_cum_loss > cp_budget + div:
            return False, prior_cum_loss, div, next_stage, _empty_key

        key = frozenset(x.id for x in b)
        step_loss = 0
        if has_prev:
            for pid, pbit, ploss in prev_bit_pairs:
                if pid not in key and not (comp_union & pbit):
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

        j_map = jump_stats_step if len(b) <= max_slots else jump_stats_nostep
        sum_j = 0
        sum_j2 = 0
        for x in b:
            sj, sj2 = j_map.get(x.id, (0, 0))
            sum_j += sj
            sum_j2 += sj2
        if sum_j > 0:
            avg_fl = sum_j2 / (2.0 * sum_j)
            ex_fr = (avg_fl - 400.0) / avg_phase_nw
            if ex_fr > 0.0:
                sf = 1.0 - 0.22 * ex_fr
                save_fac = 0.90 if sf < 0.90 else sf
            else:
                save_fac = 1.0
        else:
            save_fac = 1.0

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

                # 3b. Targeted 2-for-2 synergy & category-breakpoint swaps (unrestricted across same-slot pairs)
                if best_entry[5] <= cur_eff + 1e-6 and n_cur >= 2:
                    top_2x2 = top_pool[:10]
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
    ("bashdown_tempo", "spirit_skew", "Enemy draft >=4 heavy spirit threats (~29% Bullet / 71% Spirit)"),
    ("bashdown_tempo", "gun_skew",    "Enemy draft >=3 gun/melee carries (~63% Bullet / 37% Spirit)"),
]

# Train-only (< 2026-12-10T00:00:00Z, n_train=13,908) Top-2 sustain carries p90 ratio to enemy_target_hps_p75
# (2.08x..2.44x across 6m/14m/23m/32m; aligns with >=2 sustain-hero ~10% trigger without the 0%-occurrence 55.0 floor).
HIGH_SUSTAIN_P75_MULT: float = 2.25

INVESTMENT_MAJOR_BREAKPOINTS: tuple[int, ...] = (4800, 8000, 11200, 16000, 22400, 28800)


_BM_BLEND_FIELDS: tuple[str, ...] = tuple(f.name for f in dc_fields(BuildMetrics) if f.name != "details")


class _LobbyScopedModel:
    """Keeps 2v2 laning (<=4.8k) balanced and smoothly ramps 6v6 macro lobby skew from 4.8k to 11.2k."""

    def __init__(
        self,
        base_model: BillyCombatModel,
        lobby_override: str,
        min_macro_budget: int = 4800,
        full_macro_budget: int = 11200,
    ) -> None:
        self.base_model = base_model
        self.lobby_override = lobby_override
        self.min_macro_budget = min_macro_budget
        self.full_macro_budget = max(min_macro_budget + 1, full_macro_budget)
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
        need_details: bool = True,
    ) -> BuildMetrics:
        if lobby_override is not None or cp.budget <= self.min_macro_budget:
            return self.base_model.evaluate_build(
                stats, item_names, cp, archetype,
                total_souls=total_souls, lobby_override=lobby_override,
                hps_override=hps_override, ability_levels=ability_levels,
                need_details=need_details,
            )
        if cp.budget >= self.full_macro_budget:
            return self.base_model.evaluate_build(
                stats, item_names, cp, archetype,
                total_souls=total_souls, lobby_override=self.lobby_override,
                hps_override=hps_override, ability_levels=ability_levels,
                need_details=need_details,
            )
        w = (cp.budget - self.min_macro_budget) / float(self.full_macro_budget - self.min_macro_budget)
        w0 = 1.0 - w
        m0 = self.base_model.evaluate_build(
            stats, item_names, cp, archetype,
            total_souls=total_souls, lobby_override=None,
            hps_override=hps_override, ability_levels=ability_levels,
            need_details=need_details,
        )
        m1 = self.base_model.evaluate_build(
            stats, item_names, cp, archetype,
            total_souls=total_souls, lobby_override=self.lobby_override,
            hps_override=hps_override, ability_levels=ability_levels,
            need_details=need_details,
        )
        blended = {}
        for fn in _BM_BLEND_FIELDS:
            v0, v1 = getattr(m0, fn), getattr(m1, fn)
            if isinstance(v0, (int, float)) and isinstance(v1, (int, float)):
                blended[fn] = w0 * v0 + w * v1
        return dc_replace(m1, **blended)


PHASE_SOUL_GRIDS: dict[str, tuple[int, ...]] = {
    "early_4.8k":  (800, 1600, 2400, 3200, 4000, 4800),
    "mid_14.4k":   (5600, 6400, 7200, 8000, 8800, 9600, 10400, 11200, 12000, 12800, 13600, 14400),
    "late_25.6k":  (16000, 17600, 19200, 20800, 22400, 24000, 25600),
    "end_38.4k":   (27200, 28800, 30400, 32000, 33600, 35200, 36800, 38400),
    "ultra_51.2k": (40000, 41600, 43200, 44800, 46400, 48000, 49600, 51200),
}

_INTERP_CP_CACHE: dict[tuple[int, int, int], Checkpoint] = {}


def interpolate_checkpoint(
    checkpoints: list[Checkpoint],
    souls: int,
    max_slots_override: int | None = None,
) -> Checkpoint:
    """Exact linearly interpolated Checkpoint environment at any intermediate soul milestone."""
    c0 = checkpoints[0]
    slots = max_slots_override if max_slots_override is not None else c0.max_slots
    ck = (souls, slots, id(checkpoints[0]))
    cached = _INTERP_CP_CACHE.get(ck)
    if cached is not None:
        return cached

    for cp in checkpoints:
        if souls == cp.budget and (max_slots_override is None or max_slots_override == cp.max_slots):
            _INTERP_CP_CACHE[ck] = cp
            return cp

    if souls <= c0.budget:
        scale = max(0.35, souls / max(1, c0.budget))
        res = Checkpoint(
            f"s_{souls}", souls, max(1, int(round(c0.boons * scale))), slots,
            c0.enemy_bullet_resist * scale,
            c0.enemy_spirit_resist * scale,
            1.0 - (1.0 - c0.enemy_antiheal_mult) * scale,
            c0.enemy_bullet_dmg_share,
            c0.focus_fire_dps * (0.45 + 0.55 * scale),
            max(600.0, 650.0 + (c0.enemy_hp - 650.0) * scale),
            c0.enemy_sp * scale,
            c0.enemy_target_hps * scale,
            c0.enemy_bullet_shred * scale,
            c0.enemy_spirit_shred * scale,
            c0.enemy_target_hps_p75 * scale,
        )
        _INTERP_CP_CACHE[ck] = res
        return res

    for i in range(len(checkpoints) - 1):
        a, b = checkpoints[i], checkpoints[i + 1]
        if a.budget <= souls <= b.budget:
            f = (souls - a.budget) / max(1, b.budget - a.budget)
            res = Checkpoint(
                f"s_{souls}", souls, int(round(a.boons + f * (b.boons - a.boons))),
                max_slots_override if max_slots_override is not None else b.max_slots,
                a.enemy_bullet_resist + f * (b.enemy_bullet_resist - a.enemy_bullet_resist),
                a.enemy_spirit_resist + f * (b.enemy_spirit_resist - a.enemy_spirit_resist),
                a.enemy_antiheal_mult + f * (b.enemy_antiheal_mult - a.enemy_antiheal_mult),
                a.enemy_bullet_dmg_share,
                a.focus_fire_dps + f * (b.focus_fire_dps - a.focus_fire_dps),
                a.enemy_hp + f * (b.enemy_hp - a.enemy_hp),
                a.enemy_sp + f * (b.enemy_sp - a.enemy_sp),
                a.enemy_target_hps + f * (b.enemy_target_hps - a.enemy_target_hps),
                a.enemy_bullet_shred + f * (b.enemy_bullet_shred - a.enemy_bullet_shred),
                a.enemy_spirit_shred + f * (b.enemy_spirit_shred - a.enemy_spirit_shred),
                a.enemy_target_hps_p75 + f * (b.enemy_target_hps_p75 - a.enemy_target_hps_p75),
            )
            _INTERP_CP_CACHE[ck] = res
            return res

    last = checkpoints[-1]
    _INTERP_CP_CACHE[ck] = last
    return last


def ability_levels_at_souls(
    level_curve: list[tuple[int, int, int]],
    ability_steps: list[tuple[str, int, int, int]] | None,
    souls: float,
) -> tuple[int, int, int, int] | None:
    """Resolve the exact discrete (Bash, Blasted, Ram, CG) state in {-1..3}^4 active at `souls`.

    Step tuple format: (ability_name, tier, step_cost, trigger_val)
      - tier == 0: base ability unlock (`EAbilityUnlocks`), step_cost=0, trigger_val=required_gold
      - tier in 1..3: AP upgrade (`EAbilityPoints`), step_cost in {1,2,5}, trigger_val=cum_ap
    """
    if not ability_steps:
        return None
    from items_v4 import boons_and_ap_at_souls

    _, ap_i = boons_and_ap_at_souls(level_curve, souls)
    has_unlocks = any(t == 0 for _, t, _, _ in ability_steps)
    lvls = [-1, -1, -1, -1] if has_unlocks else [0, 0, 0, 0]
    name_to_idx = {"Bashdown": 0, "Blasted": 1, "Rising Ram": 2, "Chain Gang": 3}
    ap_blocked = False
    for nm, tier, _, trig in ability_steps:
        idx = name_to_idx.get(nm)
        if idx is None:
            continue
        if tier == 0:
            if float(trig) <= souls + 1e-6 and lvls[idx] < 0:
                lvls[idx] = 0
        else:
            if not ap_blocked and trig <= ap_i and lvls[idx] == tier - 1:
                lvls[idx] = tier
            else:
                ap_blocked = True
    return (lvls[0], lvls[1], lvls[2], lvls[3])


def optimize_transition_buy_order(
    model: HeroCombatModel,
    prev_build: list[ShopItem] | None,
    next_build: list[ShopItem],
    checkpoints: list[Checkpoint],
    cp_idx: int,
    archetype: str,
    prev_loss: int = 0,
    prev_div: int = 0,
    next_div: int = 0,
    ability_steps: list[tuple[str, int, int, int]] | None = None,
    curve_cache: dict[tuple[frozenset[int], int, int], float] | None = None,
    beam_per_layer: int = 20,
) -> dict[str, Any]:
    """Exact precedence-DAG buy-sequence & intermediate component-stepping optimizer for one phase transition.

    Evaluates BillyCombatModel directly across the continuous soul grid (800g..51,200g),
    automatically inserting zero-sell-loss intermediate components (e.g., Spirit Strike -> Spirit Snatch,
    Sprint Boots -> Enduring Speed -> Juggernaut) whenever slot-feasible to minimize dead cash float.
    """
    _t0 = time.perf_counter()
    cp = checkpoints[cp_idx]
    s_start = checkpoints[cp_idx - 1].budget if cp_idx > 0 else 0
    s_end = cp.budget
    max_slots = cp.max_slots
    grid = PHASE_SOUL_GRIDS.get(cp.name) or (s_end,)
    prev_items = list(prev_build) if prev_build else []
    prev_ids = {x.id for x in prev_items}
    prev_classes = {x.class_name for x in prev_items}
    next_ids = {x.id for x in next_build}

    consumed_next: set[str] = set()
    for it in next_build:
        consumed_next.update(all_component_classes(it))
    sold_pool = sorted(
        [x for x in prev_items if x.id not in next_ids and x.class_name not in consumed_next],
        key=lambda x: (x.cost, x.tier, x.name),
    )
    to_buy = [x for x in next_build if x.id not in prev_ids]

    owned_and_anc = set(prev_classes)
    for p in prev_items:
        owned_and_anc.update(all_component_classes(p))

    chains: list[list[ShopItem]] = []
    for target in to_buy:
        ch = component_chain(target)
        rem = [x for x in ch if x.class_name not in owned_and_anc]
        if not rem or rem[-1].id != target.id:
            rem = [target]
        chains.append(rem)

    div_slope = (next_div - prev_div) / max(1, s_end - s_start)
    level_curve = getattr(model, "level_curve", [])
    ab_at_s: dict[int, tuple[int, int, int, int] | None] = {}
    cp_at_s: dict[int, Checkpoint] = {}
    avail_at_s: dict[int, float] = {}
    for s in grid:
        d_s = prev_div + ((s - s_start) / max(1, s_end - s_start)) * (next_div - prev_div)
        avail_s = float(s) + d_s
        avail_at_s[s] = avail_s
        cp_at_s[s] = interpolate_checkpoint(checkpoints, s, max_slots_override=max_slots)
        ab_at_s[s] = ability_levels_at_souls(level_curve, ability_steps, avail_s)

    def req_base_souls(gross_spend: int) -> float:
        return (float(gross_spend) - prev_div + s_start * div_slope) / max(0.25, 1.0 + div_slope)

    local_cache: dict[tuple[frozenset[int], int, int], float] = curve_cache if curve_cache is not None else {}

    def eval_at_s(b: list[ShopItem], s: int) -> float:
        avail_s = avail_at_s[s]
        ck = (frozenset(x.id for x in b), s, int(round(avail_s)))
        sc = local_cache.get(ck)
        if sc is not None:
            _PROF["cache_hits"] += 1
            return sc
        _PROF["evals"] += 1
        st, _, _ = aggregate_build_stats(b)
        m = model.evaluate_build(
            st, {x.name for x in b}, cp_at_s[s], archetype,
            total_souls=avail_s, ability_levels=ab_at_s[s],
        )
        sc = m.objective_score
        local_cache[ck] = sc
        return sc

    prog_cache: dict[tuple[int, ...], tuple[list[ShopItem], int, int, list[str], bool]] = {}

    def state_at_prog(prog: tuple[int, ...]) -> tuple[list[ShopItem], int, int, list[str], bool]:
        cached = prog_cache.get(prog)
        if cached is not None:
            return cached
        is_goal = all(prog[i] == len(chains[i]) for i in range(len(chains)))
        if is_goal:
            loss_g = prev_loss + sum(x.cost // 2 for x in sold_pool)
            res = (list(next_build), sum(x.cost for x in next_build), loss_g, [x.name for x in sold_pool], True)
            prog_cache[prog] = res
            return res

        cur = list(prev_items)
        for ci, p in enumerate(prog):
            if p > 0:
                it = chains[ci][p - 1]
                cs = all_component_classes(it)
                cur = [x for x in cur if x.class_name not in cs and x.id != it.id] + [it]
        cur_loss = prev_loss
        sold_now: list[str] = []
        s_idx = 0
        # Sell cheapest droppable item only when needed for slot/active cap or total budget ceiling
        while s_idx < len(sold_pool) and (
            len(cur) > max_slots
            or sum(1 for x in cur if x.is_active) > 4
            or (sum(x.cost for x in cur) + cur_loss > s_end + next_div)
        ):
            drop_it = sold_pool[s_idx]
            s_idx += 1
            if any(x.id == drop_it.id for x in cur):
                cur = [x for x in cur if x.id != drop_it.id]
                cur_loss += drop_it.cost // 2
                sold_now.append(drop_it.name)
        valid = (
            len(cur) <= max_slots
            and sum(1 for x in cur if x.is_active) <= 4
            and not has_redundant_component(cur)
        )
        res = (cur, sum(x.cost for x in cur), cur_loss, sold_now, valid)
        prog_cache[prog] = res
        return res

    init = tuple(0 for _ in chains)
    goal = tuple(len(c) for c in chains)
    tot_layers = sum(goal)

    if tot_layers == 0:
        g_scores = {s: eval_at_s(next_build, s) for s in grid}
        norm_avg = sum(g_scores[s] / (s / 1000.0) for s in grid) / len(grid)
        b_cost = sum(x.cost for x in next_build)
        avg_fl = sum(max(0.0, avail_at_s[s] - (b_cost + prev_loss)) for s in grid) / len(grid)
        _PROF["curve_s"] += time.perf_counter() - _t0
        return {
            "grid_scores": g_scores,
            "norm_curve_avg": norm_avg,
            "avg_float": avg_fl,
            "buy_steps": [],
        }

    # Layer-by-layer precedence-DAG DP (exact when layer width <= beam_per_layer)
    # State value: (norm_val, eff_req_s, backptr)
    init_b, init_cost, init_loss, _, _ = state_at_prog(init)
    init_req = max(float(s_start), req_base_souls(init_cost + init_loss))
    layers: dict[int, dict[tuple[int, ...], tuple[float, float, Any]]] = {
        0: {init: (0.0, init_req, None)}
    }

    for k in range(tot_layers):
        cur_layer = layers.get(k)
        if not cur_layer:
            continue
        top_states = (
            sorted(cur_layer.items(), key=lambda kv: kv[1][0], reverse=True)[:beam_per_layer]
            if len(cur_layer) > beam_per_layer
            else list(cur_layer.items())
        )
        for prog, (val, r0, _) in top_states:
            b0, c0, l0, sold0, _ = state_at_prog(prog)
            b0_names = {x.name for x in b0}
            for ci in range(len(chains)):
                cur_p = prog[ci]
                ch_len = len(chains[ci])
                if cur_p >= ch_len:
                    continue
                # Phase-aware shop-trip realism:
                # - Early lane (<=4.8k): lane shop is next to wave -> free 800g T1 stepping.
                # - Mid (14.4k): light map-time friction per intermediate detour (0.3% of phase score).
                # - Late/End/Ultra (>=25.6k): forbid standalone 800g T1 component detours; T2 stepping
                #   must clear a 0.5% map-presence trip cost vs direct final purchase.
                if cur_p + 1 < ch_len:
                    step_it = chains[ci][cur_p]
                    if s_end >= 25600 and step_it.cost <= 800:
                        cand_next_ps = (ch_len,)
                    else:
                        cand_next_ps = (cur_p + 1, ch_len)
                else:
                    cand_next_ps = (ch_len,)
                for nxt_p in cand_next_ps:
                    nprog = prog[:ci] + (nxt_p,) + prog[ci + 1:]
                    b1, c1, l1, sold1, ok1 = state_at_prog(nprog)
                    if not ok1:
                        continue

                    raw_r1 = req_base_souls(c1 + l1)
                    r1 = r0 if raw_r1 < r0 else raw_r1
                    if nprog == goal and r1 > float(s_end):
                        r1 = float(s_end)

                    gain = 0.0
                    for s in grid:
                        if r0 <= s < r1:
                            gain += eval_at_s(b0, s) / (s / 1000.0)
                    if nprog == goal:
                        for s in grid:
                            if s >= r1:
                                gain += eval_at_s(b1, s) / (s / 1000.0)

                    # Apply realistic post-lane shop-detour map-time cost to intermediate stepping stones
                    is_inter_step = nxt_p < ch_len
                    trip_pen = 0.0
                    if is_inter_step and s_end > 4800:
                        ref_s = min(grid, key=lambda gs: abs(gs - r1))
                        ref_sc = eval_at_s(b1, ref_s) / (ref_s / 1000.0)
                        trip_rate = 0.005 if s_end >= 25600 else 0.003
                        trip_pen = trip_rate * len(grid) * ref_sc

                    nk = sum(nprog)
                    nlayer = layers.setdefault(nk, {})
                    cand_v = val + gain - trip_pen
                    prev_best = nlayer.get(nprog)
                    if prev_best is None or cand_v > prev_best[0] + 1e-12:
                        bought_it = chains[ci][nxt_p - 1]
                        cs_b = all_component_classes(bought_it)
                        upg_from = [x.name for x in b0 if x.class_name in cs_b]
                        newly_sold = [nm for nm in sold1 if nm not in sold0]
                        step_jump = max(0, (c1 + l1) - (c0 + l0))
                        nlayer[nprog] = (
                            cand_v,
                            r1,
                            (prog, ci, bought_it, r0, r1, step_jump, nxt_p < ch_len, upg_from, newly_sold, b0, b1, c0 + l0, c1 + l1),
                        )

    goal_entry = layers.get(tot_layers, {}).get(goal)
    if goal_entry is None:
        # Fallback: direct single-step evaluation if an unusual constraint blocked layered stepping
        g_scores = {s: eval_at_s(next_build if s >= s_end else prev_items, s) for s in grid}
        norm_avg = sum(g_scores[s] / (s / 1000.0) for s in grid) / len(grid)
        _PROF["curve_s"] += time.perf_counter() - _t0
        return {"grid_scores": g_scores, "norm_curve_avg": norm_avg, "avg_float": 0.0, "buy_steps": []}

    # Backtrack winning buy sequence & reconstruct exact per-grid scores and cash float
    rev_edges: list[Any] = []
    cur_p = goal
    while cur_p != init:
        _, _, info = layers[sum(cur_p)][cur_p]
        rev_edges.append(info)
        cur_p = info[0]
    rev_edges.reverse()

    grid_scores: dict[int, float] = {}
    floats: list[float] = []
    buy_steps: list[dict[str, Any]] = []
    for e_idx, (_, _, it, r0, r1, jump, is_inter, upg_from, newly_sold, b0, b1, sp0, sp1) in enumerate(rev_edges):
        is_last = e_idx == len(rev_edges) - 1
        for s in grid:
            if r0 <= s < r1:
                grid_scores[s] = eval_at_s(b0, s)
                floats.append(max(0.0, avail_at_s[s] - sp0))
        if is_last:
            for s in grid:
                if s >= r1:
                    grid_scores[s] = eval_at_s(b1, s)
                    floats.append(max(0.0, avail_at_s[s] - sp1))
        buy_steps.append({
            "item": it.name,
            "tier": it.tier,
            "at_souls": int(round(r1)),
            "jump": int(jump),
            "is_intermediate": bool(is_inter),
            "upgraded_from": upg_from,
            "sold": newly_sold,
        })

    # Ensure every grid point is populated even if init_req > grid[0]
    for s in grid:
        if s not in grid_scores:
            grid_scores[s] = eval_at_s(init_b, s)
            floats.append(max(0.0, avail_at_s[s] - (init_cost + init_loss)))

    norm_avg = sum(grid_scores[s] / (s / 1000.0) for s in grid) / len(grid)
    avg_fl = sum(floats) / max(1, len(floats))
    _PROF["curve_s"] += time.perf_counter() - _t0
    return {
        "grid_scores": grid_scores,
        "norm_curve_avg": norm_avg,
        "avg_float": avg_fl,
        "buy_steps": buy_steps,
    }


def evaluate_path_continuous_curves(
    model: HeroCombatModel,
    path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    checkpoints: list[Checkpoint],
    archetype: str,
    ability_steps: list[tuple[str, int, int, int]] | None = None,
) -> list[dict[str, Any]]:
    """Compute exact component-stepped buy sequences & continuous curves for every phase of a trajectory."""
    curves: list[dict[str, Any]] = []
    curve_cache: dict[tuple[frozenset[int], int, int], float] = {}
    for idx, (cp, items, _, _, cdiv, _) in enumerate(path):
        prev_items = path[idx - 1][1] if idx > 0 else None
        prev_loss = path[idx - 1][3] if idx > 0 else 0
        prev_div = path[idx - 1][4] if idx > 0 else 0
        res = optimize_transition_buy_order(
            model=model,
            prev_build=prev_items,
            next_build=items,
            checkpoints=checkpoints,
            cp_idx=idx,
            archetype=archetype,
            prev_loss=prev_loss,
            prev_div=prev_div,
            next_div=cdiv,
            ability_steps=ability_steps,
            curve_cache=curve_cache,
        )
        curves.append(res)
    return curves


def format_buy_steps(buy_steps: list[dict[str, Any]]) -> str:
    """Format step-by-step purchase sequence (* = zero-sell-loss intermediate component step)."""
    if not buy_steps:
        return "(no changes)"
    parts: list[str] = []
    for st in buy_steps:
        nm = st["item"] + ("*" if st["is_intermediate"] else "")
        at_k = f"{st['at_souls'] / 1000.0:.1f}k"
        extras: list[str] = [f"@{at_k}", f"+{st['jump']}"]
        if st["upgraded_from"]:
            extras.append("upg:" + "+".join(st["upgraded_from"]))
        if st["sold"]:
            extras.append("sell:" + "+".join(st["sold"]))
        parts.append(f"{nm} ({', '.join(extras)})")
    return " -> ".join(parts)


def beam_search_trajectory(
    model: HeroCombatModel,
    pool: list[ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    beam_width: int = 5,
    ability_levels_by_cp: dict[str, tuple[int, int, int, int]] | None = None,
    ability_steps: list[tuple[str, int, int, int]] | None = None,
    restarts_scale: float = 1.0,
    shared_cp_caches: dict[tuple[str, tuple[int, int, int, int] | None], dict[tuple[frozenset[int], int], tuple[BuildMetrics, int]]] | None = None,
) -> tuple[
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None,
]:
    """5-checkpoint backward-seeded continuous-curve beam search with component stepping & sell-loss stratification."""
    cp_weight = TRAJECTORY_CP_WEIGHTS
    if shared_cp_caches is not None:
        cp_eval_caches: dict[str, dict[tuple[frozenset[int], int], tuple[BuildMetrics, int]]] = {
            cp.name: shared_cp_caches.setdefault(
                (cp.name, ability_levels_by_cp.get(cp.name) if ability_levels_by_cp else None), {}
            )
            for cp in checkpoints
        }
    else:
        cp_eval_caches = {cp.name: {} for cp in checkpoints}
    curve_eval_cache: dict[tuple[frozenset[int], int, int], float] = {}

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
    def _compounded_traj_score(rel_curves: list[float]) -> float:
        """Present-tempo snowball compounding: early/mid power advantage transfers 15% into next-phase tempo
        with 50% per-phase comeback decay (clamped to [0.92, 1.08]), rewarding present map pressure over greedy saving."""
        tot = 0.0
        lead = 0.0
        for idx_r, rc in enumerate(rel_curves):
            mult = max(0.92, min(1.08, 1.0 + lead))
            tot += cp_weight[checkpoints[idx_r].name] * rc * mult
            lead = 0.50 * lead + 0.15 * (rc - 1.0)
        return tot

    beams: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[float]]] = [(0.0, [], [])]
    max_at_s_by_cp: list[dict[int, float]] = []

    for cp_idx, cp in enumerate(checkpoints):
        cp_eval_cache = cp_eval_caches[cp.name]
        grid = PHASE_SOUL_GRIDS.get(cp.name) or (cp.budget,)
        raw_expansions: list[tuple[list[float], list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], float, dict[int, float]]] = []
        trans_cache: dict[tuple[frozenset[int], frozenset[int], int, int, int], dict[str, Any]] = {}

        def _append_exp(
            prev_rels: list[float],
            base_path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
            prev_it: list[ShopItem] | None,
            p_loss: int,
            p_div: int,
            cand_items: list[ShopItem],
            cand_m: BuildMetrics,
            cand_closs: int,
            cand_cdiv: int,
            cand_cstage: int,
        ) -> None:
            tk = (
                frozenset(x.id for x in (prev_it or ())),
                frozenset(x.id for x in cand_items),
                p_loss,
                p_div,
                cand_cdiv,
            )
            cres = trans_cache.get(tk)
            if cres is None:
                cres = optimize_transition_buy_order(
                    model=model,
                    prev_build=prev_it,
                    next_build=cand_items,
                    checkpoints=checkpoints,
                    cp_idx=cp_idx,
                    archetype=archetype,
                    prev_loss=p_loss,
                    prev_div=p_div,
                    next_div=cand_cdiv,
                    ability_steps=ability_steps,
                    curve_cache=curve_eval_cache,
                )
                trans_cache[tk] = cres
            tot_cost = sum(x.cost for x in cand_items)
            unspent_div = min(cand_cdiv, max(0, (cp.budget + cand_cdiv) - (tot_cost + cand_closs)))
            div_carry = 1.0 + 0.55 * (unspent_div / max(cp.budget, 1))
            raw_expansions.append((
                prev_rels,
                base_path + [(cp, cand_items, cand_m, cand_closs, cand_cdiv, cand_cstage)],
                div_carry,
                cres["grid_scores"],
            ))

        for b_idx, (traj_sc, path, prev_rels) in enumerate(beams):
            prev_items = path[-1][1] if path else None
            prev_loss = path[-1][3] if path else 0
            prev_div = path[-1][4] if path else 0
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
            for items, m, cum_loss, cdiv, cstage, _ in cands[:take_w]:
                k_it = frozenset(x.id for x in items)
                if k_it not in chosen_keys:
                    chosen_keys.add(k_it)
                    _append_exp(prev_rels, path, prev_items, prev_loss, prev_div, items, m, cum_loss, cdiv, cstage)
            # Include any extra zero-additional-sell-loss builds returned past take_w
            for items, m, cum_loss, cdiv, cstage, _ in cands[take_w:]:
                if cum_loss == prev_loss:
                    k_it = frozenset(x.id for x in items)
                    if k_it not in chosen_keys:
                        chosen_keys.add(k_it)
                        _append_exp(prev_rels, path, prev_items, prev_loss, prev_div, items, m, cum_loss, cdiv, cstage)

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
                for items, m, cum_loss, cdiv, cstage, _ in p_cands[:6]:
                    k_it = frozenset(x.id for x in items)
                    if k_it not in chosen_keys:
                        chosen_keys.add(k_it)
                        _append_exp(prev_rels, path, prev_items, prev_loss, prev_div, items, m, cum_loss, cdiv, cstage)
            elif cp_idx == 1 and b_idx < 8 and len(mid_clean_pool) >= 8:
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
                for items, m, cum_loss, cdiv, cstage, _ in p_cands[:3]:
                    k_it = frozenset(x.id for x in items)
                    if k_it not in chosen_keys:
                        chosen_keys.add(k_it)
                        _append_exp(prev_rels, path, prev_items, prev_loss, prev_div, items, m, cum_loss, cdiv, cstage)

        # Scale-free per-grid-point normalization across all candidate curves in this phase
        max_at_s: dict[int, float] = {
            s: max((gs.get(s, 1e-6) for _, _, _, gs in raw_expansions), default=1.0)
            for s in grid
        }
        max_at_s_by_cp.append(max_at_s)
        next_beams: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[float]]] = []
        for prev_rels, new_path, div_carry, gs in raw_expansions:
            rel_curve = (
                sum(gs.get(s, 0.0) / max(max_at_s[s], 1e-6) for s in grid) / len(grid)
            ) * div_carry
            new_rels = prev_rels + [rel_curve]
            next_beams.append((_compounded_traj_score(new_rels), new_path, new_rels))
        next_beams.sort(key=lambda x: x[0], reverse=True)

        pruned: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[float]]] = []
        keep_w = max(beam_width, 12) if cp_idx == 0 else (max(beam_width, 8) if cp_idx in (1, 2) else max(beam_width, 6))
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
            # Reserve slots for lowest-sell-loss AND highest-endpoint-power trajectories at mid/late
            # so compact T3 core lines with open slots cannot be evicted by 9-slot T1/T2 spam before 25.6k/38.4k.
            reserve_clean = 2 if cp_idx in (1, 2) else 0
            reserve_end = 2 if cp_idx in (1, 2) else 0
            for cand in next_beams:
                c_ids = {x.id for x in cand[1][-1][1]}
                if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                    pruned.append(cand)
                if len(pruned) >= keep_w - reserve_clean - reserve_end:
                    break
            if reserve_clean > 0 and next_beams:
                min_loss = min(c[1][-1][3] for c in next_beams)
                added_c = 0
                for cand in next_beams:
                    if len(pruned) >= keep_w or added_c >= reserve_clean:
                        break
                    if cand[1][-1][3] > min_loss + 400:
                        continue
                    c_ids = {x.id for x in cand[1][-1][1]}
                    if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                        pruned.append(cand)
                        added_c += 1
            if reserve_end > 0 and next_beams:
                by_endpoint = sorted(next_beams, key=lambda c: c[1][-1][2].objective_score, reverse=True)
                added_e = 0
                for cand in by_endpoint:
                    if len(pruned) >= keep_w or added_e >= reserve_end:
                        break
                    c_ids = {x.id for x in cand[1][-1][1]}
                    if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                        pruned.append(cand)
                        added_e += 1
            for cand in next_beams:
                if len(pruned) >= keep_w:
                    break
                c_ids = {x.id for x in cand[1][-1][1]}
                if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                    pruned.append(cand)
        pruned.sort(key=lambda x: x[0], reverse=True)
        beams = pruned

    if restarts_scale >= 0.75 and beams:
        polish_trans_cache: dict[tuple[int, frozenset[int], frozenset[int], int, int, int], dict[str, Any]] = {}

        def _polish_trajectory(
            init_path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
        ) -> tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[float]]:
            """Coupled full-trajectory continuous-curve coordinate polish across all checkpoints."""
            _t_tp = time.perf_counter()
            k_cps = len(checkpoints)
            cur_path = list(init_path)
            cultist_id = _CULTIST_ITEM_CACHE.id if _CULTIST_ITEM_CACHE is not None else -1

            def _eval_phase(
                idx: int,
                prev_it: list[ShopItem] | None,
                next_it: list[ShopItem],
                p_loss: int,
                p_div: int,
                n_loss: int,
                n_div: int,
            ) -> float:
                cp_i = checkpoints[idx]
                grid_i = PHASE_SOUL_GRIDS.get(cp_i.name) or (cp_i.budget,)
                tk = (
                    idx,
                    frozenset(x.id for x in (prev_it or ())),
                    frozenset(x.id for x in next_it),
                    p_loss,
                    p_div,
                    n_div,
                )
                cres = polish_trans_cache.get(tk)
                if cres is None:
                    cres = optimize_transition_buy_order(
                        model=model,
                        prev_build=prev_it,
                        next_build=next_it,
                        checkpoints=checkpoints,
                        cp_idx=idx,
                        archetype=archetype,
                        prev_loss=p_loss,
                        prev_div=p_div,
                        next_div=n_div,
                        ability_steps=ability_steps,
                        curve_cache=curve_eval_cache,
                    )
                    polish_trans_cache[tk] = cres
                gs_i = cres["grid_scores"]
                m_s = max_at_s_by_cp[idx]
                tot_c = sum(x.cost for x in next_it)
                unsp_d = min(n_div, max(0, (cp_i.budget + n_div) - (tot_c + n_loss)))
                div_c = 1.0 + 0.55 * (unsp_d / max(cp_i.budget, 1))
                rel_c = (sum(gs_i.get(s, 0.0) / max(m_s[s], 1e-6) for s in grid_i) / len(grid_i)) * div_c
                return rel_c

            def _eval_cp_metrics(idx: int, items: list[ShopItem], div: int) -> BuildMetrics:
                cp_i = checkpoints[idx]
                cache_i = cp_eval_caches[cp_i.name]
                ck = (frozenset(x.id for x in items), div)
                hit = cache_i.get(ck)
                if hit is not None:
                    _PROF["cache_hits"] += 1
                    return hit[0]
                _PROF["evals"] += 1
                st, c_tot, _ = aggregate_build_stats(items)
                m_i = model.evaluate_build(
                    st, {x.name for x in items}, cp_i, archetype,
                    total_souls=cp_i.budget + div,
                    ability_levels=(ability_levels_by_cp.get(cp_i.name) if ability_levels_by_cp else None),
                )
                cache_i[ck] = (m_i, c_tot)
                return m_i

            phase_scores: list[float] = []
            for j in range(k_cps):
                p_it = cur_path[j - 1][1] if j > 0 else None
                p_lo = cur_path[j - 1][3] if j > 0 else 0
                p_dv = cur_path[j - 1][4] if j > 0 else 0
                phase_scores.append(_eval_phase(j, p_it, cur_path[j][1], p_lo, p_dv, cur_path[j][3], cur_path[j][4]))
            cur_tot = _compounded_traj_score(phase_scores)

            for _sweep in range(2):
                improved_sweep = False
                for i in range(k_cps):
                    cp_i = checkpoints[i]
                    for _step in range(3):
                        cur_items = cur_path[i][1]
                        prev_it = cur_path[i - 1][1] if i > 0 else None
                        prev_loss = cur_path[i - 1][3] if i > 0 else 0
                        prev_div = cur_path[i - 1][4] if i > 0 else 0
                        prev_cstage = cur_path[i - 1][5] if i > 0 else 0
                        prev_ids = {x.id for x in (prev_it or ())}

                        elig_i: list[ShopItem] = []
                        for it in pool:
                            if it.cost > cp_i.budget + 1200:
                                continue
                            if cp_i.budget <= 4800 and it.tier > 2:
                                continue
                            if cp_i.budget <= 14400 and it.tier > 3:
                                continue
                            if cp_i.budget >= 25600 and it.tier == 1 and it.id not in prev_ids:
                                continue
                            if cp_i.budget >= 25600 and it.name == "Trophy Collector" and it.id not in prev_ids:
                                continue
                            if cp_i.budget >= 51200 and it.tier <= 2 and it.id not in prev_ids:
                                continue
                            elig_i.append(it)

                        cur_ids = {x.id for x in cur_items}
                        cur_classes = {x.class_name for x in cur_items}
                        cur_len = len(cur_items)
                        cur_m_obj = cur_path[i][2].objective_score
                        cur_loss_after = cur_path[i + 1][3] if i + 1 < k_cps else cur_path[i][3]

                        def _check_chain(cand_b: list[ShopItem]) -> list[tuple[int, int, int]] | None:
                            if not cand_b or len(cand_b) > cp_i.max_slots:
                                return None
                            if sum(1 for x in cand_b if x.is_active) > 4:
                                return None
                            if len({x.id for x in cand_b}) != len(cand_b) or has_redundant_component(cand_b):
                                return None
                            chain_states: list[tuple[int, int, int]] = []
                            p_b = prev_it
                            p_l = prev_loss
                            p_st = prev_cstage
                            for j in range(i, k_cps):
                                b_j = cand_b if j == i else cur_path[j][1]
                                cp_j = checkpoints[j]
                                p_ids_j = {px.id for px in (p_b or ())}
                                for x in b_j:
                                    if cp_j.budget >= 25600 and x.tier == 1 and x.id not in p_ids_j:
                                        return None
                                    if cp_j.budget >= 25600 and x.name == "Trophy Collector" and x.id not in p_ids_j:
                                        return None
                                    if cp_j.budget >= 51200 and x.tier <= 2 and x.id not in p_ids_j:
                                        return None
                                owns_c = any(x.id == cultist_id for x in b_j)
                                d_j, st_j = cultist_budget_dividend(cp_j.name, owns_c, p_st)
                                l_j = p_l + compute_sell_loss(p_b, b_j)
                                if sum(x.cost for x in b_j) + l_j > cp_j.budget + d_j:
                                    return None
                                chain_states.append((l_j, d_j, st_j))
                                p_b, p_l, p_st = b_j, l_j, st_j
                            return chain_states

                        # Stage 1: Cheap endpoint + downstream-sell-loss screen over 0/1-drop, 2-drop/1-add, 1-drop/2-add & unrestricted 2-for-2
                        screened: dict[frozenset[int], tuple[float, list[ShopItem], list[tuple[int, int, int]]]] = {}
                        cand_best_proxy: dict[int, float] = {}

                        def _register(trial: list[ShopItem], track_cid: int | None = None) -> None:
                            key = frozenset(x.id for x in trial)
                            if key == cur_ids or key in screened:
                                return
                            cstates = _check_chain(trial)
                            if cstates is None:
                                return
                            l_i, d_i, _ = cstates[0]
                            m_c = _eval_cp_metrics(i, trial, d_i)
                            loss_after = cstates[1][0] if len(cstates) > 1 else l_i
                            loss_delta = loss_after - cur_loss_after
                            proxy = (m_c.objective_score / max(cur_m_obj, 1e-6)) * (
                                1.0 - 0.55 * (loss_delta / max(cp_i.budget, 1))
                            )
                            screened[key] = (proxy, trial, cstates)
                            if track_cid is not None and proxy > cand_best_proxy.get(track_cid, -1.0):
                                cand_best_proxy[track_cid] = proxy

                        for cand in elig_i:
                            cid = cand.id
                            if cid in cur_ids:
                                continue
                            cs = all_component_classes(cand)
                            has_comp = bool(cs) and not cs.isdisjoint(cur_classes)
                            if cur_len < cp_i.max_slots or has_comp:
                                t0 = ([x for x in cur_items if x.class_name not in cs] if has_comp else cur_items[:]) + [cand]
                                _register(t0, cid)
                            for idx_d in range(cur_len):
                                d_it = cur_items[idx_d]
                                if has_comp:
                                    t1 = [x for x in cur_items if x.id != d_it.id and x.class_name not in cs] + [cand]
                                else:
                                    t1 = cur_items[:idx_d] + cur_items[idx_d + 1:] + [cand]
                                _register(t1, cid)

                        t34_elig = [it for it in elig_i if it.cost >= 3200 and it.id not in cur_ids]
                        if cur_len >= 2:
                            for i1 in range(cur_len - 1):
                                d1_id = cur_items[i1].id
                                for i2 in range(i1 + 1, cur_len):
                                    d2_id = cur_items[i2].id
                                    base_rem = [x for x in cur_items if x.id != d1_id and x.id != d2_id]
                                    for cand in t34_elig:
                                        cs = all_component_classes(cand)
                                        t2 = ([x for x in base_rem if x.class_name not in cs] if cs else base_rem) + [cand]
                                        _register(t2)

                        if cand_best_proxy:
                            top_p = [it for it in elig_i if it.id not in cur_ids and it.id in cand_best_proxy]
                            top_p.sort(key=lambda x: cand_best_proxy[x.id], reverse=True)
                            top_p = top_p[:10]
                            nt = len(top_p)
                            if cur_len < cp_i.max_slots:
                                for idx_d in range(cur_len):
                                    if cur_items[idx_d].cost < 3200:
                                        continue
                                    base1 = cur_items[:idx_d] + cur_items[idx_d + 1:]
                                    for j1 in range(nt - 1):
                                        c1 = top_p[j1]
                                        for j2 in range(j1 + 1, nt):
                                            c2 = top_p[j2]
                                            cs12 = all_component_classes(c1) | all_component_classes(c2)
                                            t12 = ([x for x in base1 if x.class_name not in cs12] if cs12 else base1) + [c1, c2]
                                            _register(t12)
                            if cur_len >= 2:
                                for i1 in range(cur_len - 1):
                                    d1_id = cur_items[i1].id
                                    for i2 in range(i1 + 1, cur_len):
                                        d2_id = cur_items[i2].id
                                        base2 = [x for x in cur_items if x.id != d1_id and x.id != d2_id]
                                        for j1 in range(nt - 1):
                                            c1 = top_p[j1]
                                            for j2 in range(j1 + 1, nt):
                                                c2 = top_p[j2]
                                                cs12 = all_component_classes(c1) | all_component_classes(c2)
                                                t22 = ([x for x in base2 if x.class_name not in cs12] if cs12 else base2) + [c1, c2]
                                                _register(t22)

                        # Stage 2: Exact coupled continuous-curve evaluation of top screened edits
                        top_screened = sorted(screened.values(), key=lambda x: x[0], reverse=True)[:32]
                        best_move: tuple[float, list[ShopItem], list[tuple[int, int, int]], list[float]] | None = None
                        for _, trial, cstates in top_screened:
                            new_ps = list(phase_scores)
                            for off, (l_j, d_j, _) in enumerate(cstates):
                                j = i + off
                                p_it_j = prev_it if j == i else (trial if j == i + 1 else cur_path[j - 1][1])
                                p_lo_j = prev_loss if j == i else cstates[off - 1][0]
                                p_dv_j = prev_div if j == i else cstates[off - 1][1]
                                if j <= i + 1 or l_j != cur_path[j][3] or d_j != cur_path[j][4] or p_lo_j != cur_path[j - 1][3] or p_dv_j != cur_path[j - 1][4]:
                                    b_j = trial if j == i else cur_path[j][1]
                                    new_ps[j] = _eval_phase(j, p_it_j, b_j, p_lo_j, p_dv_j, l_j, d_j)
                            cand_tot = _compounded_traj_score(new_ps)
                            if cand_tot > cur_tot + 1e-6 and (best_move is None or cand_tot > best_move[0] + 1e-6):
                                best_move = (cand_tot, trial, cstates, new_ps)

                        if best_move is not None:
                            new_tot, best_trial, best_cstates, best_ps = best_move
                            for off, (l_j, d_j, st_j) in enumerate(best_cstates):
                                j = i + off
                                b_j = best_trial if j == i else cur_path[j][1]
                                m_j = _eval_cp_metrics(j, b_j, d_j) if (j == i or d_j != cur_path[j][4]) else cur_path[j][2]
                                cur_path[j] = (checkpoints[j], b_j, m_j, l_j, d_j, st_j)
                            phase_scores = best_ps
                            cur_tot = new_tot
                            improved_sweep = True
                        else:
                            break

                # Phase B: Coupled multi-checkpoint lifespan swaps (breaks cross-checkpoint frozen-item lock-in)
                for _span_step in range(2):
                    span_screened: list[tuple[float, int, int, dict[int, list[ShopItem]], list[tuple[int, int, int]]]] = []
                    seen_span_keys: set[tuple[int, int, int, int]] = set()
                    for i_sp in range(k_cps - 1):
                        cp_i = checkpoints[i_sp]
                        prev_it_sp = cur_path[i_sp - 1][1] if i_sp > 0 else None
                        prev_loss_sp = cur_path[i_sp - 1][3] if i_sp > 0 else 0
                        prev_cstage_sp = cur_path[i_sp - 1][5] if i_sp > 0 else 0
                        prev_ids_sp = {x.id for x in (prev_it_sp or ())}

                        elig_sp: list[ShopItem] = []
                        for it in pool:
                            if it.cost > cp_i.budget + 1200:
                                continue
                            if cp_i.budget <= 4800 and it.tier > 2:
                                continue
                            if cp_i.budget <= 14400 and it.tier > 3:
                                continue
                            if cp_i.budget >= 25600 and it.tier == 1 and it.id not in prev_ids_sp:
                                continue
                            if cp_i.budget >= 25600 and it.name == "Trophy Collector" and it.id not in prev_ids_sp:
                                continue
                            if cp_i.budget >= 51200 and it.tier <= 2 and it.id not in prev_ids_sp:
                                continue
                            elig_sp.append(it)

                        for old_it in cur_path[i_sp][1]:
                            max_end = i_sp
                            while max_end + 1 < k_cps and any(x.id == old_it.id for x in cur_path[max_end + 1][1]):
                                max_end += 1
                            if max_end == i_sp:
                                continue
                            for end_j in range(i_sp + 1, max_end + 1):
                                for cand in elig_sp:
                                    if cand.id == old_it.id or cand.cost > old_it.cost + 1600:
                                        continue
                                    sk = (i_sp, end_j, old_it.id, cand.id)
                                    if sk in seen_span_keys:
                                        continue
                                    seen_span_keys.add(sk)
                                    cs = all_component_classes(cand)
                                    trial_map: dict[int, list[ShopItem]] = {}
                                    ok_span = True
                                    for k_j in range(i_sp, end_j + 1):
                                        bk = cur_path[k_j][1]
                                        if any(x.id == cand.id for x in bk):
                                            ok_span = False
                                            break
                                        nbk = [x for x in bk if x.id != old_it.id and x.class_name not in cs] + [cand]
                                        if (
                                            not nbk
                                            or len(nbk) > checkpoints[k_j].max_slots
                                            or sum(1 for x in nbk if x.is_active) > 4
                                            or len({x.id for x in nbk}) != len(nbk)
                                            or has_redundant_component(nbk)
                                        ):
                                            ok_span = False
                                            break
                                        trial_map[k_j] = nbk
                                    if not ok_span:
                                        continue

                                    cstates_sp: list[tuple[int, int, int]] = []
                                    p_b = prev_it_sp
                                    p_l = prev_loss_sp
                                    p_st = prev_cstage_sp
                                    for j in range(i_sp, k_cps):
                                        b_j = trial_map.get(j, cur_path[j][1])
                                        cp_j = checkpoints[j]
                                        p_ids_j = {px.id for px in (p_b or ())}
                                        for x in b_j:
                                            if (
                                                (cp_j.budget >= 25600 and x.tier == 1 and x.id not in p_ids_j)
                                                or (cp_j.budget >= 25600 and x.name == "Trophy Collector" and x.id not in p_ids_j)
                                                or (cp_j.budget >= 51200 and x.tier <= 2 and x.id not in p_ids_j)
                                            ):
                                                ok_span = False
                                                break
                                        if not ok_span:
                                            break
                                        owns_c = any(x.id == cultist_id for x in b_j)
                                        d_j, st_j = cultist_budget_dividend(cp_j.name, owns_c, p_st)
                                        l_j = p_l + compute_sell_loss(p_b, b_j)
                                        if sum(x.cost for x in b_j) + l_j > cp_j.budget + d_j:
                                            ok_span = False
                                            break
                                        cstates_sp.append((l_j, d_j, st_j))
                                        p_b, p_l, p_st = b_j, l_j, st_j
                                    if not ok_span:
                                        continue

                                    w_num = 0.0
                                    w_den = 0.0
                                    for k_j in range(i_sp, end_j + 1):
                                        wk = cp_weight[checkpoints[k_j].name]
                                        d_k = cstates_sp[k_j - i_sp][1]
                                        m_k = _eval_cp_metrics(k_j, trial_map[k_j], d_k)
                                        w_num += wk * (m_k.objective_score / max(cur_path[k_j][2].objective_score, 1e-6))
                                        w_den += wk
                                    after_idx = min(k_cps - 1, end_j + 1)
                                    loss_delta = cstates_sp[after_idx - i_sp][0] - cur_path[after_idx][3]
                                    proxy = (w_num / max(w_den, 1e-6)) * (
                                        1.0 - 0.55 * (loss_delta / max(checkpoints[end_j].budget, 1))
                                    )
                                    span_screened.append((proxy, i_sp, end_j, trial_map, cstates_sp))

                    span_screened.sort(key=lambda x: x[0], reverse=True)
                    best_span: tuple[float, int, dict[int, list[ShopItem]], list[tuple[int, int, int]], list[float]] | None = None
                    for _, i_sp, end_j, trial_map, cstates_sp in span_screened[:24]:
                        new_ps = list(phase_scores)
                        prev_it_sp = cur_path[i_sp - 1][1] if i_sp > 0 else None
                        prev_loss_sp = cur_path[i_sp - 1][3] if i_sp > 0 else 0
                        prev_div_sp = cur_path[i_sp - 1][4] if i_sp > 0 else 0
                        for off, (l_j, d_j, _) in enumerate(cstates_sp):
                            j = i_sp + off
                            p_it_j = prev_it_sp if j == i_sp else trial_map.get(j - 1, cur_path[j - 1][1])
                            p_lo_j = prev_loss_sp if j == i_sp else cstates_sp[off - 1][0]
                            p_dv_j = prev_div_sp if j == i_sp else cstates_sp[off - 1][1]
                            if (
                                j <= end_j + 1
                                or l_j != cur_path[j][3]
                                or d_j != cur_path[j][4]
                                or p_lo_j != cur_path[j - 1][3]
                                or p_dv_j != cur_path[j - 1][4]
                            ):
                                b_j = trial_map.get(j, cur_path[j][1])
                                new_ps[j] = _eval_phase(j, p_it_j, b_j, p_lo_j, p_dv_j, l_j, d_j)
                        cand_tot = _compounded_traj_score(new_ps)
                        if cand_tot > cur_tot + 1e-6 and (best_span is None or cand_tot > best_span[0] + 1e-6):
                            best_span = (cand_tot, i_sp, trial_map, cstates_sp, new_ps)

                    if best_span is not None:
                        new_tot, i_sp, best_tmap, best_cstates, best_ps = best_span
                        for off, (l_j, d_j, st_j) in enumerate(best_cstates):
                            j = i_sp + off
                            b_j = best_tmap.get(j, cur_path[j][1])
                            m_j = _eval_cp_metrics(j, b_j, d_j) if (j in best_tmap or d_j != cur_path[j][4]) else cur_path[j][2]
                            cur_path[j] = (checkpoints[j], b_j, m_j, l_j, d_j, st_j)
                        phase_scores = best_ps
                        cur_tot = new_tot
                        improved_sweep = True
                    else:
                        break
                if not improved_sweep:
                    break
            _PROF["polish_s"] += time.perf_counter() - _t_tp
            return cur_tot, cur_path, phase_scores

        # Polish top 2 distinct final beams so runner-up lines with cleaner late-game transitions compete on equal footing
        to_polish_idx: list[int] = [0]
        b0_end = {x.id for x in beams[0][1][-2][1]}
        for bi in range(1, len(beams)):
            if len(b0_end ^ {x.id for x in beams[bi][1][-2][1]}) >= 2:
                to_polish_idx.append(bi)
                break
        if len(to_polish_idx) == 1 and len(beams) > 1:
            to_polish_idx.append(1)

        polished_beams: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[float]]] = []
        polished_set = set(to_polish_idx)
        for bi in to_polish_idx:
            polished_beams.append(_polish_trajectory(beams[bi][1]))
        for bi, b_entry in enumerate(beams):
            if bi not in polished_set:
                polished_beams.append(b_entry)
        polished_beams.sort(key=lambda x: x[0], reverse=True)
        beams = polished_beams

    best_path = beams[0][1]
    alt_path = None
    best_end = {x.id for x in best_path[-2][1]}
    for _, p, _ in beams[1:]:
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


def _reconstruct_build_at_souls(
    path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    curves: list[dict[str, Any]],
    target_s: float,
) -> tuple[list[ShopItem], int, float]:
    """Reconstruct exact intermediate component-stepped build, slot cap, and total souls at `target_s`."""
    for idx, (cp, _, _, _, cdiv, _) in enumerate(path):
        s_start = path[idx - 1][0].budget if idx > 0 else 0
        s_end = cp.budget
        if target_s <= s_end or idx == len(path) - 1:
            cur = list(path[idx - 1][1]) if idx > 0 else []
            for step in curves[idx]["buy_steps"]:
                if step["at_souls"] <= target_s:
                    it = _SHOP_BY_NAME.get(step["item"])
                    if it is None:
                        continue
                    cs = all_component_classes(it)
                    sold_set = set(step["sold"])
                    cur = [x for x in cur if x.class_name not in cs and x.id != it.id and x.name not in sold_set] + [it]
                else:
                    break
            prev_div = path[idx - 1][4] if idx > 0 else 0
            frac = max(0.0, min(1.0, (target_s - s_start) / max(1, s_end - s_start)))
            d_s = prev_div + frac * (cdiv - prev_div)
            return cur, cp.max_slots, target_s + d_s
    return list(path[-1][1]), path[-1][0].max_slots, target_s + path[-1][4]


def optimize_ability_order(
    model: BillyCombatModel,
    path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    archetype: str,
    checkpoints: list[Checkpoint] | None = None,
    ability_steps_hint: list[tuple[str, int, int, int]] | None = None,
) -> tuple[
    list[tuple[str, int, int, int]],
    dict[str, tuple[int, int, int, int]],
    dict[str, int],
]:
    """Globally optimal 16-click (4 EAbilityUnlocks + 12 EAbilityPoints) order via exact 36-level DAG DP.

    Models Deadlock Patch 5044's exact heroes.json level_info progression:
      - Dedicated EAbilityUnlocks at Lv 1 (0g), Lv 3 (500g), Lv 5 (1,400g), Lv 8 (3,200g -> Chain Gang)
      - Dedicated EAbilityPoints at Lv 2 (200g -> 1 AP), Lv 4 (900g -> 2 AP), Lv 6 (2,000g -> 3 AP),
        Lv 7 (2,600g -> 4 AP), and Lv 9..36 (3,900g.. -> 5..32 AP)
      - An ability CANNOT be upgraded with AP until its base unlock has been taken; AP can be banked
        across unlock milestones (e.g., holding the 200g AP until Unlock #2 at 500g).
    """
    from items_v4 import boons_and_ap_at_souls

    cps_eff = checkpoints if checkpoints is not None else [cp for cp, *_ in path]
    curves = evaluate_path_continuous_curves(model, path, cps_eff, archetype, ability_steps=ability_steps_hint)
    cp_weight = TRAJECTORY_CP_WEIGHTS

    cp_aps: list[int] = []
    cp_souls: list[float] = []
    for cp, _, _, _, cdiv, _ in path:
        souls = float(cp.budget + cdiv)
        cp_souls.append(souls)
        _, ap_i = boons_and_ap_at_souls(model.level_curve, souls)
        cp_aps.append(min(32, max(1, int(ap_i))))

    # Build exact 36-level milestone sequence from model.level_curve:
    # A level grants EAbilityUnlocks when cum_ap did NOT increase (Lv 1, 3, 5, 8); otherwise +1 AP.
    # Level record: (lvl_idx, req_gold, cum_unlocks, cum_ap, kind) where kind in {"unlock", "ap"}
    milestones: list[tuple[int, float, int, int, str]] = []
    prev_ap = -1
    cum_u = 0
    for idx_lc, (req_g, _, cum_ap) in enumerate(model.level_curve):
        if idx_lc == 0 or cum_ap == prev_ap:
            cum_u += 1
            kind = "unlock"
        else:
            kind = "ap"
        milestones.append((idx_lc + 1, float(req_g), cum_u, int(cum_ap), kind))
        prev_ap = int(cum_ap)

    # Exact piecewise-constant phase weight density = cp_weight / (hi - lo) across each level interval
    phase_intervals: list[tuple[float, float, float]] = []
    prev_s_bound = 0.0
    for idx, (cp, _, _, _, _, _) in enumerate(path):
        hi_s = max(prev_s_bound + 1.0, cp_souls[idx])
        phase_intervals.append((prev_s_bound, hi_s, cp_weight[cp.name]))
        prev_s_bound = hi_s

    n_lvl = len(milestones)
    lvl_w: list[float] = []
    lvl_ctx: list[tuple[dict[str, Any], set[str], Checkpoint, float, float]] = []
    for i, (_, req_g, _, _, _) in enumerate(milestones):
        s_next = milestones[i + 1][1] if (i + 1) < n_lvl else max(req_g + 1.0, cp_souls[-1])
        if s_next <= req_g:
            s_next = req_g + 1.0
        w_i = 0.0
        for lo_s, hi_s, pw in phase_intervals:
            ov = min(s_next, hi_s) - max(req_g, lo_s)
            if ov > 0.0:
                w_i += pw * (ov / (hi_s - lo_s))
        if w_i <= 0.0:
            last_lo, last_hi, last_pw = phase_intervals[-1]
            w_i = last_pw * ((s_next - req_g) / (last_hi - last_lo))
        lvl_w.append(w_i)

        b_i, max_sl, avail_s = _reconstruct_build_at_souls(path, curves, req_g)
        cp_i = interpolate_checkpoint(cps_eff, int(round(req_g)), max_slots_override=max_sl)
        st_vec, _, _ = aggregate_build_stats(b_i)
        lvl_ctx.append((st_vec, {x.name for x in b_i}, cp_i, avail_s, req_g))

    tot_w = sum(lvl_w)
    if tot_w > 0.0:
        lvl_w = [w / tot_w for w in lvl_w]

    def _ap_spent(s: tuple[int, int, int, int]) -> int:
        return sum(TIER_CUM_AP[x] for x in s if x > 0)

    def _eval_at_level(lvl_i: int, s: tuple[int, int, int, int]) -> float:
        st_vec, names, cp_i, avail_s, req_g = lvl_ctx[lvl_i]
        m = model.evaluate_build(st_vec, names, cp_i, archetype, total_souls=avail_s, ability_levels=s)
        return m.objective_score

    # Forward exact DP across levels 0..n_lvl-1.
    # At each level i: apply mandatory unlock (if kind=="unlock"), then optionally spend any available
    # banked AP on unlocked abilities (<= 5 AP saving rule bounds reachable states cleanly).
    # Parent pointer stores (prev_state, list_of_actions_taken_at_level_i).
    dp_layers: list[dict[tuple[int, int, int, int], float]] = []
    parent_layers: list[dict[tuple[int, int, int, int], tuple[tuple[int, int, int, int] | None, tuple[tuple[int, int, int, int], ...]]]] = []

    def _expand_ap_spends(
        start_s: tuple[int, int, int, int],
        base_acts: tuple[tuple[int, int, int, int], ...],
        cum_ap: int,
    ) -> list[tuple[tuple[int, int, int, int], tuple[tuple[int, int, int, int], ...]]]:
        """Return all valid states reachable from start_s by spending 0+ available AP at this level."""
        out: list[tuple[tuple[int, int, int, int], tuple[tuple[int, int, int, int], ...]]] = []
        stack = [(start_s, base_acts)]
        seen_local = {start_s}
        while stack:
            cur_s, cur_acts = stack.pop()
            spent = _ap_spent(cur_s)
            rem_ap = cum_ap - spent
            # Only keep states with <=4 unspent AP (never bank >=5 AP past a buyable upgrade; at 32 AP must finish)
            if rem_ap <= 4 and (cum_ap < 32 or cur_s == (3, 3, 3, 3)):
                out.append((cur_s, cur_acts))
            for ab_idx in range(4):
                lv = cur_s[ab_idx]
                if lv < 0 or lv >= 3:
                    continue
                nxt_lv = lv + 1
                step_ap = TIER_STEP_AP[nxt_lv]
                if step_ap <= rem_ap:
                    ns = cur_s[:ab_idx] + (nxt_lv,) + cur_s[ab_idx + 1:]
                    if ns not in seen_local:
                        seen_local.add(ns)
                        new_spent = spent + step_ap
                        # Action tuple: (ab_idx, nxt_lv, step_ap, new_spent)
                        stack.append((ns, cur_acts + ((ab_idx, nxt_lv, step_ap, new_spent),)))
        return out

    # Level 0 (0g, Unlock #1, 0 AP): choose one of Bashdown / Blasted / Rising Ram
    init_states: dict[tuple[int, int, int, int], tuple[tuple[int, int, int, int] | None, tuple[tuple[int, int, int, int], ...]]] = {}
    for ab_idx in range(3):
        s0 = (-1, -1, -1, -1)
        s1 = s0[:ab_idx] + (0,) + s0[ab_idx + 1:]
        init_states[s1] = (None, ((ab_idx, 0, 0, int(round(milestones[0][1]))),))

    raw0 = {s: _eval_at_level(0, s) for s in init_states}
    best0 = max(raw0.values()) if raw0 else 1e-9
    dp_layers.append({s: lvl_w[0] * (sc / best0) for s, sc in raw0.items()})
    parent_layers.append(init_states)

    for i in range(1, n_lvl):
        _, req_g, cum_u, cum_ap, kind = milestones[i]
        req_g_i = int(round(req_g))
        prev_dp = dp_layers[i - 1]

        # Collect candidate transitions from level i-1 -> level i
        cand_best: dict[tuple[int, int, int, int], tuple[float, tuple[int, int, int, int], tuple[tuple[int, int, int, int], ...]]] = {}
        for ps, pval in prev_dp.items():
            if kind == "unlock":
                # 4th unlock (Lv 8, 3,200g) always unlocks Chain Gang; unlocks #2/#3 pick any locked basic ability
                unlock_choices = [3] if cum_u == 4 else [k for k in range(3) if ps[k] == -1]
                for u_idx in unlock_choices:
                    us = ps[:u_idx] + (0,) + ps[u_idx + 1:]
                    u_act = ((u_idx, 0, 0, req_g_i),)
                    for ns, acts in _expand_ap_spends(us, u_act, cum_ap):
                        cur_entry = cand_best.get(ns)
                        if cur_entry is None or pval > cur_entry[0] + 1e-12:
                            cand_best[ns] = (pval, ps, acts)
            else:
                for ns, acts in _expand_ap_spends(ps, (), cum_ap):
                    cur_entry = cand_best.get(ns)
                    if cur_entry is None or pval > cur_entry[0] + 1e-12:
                        cand_best[ns] = (pval, ps, acts)

        raw_i = {ns: _eval_at_level(i, ns) for ns in cand_best}
        best_i = max(raw_i.values()) if raw_i else 1e-9
        w_i = lvl_w[i]
        cur_dp: dict[tuple[int, int, int, int], float] = {}
        cur_par: dict[tuple[int, int, int, int], tuple[tuple[int, int, int, int] | None, tuple[tuple[int, int, int, int], ...]]] = {}
        for ns, (pval, ps, acts) in cand_best.items():
            cur_dp[ns] = pval + w_i * (raw_i[ns] / best_i)
            cur_par[ns] = (ps, acts)
        dp_layers.append(cur_dp)
        parent_layers.append(cur_par)

    # Backtrack optimal 16-click progression (4 unlocks + 12 AP upgrades) from (3, 3, 3, 3)
    cur_s: tuple[int, int, int, int] | None = (3, 3, 3, 3)
    step_chunks: list[tuple[tuple[int, int, int, int], ...]] = []
    for i in range(n_lvl - 1, -1, -1):
        assert cur_s is not None
        prev_s, acts = parent_layers[i][cur_s]
        if acts:
            step_chunks.append(acts)
        cur_s = prev_s
    step_chunks.reverse()

    steps_out: list[tuple[str, int, int, int]] = []
    for chunk in step_chunks:
        for ab_idx, tier, step_cost, trig in chunk:
            steps_out.append((ABILITY_NAMES[ab_idx], tier, step_cost, trig))

    levels_by_cp: dict[str, tuple[int, int, int, int]] = {}
    ap_by_cp: dict[str, int] = {}
    for idx, (cp, _, _, _, _, _) in enumerate(path):
        ap_by_cp[cp.name] = cp_aps[idx]
        lvls = ability_levels_at_souls(model.level_curve, steps_out, cp_souls[idx])
        levels_by_cp[cp.name] = lvls if lvls is not None else (0, 0, 0, 0)

    return steps_out, levels_by_cp, ap_by_cp


def format_skill_tag(levels: tuple[int, int, int, int], ap_val: int) -> str:
    def _f(v: int) -> str:
        return "-" if v < 0 else str(v)
    return f"Skills[B{_f(levels[0])}/Bl{_f(levels[1])}/R{_f(levels[2])}/CG{_f(levels[3])} @{ap_val}AP]"


def format_ability_order(steps: list[tuple[str, int, int, int]]) -> str:
    parts: list[str] = []
    for nm, t, _, trig in steps:
        if t == 0:
            parts.append(f"Unlock {nm} ({trig:,}g)")
        else:
            parts.append(f"{nm} T{t} ({trig} AP)")
    return " -> ".join(parts)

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
    shared_cp_caches: dict[tuple[str, tuple[int, int, int, int] | None], dict[tuple[frozenset[int], int], tuple[BuildMetrics, int]]] = {}
    # Pass 1: warm-up item trajectory -> globally optimal 12-step ability order on continuous buy curve
    p1_best, _ = beam_search_trajectory(
        model, pool, checkpoints, archetype, beam_width=beam_width, restarts_scale=0.60, shared_cp_caches=shared_cp_caches
    )
    ab_steps, levels_by_cp, ap_by_cp = optimize_ability_order(model, p1_best, archetype, checkpoints=checkpoints)

    # Pass 2: full continuous-curve item trajectory conditioned on optimal ability order -> confirm fixed point
    best_path, alt_path = beam_search_trajectory(
        model, pool, checkpoints, archetype, beam_width=beam_width,
        ability_levels_by_cp=levels_by_cp, ability_steps=ab_steps, restarts_scale=1.0, shared_cp_caches=shared_cp_caches,
    )
    ab_steps2, levels_by_cp2, ap_by_cp2 = optimize_ability_order(
        model, best_path, archetype, checkpoints=checkpoints, ability_steps_hint=ab_steps
    )
    if ab_steps2 != ab_steps or levels_by_cp2 != levels_by_cp:
        # One additional fixed-point pass when ability order shifted after Pass 2
        best_path, alt_path = beam_search_trajectory(
            model, pool, checkpoints, archetype, beam_width=beam_width,
            ability_levels_by_cp=levels_by_cp2, ability_steps=ab_steps2, restarts_scale=0.80, shared_cp_caches=shared_cp_caches,
        )
        ab_steps2, levels_by_cp3, ap_by_cp2 = optimize_ability_order(
            model, best_path, archetype, checkpoints=checkpoints, ability_steps_hint=ab_steps2
        )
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


def slim_beam_search_trajectory(
    model: HeroCombatModel,
    pool: list[ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    beam_width: int = 4,
    restarts: int = 14,
    steps: int = 100,
    early_restarts: int = 28,
    early_steps: int = 130,
    early_polish_seeds: int = 3,
    use_lookahead: bool = True,
    beam_per_layer: int = 10,
    ability_levels_by_cp: dict[str, tuple[int, int, int, int]] | None = None,
    ability_steps: list[tuple[str, int, int, int]] | None = None,
    shared_cp_caches: dict[tuple[str, tuple[int, int, int, int] | None], dict[tuple[frozenset[int], int], tuple[BuildMetrics, int]]] | None = None,
) -> tuple[
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None,
]:
    """Phase 3A lean Stage 1 seeder: removes redundant 2x2 & discrete trajectory polish overwritten by Stage 2."""
    cp_weight = TRAJECTORY_CP_WEIGHTS
    if shared_cp_caches is not None:
        cp_eval_caches = {
            cp.name: shared_cp_caches.setdefault(
                (cp.name, ability_levels_by_cp.get(cp.name) if ability_levels_by_cp else None), {}
            )
            for cp in checkpoints
        }
    else:
        cp_eval_caches = {cp.name: {} for cp in checkpoints}
    curve_eval_cache: dict[tuple[frozenset[int], int, int], float] = {}

    early_prefix_pool: list[ShopItem] = []
    if use_lookahead:
        mid_late_end_cls: set[str] = set()
        for target_idx in (1, 2, 3):
            if target_idx >= len(checkpoints):
                continue
            tcp = checkpoints[target_idx]
            t_cands = optimize_checkpoint(
                model=model, pool=pool, cp=tcp, archetype=archetype,
                prev_build=None, prior_cum_loss=0, prev_cultist_stage=0,
                restarts=10, steps=90, rng_seed=9100 + target_idx * 37,
                eval_cache=cp_eval_caches[tcp.name], polish_seeds=1,
                ability_levels=(ability_levels_by_cp.get(tcp.name) if ability_levels_by_cp else None),
                enable_2x2=False,
            )
            for items, _, _, _, _, _ in t_cands[:5]:
                for it in items:
                    mid_late_end_cls.add(it.class_name)
                    mid_late_end_cls.update(all_component_classes(it))
        early_prefix_pool = [it for it in pool if it.class_name in mid_late_end_cls]

    def _compounded_traj_score(rel_curves: list[float]) -> float:
        tot = 0.0
        lead = 0.0
        for idx_r, rc in enumerate(rel_curves):
            mult = max(0.92, min(1.08, 1.0 + lead))
            tot += cp_weight[checkpoints[idx_r].name] * rc * mult
            lead = 0.50 * lead + 0.15 * (rc - 1.0)
        return tot

    beams: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[float]]] = [(0.0, [], [])]
    for cp_idx, cp in enumerate(checkpoints):
        cp_eval_cache = cp_eval_caches[cp.name]
        grid = PHASE_SOUL_GRIDS.get(cp.name) or (cp.budget,)
        raw_expansions: list[tuple[list[float], list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], float, dict[int, float]]] = []
        trans_cache: dict[tuple[frozenset[int], frozenset[int], int, int, int], dict[str, Any]] = {}
        ab_lv = ability_levels_by_cp.get(cp.name) if ability_levels_by_cp else None

        def _append_exp(
            prev_rels: list[float],
            base_path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
            prev_it: list[ShopItem] | None,
            p_loss: int,
            p_div: int,
            cand_items: list[ShopItem],
            cand_m: BuildMetrics,
            cand_closs: int,
            cand_cdiv: int,
            cand_cstage: int,
        ) -> None:
            tk = (
                frozenset(x.id for x in (prev_it or ())),
                frozenset(x.id for x in cand_items),
                p_loss,
                p_div,
                cand_cdiv,
            )
            cres = trans_cache.get(tk)
            if cres is None:
                cres = optimize_transition_buy_order(
                    model=model, prev_build=prev_it, next_build=cand_items,
                    checkpoints=checkpoints, cp_idx=cp_idx, archetype=archetype,
                    prev_loss=p_loss, prev_div=p_div, next_div=cand_cdiv,
                    ability_steps=ability_steps, curve_cache=curve_eval_cache,
                    beam_per_layer=beam_per_layer,
                )
                trans_cache[tk] = cres
            tot_cost = sum(x.cost for x in cand_items)
            unspent_div = min(cand_cdiv, max(0, (cp.budget + cand_cdiv) - (tot_cost + cand_closs)))
            div_carry = 1.0 + 0.55 * (unspent_div / max(cp.budget, 1))
            raw_expansions.append((
                prev_rels,
                base_path + [(cp, cand_items, cand_m, cand_closs, cand_cdiv, cand_cstage)],
                div_carry,
                cres["grid_scores"],
            ))

        for b_idx, (_, path, prev_rels) in enumerate(beams):
            prev_items = path[-1][1] if path else None
            prev_loss = path[-1][3] if path else 0
            prev_div = path[-1][4] if path else 0
            prev_cstage = path[-1][5] if path else 0
            cands = optimize_checkpoint(
                model=model, pool=pool, cp=cp, archetype=archetype,
                prev_build=prev_items, prior_cum_loss=prev_loss, prev_cultist_stage=prev_cstage,
                restarts=early_restarts if cp_idx == 0 else restarts,
                steps=early_steps if cp_idx == 0 else steps,
                rng_seed=500 + cp_idx * 43 + b_idx * 17,
                eval_cache=cp_eval_cache,
                polish_seeds=early_polish_seeds if cp_idx == 0 else 1,
                ability_levels=ab_lv, enable_2x2=False,
            )
            take_w = 4 if use_lookahead else 3
            chosen_keys: set[frozenset[int]] = set()
            for items, m, cum_loss, cdiv, cstage, _ in cands[:take_w]:
                k_it = frozenset(x.id for x in items)
                if k_it not in chosen_keys:
                    chosen_keys.add(k_it)
                    _append_exp(prev_rels, path, prev_items, prev_loss, prev_div, items, m, cum_loss, cdiv, cstage)
            if use_lookahead:
                for items, m, cum_loss, cdiv, cstage, _ in cands[take_w:]:
                    if cum_loss == prev_loss:
                        k_it = frozenset(x.id for x in items)
                        if k_it not in chosen_keys:
                            chosen_keys.add(k_it)
                            _append_exp(prev_rels, path, prev_items, prev_loss, prev_div, items, m, cum_loss, cdiv, cstage)

            if use_lookahead and cp_idx == 0 and len(early_prefix_pool) >= 6:
                p_cands = optimize_checkpoint(
                    model=model, pool=early_prefix_pool, cp=cp, archetype=archetype,
                    prev_build=None, prior_cum_loss=0, prev_cultist_stage=0,
                    restarts=20, steps=120, rng_seed=7100 + b_idx * 17,
                    eval_cache=cp_eval_cache, polish_seeds=2,
                    ability_levels=ab_lv, enable_2x2=False,
                )
                for items, m, cum_loss, cdiv, cstage, _ in p_cands[:4]:
                    k_it = frozenset(x.id for x in items)
                    if k_it not in chosen_keys:
                        chosen_keys.add(k_it)
                        _append_exp(prev_rels, path, prev_items, prev_loss, prev_div, items, m, cum_loss, cdiv, cstage)

        max_at_s = {s: max((gs.get(s, 1e-6) for _, _, _, gs in raw_expansions), default=1.0) for s in grid}
        next_beams: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[float]]] = []
        for prev_rels, new_path, div_carry, gs in raw_expansions:
            rel_curve = (sum(gs.get(s, 0.0) / max(max_at_s[s], 1e-6) for s in grid) / len(grid)) * div_carry
            new_rels = prev_rels + [rel_curve]
            next_beams.append((_compounded_traj_score(new_rels), new_path, new_rels))
        next_beams.sort(key=lambda x: x[0], reverse=True)

        keep_w = (max(beam_width, 6) if use_lookahead else beam_width) if cp_idx == 0 else beam_width
        pruned: list[tuple[float, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[float]]] = []
        if use_lookahead and cp_idx == 0:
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
        elif use_lookahead and cp_idx in (1, 2):
            for cand in next_beams:
                c_ids = {x.id for x in cand[1][-1][1]}
                if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                    pruned.append(cand)
                if len(pruned) >= keep_w - 2:
                    break
            if next_beams:
                min_loss = min(c[1][-1][3] for c in next_beams)
                for cand in next_beams:
                    if len(pruned) >= keep_w:
                        break
                    if cand[1][-1][3] > min_loss + 400:
                        continue
                    c_ids = {x.id for x in cand[1][-1][1]}
                    if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                        pruned.append(cand)
                        break
                for cand in sorted(next_beams, key=lambda c: c[1][-1][2].objective_score, reverse=True):
                    if len(pruned) >= keep_w:
                        break
                    c_ids = {x.id for x in cand[1][-1][1]}
                    if all(len(c_ids ^ {x.id for x in kept[1][-1][1]}) >= 2 for kept in pruned):
                        pruned.append(cand)
                        break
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
    for _, p, _ in beams[1:]:
        if len(best_end ^ {x.id for x in p[-2][1]}) >= 3:
            alt_path = p
            break
    if alt_path is None and len(beams) > 1:
        alt_path = beams[1][1]
    return best_path, alt_path


def solve_slim_stage1_trajectory(
    model: Any,
    shop_by_id: dict[int, ShopItem],
    shop_by_name: dict[str, ShopItem],
    pool: list[ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
) -> tuple[
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None,
    list[tuple[str, int, int, int]],
    dict[str, tuple[int, int, int, int]],
    dict[str, int],
]:
    """Phase 3A fast 2-pass Stage 1 seeder (~15s/worker) with continuous-time ab1/ab2 tie-break."""
    from timeline import DEFAULT_V9_CONFIG, plan_from_solver_path, score_plans_shared_baseline

    shared_cp_caches: dict[tuple[str, tuple[int, int, int, int] | None], dict[tuple[frozenset[int], int], tuple[BuildMetrics, int]]] = {}
    # Pass 1: ultra-lean warm-up (~2.5s) -> clean ability order ab1/lv1
    p1_best, _ = slim_beam_search_trajectory(
        model, pool, checkpoints, archetype,
        beam_width=2, restarts=6, steps=60, early_restarts=10, early_steps=80, early_polish_seeds=1,
        use_lookahead=False, beam_per_layer=8,
        ability_levels_by_cp=None, ability_steps=None, shared_cp_caches=shared_cp_caches,
    )
    ab1, lv1, ap1 = optimize_ability_order(model, p1_best, archetype, checkpoints=checkpoints)

    # Pass 2: ability-conditioned guided slim beam (~10s) -> s1_best, s1_alt, ab2
    best_path, alt_path = slim_beam_search_trajectory(
        model, pool, checkpoints, archetype,
        beam_width=4, restarts=14, steps=100, early_restarts=28, early_steps=130, early_polish_seeds=3,
        use_lookahead=True, beam_per_layer=10,
        ability_levels_by_cp=lv1, ability_steps=ab1, shared_cp_caches=shared_cp_caches,
    )
    ab2, lv2, ap2 = optimize_ability_order(model, best_path, archetype, checkpoints=checkpoints, ability_steps_hint=ab1)

    ab_steps, levels_by_cp, ap_by_cp = ab2, lv2, ap2
    if ab2 != ab1:
        c1_tmp = evaluate_path_continuous_curves(model, best_path, checkpoints, archetype, ability_steps=ab2)
        vis_b_tmp = plan_from_solver_path(c1_tmp, shop_by_name, shop_by_id)
        ab_sh = score_plans_shared_baseline(
            model, shop_by_id, checkpoints, archetype,
            [("ab1", vis_b_tmp, ab1), ("ab2", vis_b_tmp, ab2)],
            config=DEFAULT_V9_CONFIG,
        )
        if ab_sh["ab1"]["J_42m"] > ab_sh["ab2"]["J_42m"] + 1e-6:
            ab_steps, levels_by_cp, ap_by_cp = ab1, lv1, ap1
    return best_path, alt_path, ab_steps, levels_by_cp, ap_by_cp


def run_stage2_timeline(
    eff_model: Any,
    shop_by_id: dict[int, ShopItem],
    shop_by_name: dict[str, ShopItem],
    pool: list[ShopItem],
    checkpoints: list[Checkpoint],
    arch: str,
    s1_best: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    s1_alt: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None,
    ab_steps: list[tuple[str, int, int, int]],
    levels_by_cp: dict[str, tuple[int, int, int, int]],
    max_rounds: int = 5,
) -> tuple[
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    list[Any],
    Any,
    list[tuple[str, int, int, int]],
    dict[str, tuple[int, int, int, int]],
    dict[str, int],
    float,
    int,
    int,
]:
    """Stage 2: Continuous-time (1..42m) multi-basin optimizer with coupled Unlock+AP DAG & guarded re-polish."""
    from items_v4 import boons_and_ap_at_souls
    from timeline import (
        ContinuousTimelineEvaluator,
        DEFAULT_V9_CONFIG,
        build_cultist_seed,
        build_lane_anchor_plan,
        optimize_ability_order_continuous,
        optimize_action_plan,
        plan_from_solver_path,
        project_timeline_to_checkpoints,
        score_plans_shared_baseline,
    )
    t_s2 = time.perf_counter()
    c1 = evaluate_path_continuous_curves(eff_model, s1_best, checkpoints, arch, ability_steps=ab_steps)
    vis_b = plan_from_solver_path(c1, shop_by_name, shop_by_id)
    seed_plans: list[tuple[str, list[Any]]] = [("stage1_best", vis_b)]
    lane_anchor = build_lane_anchor_plan(
        eff_model, pool, checkpoints, arch, ability_steps=ab_steps,
        all_comp_fn=all_component_classes, interp_cp_fn=interpolate_checkpoint, ab_at_souls_fn=ability_levels_at_souls,
    )
    cal_plans: list[list[Any]] = [vis_b, lane_anchor]
    if s1_alt is not None:
        c2 = evaluate_path_continuous_curves(eff_model, s1_alt, checkpoints, arch, ability_steps=ab_steps)
        alt_vis = plan_from_solver_path(c2, shop_by_name, shop_by_id)
        if alt_vis and alt_vis != vis_b:
            seed_plans.append(("stage1_alt", alt_vis))
            cal_plans.append(alt_vis)
    vis_cult = build_cultist_seed(shop_by_name)
    seed_plans.append(("cultist_basin", vis_cult))
    cal_plans.append(vis_cult)
    if lane_anchor and all(lane_anchor != pl for _, pl in seed_plans):
        seed_plans.append(("lane_anchor", lane_anchor))

    evl = ContinuousTimelineEvaluator(
        eff_model, shop_by_id, checkpoints, arch, ability_steps=ab_steps, config=DEFAULT_V9_CONFIG,
        soul_bucket_g=200,
        all_comp_fn=all_component_classes, interp_cp_fn=interpolate_checkpoint, ab_at_souls_fn=ability_levels_at_souls,
    )
    evl.calibrate_baseline(cal_plans)

    # Round-0 multi-basin screen on every distinct seed (stage1_best, stage1_alt, cultist_basin, lane_anchor)
    r0_results: list[tuple[str, list[Any]]] = []
    seen_r0: set[tuple[Any, ...]] = set()
    for sn, pl in seed_plans:
        v_r0, _, _ = optimize_action_plan(
            evl, [(sn, pl)], pool,
            component_chain_fn=component_chain, all_comp_fn=all_component_classes,
            max_rounds=1, m3_inner_top_k=32, m4_top_k_r0=10, m4_top_k_later=5,
        )
        tk = tuple(v_r0)
        if tk not in seen_r0:
            seen_r0.add(tk)
            r0_results.append((sn, v_r0))

    # Tighten baseline_power monotonically with post-R0 plans to eliminate weak-seed baseline dips
    base_cal = cal_plans + [pl for _, pl in r0_results]
    evl.calibrate_baseline(base_cal)

    # Unthrottled finalist selection (Phase 3F): polish all distinct R0 finalists in score order
    r0_scored = sorted(
        [(evl.evaluate_plan(pl).total_score, sn, pl) for sn, pl in r0_results],
        key=lambda x: x[0], reverse=True,
    )
    selected_r0: list[tuple[str, list[Any]]] = [(sn, pl) for _, sn, pl in r0_scored]

    # Coupled coordinate ascent: R0 -> continuous Unlock+AP -> R1-R2 (warm cache) -> Unlock+AP fixed-point check
    rem_rounds = max(1, max_rounds - 1)
    finalists: list[tuple[str, list[Any], list[tuple[str, int, int, int]], bool]] = []
    extra_eval_calls = 0
    extra_cache_hits = 0
    for sn, pl in selected_r0:
        ab_r0, ab0_ev, ab0_hits = optimize_ability_order_continuous(
            eff_model, shop_by_id, checkpoints, arch, pl, ab_steps,
            config=DEFAULT_V9_CONFIG, soul_bucket_g=200,
            all_comp_fn=all_component_classes, interp_cp_fn=interpolate_checkpoint, ab_at_souls_fn=ability_levels_at_souls,
        )
        extra_eval_calls += ab0_ev
        extra_cache_hits += ab0_hits

        evl.set_ability_steps(ab_r0)
        evl.calibrate_baseline(base_cal)
        vf, _, _ = optimize_action_plan(
            evl, [(sn, pl)], pool,
            component_chain_fn=component_chain, all_comp_fn=all_component_classes,
            max_rounds=rem_rounds, m3_inner_top_k=32, m4_top_k_r0=6, m4_top_k_later=5,
        )
        ab_f, ab_ev, ab_hits = optimize_ability_order_continuous(
            eff_model, shop_by_id, checkpoints, arch, vf, ab_r0,
            extra_ab_seeds=[ab_steps], config=DEFAULT_V9_CONFIG, soul_bucket_g=200,
            all_comp_fn=all_component_classes, interp_cp_fn=interpolate_checkpoint, ab_at_souls_fn=ability_levels_at_souls,
        )
        extra_eval_calls += ab_ev
        extra_cache_hits += ab_hits
        finalists.append((sn, vf, ab_f, ab_f == ab_r0))

    if len(finalists) > 1:
        # Pairwise 1-vs-1 exact 0g adjudication (eliminates multi-plan shared-baseline spoiler flips)
        n_fin = len(finalists)
        pw_wins = [0] * n_fin
        pw_margin = [0.0] * n_fin
        for i in range(n_fin):
            _, vf_i, ab_i, _ = finalists[i]
            for j in range(i + 1, n_fin):
                _, vf_j, ab_j, _ = finalists[j]
                if vf_i == vf_j and ab_i == ab_j:
                    continue
                pw = score_plans_shared_baseline(
                    eff_model, shop_by_id, checkpoints, arch,
                    [("a", vf_i, ab_i), ("b", vf_j, ab_j)],
                    config=DEFAULT_V9_CONFIG, soul_bucket_g=0,
                )
                ja = pw["a"]["J_42m"]
                jb = pw["b"]["J_42m"]
                if ja > jb + 1e-6:
                    pw_wins[i] += 1
                elif jb > ja + 1e-6:
                    pw_wins[j] += 1
                m_ij = (ja / max(jb, 1e-9)) - 1.0
                pw_margin[i] += m_ij
                pw_margin[j] -= m_ij
        best_idx = max(range(n_fin), key=lambda idx: (pw_wins[idx], pw_margin[idx]))
        _, opt_vis, opt_ab, ab_fixed = finalists[best_idx]
    else:
        _, opt_vis, opt_ab, ab_fixed = finalists[0]

    # Guarded warm-cache 1-round item re-polish only if ability order shifted again after R2
    if not ab_fixed:
        evl.set_ability_steps(opt_ab)
        evl.calibrate_baseline(base_cal + [opt_vis])
        vis_rp, _, _ = optimize_action_plan(
            evl, [("coupled_repolish", opt_vis)], pool,
            component_chain_fn=component_chain, all_comp_fn=all_component_classes,
            max_rounds=1, m3_inner_top_k=32, m4_top_k_r0=6, m4_top_k_later=5,
        )
        if vis_rp != opt_vis:
            ab_rp, ab2_ev, ab2_hits = optimize_ability_order_continuous(
                eff_model, shop_by_id, checkpoints, arch, vis_rp, opt_ab,
                extra_ab_seeds=[ab_steps], config=DEFAULT_V9_CONFIG, soul_bucket_g=200,
                all_comp_fn=all_component_classes, interp_cp_fn=interpolate_checkpoint, ab_at_souls_fn=ability_levels_at_souls,
            )
            extra_eval_calls += ab2_ev
            extra_cache_hits += ab2_hits

            rp_sh = score_plans_shared_baseline(
                eff_model, shop_by_id, checkpoints, arch,
                [("pre_repol", opt_vis, opt_ab), ("post_repol", vis_rp, ab_rp)],
                config=DEFAULT_V9_CONFIG, soul_bucket_g=0,
            )
            if rp_sh["post_repol"]["J_42m"] > rp_sh["pre_repol"]["J_42m"] + 1e-6:
                opt_vis, opt_ab = vis_rp, ab_rp

    # Evaluate final coupled (opt_vis, opt_ab) cleanly on evl with synchronized ability_steps
    evl.set_ability_steps(opt_ab)
    evl.calibrate_baseline(base_cal + [opt_vis])
    opt_eval = evl.evaluate_plan(opt_vis)

    v9_path = project_timeline_to_checkpoints(evl, opt_eval, checkpoints, shop_by_name, levels_by_cp=None)
    opt_levels_by_cp: dict[str, tuple[int, int, int, int]] = {}
    opt_ap_by_cp: dict[str, int] = {}
    lc = getattr(eff_model, "level_curve", [])
    for cp_i, _, _, _, cdiv_i, _ in v9_path:
        souls_i = float(cp_i.budget + cdiv_i)
        _, ap_i = boons_and_ap_at_souls(lc, souls_i)
        opt_ap_by_cp[cp_i.name] = min(32, max(1, int(ap_i)))
        lv_i = ability_levels_at_souls(lc, opt_ab, souls_i)
        opt_levels_by_cp[cp_i.name] = lv_i if lv_i is not None else (0, 0, 0, 0)

    return (
        v9_path, opt_vis, opt_eval, opt_ab, opt_levels_by_cp, opt_ap_by_cp,
        time.perf_counter() - t_s2, evl.eval_calls + extra_eval_calls, evl.cache_hits + extra_cache_hits,
    )


def _solve_archetype_worker(args: tuple[str, str | None, bool, int, bool]) -> tuple[
    str,
    str | None,
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
    list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] | None,
    list[tuple[str, int, int, int]],
    dict[str, tuple[int, int, int, int]],
    dict[str, int],
    list[Any] | None,
    Any | None,
    dict[str, float | int],
    float,
]:
    """Windows spawn-safe top-level worker for parallel Two-Stage (Slim Stage 1 + Continuous Stage 2)."""
    arch, lobby_override, use_empirical_cal, beam_width, use_stage2 = args
    t0 = time.perf_counter()
    for _k in _PROF:
        _PROF[_k] = 0 if isinstance(_PROF[_k], int) else 0.0
    shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(72)
    checkpoints = load_calibrated_checkpoints(use_empirical_cal=use_empirical_cal, include_ultra=True)
    base_model = BillyCombatModel(hero_json, kit_items)
    eff_model: Any = _LobbyScopedModel(base_model, lobby_override) if lobby_override else base_model
    pool = build_candidate_pool(shop_by_id)
    if use_stage2:
        s1_best, s1_alt, ab_steps, levels_by_cp, ap_by_cp = solve_slim_stage1_trajectory(
            eff_model, shop_by_id, shop_by_name, pool, checkpoints, arch
        )
    else:
        s1_best, s1_alt, ab_steps, levels_by_cp, ap_by_cp = solve_joint_trajectory(
            eff_model, pool, checkpoints, arch, beam_width=beam_width
        )
    opt_vis = None
    opt_eval = None
    best_path = s1_best
    alt_path = s1_alt
    prof = dict(_PROF)
    prof["stage2_s"] = 0.0
    if use_stage2:
        v9_path, opt_vis, opt_eval, ab_steps, levels_by_cp, ap_by_cp, s2_dt, s2_evals, s2_hits = run_stage2_timeline(
            eff_model, shop_by_id, shop_by_name, pool, checkpoints, arch,
            s1_best, s1_alt, ab_steps, levels_by_cp, max_rounds=5,
        )
        best_path = v9_path
        alt_path = s1_best
        prof["stage2_s"] = s2_dt
        prof["evals"] = int(prof["evals"]) + s2_evals
        prof["cache_hits"] = int(prof["cache_hits"]) + s2_hits
    return (
        arch, lobby_override, best_path, alt_path, ab_steps, levels_by_cp, ap_by_cp,
        opt_vis, opt_eval, prof, time.perf_counter() - t0,
    )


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
    base_bank = max(0, (cp.budget + base_div) - (base_cost + base_loss))
    base_names = {x.name for x in base_build}
    base_m = model.evaluate_build(base_st, base_names, cp, archetype, total_souls=cp.budget + base_div, ability_levels=ability_levels)
    # Unified cash-bank carry (0.55x unspent-bank carry matching solver's div_carry) so T1-T3 swaps
    # preserve base_bank exactly while T4 swaps can spend an intentional >=1,600g T4 bank at fair opportunity cost.
    base_tempo_mult = compute_save_float_factor(prev_build, base_build, cp) * (1.0 + 0.55 * (base_bank / max(cp.budget, 1)))
    base_eff = base_m.objective_score * base_tempo_mult
    base_bp = {
        "W": _bp_tier(base_st["spend_weapon"]),
        "V": _bp_tier(base_st["spend_vitality"]),
        "S": _bp_tier(base_st["spend_spirit"]),
    }

    high_sustain_hps = cp.enemy_target_hps_p75 * HIGH_SUSTAIN_P75_MULT
    base_trig_scores = {
        "spirit_heavy": model.evaluate_build(base_st, base_names, cp, archetype, total_souls=cp.budget + base_div, lobby_override="spirit_skew", ability_levels=ability_levels).objective_score * base_tempo_mult,
        "gun_heavy":    model.evaluate_build(base_st, base_names, cp, archetype, total_souls=cp.budget + base_div, lobby_override="gun_skew", ability_levels=ability_levels).objective_score * base_tempo_mult,
        "high_sustain": model.evaluate_build(base_st, base_names, cp, archetype, total_souls=cp.budget + base_div, hps_override=high_sustain_hps, ability_levels=ability_levels).objective_score * base_tempo_mult,
    }

    # Dynamic candidate filler pool from the full shop (replaces stale 24-item hardcoded tuple)
    prev_ids_set = {x.id for x in (prev_build or [])}
    raw_fillers = [
        it for it in build_candidate_pool({x.id: x for x in shop_by_name.values()})
        if not (cp.budget <= 4800 and it.tier > 2)
        and not (cp.budget <= 14400 and it.tier > 3)
        and not (cp.budget >= 25600 and it.tier == 1 and it.id not in prev_ids_set)
        and not (cp.budget >= 51200 and it.tier <= 2 and it.id not in prev_ids_set)
    ]
    # Pre-rank fillers by marginal value per soul on base_build (plus always retain prev_build items for 0-loss fills)
    filler_scored: list[tuple[float, ShopItem]] = []
    for fl in raw_fillers:
        if fl.id in {x.id for x in base_build}:
            continue
        st_f, _, _ = aggregate_build_stats(base_build + [fl])
        m_f = model.evaluate_build(st_f, base_names | {fl.name}, cp, archetype, total_souls=cp.budget + base_div, ability_levels=ability_levels)
        gain_per_soul = (m_f.objective_score - base_m.objective_score) / max(fl.cost, 800)
        filler_scored.append((gain_per_soul, fl))
    filler_scored.sort(key=lambda kv: kv[0], reverse=True)
    top_filler_ids = {fl.id for _, fl in filler_scored[:32]} | prev_ids_set
    fillers = [fl for _, fl in filler_scored if fl.id in top_filler_ids]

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
        # T1-T3 swaps preserve base_bank (cannot steal banked cash for free); T4 swaps may spend an intentional >=1,600g T4 bank
        eff_bank_reserve = 0 if (u.tier == 4 and base_bank >= 1600) else base_bank
        comp_set = set(all_component_classes(u))
        cand_drop_sets: list[tuple[ShopItem, ...]] = [()]
        cand_drop_sets.extend((x,) for x in base_build)
        if u.cost >= 1600:
            cand_drop_sets.extend(itertools.combinations(base_build, 2))

        prev_by_cls = {x.class_name: x for x in (prev_build or [])}
        for drops in cand_drop_sets:
            n_drops = len(drops)
            dropped_prev_comp_ids: set[int] = set()
            for d in drops:
                for anc_cls in all_component_classes(d):
                    anc_it = prev_by_cls.get(anc_cls)
                    if anc_it is not None:
                        dropped_prev_comp_ids.add(anc_it.id)

            # Prevent filler-smuggling / core overhauls masquerading as cheap utility swaps:
            # - 2-item drops are valid only when BOTH items are cheaper than `u` (genuine 2-for-1 funding),
            #   OR when un-upgrading a prev_build component of an equal-or-cheaper dropped item (zero-sell-loss retention).
            if n_drops == 2:
                both_cheaper = all(d.cost < u.cost for d in drops)
                can_unupgrade = bool(dropped_prev_comp_ids) and max(d.cost for d in drops) <= u.cost
                if not both_cheaper and not can_unupgrade:
                    continue

            drop_ids = {d.id for d in drops}
            base_trial = [x for x in base_build if x.id not in drop_ids and x.class_name not in comp_set] + [u]
            if len(base_trial) > cp.max_slots:
                continue

            trial_variants: list[tuple[list[ShopItem], ShopItem | None]] = []
            if n_drops < 2 or all(d.cost < u.cost for d in drops):
                trial_variants.append((base_trial, None))

            if len(base_trial) < cp.max_slots and n_drops >= 1:
                bt_ids = {x.id for x in base_trial}
                bt_cls = {x.class_name for x in base_trial}
                bt_comps: set[str] = set()
                for x in base_trial:
                    bt_comps.update(all_component_classes(x))
                bt_cost = sum(x.cost for x in base_trial)
                max_rem = (cp.budget + 1200 - eff_bank_reserve) - bt_cost
                single_change_cap = (drops[0].cost - u.cost) if (n_drops == 1 and drops[0].cost > u.cost) else 0
                for fl in fillers:
                    # Only allow (a) retaining a prev_build ancestor component of a dropped upgrade, OR
                    # (b) a strictly cheaper change filler (< u.cost) when downgrading a single higher-tier item.
                    is_prev_comp = fl.id in dropped_prev_comp_ids
                    is_small_change = n_drops == 1 and single_change_cap > 0 and fl.cost < u.cost and fl.cost <= single_change_cap
                    if not (is_prev_comp or is_small_change):
                        continue
                    # Never re-add a dropped item or add a redundant component/upgrade of base_trial
                    if (
                        fl.cost <= max_rem
                        and fl.id not in drop_ids
                        and fl.id not in bt_ids
                        and fl.class_name not in bt_cls
                        and fl.class_name not in bt_comps
                        and all_component_classes(fl).isdisjoint(bt_cls)
                    ):
                        trial_variants.append((base_trial + [fl], fl))

            for trial, added_fill in trial_variants:
                if len(trial) > cp.max_slots or sum(1 for x in trial if x.is_active) > 4 or has_redundant_component(trial):
                    continue
                owns_cult = any(x.name == "Cultist Sacrifice" for x in trial)
                t_div, _ = cultist_budget_dividend(cp.name, owns_cult, prev_cultist_stage)
                trial_loss = prior_cum_loss + compute_sell_loss(prev_build, trial)
                trial_st, trial_cost, _ = aggregate_build_stats(trial)
                if trial_cost + trial_loss > (cp.budget + t_div) - eff_bank_reserve:
                    continue

                trial_names = {x.name for x in trial}
                t_raw_bank = max(0, (cp.budget + t_div) - (trial_cost + trial_loss))
                t_credited_bank = min(t_raw_bank, max(base_bank, t_div))
                t_tempo_mult = compute_save_float_factor(prev_build, trial, cp) * (1.0 + 0.55 * (t_credited_bank / max(cp.budget, 1)))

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


INGAME_BUILDS_PATH = DOSSIER_PATH.parent / "billy_ingame_builds.md"
KNOWN_TRAP_ITEMS: set[str] = {"Warp Stone", "Metal Skin", "Return Fire", "Counterspell", "Fleetfoot", "Heroic Aura"}


class _HighSustainScopedModel:
    """Wrapper applying Section 5's high-sustain enemy HPS stress test on ContinuousTimelineEvaluator."""

    def __init__(self, inner: Any, cal_path: Path | str | None = None) -> None:
        self.inner = inner
        self.cal_path = cal_path
        self.level_curve = getattr(inner, "level_curve", [])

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
        need_details: bool = True,
    ) -> BuildMetrics:
        hs_mult = load_high_sustain_mult(self.cal_path, cp.name) if self.cal_path is not None else HIGH_SUSTAIN_P75_MULT
        eff_hps = cp.enemy_target_hps_p75 * hs_mult
        return self.inner.evaluate_build(
            stats,
            item_names,
            cp,
            archetype,
            total_souls=total_souls,
            lobby_override=lobby_override,
            hps_override=eff_hps,
            ability_levels=ability_levels,
            need_details=need_details,
        )


def analyze_continuous_flex_swaps(
    base_model: BillyCombatModel,
    native_model: Any,
    shop_by_name: dict[str, ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    tag: str,
    base_visits: list[Any],
    ab_steps: list[tuple[str, int, int, int]],
    flex_requests: list[tuple[int, str]],
) -> dict[tuple[int, str], dict[str, Any]]:
    """Price Build Editor Optional Flex swaps directly on the 1..42m continuous timeline (0g exact).

    Eliminates static-checkpoint phantom fillers, catches zero-slot upgrade 12-slot overflows,
    enforces hard <= 4 active-slot legality at every minute, and measures unbiased post-swap delta.
    """
    from dataclasses import replace as dc_replace
    from timeline import ContinuousTimelineEvaluator, DEFAULT_V9_CONFIG, ShopVisit

    shop_by_id = {it.id: it for it in shop_by_name.values()}
    trig_catalog = {nm: tk for nm, tk, _ in BINARY_UTILITY_CATALOG}

    anc_ids = {
        iid: {oid for oid, oit in shop_by_id.items() if oit.class_name in all_component_classes(it)}
        for iid, it in shop_by_id.items()
    }
    desc_ids = {
        iid: {oid for oid, oit in shop_by_id.items() if it.class_name in all_component_classes(oit)}
        for iid, it in shop_by_id.items()
    }

    def _make_anchored_evl(ev_model: Any) -> tuple[ContinuousTimelineEvaluator, Any]:
        cfg_cal = dc_replace(DEFAULT_V9_CONFIG, beta_tempo=0.0)
        evl = ContinuousTimelineEvaluator(
            ev_model,
            shop_by_id,
            checkpoints,
            archetype,
            ability_steps=ab_steps,
            config=cfg_cal,
            all_comp_fn=all_component_classes,
            interp_cp_fn=interpolate_checkpoint,
            ab_at_souls_fn=ability_levels_at_souls,
            soul_bucket_g=0,
        )
        cal_res = evl.evaluate_plan(base_visits)
        evl.baseline_power = [max(1e-6, sc) for sc in cal_res.minute_scores]
        evl.cfg.beta_tempo = DEFAULT_V9_CONFIG.beta_tempo
        evl._plan_score_cache.clear()
        base_res = evl.evaluate_plan(base_visits)
        return evl, base_res

    evl_nat, ev_base_nat = _make_anchored_evl(native_model)
    n_exec_base = len(ev_base_nat.visit_log)
    if n_exec_base < len(base_visits):
        base_visits = list(base_visits[:n_exec_base])
        evl_nat, ev_base_nat = _make_anchored_evl(native_model)
    base_loss = int(ev_base_nat.total_sell_loss)

    trig_evls: dict[str, tuple[ContinuousTimelineEvaluator, Any]] = {}

    def _get_trig_evl(trig_key: str) -> tuple[ContinuousTimelineEvaluator, Any]:
        if trig_key not in trig_evls:
            if trig_key == "spirit_heavy":
                m_tr: Any = native_model if tag == "spirit_skew" else _LobbyScopedModel(base_model, "spirit_skew")
            elif trig_key == "gun_heavy":
                m_tr = native_model if tag == "gun_skew" else _LobbyScopedModel(base_model, "gun_skew")
            else:
                m_tr = _HighSustainScopedModel(native_model)
            trig_evls[trig_key] = _make_anchored_evl(m_tr)
        return trig_evls[trig_key]

    core_meta: list[dict[str, Any]] = []
    for vi, v in enumerate(ev_base_nat.visit_log):
        for b_nm in v["buys"]:
            b_it = shop_by_name[b_nm]
            b_upgs = [x for x in v["upgrades"] if shop_by_name[x].class_name in all_component_classes(b_it)]
            core_meta.append({
                "vi": vi,
                "name": b_nm,
                "id": b_it.id,
                "cost": b_it.cost,
                "tier": b_it.tier,
                "min": int(v["min"]),
                "nw": int(v["nw"]),
                "slots": int(v["slots"]),
                "upgs": b_upgs,
            })

    last_slot_add: dict[str, Any] | None = None
    prev_sl = 0
    for cm in core_meta:
        if cm["slots"] > prev_sl:
            last_slot_add = cm
        prev_sl = cm["slots"]
    buy_min_by_nm = {cm["name"]: cm["min"] for cm in core_meta}

    def _build_mutated(u_id: int, target_ids: tuple[int, ...], sell_on_swap: tuple[int, ...] = (), drop_ids: tuple[int, ...] = ()) -> list[Any]:
        u_anc = anc_ids[u_id]
        t_set = set(target_ids)
        t_descs: set[int] = set()
        for tid in t_set:
            t_descs |= desc_ids[tid]
        d_set = set(drop_ids)
        for did in list(d_set):
            d_set |= desc_ids[did]
        placed = False
        out_v: list[Any] = []
        for v in base_visits:
            sells = [s for s in v.sell_ids if s not in t_set and s not in d_set and s not in u_anc]
            buys: list[int] = []
            extra_sells: list[int] = []
            for b in v.buy_ids:
                if b in t_set:
                    if not placed:
                        buys.append(u_id)
                        extra_sells.extend(sell_on_swap)
                        placed = True
                elif b in d_set or b in t_descs:
                    continue
                elif placed and (b == u_id or b in u_anc or bool(anc_ids[b] & u_anc)):
                    continue
                else:
                    buys.append(b)
            if buys:
                out_v.append(ShopVisit(buy_ids=tuple(buys), sell_ids=tuple(sells + extra_sells)))
        return out_v

    def _inspect(ev_s: Any, u_name: str) -> tuple[bool, int | None, int, int, list[str]]:
        owned: set[str] = set()
        sold_ever: set[str] = set()
        sell_loss = n_rebuys = max_act = max_sl = 0
        u_min: int | None = None
        u_upg: list[str] = []
        u_comps_cls = all_component_classes(shop_by_name[u_name])
        for v in ev_s.visit_log:
            for s in v["sells"]:
                owned.discard(s)
                sold_ever.add(s)
                sell_loss += shop_by_name[s].cost // 2
            for u in v["upgrades"]:
                owned.discard(u)
            for b in v["buys"]:
                if b in sold_ever:
                    n_rebuys += 1
                owned.add(b)
                if b == u_name:
                    u_min = int(v["min"])
                    u_upg = [x for x in v["upgrades"] if shop_by_name[x].class_name in u_comps_cls]
            max_act = max(max_act, sum(1 for nm in owned if shop_by_name[nm].is_active))
            max_sl = max(max_sl, len(owned))
        ok = (u_min is not None) and (n_rebuys == 0) and (max_act <= 4) and (max_sl <= 12)
        return ok, u_min, max_act, sell_loss, u_upg

    def _post_delta_pct(ev_b: Any, ev_s: Any, m0: int) -> float:
        i0 = max(0, m0 - 1)
        b_sum = sum(ev_b.minute_eff_terms[i0:])
        s_sum = sum(ev_s.minute_eff_terms[i0:])
        return ((s_sum - b_sum) / max(b_sum, 1e-9)) * 100.0

    results: dict[tuple[int, str], dict[str, Any]] = {}
    for phase_idx, u_name in flex_requests:
        u_it = shop_by_name.get(u_name)
        if u_it is None:
            continue
        u_id = u_it.id
        u_anc = anc_ids[u_id]

        if phase_idx == 1:
            # Prefer Row 2 items (4.8k..14.4k); fallback slightly into early Row 3 only if none eligible
            eligible = [cm for cm in core_meta if 4800 < cm["nw"] <= 14400]
            if not eligible:
                eligible = [cm for cm in core_meta if 4800 < cm["nw"] <= 18500]
            arr_lo, arr_hi = 7, 21
        elif phase_idx == 2:
            # Prefer Row 3 items (14.4k..25.6k); for T4 Late Flex (e.g. Plated Armor), include up to 36k if needed
            eligible = [cm for cm in core_meta if 14400 < cm["nw"] <= 25600]
            if u_it.tier >= 4:
                eligible = [cm for cm in core_meta if 14400 < cm["nw"] <= 36000 and cm["cost"] >= 3200]
                arr_lo, arr_hi = 15, 34
            else:
                if not any(cm["cost"] >= 1600 for cm in eligible):
                    eligible = [cm for cm in core_meta if 13000 <= cm["nw"] <= 29500]
                arr_lo, arr_hi = 15, 29
        else:
            # Row 4 Endgame Flex: arrive by 39m so counters come online before match end
            eligible = [cm for cm in core_meta if cm["nw"] > 25600 and cm["min"] <= 39]
            if not eligible:
                eligible = [cm for cm in core_meta if cm["nw"] > 24000]
            arr_lo, arr_hi = 23, 39

        cands: list[tuple[str, list[Any], int]] = []
        for cm in eligible:
            t_nm, t_id = cm["name"], cm["id"]
            has_later_upg = any(
                shop_by_name[t_nm].class_name in all_component_classes(shop_by_name[o["name"]])
                for o in core_meta
                if o["vi"] > cm["vi"]
            )
            if has_later_upg or t_id in u_anc:
                continue
            if u_it.tier >= 4 and cm["cost"] < 3200:
                continue

            short_step = [
                up for up in cm["upgs"]
                if buy_min_by_nm.get(up, -99) >= cm["min"] - 3 and shop_by_name[up].id not in u_anc
            ]
            if short_step:
                drop_ids = tuple(shop_by_name[x].id for x in short_step)
                lbl = f"{t_nm} (skip {'+'.join(short_step)})"
                cands.append((lbl, _build_mutated(u_id, (t_id,), drop_ids=drop_ids), cm["min"]))
            else:
                cands.append((t_nm, _build_mutated(u_id, (t_id,)), cm["min"]))
                old_upgs = [up for up in cm["upgs"] if shop_by_name[up].id not in u_anc]
                if old_upgs and not ({x["id"] for x in core_meta if x["vi"] < cm["vi"]} & u_anc):
                    for up in old_upgs:
                        cands.append((
                            f"{t_nm} (SELL {up})",
                            _build_mutated(u_id, (t_id,), sell_on_swap=(shop_by_name[up].id,)),
                            cm["min"],
                        ))
                    if last_slot_add is not None and last_slot_add["vi"] > cm["vi"]:
                        sk_nm = last_slot_add["name"]
                        sk_descs = [
                            o["name"] for o in core_meta
                            if shop_by_name[sk_nm].class_name in all_component_classes(shop_by_name[o["name"]])
                        ]
                        sk_lbl = f"{sk_nm}/{sk_descs[-1]}" if sk_descs else sk_nm
                        cands.append((
                            f"{t_nm} (skip {sk_lbl})",
                            _build_mutated(u_id, (t_id,), drop_ids=(last_slot_add["id"],)),
                            cm["min"],
                        ))

        if u_it.cost >= 3200:
            elig_cheap = [
                cm for cm in eligible
                if cm["cost"] < u_it.cost and not cm["upgs"] and cm["id"] not in u_anc
                and not any(
                    shop_by_name[cm["name"]].class_name in all_component_classes(shop_by_name[o["name"]])
                    for o in core_meta if o["vi"] > cm["vi"]
                )
            ]
            for i_c in range(len(elig_cheap)):
                for j_c in range(i_c + 1, len(elig_cheap)):
                    c1, c2 = elig_cheap[i_c], elig_cheap[j_c]
                    if c1["cost"] + c2["cost"] <= u_it.cost and abs(c1["min"] - c2["min"]) <= 5:
                        lbl = f"{c1['name']} + {c2['name']}"
                        cands.append((lbl, _build_mutated(u_id, (c1["id"], c2["id"])), min(c1["min"], c2["min"])))

        seen_lbl: set[str] = set()
        uniq_cands: list[tuple[str, list[Any], int]] = []
        for lbl, mv, om in cands:
            if lbl not in seen_lbl:
                seen_lbl.add(lbl)
                uniq_cands.append((lbl, mv, om))

        trig_key = trig_catalog.get(u_name)
        trig_pfx = {"spirit_heavy": "Spi", "gun_heavy": "Gun", "high_sustain": "Sus"}.get(trig_key or "")
        evl_tr, ev_base_tr = _get_trig_evl(trig_key) if trig_key else (None, None)

        best_rec: dict[str, Any] | None = None
        for lbl, mut_visits, orig_min in uniq_cands:
            ev_s = evl_nat.evaluate_plan(mut_visits)
            ok, u_min, max_act, sloss, u_upg = _inspect(ev_s, u_name)
            if not ok or u_min is None or not (arr_lo <= u_min <= arr_hi):
                continue
            if len(ev_s.visit_log) < len(mut_visits):
                continue
            m0 = min(u_min, orig_min)
            nat_post = _post_delta_pct(ev_base_nat, ev_s, m0)
            trig_post: float | None = None
            if evl_tr is not None and ev_base_tr is not None:
                ev_tr_s = evl_tr.evaluate_plan(mut_visits)
                trig_post = _post_delta_pct(ev_base_tr, ev_tr_s, m0)

            notes: list[str] = []
            if u_upg:
                notes.append(f"UPG {'+'.join(u_upg)}")
            final_buys = {b for v in ev_s.visit_log for b in v["buys"]}
            extra_dropped = [cm["name"] for cm in core_meta if cm["name"] not in final_buys and cm["name"] not in lbl]
            if extra_dropped:
                notes.append(f"skip {'+'.join(extra_dropped)}")
            disp_lbl = f"{lbl} [{'; '.join(notes)}]" if notes else lbl

            rank_val = trig_post if trig_post is not None else nat_post
            cand_rec = {
                "drop": disp_lbl,
                "u_min": u_min,
                "max_act": max_act,
                "score_delta_pct": nat_post,
                "trig_delta_pct": trig_post,
                "trig_pfx": trig_pfx,
                "extra_loss": sloss - base_loss,
                "_rank": (rank_val, nat_post),
            }
            if best_rec is None or cand_rec["_rank"] > best_rec["_rank"]:
                best_rec = cand_rec

        if best_rec is not None:
            best_rec.pop("_rank", None)
            results[(phase_idx, u_name)] = best_rec

    return results



class _ConditionalStressModel:
    """Read-only wrapper around frozen BillyCombatModel for Optional/Flex tail discovery.

    Never alters core average-lobby scoring; models realistic Train tail stress regimes
    (heavy CC/debuff, high sustain, off-skew spirit/gun) for Phase 3K automated Flex discovery.
    """

    _CLEANSE_ITEMS: frozenset[str] = frozenset(
        {"Dispel Magic", "Divine Barrier", "Unstoppable", "Indomitable", "Debuff Reducer", "Ethereal Shift"}
    )

    def __init__(self, inner: Any, mode: str, base_model_ref: BillyCombatModel) -> None:
        self.inner = inner
        self.mode = mode
        self.base_model_ref = base_model_ref
        self.level_curve = getattr(inner, "level_curve", [])
        self.archetypes = getattr(inner, "archetypes", ["bashdown_tempo"])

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
        need_details: bool = True,
    ) -> BuildMetrics:
        m = self.mode
        if m == "spirit_skew":
            return self.base_model_ref.evaluate_build(
                stats, item_names, cp, archetype,
                total_souls=total_souls, lobby_override="spirit_skew",
                hps_override=hps_override, ability_levels=ability_levels, need_details=need_details,
            )
        if m == "gun_skew":
            return self.base_model_ref.evaluate_build(
                stats, item_names, cp, archetype,
                total_souls=total_souls, lobby_override="gun_skew",
                hps_override=hps_override, ability_levels=ability_levels, need_details=need_details,
            )
        if m == "high_sustain":
            eff_hps = cp.enemy_target_hps_p75 * HIGH_SUSTAIN_P75_MULT
            return self.inner.evaluate_build(
                stats, item_names, cp, archetype,
                total_souls=total_souls, lobby_override=lobby_override,
                hps_override=eff_hps, ability_levels=ability_levels, need_details=need_details,
            )
        if m == "heavy_cc_debuff":
            cp2 = dc_replace(
                cp,
                enemy_antiheal_mult=max(0.50, cp.enemy_antiheal_mult - 0.15),
                enemy_bullet_shred=min(0.35, cp.enemy_bullet_shred * 1.8 + 0.05),
                enemy_spirit_shred=min(0.35, cp.enemy_spirit_shred * 1.8 + 0.05),
            )
            st2 = stats
            if item_names & self._CLEANSE_ITEMS:
                st2 = dict(stats)
                st2["status_resist_sources"] = [min(0.90, x * 1.85) for x in stats["status_resist_sources"]]
                st2["indom_cc_cleanse"] = min(0.95, stats["indom_cc_cleanse"] * 1.85)
                if "Unstoppable" in item_names:
                    st2["control_proc_util"] = stats["control_proc_util"] * 1.85
                if "Ethereal Shift" in item_names:
                    st2["eshift_stall"] = stats["eshift_stall"] * 1.65
            return self.inner.evaluate_build(
                st2, item_names, cp2, archetype,
                total_souls=total_souls, lobby_override=lobby_override,
                hps_override=hps_override, ability_levels=ability_levels, need_details=need_details,
            )
        return self.inner.evaluate_build(
            stats, item_names, cp, archetype,
            total_souls=total_souls, lobby_override=lobby_override,
            hps_override=hps_override, ability_levels=ability_levels, need_details=need_details,
        )


def _train_two_plus_draft_pct(item_name: str, min_pot: float = 0.80) -> tuple[list[str], float]:
    """Return (top trigger hero names, Train probability of >=2 such enemies in a 6-hero draft)."""
    import counter_potency as cp_mod

    prof = cp_mod.get_flex_tail_profile(item_name, top_k=10)
    tbl = cp_mod.COUNTER_POTENCY_TABLE.get(item_name, {})
    qual = [hid for hid, pot in tbl.items() if pot >= min_pot]
    if not qual:
        qual = [hid for hid, _, _, _ in prof["trigger_heroes"][:6]]
    p_single = min(1.0, sum(cp_mod.TRAIN_ENEMY_PICK_RATES.get(hid, 0.0) for hid in qual) / 6.0)
    q = 1.0 - p_single
    p_two_plus = max(0.0, min(1.0, 1.0 - (q ** 6) - 6.0 * p_single * (q ** 5)))
    top_heroes = [h_nm for _, h_nm, pot, _ in prof["trigger_heroes"] if pot >= min_pot][:5]
    if not top_heroes:
        top_heroes = [h_nm for _, h_nm, _, _ in prof["trigger_heroes"][:5]]
    return top_heroes, p_two_plus * 100.0


def _classify_counter_family(it: ShopItem, stats: dict[str, Any], targeting_mode: str) -> str | None:
    """Derive functional counter family purely from parsed .vdata stats and counter_potency mode."""
    if stats["antiheal_sources"] or stats["aoe_antiheal_sources"] or stats["toxic_ah"] > 0.0:
        return "high_sustain"
    if stats["slowing_hex_move_sil"] > 0.0 or stats["anti_air_delayed_stun"] > 0.0 or stats["anti_air_grounding"] > 0.0:
        return "airborne_mobile"
    if stats["unstoppable_dur"] > 0.0:
        return "cc_unblockable"
    if targeting_mode == "def_any" and (stats["purge_active_heal"] > 0.0 or stats["status_resist_sources"]):
        return "cc_cleansable"
    return None


def discover_optional_flex_items(
    base_model: BillyCombatModel,
    native_model: Any,
    shop_by_name: dict[str, ShopItem],
    checkpoints: list[Checkpoint],
    archetype: str,
    tag: str,
    base_visits: list[Any],
    ab_steps: list[tuple[str, int, int, int]],
) -> dict[int, list[dict[str, Any]]]:
    """Automated 156-item Optional/Flex discovery with dominance pruning and auto-generated buy rules.

    Pass 1: Full-pool scan across realistic Train stress regimes keeping winners with positive net gain
            (stress_delta > 0 and conditional lift >= +1.5% over native) after real slot/soul/sell costs
            and strict <=4 active-slot legality on the 1..42m continuous timeline.
    Pass 2: Automated counter_potency.py threat-family coverage by budget tier for families diluted by
            frozen v10 average-lobby constants (automatically graduates to Pass 1 in v11).
    Returns mapping: bucket_idx (0=Lane, 1=Mid, 2=Late/Endgame) -> list of discovered Optional records.
    """
    import counter_potency as cp_mod
    from timeline import ContinuousTimelineEvaluator, DEFAULT_V9_CONFIG, ShopVisit

    shop_by_id = {it.id: it for it in shop_by_name.values()}
    full_pool = build_candidate_pool(shop_by_id)
    anc_ids = {
        iid: {oid for oid, oit in shop_by_id.items() if oit.class_name in all_component_classes(it)}
        for iid, it in shop_by_id.items()
    }
    desc_ids = {
        iid: {oid for oid, oit in shop_by_id.items() if it.class_name in all_component_classes(oit)}
        for iid, it in shop_by_id.items()
    }

    def _make_evl(ev_model: Any) -> tuple[ContinuousTimelineEvaluator, Any]:
        cfg_cal = dc_replace(DEFAULT_V9_CONFIG, beta_tempo=0.0)
        evl = ContinuousTimelineEvaluator(
            ev_model, shop_by_id, checkpoints, archetype,
            ability_steps=ab_steps, config=cfg_cal,
            all_comp_fn=all_component_classes, interp_cp_fn=interpolate_checkpoint,
            ab_at_souls_fn=ability_levels_at_souls, soul_bucket_g=0,
        )
        cal_res = evl.evaluate_plan(base_visits)
        evl.baseline_power = [max(1e-6, sc) for sc in cal_res.minute_scores]
        evl.cfg.beta_tempo = DEFAULT_V9_CONFIG.beta_tempo
        evl._plan_score_cache.clear()
        return evl, evl.evaluate_plan(base_visits)

    evl_nat, ev_base_nat = _make_evl(native_model)
    n_exec = len(ev_base_nat.visit_log)
    if n_exec < len(base_visits):
        base_visits = list(base_visits[:n_exec])
        evl_nat, ev_base_nat = _make_evl(native_model)
    base_loss = int(ev_base_nat.total_sell_loss)

    core_meta: list[dict[str, Any]] = []
    for vi, v in enumerate(ev_base_nat.visit_log):
        for b_nm in v["buys"]:
            b_it = shop_by_name[b_nm]
            b_upgs = [x for x in v["upgrades"] if shop_by_name[x].class_name in all_component_classes(b_it)]
            core_meta.append({
                "vi": vi, "name": b_nm, "id": b_it.id, "cost": b_it.cost, "tier": b_it.tier,
                "min": int(v["min"]), "nw": int(v["nw"]), "slots": int(v["slots"]), "upgs": b_upgs,
            })
    core_names = {cm["name"] for cm in core_meta}
    core_ids = {cm["id"] for cm in core_meta}
    core_anc_ids: set[int] = set()
    for cid in core_ids:
        core_anc_ids |= anc_ids[cid]

    # Exclude items already in core, components of core items, and empirically verified traps
    non_core = [
        it for it in full_pool
        if it.name not in core_names and it.id not in core_anc_ids and it.name not in KNOWN_TRAP_ITEMS
    ]

    last_slot_add = None
    prev_sl = 0
    for cm in core_meta:
        if cm["slots"] > prev_sl:
            last_slot_add = cm
        prev_sl = cm["slots"]
    buy_min_by_nm = {cm["name"]: cm["min"] for cm in core_meta}

    def _owned_at(bud: int) -> list[ShopItem]:
        ow: list[ShopItem] = []
        for v in ev_base_nat.visit_log:
            if int(v["nw"]) > bud:
                break
            for s in v["sells"]:
                ow = [x for x in ow if x.name != s]
            for u in v["upgrades"]:
                ow = [x for x in ow if x.name != u]
            for b in v["buys"]:
                ow.append(shop_by_name[b])
        return ow

    def _build_mutated(
        u_id: int, target_ids: tuple[int, ...],
        sell_on_swap: tuple[int, ...] = (), drop_ids: tuple[int, ...] = (),
    ) -> list[Any]:
        u_anc = anc_ids[u_id]
        t_set = set(target_ids)
        t_descs: set[int] = set()
        for tid in t_set:
            t_descs |= desc_ids[tid]
        d_set = set(drop_ids)
        for did in list(d_set):
            d_set |= desc_ids[did]
        placed = False
        out_v: list[Any] = []
        for v in base_visits:
            sells = [s for s in v.sell_ids if s not in t_set and s not in d_set and s not in u_anc]
            buys: list[int] = []
            extra_sells: list[int] = []
            for b in v.buy_ids:
                if b in t_set:
                    if not placed:
                        buys.append(u_id)
                        extra_sells.extend(sell_on_swap)
                        placed = True
                elif b in d_set or b in t_descs:
                    continue
                elif placed and (b == u_id or b in u_anc or bool(anc_ids[b] & u_anc)):
                    continue
                else:
                    buys.append(b)
            if buys:
                out_v.append(ShopVisit(buy_ids=tuple(buys), sell_ids=tuple(sells + extra_sells)))
        return out_v

    def _inspect(ev_s: Any, u_name: str) -> tuple[bool, int | None, int, int, list[str]]:
        owned: set[str] = set()
        sold_ever: set[str] = set()
        sell_loss = n_rebuys = max_act = max_sl = 0
        u_min: int | None = None
        u_upg: list[str] = []
        u_comps_cls = all_component_classes(shop_by_name[u_name])
        for v in ev_s.visit_log:
            for s in v["sells"]:
                owned.discard(s)
                sold_ever.add(s)
                sell_loss += shop_by_name[s].cost // 2
            for u in v["upgrades"]:
                owned.discard(u)
            for b in v["buys"]:
                if b in sold_ever:
                    n_rebuys += 1
                owned.add(b)
                if b == u_name:
                    u_min = int(v["min"])
                    u_upg = [x for x in v["upgrades"] if shop_by_name[x].class_name in u_comps_cls]
            max_act = max(max_act, sum(1 for nm in owned if shop_by_name[nm].is_active))
            max_sl = max(max_sl, len(owned))
        ok = (u_min is not None) and (n_rebuys == 0) and (max_act <= 4) and (max_sl <= 12)
        return ok, u_min, max_act, sell_loss, u_upg

    def _post_delta(ev_b: Any, ev_s: Any, m0: int) -> float:
        i0 = max(0, m0 - 1)
        b_sum = sum(ev_b.minute_eff_terms[i0:])
        s_sum = sum(ev_s.minute_eff_terms[i0:])
        return ((s_sum - b_sum) / max(b_sum, 1e-9)) * 100.0

    def _legal_swaps_for(phase_idx: int, u_name: str) -> list[dict[str, Any]]:
        u_it = shop_by_name[u_name]
        u_id = u_it.id
        u_anc = anc_ids[u_id]
        if phase_idx == 1:
            eligible = [cm for cm in core_meta if 4800 < cm["nw"] <= 14400]
            if not eligible:
                eligible = [cm for cm in core_meta if 4800 < cm["nw"] <= 18500]
            arr_lo, arr_hi = 7, 21
        elif phase_idx == 2:
            eligible = [cm for cm in core_meta if 14400 < cm["nw"] <= 25600]
            if u_it.tier >= 4:
                eligible = [cm for cm in core_meta if 14400 < cm["nw"] <= 36000 and cm["cost"] >= 3200]
                arr_lo, arr_hi = 15, 34
            else:
                if not any(cm["cost"] >= 1600 for cm in eligible):
                    eligible = [cm for cm in core_meta if 13000 <= cm["nw"] <= 29500]
                arr_lo, arr_hi = 15, 29
        else:
            eligible = [cm for cm in core_meta if cm["nw"] > 25600 and cm["min"] <= 39]
            if not eligible:
                eligible = [cm for cm in core_meta if cm["nw"] > 24000]
            arr_lo, arr_hi = 23, 39

        cands: list[tuple[str, list[Any], int]] = []
        for cm in eligible:
            t_nm, t_id = cm["name"], cm["id"]
            has_later_upg = any(
                shop_by_name[t_nm].class_name in all_component_classes(shop_by_name[o["name"]])
                for o in core_meta if o["vi"] > cm["vi"]
            )
            if has_later_upg or t_id in u_anc:
                continue
            if u_it.tier >= 4 and cm["cost"] < 3200:
                continue
            short_step = [
                up for up in cm["upgs"]
                if buy_min_by_nm.get(up, -99) >= cm["min"] - 3 and shop_by_name[up].id not in u_anc
            ]
            if short_step:
                drop_ids = tuple(shop_by_name[x].id for x in short_step)
                cands.append((f"{t_nm} (skip {' and '.join(short_step)})", _build_mutated(u_id, (t_id,), drop_ids=drop_ids), cm["min"]))
            else:
                cands.append((t_nm, _build_mutated(u_id, (t_id,)), cm["min"]))
                old_upgs = [up for up in cm["upgs"] if shop_by_name[up].id not in u_anc]
                if old_upgs and not ({x["id"] for x in core_meta if x["vi"] < cm["vi"]} & u_anc):
                    for up in old_upgs:
                        cands.append((f"{t_nm} and sell {up}", _build_mutated(u_id, (t_id,), sell_on_swap=(shop_by_name[up].id,)), cm["min"]))
                    if last_slot_add is not None and last_slot_add["vi"] > cm["vi"]:
                        sk_nm = last_slot_add["name"]
                        cands.append((f"{t_nm} (skip {sk_nm})", _build_mutated(u_id, (t_id,), drop_ids=(last_slot_add["id"],)), cm["min"]))
        if u_it.cost >= 3200:
            elig_cheap = [
                cm for cm in eligible if cm["cost"] < u_it.cost and not cm["upgs"] and cm["id"] not in u_anc
                and not any(shop_by_name[cm["name"]].class_name in all_component_classes(shop_by_name[o["name"]]) for o in core_meta if o["vi"] > cm["vi"])
            ]
            for i_c in range(len(elig_cheap)):
                for j_c in range(i_c + 1, len(elig_cheap)):
                    c1, c2 = elig_cheap[i_c], elig_cheap[j_c]
                    if c1["cost"] + c2["cost"] <= u_it.cost and abs(c1["min"] - c2["min"]) <= 5:
                        cands.append((f"{c1['name']} and {c2['name']}", _build_mutated(u_id, (c1["id"], c2["id"])), min(c1["min"], c2["min"])))

        seen_lbl: set[str] = set()
        out_swaps: list[dict[str, Any]] = []
        for lbl, mv, om in cands:
            if lbl in seen_lbl:
                continue
            seen_lbl.add(lbl)
            ev_s = evl_nat.evaluate_plan(mv)
            ok, u_min, max_act, sloss, u_upg = _inspect(ev_s, u_name)
            if not ok or u_min is None or not (arr_lo <= u_min <= arr_hi) or len(ev_s.visit_log) < len(mv):
                continue
            m0 = min(u_min, om)
            nat_d = _post_delta(ev_base_nat, ev_s, m0)
            final_buys = {b for v in ev_s.visit_log for b in v["buys"]}
            extra_dropped = [cm["name"] for cm in core_meta if cm["name"] not in final_buys and cm["name"] not in lbl]
            details_bits: list[str] = []
            if u_upg:
                details_bits.append(f"upgrade {' + '.join(u_upg)}")
            if extra_dropped:
                details_bits.append(f"skip {' and '.join(extra_dropped)}")
            disp = f"{lbl} ({'; '.join(details_bits)})" if details_bits else lbl
            out_swaps.append({
                "drop": disp, "visits": mv, "m0": m0, "u_min": u_min,
                "max_act": max_act, "extra_loss": sloss - base_loss, "nat_delta": nat_d,
            })
        return out_swaps

    # --- Bucket 0: Early Lane Flex (0 -> 4.8k) ---
    lane_recs: list[dict[str, Any]] = []
    lane_owned = _owned_at(4800)
    cp_lane = checkpoints[0]
    ab_lane = ability_levels_at_souls(base_model.level_curve, ab_steps, 4800.0)
    lane_st, _, _ = aggregate_build_stats(lane_owned)
    lane_nms = {x.name for x in lane_owned}
    lane_base_nat = base_model.evaluate_build(lane_st, lane_nms, cp_lane, archetype, total_souls=4800.0, ability_levels=ab_lane, need_details=False).objective_score
    for lane_mode, lane_trigger in [
        ("gun_skew", "2 enemy gun or melee lane opponents"),
        ("spirit_skew", "2 enemy spirit-poke lane opponents"),
    ]:
        lane_base_st = base_model.evaluate_build(lane_st, lane_nms, cp_lane, archetype, total_souls=4800.0, lobby_override=lane_mode, ability_levels=ab_lane, need_details=False).objective_score
        best_lane: dict[str, Any] | None = None
        for it in non_core:
            if it.tier > 2 or it.cost > 1600:
                continue
            for dr in lane_owned:
                if dr.cost != it.cost:
                    continue
                if any(dr.class_name in all_component_classes(shop_by_name[o["name"]]) for o in core_meta if o["min"] > 7):
                    continue
                alt = [x for x in lane_owned if x.id != dr.id] + [it]
                if sum(1 for x in alt if x.is_active) > 4:
                    continue
                st_a, _, _ = aggregate_build_stats(alt)
                nms_a = {x.name for x in alt}
                sc_nat = base_model.evaluate_build(st_a, nms_a, cp_lane, archetype, total_souls=4800.0, ability_levels=ab_lane, need_details=False).objective_score
                sc_str = base_model.evaluate_build(st_a, nms_a, cp_lane, archetype, total_souls=4800.0, lobby_override=lane_mode, ability_levels=ab_lane, need_details=False).objective_score
                d_nat = (sc_nat / max(lane_base_nat, 1e-9) - 1.0) * 100.0
                d_str = (sc_str / max(lane_base_st, 1e-9) - 1.0) * 100.0
                lift = d_str - d_nat
                if d_str > 0.0 and lift >= 1.5:
                    rec = {
                        "item": it.name, "tier": it.tier, "cost": it.cost, "is_active": it.is_active,
                        "bucket": 0, "phase_label": "Lane", "u_min": buy_min_by_nm.get(dr.name, 7),
                        "drop": dr.name, "max_act": sum(1 for x in alt if x.is_active),
                        "extra_loss": 0, "nat_delta": d_nat, "stress_delta": d_str, "lift": lift,
                        "regime": f"lane_{lane_mode}", "track": "physics_positive",
                        "trigger_text": f"Against {lane_trigger}",
                    }
                    if best_lane is None or rec["stress_delta"] > best_lane["stress_delta"]:
                        best_lane = rec
        if best_lane is not None and not any(r["item"] == best_lane["item"] for r in lane_recs):
            lane_recs.append(best_lane)

    # Lane poke sustain note when neither Melee Lifesteal nor Lifestrike is purchased early
    early_sustain_core = any(
        cm["name"] in ("Melee Lifesteal", "Lifestrike") and cm["min"] <= 10 for cm in core_meta
    )
    if not early_sustain_core and "Melee Lifesteal" not in core_names and "Melee Lifesteal" in shop_by_name:
        ml_it = shop_by_name["Melee Lifesteal"]
        t1_lane = [x for x in lane_owned if x.tier == 1 and not any(x.class_name in all_component_classes(shop_by_name[o["name"]]) for o in core_meta if o["min"] > 7)]
        drop_lane = t1_lane[0].name if t1_lane else (lane_owned[-1].name if lane_owned else "an early lane item")
        lane_recs.append({
            "item": "Melee Lifesteal", "tier": ml_it.tier, "cost": ml_it.cost, "is_active": ml_it.is_active,
            "bucket": 0, "phase_label": "Lane", "u_min": 4, "drop": drop_lane,
            "max_act": 0, "extra_loss": 0, "nat_delta": 0.0, "stress_delta": None, "lift": 0.0,
            "regime": "lane_poke_sustain", "track": "lane_sustain_option",
            "trigger_text": "Heavy lane poke where out-of-combat health recovery is needed",
        })

    # --- Pass 1: Full-Pool 156-Item Physics Scan (Mid / Late / Endgame) ---
    regimes = ["heavy_cc_debuff", "high_sustain"]
    if tag != "spirit_skew":
        regimes.append("spirit_skew")
    if tag != "gun_skew":
        regimes.append("gun_skew")

    stress_models = {r: _ConditionalStressModel(native_model, r, base_model) for r in regimes}
    stress_evls = {r: _make_evl(stress_models[r]) for r in regimes}

    # Static pre-screen across all non-core items
    cp_by_ph = {1: checkpoints[1], 2: checkpoints[2], 3: checkpoints[3]}
    ph_owned = {1: _owned_at(14400), 2: _owned_at(25600), 3: _owned_at(38400)}
    cand_by_ph: dict[int, set[str]] = {1: set(), 2: set(), 3: set()}

    # Pre-classify counter_potency items by .vdata stats so Pass 2 always screens them too
    cp_family_by_item: dict[str, str] = {}
    for nm in cp_mod.COUNTER_POTENCY_TABLE:
        it = shop_by_name.get(nm)
        if it is None or it.name in core_names or it.id in core_anc_ids or it.name in KNOWN_TRAP_ITEMS:
            continue
        st_one, _, _ = aggregate_build_stats([it])
        fam = _classify_counter_family(it, st_one, cp_mod.ITEM_TARGETING_MODE.get(nm, "st_priority"))
        if fam is not None:
            cp_family_by_item[nm] = fam
            if it.tier <= 2:
                cand_by_ph[1].add(nm)
            elif it.tier == 3:
                cand_by_ph[2].add(nm)
            else:
                cand_by_ph[3].add(nm)

    for ph_idx in (1, 2, 3):
        cp_i = cp_by_ph[ph_idx]
        b_items = ph_owned[ph_idx]
        b_st, _, _ = aggregate_build_stats(b_items)
        b_nms = {x.name for x in b_items}
        ab_lv = ability_levels_at_souls(base_model.level_curve, ab_steps, float(cp_i.budget))
        base_nat_sc = native_model.evaluate_build(b_st, b_nms, cp_i, archetype, total_souls=float(cp_i.budget), ability_levels=ab_lv, need_details=False).objective_score
        base_str_sc = {
            r: stress_models[r].evaluate_build(b_st, b_nms, cp_i, archetype, total_souls=float(cp_i.budget), ability_levels=ab_lv, need_details=False).objective_score
            for r in regimes
        }
        for it in non_core:
            if ph_idx == 1 and it.tier >= 4:
                continue
            if ph_idx == 3 and it.tier <= 1:
                continue
            drops = sorted(b_items, key=lambda x: abs(x.cost - it.cost))[:3]
            best_lift_or_gain = -999.0
            for dr in drops:
                if abs(dr.cost - it.cost) > 3200:
                    continue
                alt = [x for x in b_items if x.id != dr.id] + [it]
                if sum(1 for x in alt if x.is_active) > 4:
                    continue
                st_a, _, _ = aggregate_build_stats(alt)
                nms_a = {x.name for x in alt}
                sc_n = native_model.evaluate_build(st_a, nms_a, cp_i, archetype, total_souls=float(cp_i.budget), ability_levels=ab_lv, need_details=False).objective_score
                d_n = (sc_n / max(base_nat_sc, 1e-9) - 1.0) * 100.0
                for r in regimes:
                    sc_r = stress_models[r].evaluate_build(st_a, nms_a, cp_i, archetype, total_souls=float(cp_i.budget), ability_levels=ab_lv, need_details=False).objective_score
                    d_r = (sc_r / max(base_str_sc[r], 1e-9) - 1.0) * 100.0
                    if d_r > -2.0 and (d_r - d_n) >= 1.0:
                        best_lift_or_gain = max(best_lift_or_gain, d_r)
            if best_lift_or_gain > -2.0:
                cand_by_ph[ph_idx].add(it.name)

    def _tier_bucket(cost: int) -> str:
        return "mid_t2" if cost <= 1600 else ("late_t3" if cost <= 3200 else "end_t4")

    # Evaluate exact continuous 1..42m swaps for all survivors
    swap_cache: dict[tuple[int, str], list[dict[str, Any]]] = {}
    pass1_by_key: dict[tuple[str, str], dict[str, Any]] = {}  # (regime, tier_bucket) -> best record

    for ph_idx in (1, 2, 3):
        for u_name in sorted(cand_by_ph[ph_idx]):
            swaps = _legal_swaps_for(ph_idx, u_name)
            swap_cache[(ph_idx, u_name)] = swaps
            if not swaps:
                continue
            u_it = shop_by_name[u_name]
            tb = _tier_bucket(u_it.cost)
            for r in regimes:
                evl_r, eb_r = stress_evls[r]
                best_sw: dict[str, Any] | None = None
                for sw in swaps:
                    ev_rs = evl_r.evaluate_plan(sw["visits"])
                    rd = _post_delta(eb_r, ev_rs, sw["m0"])
                    lift = rd - sw["nat_delta"]
                    if best_sw is None or (rd, sw["nat_delta"]) > (best_sw["stress_delta"], best_sw["nat_delta"]):
                        best_sw = {
                            "item": u_name, "tier": u_it.tier, "cost": u_it.cost, "is_active": u_it.is_active,
                            "phase_idx": ph_idx, "tier_bucket": tb, "u_min": sw["u_min"],
                            "drop": sw["drop"], "max_act": sw["max_act"], "extra_loss": sw["extra_loss"],
                            "nat_delta": sw["nat_delta"], "stress_delta": rd, "lift": lift,
                            "regime": r, "track": "physics_positive",
                        }
                # Qualification bar: strict positive net gain AND genuine conditional lift (>= +1.5%)
                min_gain = 2.0 if (r in ("spirit_skew", "gun_skew") and tb == "mid_t2") else 0.0
                if best_sw is not None and best_sw["stress_delta"] > min_gain and best_sw["lift"] >= 1.5:
                    # Prune off-skew T2 armor/locket clutter when late/endgame skew pivot exists unless strong (>+2%)
                    if r in ("spirit_skew", "gun_skew") and u_it.tier <= 1:
                        continue
                    key = (r, tb)
                    prev = pass1_by_key.get(key)
                    if prev is None or (best_sw["stress_delta"], best_sw["lift"]) > (prev["stress_delta"], prev["lift"]):
                        pass1_by_key[key] = best_sw

    # Deduplicate Pass 1 winners by item (keep each item's highest-gain regime) and keep dominant tier winners
    pass1_by_item: dict[str, dict[str, Any]] = {}
    for rec in sorted(pass1_by_key.values(), key=lambda x: x["stress_delta"], reverse=True):
        nm = rec["item"]
        if nm not in pass1_by_item:
            pass1_by_item[nm] = rec
    # Avoid listing two T3+ items for the exact same off-skew damage pivot (keep the single dominant pivot)
    for off_r in ("spirit_skew", "gun_skew"):
        off_recs = [r for r in pass1_by_item.values() if r["regime"] == off_r and r["cost"] >= 3200]
        if len(off_recs) > 1:
            off_recs.sort(key=lambda x: x["stress_delta"], reverse=True)
            for drop_r in off_recs[1:]:
                pass1_by_item.pop(drop_r["item"], None)

    selected: dict[str, dict[str, Any]] = dict(pass1_by_item)

    # Track which (counter_family, tier_bucket) slots are already covered by Pass 1
    covered_fam_tier: set[tuple[str, str]] = set()
    for nm, rec in selected.items():
        fam = cp_family_by_item.get(nm)
        if fam is not None:
            covered_fam_tier.add((fam, rec["tier_bucket"]))

    # --- Pass 2: Automated counter_potency.py Threat-Family Coverage ---
    target_fam_tiers = [
        ("high_sustain", "mid_t2", 1, 0.88),
        ("high_sustain", "late_t3", 2, 0.90),
        ("airborne_mobile", "mid_t2", 1, 0.85),
        ("airborne_mobile", "late_t3", 2, 0.80),
        ("airborne_mobile", "end_t4", 3, 0.82),
        ("cc_cleansable", "late_t3", 2, 0.85),
        ("cc_unblockable", "end_t4", 3, 0.90),
    ]
    for fam, tb, ph_idx, pot_thr in target_fam_tiers:
        if (fam, tb) in covered_fam_tier:
            continue
        fam_cands = [
            nm for nm, f in cp_family_by_item.items()
            if f == fam and _tier_bucket(shop_by_name[nm].cost) == tb and nm not in selected
        ]
        if not fam_cands:
            continue
        best_p2: dict[str, Any] | None = None
        for nm in fam_cands:
            swaps = swap_cache.get((ph_idx, nm))
            if swaps is None:
                swaps = _legal_swaps_for(ph_idx, nm)
            if not swaps:
                continue
            u_it = shop_by_name[nm]
            prof = cp_mod.get_flex_tail_profile(nm, top_k=6)
            # Rank swap by high_sustain stress if sustain family, else lowest neutral opportunity cost
            evl_s, eb_s = stress_evls["high_sustain"] if fam == "high_sustain" else (None, None)
            best_sw_item = None
            for sw in swaps:
                st_d = _post_delta(eb_s, evl_s.evaluate_plan(sw["visits"]), sw["m0"]) if (evl_s is not None and eb_s is not None) else None
                rank_val = st_d if st_d is not None else sw["nat_delta"]
                cand = {
                    "item": nm, "tier": u_it.tier, "cost": u_it.cost, "is_active": u_it.is_active,
                    "phase_idx": ph_idx, "tier_bucket": tb, "u_min": sw["u_min"],
                    "drop": sw["drop"], "max_act": sw["max_act"], "extra_loss": sw["extra_loss"],
                    "nat_delta": sw["nat_delta"], "stress_delta": st_d, "lift": (st_d - sw["nat_delta"]) if st_d is not None else 0.0,
                    "regime": fam, "track": "counter_potency_tail",
                    "p90_pot": prof["draft_p90"], "pot_thr": pot_thr, "_rank": (rank_val, prof["draft_p90"], -sw["extra_loss"]),
                }
                if best_sw_item is None or cand["_rank"] > best_sw_item["_rank"]:
                    best_sw_item = cand
            if best_sw_item is not None:
                if best_p2 is None or best_sw_item["_rank"] > best_p2["_rank"]:
                    best_p2 = best_sw_item
        if best_p2 is not None:
            best_p2.pop("_rank", None)
            selected[best_p2["item"]] = best_p2
            covered_fam_tier.add((fam, tb))

    # --- Auto-Generate Plain-English Trigger Rules & Assign Timing Buckets ---
    # Bucket 0 = Lane Flex (after Row 1), Bucket 1 = Mid Flex (after Row 2), Bucket 2 = Situational/Late (at end)
    by_bucket: dict[int, list[dict[str, Any]]] = {0: list(lane_recs), 1: [], 2: []}
    used_all = {r["item"] for r in lane_recs}

    for nm, rec in selected.items():
        if nm in used_all:
            continue
        used_all.add(nm)
        r = rec["regime"]
        if nm in cp_mod.COUNTER_POTENCY_TABLE:
            fam_nm = cp_family_by_item.get(nm)
            pot_thr = rec.get("pot_thr", 0.90 if (r == "cc_unblockable" or fam_nm == "cc_unblockable") else 0.85)
            heroes, pct = _train_two_plus_draft_pct(nm, min_pot=pot_thr)
            h_str = ", ".join(heroes)
            if r == "high_sustain":
                label = "2 or more high-healing enemies" if rec["tier_bucket"] == "mid_t2" else "a fed high-healing carry or 2+ sustain enemies"
            elif r == "airborne_mobile":
                label = "2 or more high-mobility dash heroes" if rec["tier_bucket"] == "mid_t2" else ("2 or more airborne or channeled-ultimate heroes" if rec["tier_bucket"] == "late_t3" else "2 or more airborne or long-range kiting heroes")
            elif r == "cc_cleansable" or (r == "heavy_cc_debuff" and cp_family_by_item.get(nm) == "cc_cleansable"):
                label = "2 or more cleansable debuff, silence, or root threats"
            elif r == "cc_unblockable" or (r == "heavy_cc_debuff" and cp_family_by_item.get(nm) == "cc_unblockable"):
                label = "2 or more unblockable crowd-control chains"
            else:
                label = "high-priority enemy counter targets"
            rec["trigger_text"] = f"Against {label} ({h_str}; ~{pct:.0f}% of lobbies)"
        elif r == "heavy_cc_debuff":
            timing_adj = "early " if rec["u_min"] <= 15 else ""
            rec["trigger_text"] = f"Against heavy {timing_adj}crowd control, shred, or anti-heal pressure"
        elif r == "spirit_skew":
            rec["trigger_text"] = "If enemy spirit damage snowballs after lane"
        elif r == "gun_skew":
            rec["trigger_text"] = "If enemy gun or melee carries snowball after lane"
        else:
            rec["trigger_text"] = "Situational matchup counter"

        bucket = 1 if rec["u_min"] <= 15 else 2
        rec["bucket"] = bucket
        rec["phase_label"] = "Mid" if bucket == 1 else ("Late" if rec["u_min"] <= 26 else "Endgame")
        by_bucket[bucket].append(rec)

    for b_idx in (1, 2):
        by_bucket[b_idx].sort(key=lambda x: (x["u_min"], x["cost"], x["item"]))
    return by_bucket


def export_ingame_builds(
    model: BillyCombatModel,
    shop_by_name: dict[str, ShopItem],
    checkpoints: list[Checkpoint],
    best_paths: dict[str, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]]],
    best_ab_steps: dict[str, list[tuple[str, int, int, int]]],
    best_ab_levels: dict[str, dict[str, tuple[int, int, int, int]]],
    branch_results: dict[tuple[str, str], tuple[
        list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]],
        list[tuple[str, int, int, int]],
        dict[str, tuple[int, int, int, int]],
        dict[str, int],
    ]],
    swap_tables: dict[tuple[str, int], list[dict[str, Any]]],
    timeline_evals: dict[str, Any] | None = None,
    timeline_visits: dict[str, list[Any]] | None = None,
) -> None:
    """Export copy-paste-friendly, Build-Editor-legal Deadlock builds with automated Optional discovery."""
    specs: list[tuple[str, str, str, Any, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]], list[tuple[str, int, int, int]], str]] = [
        (
            "Billy v10 - Balanced (Default / Mixed Draft)",
            "Default balanced or mixed enemy draft (~65% of lobbies). Continuous-time 1..42m core progression with automated situational counters.",
            "bashdown_tempo",
            model,
            best_paths["bashdown_tempo"],
            best_ab_steps["bashdown_tempo"],
            "balanced",
        ),
        (
            "Billy v10 - vs Heavy Spirit (Macro Pivot at 4.8k)",
            "Use against 4 or more heavy spirit threats (~29% Bullet / 71% Spirit). Plays a standard 0-4.8k lane, then pivots into spirit defense.",
            "bashdown_tempo",
            _LobbyScopedModel(model, "spirit_skew"),
            branch_results[("bashdown_tempo", "spirit_skew")][0],
            branch_results[("bashdown_tempo", "spirit_skew")][1],
            "spirit_skew",
        ),
        (
            "Billy v10 - vs Heavy Gun/Melee (Macro Pivot at 4.8k)",
            "Use against 3 or more gun or melee carries (~63% Bullet / 37% Spirit). Plays a standard 0-4.8k lane, then pivots into bullet armor and shred.",
            "bashdown_tempo",
            _LobbyScopedModel(model, "gun_skew"),
            branch_results[("bashdown_tempo", "gun_skew")][0],
            branch_results[("bashdown_tempo", "gun_skew")][1],
            "gun_skew",
        ),
    ]

    shop_by_cls = {it.class_name: it for it in shop_by_name.values()}
    t4_upgrades_by_comp: dict[str, list[str]] = {}
    for it in shop_by_name.values():
        if it.tier == 4:
            for c_cls in all_component_classes(it):
                c_it = shop_by_cls.get(c_cls)
                if c_it is not None:
                    t4_upgrades_by_comp.setdefault(c_it.name, []).append(it.name)

    def _format_ability_grid(ab_steps: list[tuple[str, int, int, int]]) -> list[str]:
        slot_order = ["Bashdown", "Rising Ram", "Blasted", "Chain Gang"]
        n_clicks = len(ab_steps)
        hdr = "| Ability | " + " | ".join(str(i) for i in range(1, n_clicks + 1)) + " |"
        sep = "|---|" + "|".join("---" for _ in range(n_clicks)) + "|"
        grid_lines = [
            "### Ability Point Order (Click Left to Right: U = Unlock, 1/2/5 = AP Upgrade)",
            hdr,
            sep,
        ]
        for s_idx, ab_nm in enumerate(slot_order, 1):
            cells: list[str] = []
            for st_nm, tier, ap_cost, _ in ab_steps:
                if st_nm == ab_nm:
                    cells.append("U" if tier == 0 else str(ap_cost))
                else:
                    cells.append("")
            grid_lines.append(f"| **{s_idx}. {ab_nm}** | " + " | ".join(cells) + " |")
        first_ap_idx = next((i for i, (_, t, _, _) in enumerate(ab_steps) if t > 0), 99)
        unlock2_idx = next((i for i, (_, t, _, trig) in enumerate(ab_steps) if t == 0 and trig == 500), -1)
        if first_ap_idx > unlock2_idx >= 0:
            grid_lines.append("")
            grid_lines.append("*Note: Hold your 200-soul ability point for one wave until your second ability unlocks.*")
        return grid_lines

    def _format_optional_note(rec: dict[str, Any]) -> str:
        parts = [f"{rec['trigger_text']}.", f"Target ~{rec['u_min']}m."]
        parts.append(f"Replace {rec['drop']}.")
        metrics: list[str] = []
        sd = rec.get("stress_delta")
        if sd is not None:
            r = rec["regime"]
            if r == "heavy_cc_debuff":
                lbl = "heavy crowd-control lobbies"
            elif r == "high_sustain":
                lbl = "high-healing lobbies"
            elif r == "spirit_skew" or r == "lane_spirit_skew":
                lbl = "spirit-heavy lobbies"
            elif r == "gun_skew" or r == "lane_gun_skew":
                lbl = "gun-heavy lobbies"
            else:
                lbl = "target lobbies"
            verb = "Gains" if sd > 0 else "Delta"
            metrics.append(f"{verb} {sd:+.1f}% in {lbl}")
        if rec["track"] != "lane_sustain_option":
            metrics.append(f"{rec['nat_delta']:+.1f}% neutral")
            eloss = int(rec["extra_loss"])
            if eloss != 0:
                metrics.append(f"{eloss:+d}g sell loss")
            metrics.append(f"{rec['max_act']}/4 actives")
        if metrics:
            parts.append("(" + ", ".join(metrics) + ").")
        return " ".join(parts)

    out: list[str] = [
        "# Deadlock Build Editor Layouts (Billy v10)",
        "",
        "> Each section below is a separate Build Editor preset verified for zero duplicate items and at most 4 active items. "
        "Item costs and component upgrade paths are omitted because Deadlock displays them natively. "
        "Expand the Copy-Paste Build Notes block at the bottom of each build for one-click annotation blocks.",
        "",
    ]

    for b_title, b_desc, arch, eval_m, path, ab_steps, tag in specs:
        used_items: set[str] = set()
        core_rows: list[list[tuple[str, str, str | None]]] = [[], [], [], []]
        core_actives_list: list[str] = []
        core_sells_count = 0
        core_sell_loss = 0

        t_ev = (timeline_evals or {}).get(tag)
        t_vis = (timeline_visits or {}).get(tag)
        if t_ev is not None and getattr(t_ev, "visit_log", None):
            owned_live: set[str] = set()
            max_core_act = 0
            last_v_idx = len(t_ev.visit_log)
            # Pre-map when each item gets sold so earlier items stay clean and sell instructions appear on the triggering buy
            for v_idx, v in enumerate(t_ev.visit_log, 1):
                nw_v = int(v["nw"])
                row_idx = 0 if nw_v <= 4800 else (1 if nw_v <= 14400 else (2 if nw_v <= 25600 else 3))
                for s_nm in v["sells"]:
                    owned_live.discard(s_nm)
                    core_sells_count += 1
                    core_sell_loss += shop_by_name[s_nm].cost // 2
                for u_nm in v["upgrades"]:
                    owned_live.discard(u_nm)
                for b_i, nm in enumerate(v["buys"]):
                    owned_live.add(nm)
                    if nm in used_items:
                        continue
                    used_items.add(nm)
                    it_obj = shop_by_name[nm]
                    if it_obj.is_active and nm not in core_actives_list:
                        core_actives_list.append(nm)
                    extra_notes: list[str] = []
                    if b_i == 0 and v["sells"]:
                        s_joined = " and ".join(v["sells"])
                        extra_notes.append(f"Sell {s_joined} here.")
                    if tag == "balanced" and nm == "Greater Expansion":
                        extra_notes.append(
                            "If your team lacks another primary initiator, buy Greater Expansion earlier and take Chain Gang T2 and T3 at 15 AP."
                        )
                    if v_idx == last_v_idx and int(v["slots"]) == 12 and int(v["min"]) >= 38 and it_obj.tier <= 2:
                        bridges = sorted(t4_upgrades_by_comp.get(nm, []))
                        if bridges:
                            extra_notes.append(
                                f"Fills slot 12; upgrade into {' or '.join(bridges)} if the match continues past 45 minutes."
                            )
                    disp_note = f"Target ~{v['min']}m." + (" " + " ".join(extra_notes) if extra_notes else "")
                    paste_note = f"Target ~{v['min']}m. " + " ".join(extra_notes) if extra_notes else None
                    core_rows[row_idx].append((nm, disp_note, paste_note))
                max_core_act = max(max_core_act, sum(1 for x_nm in owned_live if shop_by_name[x_nm].is_active))
            assert max_core_act <= 4, f"Core build {b_title} exceeded 4 actives ({max_core_act})!"
        else:
            curves = evaluate_path_continuous_curves(eval_m, path, checkpoints, arch, ability_steps=ab_steps)
            for p_idx in range(len(path)):
                row_idx = min(3, p_idx)
                for step in curves[p_idx]["buy_steps"]:
                    nm = step["item"]
                    if nm in used_items:
                        continue
                    used_items.add(nm)
                    if shop_by_name[nm].is_active and nm not in core_actives_list:
                        core_actives_list.append(nm)
                    extra_notes = []
                    if step["sold"]:
                        extra_notes.append(f"Sell {' and '.join(step['sold'])} here.")
                    disp_note = f"Target ~{step['at_souls']/1000:.1f}k." + (" " + " ".join(extra_notes) if extra_notes else "")
                    paste_note = disp_note if extra_notes else None
                    core_rows[row_idx].append((nm, disp_note, paste_note))

        disc_opt: dict[int, list[dict[str, Any]]] = {0: [], 1: [], 2: []}
        if t_vis:
            exec_vis = list(t_vis[:len(t_ev.visit_log)]) if (t_ev is not None and getattr(t_ev, "visit_log", None)) else list(t_vis)
            disc_opt = discover_optional_flex_items(
                base_model=model,
                native_model=eval_m,
                shop_by_name=shop_by_name,
                checkpoints=checkpoints,
                archetype=arch,
                tag=tag,
                base_visits=exec_vis,
                ab_steps=ab_steps,
            )

        opt_buckets: dict[int, list[tuple[str, str]]] = {0: [], 1: [], 2: []}
        for b_idx in (0, 1, 2):
            for rec in disc_opt.get(b_idx, []):
                nm = rec["item"]
                if nm in used_items or nm not in shop_by_name:
                    continue
                used_items.add(nm)
                opt_buckets[b_idx].append((nm, _format_optional_note(rec)))

        all_core_items = [nm for row in core_rows for nm, _, _ in row]
        all_opt_items = [nm for b_idx in (0, 1, 2) for nm, _ in opt_buckets[b_idx]]
        all_build_items = all_core_items + all_opt_items
        assert len(all_build_items) == len(set(all_build_items)), f"Duplicate item in exported build {b_title}!"

        act_str = ", ".join(core_actives_list) if core_actives_list else "none"
        free_act = 4 - len(core_actives_list)
        build_desc_copy = (
            f"{b_desc} Core actives: {len(core_actives_list)}/4 ({free_act} free for situational counters)."
            + (
                " If your team lacks another primary initiator, buy Greater Expansion earlier and take Chain Gang T2 and T3 at 15 AP."
                if tag == "balanced" else ""
            )
        )

        out.append("---")
        out.append(f"## {b_title}")
        out.append(f"- **When to use:** {b_desc}")
        out.append(
            f"- **Summary:** `{len(all_core_items)}` Core + `{len(all_opt_items)}` Optional (`{len(all_build_items)}` unique, 0 duplicates) | "
            f"**Core Actives:** `{len(core_actives_list)}/4` ({act_str}; `{free_act}` free) | "
            f"**Core Sells:** `{core_sells_count}` (`{core_sell_loss:,}g` loss)"
        )
        out.append("")
        out.extend(_format_ability_grid(ab_steps))
        out.append("")

        cat_titles = [
            "Category 1: Early Game (Lane: 0 -> 4.8k)",
            "Category 2: Mid Game (4.8k -> 14.4k)",
            "Category 3: Late Game (14.4k -> 25.6k)",
            "Category 4: Endgame (25.6k -> 51.2k)",
        ]
        opt_after = {
            0: ("Category 1B: Lane Flex (Optional)", 0),
            1: ("Category 2B: Mid Flex (Optional)", 1),
        }
        copy_blocks: list[tuple[str, str]] = [("Build Description", build_desc_copy)]

        for r_idx in range(4):
            out.append(f"### {cat_titles[r_idx]}")
            for pos, (nm, disp_note, paste_note) in enumerate(core_rows[r_idx], 1):
                out.append(f"{pos}. **{nm}** - {disp_note}")
                if paste_note is not None:
                    copy_blocks.append((nm, paste_note))
            out.append("")
            if r_idx in opt_after and opt_buckets[opt_after[r_idx][1]]:
                o_title, b_idx = opt_after[r_idx]
                out.append(f"### {o_title}")
                for nm, onote in opt_buckets[b_idx]:
                    out.append(f"- **{nm}** - {onote}")
                    copy_blocks.append((nm, onote))
                out.append("")

        if opt_buckets[2]:
            out.append("### Category 5: Situational & Late Counters (Optional)")
            for nm, onote in opt_buckets[2]:
                out.append(f"- **{nm}** - {onote}")
                copy_blocks.append((nm, onote))
            out.append("")

        out.append("<details>")
        out.append("<summary>Copy-Paste Build Notes (1-click blocks for Deadlock Build Editor)</summary>")
        out.append("")
        for blk_title, blk_text in copy_blocks:
            out.append(f"**{blk_title}**")
            out.append("```text")
            out.append(blk_text)
            out.append("```")
            out.append("")
        out.append("</details>")
        out.append("")

    INGAME_BUILDS_PATH.write_text("\n".join(out), encoding="utf-8")
    print(f"Saved zero-duplicate Deadlock Build Editor layouts to {INGAME_BUILDS_PATH} ({INGAME_BUILDS_PATH.stat().st_size:,} bytes)")

def main() -> None:
    parser = argparse.ArgumentParser(description="Deadlock v9.0 Continuous-Time 6v6 Physics Build Solver")
    parser.add_argument("--day0", action="store_true", help="Pure Patch-Day-0 mode (ignores match calibration JSON)")
    parser.add_argument("--serial", action="store_true", help="Disable multiprocessing (run archetypes serially)")
    parser.add_argument("--stage1-only", action="store_true", help="Skip Stage 2 continuous-time action-plan optimizer")
    args = parser.parse_args()

    timer = StageTimer("SOLVER v9.0 RUNTIME PROFILE")
    for _k in _PROF:
        _PROF[_k] = 0 if isinstance(_PROF[_k], int) else 0.0

    with timer.stage("0. Load assets & calibration"):
        shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(72)
        checkpoints = load_calibrated_checkpoints(use_empirical_cal=not args.day0, include_ultra=True)
        model = BillyCombatModel(hero_json, kit_items)
        pool = build_candidate_pool(shop_by_id)

    mode_tag = "v9.0 DAY-0 ANALYTICAL" if args.day0 else "v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE"
    d14, _ = cultist_budget_dividend("mid_14.4k", True, 0)
    d25, _ = cultist_budget_dividend("late_25.6k", True, 1)
    d38, _ = cultist_budget_dividend("end_38.4k", True, 2)
    print(f"Loaded {len(shop_by_id)} T1-T4 shop items ({mode_tag}); Modeled={len(EXPLICITLY_MODELED_PASSIVES)} | Pool={len(pool)} | Cultist Div=+{d14}/+{d25}/+{d38}.\n")

    lines: list[str] = [
        f"# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- {mode_tag})",
        "",
        "## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)",
        "- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 1 unimodal core spine (`bashdown_tempo`) and 2 empirically calibrated draft pivots (`spirit_skew`, `gun_skew`), producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.",
        "- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.",
        "- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.",
        "",
        "## 2. Phantom+ Meta Benchmarks Scored on Identical Physics",
    ]

    _t_meta = time.perf_counter()
    print("=" * 98)
    print(f"A. BENCHMARKING REAL PHANTOM+ META CLUSTERS ({mode_tag})")
    print("=" * 98)
    meta_paths: dict[str, list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]]] = {}
    meta_ab_steps: dict[str, list[tuple[str, int, int, int]]] = {}
    meta_ab_lvls: dict[str, dict[str, tuple[int, int, int, int]]] = {}
    for bname, cp_map in META_BENCHMARKS.items():
        raw_path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] = []
        for cp in checkpoints[:4]:
            b_items = [shop_by_name[n] for n in cp_map[cp.name] if n in shop_by_name]
            cdiv = 0
            if "Cultist Sacrifice" in cp_map.get("mid_14.4k", []):
                p_st = 0 if cp.name == "mid_14.4k" else (1 if cp.name == "late_25.6k" else 2)
                cdiv, _ = cultist_budget_dividend(cp.name, "Cultist Sacrifice" in cp_map[cp.name], p_st)
            prev_m_items = raw_path[-1][1] if raw_path else None
            prev_m_loss = raw_path[-1][3] if raw_path else 0
            m_loss = prev_m_loss + compute_sell_loss(prev_m_items, b_items)
            raw_path.append((cp, b_items, BuildMetrics(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0), m_loss, cdiv, 0))
        m_steps, m_lvls, _ = optimize_ability_order(model, raw_path, "bashdown_tempo", checkpoints=checkpoints[:4])
        meta_ab_steps[bname] = m_steps
        meta_ab_lvls[bname] = m_lvls
        eval_path: list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]] = []
        for cp, b_items, _, m_loss, cdiv, cstage in raw_path:
            st, _, _ = aggregate_build_stats(b_items)
            m = model.evaluate_build(
                st, {x.name for x in b_items}, cp, "bashdown_tempo",
                total_souls=cp.budget + cdiv, ability_levels=m_lvls[cp.name],
            )
            eval_path.append((cp, b_items, m, m_loss, cdiv, cstage))
        meta_paths[bname] = eval_path

    for cp_idx, cp in enumerate(checkpoints[:4]):
        print(f"\n--- Checkpoint: {cp.name} (Budget={cp.budget:,}, EnemyBRes={cp.enemy_bullet_resist:.1%}, EnemySRes={cp.enemy_spirit_resist:.1%}, InShred={cp.enemy_bullet_shred:.1%}/{cp.enemy_spirit_shred:.1%}) ---")
        lines.append(f"\n### Checkpoint: `{cp.name}` (Base Budget: {cp.budget:,} souls, max {cp.max_slots} slots)")
        for bname in META_BENCHMARKS:
            _, b_items, m, _, cdiv, _ = meta_paths[bname][cp_idx]
            out = f"[META {bname}] " + format_build_line(b_items, m, 0, cdiv)
            print(out)
            lines.append(f"- **{bname} (`bashdown_tempo`):** {format_build_line(b_items, m, 0, cdiv)}")

    from timeline import (
        ContinuousTimelineEvaluator,
        DEFAULT_V9_CONFIG,
        format_phase_visits,
        format_timeline_lines,
        plan_from_solver_path,
        score_plans_shared_baseline,
        slice_visit_log_by_checkpoints,
    )
    meta_curves: dict[str, list[dict[str, Any]]] = {}
    meta_visits: dict[str, list[Any]] = {}
    lines.append("\n### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)")
    for bname, mpath in meta_paths.items():
        mcurves = evaluate_path_continuous_curves(
            model, mpath, checkpoints[:4], "bashdown_tempo", ability_steps=meta_ab_steps[bname]
        )
        meta_curves[bname] = mcurves
        meta_visits[bname] = plan_from_solver_path(mcurves, shop_by_name, shop_by_id)
        w_sum = sum(TRAJECTORY_CP_WEIGHTS[checkpoints[i].name] for i in range(4))
        w_curve = sum(TRAJECTORY_CP_WEIGHTS[checkpoints[i].name] * mcurves[i]["norm_curve_avg"] for i in range(4)) / w_sum
        phase_str = " | ".join(
            f"{checkpoints[i].name}={mcurves[i]['norm_curve_avg']:.4f} (Fl={mcurves[i]['avg_float']:.0f}g)"
            for i in range(4)
        )
        print(f"  [META CURVE {bname}] Weighted 0-38.4k={w_curve:.4f} | {phase_str}")
        lines.append(f"- **{bname} Continuous Curve (0-38.4k Weighted={w_curve:.4f}):** {phase_str}")
    timer.add_time("1. Meta cluster benchmarks", time.perf_counter() - _t_meta)

    print("\n" + "=" * 98)
    exec_mode = "SERIAL" if args.serial else "PARALLEL 5-WORKER (3 CORE + 2 DRAFT BRANCHES)"
    print(f"B. RUNNING 5-CHECKPOINT BEAM SEARCH ACROSS {len(model.archetypes)} CORE SPINE + {len(DRAFT_BRANCH_SPECS)} DRAFT BRANCHES ({'SERIAL' if args.serial else f'PARALLEL {len(model.archetypes) + len(DRAFT_BRANCH_SPECS)}-WORKER'})")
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
    best_timeline_visits: dict[str, list[Any]] = {}
    best_timeline_evals: dict[str, Any] = {}
    branch_timeline_visits: dict[tuple[str, str], list[Any]] = {}
    branch_timeline_evals: dict[tuple[str, str], Any] = {}
    tot_evals = tot_hits = 0
    tot_rst_s = tot_pol_s = tot_cur_s = tot_s2_s = 0.0
    use_stage2 = not args.stage1_only

    _t_beam_wall = time.perf_counter()
    if args.serial:
        for arch in model.archetypes:
            _, _, bp, ap, abs_s, abl_cp, abap_cp, o_vis, o_ev, w_prof, w_dt = _solve_archetype_worker(
                (arch, None, not args.day0, 5, use_stage2)
            )
            best_paths[arch], alt_paths[arch] = bp, ap
            best_ab_steps[arch], best_ab_levels[arch], best_ab_aps[arch] = abs_s, abl_cp, abap_cp
            if o_vis is not None and o_ev is not None:
                best_timeline_visits[arch] = o_vis
                best_timeline_evals[arch] = o_ev
            timer.add_time(f"2. Two-stage solve: {arch}", w_dt)
            tot_evals += int(w_prof["evals"])
            tot_hits += int(w_prof["cache_hits"])
            tot_rst_s += float(w_prof["restarts_s"])
            tot_pol_s += float(w_prof["polish_s"])
            tot_cur_s += float(w_prof.get("curve_s", 0.0))
            tot_s2_s += float(w_prof.get("stage2_s", 0.0))
        for br_arch, br_lob, _ in DRAFT_BRANCH_SPECS:
            _, _, bp, _, abs_s, abl_cp, abap_cp, o_vis, o_ev, w_prof, w_dt = _solve_archetype_worker(
                (br_arch, br_lob, not args.day0, 5, use_stage2)
            )
            branch_results[(br_arch, br_lob)] = (bp, abs_s, abl_cp, abap_cp)
            if o_vis is not None and o_ev is not None:
                branch_timeline_visits[(br_arch, br_lob)] = o_vis
                branch_timeline_evals[(br_arch, br_lob)] = o_ev
            timer.add_time(f"2b. Draft branch solve: {br_arch}@{br_lob}", w_dt)
            tot_evals += int(w_prof["evals"])
            tot_hits += int(w_prof["cache_hits"])
            tot_rst_s += float(w_prof["restarts_s"])
            tot_pol_s += float(w_prof["polish_s"])
            tot_cur_s += float(w_prof.get("curve_s", 0.0))
            tot_s2_s += float(w_prof.get("stage2_s", 0.0))
    else:
        worker_args: list[tuple[str, str | None, bool, int, bool]] = [
            (arch, None, not args.day0, 5, use_stage2) for arch in model.archetypes
        ] + [
            (br_arch, br_lob, not args.day0, 5, use_stage2) for br_arch, br_lob, _ in DRAFT_BRANCH_SPECS
        ]
        with concurrent.futures.ProcessPoolExecutor(max_workers=len(worker_args)) as ex:
            results = list(ex.map(_solve_archetype_worker, worker_args))
        timer.add_time(f"2. Parallel two-stage solve (Stage 1 Beam + Stage 2 Timeline, {len(worker_args)} workers wall)", time.perf_counter() - _t_beam_wall)
        for arch, lob_ov, bp, ap, abs_s, abl_cp, abap_cp, o_vis, o_ev, w_prof, w_dt in results:
            if lob_ov is None:
                best_paths[arch], alt_paths[arch] = bp, ap
                best_ab_steps[arch], best_ab_levels[arch], best_ab_aps[arch] = abs_s, abl_cp, abap_cp
                if o_vis is not None and o_ev is not None:
                    best_timeline_visits[arch] = o_vis
                    best_timeline_evals[arch] = o_ev
                timer.add_time(f"  [worker CPU] {arch} (s2={w_prof.get('stage2_s', 0.0):.1f}s)", w_dt)
            else:
                branch_results[(arch, lob_ov)] = (bp, abs_s, abl_cp, abap_cp)
                if o_vis is not None and o_ev is not None:
                    branch_timeline_visits[(arch, lob_ov)] = o_vis
                    branch_timeline_evals[(arch, lob_ov)] = o_ev
                timer.add_time(f"  [worker CPU] {arch}@{lob_ov} (s2={w_prof.get('stage2_s', 0.0):.1f}s)", w_dt)
            tot_evals += int(w_prof["evals"])
            tot_hits += int(w_prof["cache_hits"])
            tot_rst_s += float(w_prof["restarts_s"])
            tot_pol_s += float(w_prof["polish_s"])
            tot_cur_s += float(w_prof.get("curve_s", 0.0))
            tot_s2_s += float(w_prof.get("stage2_s", 0.0))

    for arch in model.archetypes:
        ab_str = format_ability_order(best_ab_steps[arch])
        best_path = best_paths[arch]
        alt_path = alt_paths[arch]
        t_ev_a = best_timeline_evals.get(arch)
        t_vis_a = best_timeline_visits.get(arch)

        print(f"\n>>> ARCHETYPE: {arch.upper()} (v9.0 CONTINUOUS-TIME ACTION-PLAN SOLVER) <<<")
        print(f"  Optimal Ability Order (Exact 36-Level Unlock+AP DAG): {ab_str}")
        lines.append(f"\n### Archetype: `{arch}`")
        lines.append(f"- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** {ab_str}")

        if t_ev_a is not None and t_vis_a is not None:
            if arch == "bashdown_tempo":
                meta_specs = [("v9.0 bashdown_tempo", t_vis_a, best_ab_steps[arch])] + [
                    (bname, meta_visits[bname], meta_ab_steps[bname]) for bname in META_BENCHMARKS
                ]
                shared_cmp = score_plans_shared_baseline(
                    model, shop_by_id, checkpoints, arch, meta_specs, config=DEFAULT_V9_CONFIG
                )
                v9_j32 = shared_cmp["v9.0 bashdown_tempo"]["J_32m"]
                v9_j42 = shared_cmp["v9.0 bashdown_tempo"]["J_42m"]
                cmp_parts = []
                for bname in META_BENCHMARKS:
                    mj32 = shared_cmp[bname]["J_32m"]
                    mj42 = shared_cmp[bname]["J_42m"]
                    d32 = ((v9_j32 - mj32) / max(mj32, 1e-6)) * 100.0
                    d42 = ((v9_j42 - mj42) / max(mj42, 1e-6)) * 100.0
                    cmp_parts.append(f"{d32:+.1f}% J_32m / {d42:+.1f}% J_42m vs {bname}")
                cmp_line = f"J_32m={v9_j32:.4f}, J_42m={v9_j42:.4f} (" + "; ".join(cmp_parts) + ")"
                print(f"  [Apples-to-Apples Continuous J vs Meta] {cmp_line}")
                lines.append(f"- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `{cmp_line}`")
                for bname in META_BENCHMARKS:
                    mev = shared_cmp[bname]["eval"]
                    m_ln = (
                        f"{bname}: J_32m={shared_cmp[bname]['J_32m']:.4f}, J_42m={shared_cmp[bname]['J_42m']:.4f} | "
                        f"trips={mev.total_trips} {mev.trips_by_phase} | farm_loss={mev.farm_loss_souls:.0f}g | "
                        f"sell_loss={mev.total_sell_loss}g (sells={mev.true_sells}, rebuys={mev.rebuy_count})"
                    )
                    print(f"    [META J] {m_ln}")
                    lines.append(f"  - `{m_ln}`")

            summary_tl = (
                f"J={t_ev_a.total_score:.4f} (raw={t_ev_a.raw_power_integral:.4f}, pres=-{t_ev_a.presence_loss:.4f}) | "
                f"trips={t_ev_a.total_trips} {t_ev_a.trips_by_phase} | farm_loss={t_ev_a.farm_loss_souls:.0f}g | "
                f"sell_loss={t_ev_a.total_sell_loss}g (sells={t_ev_a.true_sells}, rebuys={t_ev_a.rebuy_count}) | "
                f"cult_div={t_ev_a.cultist_dividend_total:.0f}g | 4.8k={t_ev_a.first_48k_nws}"
            )
            print(f"  [v9.0 Continuous Timeline 1..42m] {summary_tl}")
            lines.append(f"- **v9.0 Continuous Timeline (`1..42m`):** `{summary_tl}`")
            for tl_ln in format_timeline_lines(t_ev_a):
                print(f"    {tl_ln}")
                lines.append(f"  - `{tl_ln}`")

            evl_slice = ContinuousTimelineEvaluator(
                model, shop_by_id, checkpoints, arch, ability_steps=best_ab_steps[arch], config=DEFAULT_V9_CONFIG
            )
            phase_slices, overflow_vis = slice_visit_log_by_checkpoints(evl_slice, t_ev_a, checkpoints, shop_by_name)
            for idx, (cp, items, m, closs, cdiv, _) in enumerate(best_path):
                sk_tag = format_skill_tag(best_ab_levels[arch][cp.name], best_ab_aps[arch][cp.name])
                buy_str = format_phase_visits(phase_slices[idx])
                print(f"\n  [{cp.name}] TRAJ #1 ({sk_tag}):")
                print("   ", format_build_line(items, m, closs, cdiv))
                print(f"    Stage 2 Visits: {buy_str}")
                lines.append(f"- **`{cp.name}` Traj #1 ({sk_tag}):** {format_build_line(items, m, closs, cdiv)}")
                lines.append(f"    Stage 2 Visits: {buy_str}")
                if alt_path and cp.name in ("late_25.6k", "end_38.4k"):
                    _, a_items, a_m, a_closs, a_cdiv, _ = alt_path[idx]
                    if len({x.name for x in items} ^ {x.name for x in a_items}) >= 2:
                        print(f"  [{cp.name}] STAGE-1 ALT:")
                        print("   ", format_build_line(a_items, a_m, a_closs, a_cdiv))
                        lines.append(f"- **`{cp.name}` Stage-1 Alt:** {format_build_line(a_items, a_m, a_closs, a_cdiv)}")
            if overflow_vis:
                ov_str = format_phase_visits(overflow_vis)
                print(f"    Post-51.2k Stage 2 Visits: {ov_str}")
                lines.append(f"    Post-51.2k Stage 2 Visits: {ov_str}")
        else:
            arch_curves = evaluate_path_continuous_curves(model, best_path, checkpoints, arch, ability_steps=best_ab_steps[arch])
            w_sum4 = sum(TRAJECTORY_CP_WEIGHTS[checkpoints[i].name] for i in range(4))
            w_curve4 = sum(TRAJECTORY_CP_WEIGHTS[checkpoints[i].name] * arch_curves[i]["norm_curve_avg"] for i in range(4)) / w_sum4
            pro_cmp_str = ""
            if arch == "bashdown_tempo":
                cmp_parts = []
                for bname, mcurves in meta_curves.items():
                    mw = sum(TRAJECTORY_CP_WEIGHTS[checkpoints[i].name] * mcurves[i]["norm_curve_avg"] for i in range(4)) / w_sum4
                    delta_pct = ((w_curve4 - mw) / max(mw, 1e-6)) * 100.0
                    cmp_parts.append(f"{delta_pct:+.1f}% vs {bname}")
                pro_cmp_str = " (" + ", ".join(cmp_parts) + ")"
            print(f"  Continuous 0-38.4k Weighted Curve (Stage-1 Only): {w_curve4:.4f}{pro_cmp_str}")
            lines.append(f"- **Continuous 0-38.4k Weighted Curve (Stage-1 Only):** `{w_curve4:.4f}`{pro_cmp_str}")
            for idx, (cp, items, m, closs, cdiv, _) in enumerate(best_path):
                sk_tag = format_skill_tag(best_ab_levels[arch][cp.name], best_ab_aps[arch][cp.name])
                crv = arch_curves[idx]
                buy_str = format_buy_steps(crv["buy_steps"])
                print(f"\n  [{cp.name}] TRAJ #1 ({sk_tag}):")
                print("   ", format_build_line(items, m, closs, cdiv))
                print(f"    Buy Order (Curve={crv['norm_curve_avg']:.4f}, AvgFloat={crv['avg_float']:.0f}g): {buy_str}")
                lines.append(f"- **`{cp.name}` Traj #1 ({sk_tag}):** {format_build_line(items, m, closs, cdiv)}")
                lines.append(f"    Buy Order (Curve={crv['norm_curve_avg']:.4f}, AvgFloat={crv['avg_float']:.0f}g): {buy_str}")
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
        blind_ab_steps = best_ab_steps[br_arch]
        scoped_eval: Any = _LobbyScopedModel(model, br_lob)
        ab_str = format_ability_order(br_ab_steps)
        print(f"\n>>> DRAFT BRANCH: {br_arch.upper()} @ {br_lob.upper()} ({br_desc}) <<<")
        print(f"  Optimal Ability Order: {ab_str}")
        lines.append(f"\n### Draft Branch: `{br_arch}` @ `{br_lob}`")
        lines.append(f"- **Trigger:** {br_desc}")
        lines.append(f"- **Optimal Ability Order:** {ab_str}")
        t_ev_b = branch_timeline_evals.get((br_arch, br_lob))
        t_vis_b = branch_timeline_visits.get((br_arch, br_lob))
        blind_vis = best_timeline_visits.get(br_arch)

        if t_ev_b is not None and t_vis_b is not None and blind_vis is not None:
            br_cmp = score_plans_shared_baseline(
                scoped_eval, shop_by_id, checkpoints, br_arch,
                [("branch", t_vis_b, br_ab_steps), ("blind", blind_vis, blind_ab_steps)],
                config=DEFAULT_V9_CONFIG,
            )
            dj32 = ((br_cmp["branch"]["J_32m"] - br_cmp["blind"]["J_32m"]) / max(br_cmp["blind"]["J_32m"], 1e-6)) * 100.0
            dj42 = ((br_cmp["branch"]["J_42m"] - br_cmp["blind"]["J_42m"]) / max(br_cmp["blind"]["J_42m"], 1e-6)) * 100.0
            summary_br = (
                f"J={t_ev_b.total_score:.4f} (vs Blind in {br_lob}: {dj32:+.1f}% J_32m / {dj42:+.1f}% J_42m) | "
                f"trips={t_ev_b.total_trips} {t_ev_b.trips_by_phase} | farm_loss={t_ev_b.farm_loss_souls:.0f}g | "
                f"sell_loss={t_ev_b.total_sell_loss}g (sells={t_ev_b.true_sells}, rebuys={t_ev_b.rebuy_count}) | "
                f"4.8k={t_ev_b.first_48k_nws}"
            )
            print(f"  [v9.0 Continuous Timeline 1..42m] {summary_br}")
            lines.append(f"- **v9.0 Continuous Timeline (`1..42m`):** `{summary_br}`")
            for tl_ln in format_timeline_lines(t_ev_b):
                print(f"    {tl_ln}")
                lines.append(f"  - `{tl_ln}`")

            evl_br_sl = ContinuousTimelineEvaluator(
                scoped_eval, shop_by_id, checkpoints, br_arch, ability_steps=br_ab_steps, config=DEFAULT_V9_CONFIG
            )
            br_slices, br_overflow = slice_visit_log_by_checkpoints(evl_br_sl, t_ev_b, checkpoints, shop_by_name)
            for idx, (cp, items, m, closs, cdiv, _) in enumerate(br_path):
                _, b_items, _, _, b_cdiv, _ = blind_path[idx]
                bst, _, _ = aggregate_build_stats(b_items)
                bm_lob = scoped_eval.evaluate_build(
                    bst, {x.name for x in b_items}, cp, br_arch,
                    total_souls=cp.budget + b_cdiv,
                    ability_levels=blind_ab_lvls[cp.name],
                )
                gain_pct = ((m.objective_score - bm_lob.objective_score) / max(bm_lob.objective_score, 1e-6)) * 100.0
                buy_str = format_phase_visits(br_slices[idx])
                sk_tag = format_skill_tag(br_ab_lvls[cp.name], br_ab_aps[cp.name])
                print(f"  [{cp.name}] BRANCH ({sk_tag}, {gain_pct:+.1f}% end vs Blind in {br_lob}):")
                print("   ", format_build_line(items, m, closs, cdiv))
                print(f"    Stage 2 Visits: {buy_str}")
                lines.append(f"- **`{cp.name}` Branch ({sk_tag}, {gain_pct:+.1f}% end vs Blind in `{br_lob}`):** {format_build_line(items, m, closs, cdiv)}")
                lines.append(f"    Stage 2 Visits: {buy_str}")
            if br_overflow:
                ov_str = format_phase_visits(br_overflow)
                print(f"    Post-51.2k Stage 2 Visits: {ov_str}")
                lines.append(f"    Post-51.2k Stage 2 Visits: {ov_str}")
        else:
            br_curves = evaluate_path_continuous_curves(scoped_eval, br_path, checkpoints, br_arch, ability_steps=br_ab_steps)
            blind_in_lob_curves = evaluate_path_continuous_curves(scoped_eval, blind_path, checkpoints, br_arch, ability_steps=blind_ab_steps)
            for idx, (cp, items, m, closs, cdiv, _) in enumerate(br_path):
                _, b_items, _, _, b_cdiv, _ = blind_path[idx]
                bst, _, _ = aggregate_build_stats(b_items)
                bm_lob = scoped_eval.evaluate_build(
                    bst, {x.name for x in b_items}, cp, br_arch,
                    total_souls=cp.budget + b_cdiv,
                    ability_levels=blind_ab_lvls[cp.name],
                )
                gain_pct = ((m.objective_score - bm_lob.objective_score) / max(bm_lob.objective_score, 1e-6)) * 100.0
                crv = br_curves[idx]
                b_crv = blind_in_lob_curves[idx]
                crv_gain_pct = ((crv["norm_curve_avg"] - b_crv["norm_curve_avg"]) / max(b_crv["norm_curve_avg"], 1e-6)) * 100.0
                buy_str = format_buy_steps(crv["buy_steps"])
                sk_tag = format_skill_tag(br_ab_lvls[cp.name], br_ab_aps[cp.name])
                print(f"  [{cp.name}] BRANCH ({sk_tag}, {gain_pct:+.1f}% end / {crv_gain_pct:+.1f}% curve vs Blind in {br_lob}):")
                print("   ", format_build_line(items, m, closs, cdiv))
                print(f"    Buy Order (Curve={crv['norm_curve_avg']:.4f}, AvgFloat={crv['avg_float']:.0f}g): {buy_str}")
                lines.append(f"- **`{cp.name}` Branch ({sk_tag}, {gain_pct:+.1f}% end / {crv_gain_pct:+.1f}% curve vs Blind in `{br_lob}`):** {format_build_line(items, m, closs, cdiv)}")
                lines.append(f"    Buy Order (Curve={crv['norm_curve_avg']:.4f}, AvgFloat={crv['avg_float']:.0f}g): {buy_str}")

    _t_swap = time.perf_counter()
    print("\n" + "=" * 116)
    print("C. PINNED DUAL-COLUMN BINARY UTILITY MATRIX (TRIGGER-OPTIMAL COUNTER SWAPS vs NEUTRAL TAX)")
    print("=" * 116)
    lines.append("\n## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix")

    swap_specs = [
        ("bashdown_tempo", 1),
        ("bashdown_tempo", 2),
        ("bashdown_tempo", 3),
    ]
    swap_tables: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for arch, cp_idx in swap_specs:
        cp, base_b, _, base_closs, base_cdiv, _ = best_paths[arch][cp_idx]
        prev_b = best_paths[arch][cp_idx - 1][1] if cp_idx > 0 else None
        prev_closs = best_paths[arch][cp_idx - 1][3] if cp_idx > 0 else 0
        prev_cstage = best_paths[arch][cp_idx - 1][5] if cp_idx > 0 else 0
        swap_rows = analyze_utility_swaps(model, shop_by_name, base_b, prev_b, prev_closs, prev_cstage, cp, arch, ability_levels=best_ab_levels[arch][cp.name])
        swap_tables[(arch, cp_idx)] = swap_rows
        base_spent = sum(x.cost for x in base_b) + base_closs
        bank_amt = max(0, (cp.budget + base_cdiv) - base_spent)
        bank_note = f"; {base_spent:,}g spent, {bank_amt:,}g banked for next T4" if bank_amt >= 1600 else ""
        title = f"`{arch}` @ `{cp.name}` ({cp.budget:,} base souls{bank_note})"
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
    timer.add_time("  [sub CPU] continuous buy-order DP", tot_cur_s)
    timer.add_time("  [sub CPU] stage 2 continuous timeline", tot_s2_s)
    cpu_beam_s = max(1e-6, tot_rst_s + tot_pol_s + tot_cur_s + tot_s2_s)
    timer.note(
        f"Unique evals: {tot_evals:,} ({tot_evals / cpu_beam_s:,.0f} evals/CPU-s) | "
        f"Cache hits: {tot_hits:,} ({(100.0 * tot_hits / max(1, tot_evals + tot_hits)):.1f}%)"
    )

    # Compute branch-specific swap matrices for all 3 exported in-game builds
    export_swap_tables: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for cp_i in (1, 2, 3):
        export_swap_tables[("balanced", cp_i)] = swap_tables[("bashdown_tempo", cp_i)]
    for tag_k, eval_m, br_arch, br_path, br_lvls in [
        ("spirit_skew", _LobbyScopedModel(model, "spirit_skew"), "bashdown_tempo", branch_results[("bashdown_tempo", "spirit_skew")][0], branch_results[("bashdown_tempo", "spirit_skew")][2]),
        ("gun_skew", _LobbyScopedModel(model, "gun_skew"), "bashdown_tempo", branch_results[("bashdown_tempo", "gun_skew")][0], branch_results[("bashdown_tempo", "gun_skew")][2]),
    ]:
        for cp_i in (1, 2, 3):
            cp_e, base_e, _, _, _, _ = br_path[cp_i]
            prev_e = br_path[cp_i - 1][1]
            prev_l = br_path[cp_i - 1][3]
            prev_cs = br_path[cp_i - 1][5]
            export_swap_tables[(tag_k, cp_i)] = analyze_utility_swaps(
                eval_m, shop_by_name, base_e, prev_e, prev_l, prev_cs, cp_e, br_arch, ability_levels=br_lvls[cp_e.name]
            )

    DOSSIER_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nSaved v9.0 Decision Dossier to {DOSSIER_PATH} ({DOSSIER_PATH.stat().st_size:,} bytes)")
    export_tl_evals = {
        "balanced": best_timeline_evals.get("bashdown_tempo"),
        "spirit_skew": branch_timeline_evals.get(("bashdown_tempo", "spirit_skew")),
        "gun_skew": branch_timeline_evals.get(("bashdown_tempo", "gun_skew")),
    }
    export_tl_visits = {
        "balanced": best_timeline_visits.get("bashdown_tempo"),
        "spirit_skew": branch_timeline_visits.get(("bashdown_tempo", "spirit_skew")),
        "gun_skew": branch_timeline_visits.get(("bashdown_tempo", "gun_skew")),
    }
    _t_exp = time.perf_counter()
    export_ingame_builds(
        model=model,
        shop_by_name=shop_by_name,
        checkpoints=checkpoints,
        best_paths=best_paths,
        best_ab_steps=best_ab_steps,
        best_ab_levels=best_ab_levels,
        branch_results=branch_results,
        swap_tables=export_swap_tables,
        timeline_evals=export_tl_evals,
        timeline_visits=export_tl_visits,
    )
    timer.add_time("4. Build-Editor export + continuous Flex swaps", time.perf_counter() - _t_exp)
    timer.report()


if __name__ == "__main__":
    main()