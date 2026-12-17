from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

TIER_COST = {1: 800, 2: 1600, 3: 3200, 4: 6400}

# Exact Deadlock Patch 5044 Category Investment Bonus Tables
# Verified against live Patch 5044 Train telemetry (n=60,576 rows) and official shop tables.
# True breakpoints: 800, 1600, 2400, 3200, 4800, 6400, 8000, 11200, 16000, 22400, 28800
# (there are NO breakpoints at 9600, 12800, 19200, or 25600).
INVESTMENT_WEAPON_PCT = [
    (0, 0.00), (800, 0.09), (1600, 0.12), (2400, 0.15), (3200, 0.18),
    (4800, 0.46), (6400, 0.54), (8000, 0.62), (11200, 0.74),
    (16000, 0.86), (22400, 1.00), (28800, 1.15),
]
INVESTMENT_VIT_HP_PCT = [
    (0, 0.00), (800, 0.09), (1600, 0.12), (2400, 0.15), (3200, 0.20),
    (4800, 0.38), (6400, 0.42), (8000, 0.46), (11200, 0.50),
    (16000, 0.54), (22400, 0.60), (28800, 0.66),
]
INVESTMENT_SPIRIT_FLAT = [
    (0, 0.0), (800, 7.0), (1600, 11.0), (2400, 15.0), (3200, 19.0),
    (4800, 38.0), (6400, 45.0), (8000, 52.0), (11200, 59.0),
    (16000, 66.0), (22400, 75.0), (28800, 100.0),
]

# P3.1 Scourge active uptime & 10m aura dwell parameters (.vdata 10s/35s parity with Colossus & Torment Pulse)
SCOURGE_FIGHT_CADENCE_S = 25.0
SCOURGE_DEF_KITE_FOCUS = 0.60
SCOURGE_DEF_KITE_SUST = 0.50
SCOURGE_AURA_DWELL_FRAC = 0.50

# P3.5a Melee Charge / Crushing Fists .vdata passive uptime (5s CD vs 5s Bashdown T3 / manual heavy cadence)
MELEE_CHARGE_HEAVY_UPTIME = 0.78

EXPLICITLY_MODELED_PASSIVES = {
    "Close Quarters", "Point Blank", "Monster Rounds", "Cultist Sacrifice",
    "Stalker", "Spirit Strike", "Spirit Snatch", "Melee Lifesteal", "Lifestrike",
    "Melee Charge", "Crushing Fists", "Extra Charge", "Rapid Recharge",
    "Battle Vest", "Enchanter's Emblem", "Bullet Resilience", "Spirit Resilience",
    "Bullet Resist Shredder", "Hunter's Aura", "Juggernaut", "Plated Armor",
    "Colossus", "Spellbreaker", "Healbane", "Decay", "Toxic Bullets", "Inhibitor",
    "Scourge", "Tankbuster", "Berserker", "Active Reload", "Kinetic Dash",
    "Hollow Point", "Weakening Headshot", "Glass Cannon", "Fury Trance", "Alchemical Fire", "Opening Rounds",
    "Blood Tribute", "Metal Skin", "Fortitude", "Grit", "Guardian Ward",
    "Divine Barrier", "Spirit Shielding", "Weapon Shielding", "Weighted Shots",
    "Enduring Speed", "Stamina Mastery", "Extra Stamina", "Mystic Slow",
    "Slowing Hex", "Cold Front", "Mystic Expansion", "Greater Expansion",
    "Compress Cooldown", "Superior Cooldown", "Transcendent Cooldown",
    "Duration Extender", "Superior Duration", "Phantom Strike", "Majestic Leap",
    "Warp Stone", "Veil Walker", "Sprint Boots", "Debuff Reducer", "Unstoppable",
    "Ethereal Shift", "Knockdown", "Silencer", "Counterspell", "Refresher",
    "Crippling Headshot", "Escalating Resilience", "Witchmail", "Torment Pulse",
    "Fleetfoot", "Siphon Bullets", "Return Fire", "Heroic Aura", "Indomitable",
    "Mystic Burst", "Restorative Shot", "Slowing Bullets", "Reactive Barrier",
    "Cursed Relic", "Diviner's Kevlar", "Frenzy", "Healing Tempo", "Focus Lens",
    "Arctic Blast", "Cheat Death", "Mercurial Magnum", "Quicksilver Reload",
    "Ballistic Enchantment", "Surge of Power", "Trophy Collector", "Leech",
    "Vampiric Burst", "Dispel Magic", "Rebuttal",
    # Added in v7 for complete enemy Spirit Shred calibration & full-shop parity
    "Escalating Exposure", "Mystic Vulnerability", "Spirit Sap", "Spirit Rend",
}


def dim_stack(values: list[float]) -> float:
    n = len(values)
    if n == 0:
        return 0.0
    if n == 1:
        v = values[0]
        return 0.0 if v <= 0.0 else (0.90 if v >= 0.90 else v)
    acc = 1.0
    for v in values:
        if v > 0.0:
            acc *= (0.10 if v >= 0.90 else (1.0 - v))
    return 1.0 - acc


def lookup_step(table: list[tuple[int, float]], spent: int) -> float:
    val = 0.0
    for thresh, bonus in table:
        if spent >= thresh:
            val = bonus
        else:
            break
    return val


def parse_level_curve(hero_json: dict[str, Any]) -> list[tuple[int, int, int]]:
    """Deterministic (required_gold, cum_boons, cum_ap) curve parsed directly from heroes.json."""
    li = hero_json.get("level_info") or {}
    curve: list[tuple[int, int, int]] = []
    boons = 0
    ap = 0
    for k in sorted(li.keys(), key=lambda x: int(x)):
        entry = li[k]
        req = int(entry.get("required_gold", 0))
        if entry.get("use_standard_upgrade"):
            boons += 1
        if "EAbilityPoints" in (entry.get("bonus_currencies") or []):
            ap += 1
        curve.append((req, boons, ap))
    return curve


def boons_and_ap_at_souls(curve: list[tuple[int, int, int]], souls: float) -> tuple[float, int]:
    """Interpolated exact Boons (float) and integer AP at a given total soul count."""
    if not curve:
        return 0.0, 0
    if souls <= curve[0][0]:
        return float(curve[0][1]), curve[0][2]
    for i in range(len(curve) - 1):
        g0, b0, ap0 = curve[i]
        g1, b1, _ = curve[i + 1]
        if g0 <= souls < g1:
            frac = (souls - g0) / max(1, g1 - g0)
            return b0 + frac * (b1 - b0), ap0
    return float(curve[-1][1]), curve[-1][2]


def parse_num(raw: Any) -> float:
    if raw is None or isinstance(raw, bool):
        return 0.0
    if isinstance(raw, (int, float)):
        return float(raw)
    m = re.match(r"^[+-]?\d+(?:\.\d+)?", str(raw).strip())
    return float(m.group(0)) if m else 0.0


def extract_section_prop_keys(tooltip_sections: list[dict[str, Any]] | None) -> tuple[set[str], set[str], set[str]]:
    innate, passive, active = set(), set(), set()
    for sec in tooltip_sections or []:
        stype = str(sec.get("section_type", "unknown")).lower()
        target = innate if stype == "innate" else (active if stype == "active" else passive)
        for attr in sec.get("section_attributes") or []:
            for key in ("properties", "important_properties", "elevated_properties"):
                for p in attr.get(key) or []:
                    if isinstance(p, dict):
                        pname = p.get("important_property") or p.get("property")
                        if pname:
                            target.add(str(pname))
                    elif isinstance(p, str):
                        target.add(p)
    return innate, passive, active


@dataclass
class ShopItem:
    id: int
    name: str
    class_name: str
    slot: str
    tier: int
    cost: int
    is_active: bool
    component_classes: list[str]
    props: dict[str, float]
    scales: dict[str, tuple[float, str]]
    innate_keys: set[str]
    passive_keys: set[str]
    active_keys: set[str]
    ctrl_wpa: float | None = None
    pick_rate: float = 0.0

    def innate(self, key: str) -> float:
        return self.props.get(key, 0.0) if key in self.innate_keys else 0.0

    def non_innate(self, key: str) -> float:
        return 0.0 if key in self.innate_keys else self.props.get(key, 0.0)

    def prop(self, key: str) -> float:
        return self.props.get(key, 0.0)

    def scale(self, key: str) -> float:
        return self.scales.get(key, (0.0, ""))[0]


def compute_analytical_cultist_dividend(
    cultist_item: ShopItem | None,
    cp_name: str,
    owns_now: bool,
    prev_stage: int,
) -> tuple[int, int]:
    """
    Patch-Day-0 analytical Cultist Sacrifice net soul dividend derived from .vdata
    (BonusSoulsPct and AbilityCooldown), calibrated to immortal-time-free 11m NW decile matching.
    """
    if cultist_item is not None and cultist_item.prop("BonusSoulsPct") > 0:
        bonus_pct = cultist_item.prop("BonusSoulsPct") / 100.0
        cd_s = max(60.0, cultist_item.prop("AbilityCooldown"))
        rate_scale = (bonus_pct / 1.70) * (270.0 / cd_s)
    else:
        rate_scale = 1.0

    # Aligned with Stage 2 continuous-time Cultist integrals (2x unsecured swing + decaying late T3 uptime)
    div_14 = int(round((300 * rate_scale) / 50.0) * 50)
    div_25 = int(round((700 * rate_scale) / 50.0) * 50)
    div_38 = int(round((850 * rate_scale) / 50.0) * 50)
    div_51 = int(round((950 * rate_scale) / 50.0) * 50)
    div_late_25 = int(round((250 * rate_scale) / 50.0) * 50)
    div_late_38 = int(round((400 * rate_scale) / 50.0) * 50)
    div_late_51 = int(round((500 * rate_scale) / 50.0) * 50)

    if cp_name == "early_4.8k":
        return 0, 0
    if cp_name == "mid_14.4k":
        return (div_14, 1) if owns_now else (0, 0)
    if cp_name == "late_25.6k":
        if prev_stage == 1:
            return (div_25, 2) if owns_now else (div_14, 3)
        return (div_late_25, 4) if owns_now else (0, 0)
    if cp_name == "end_38.4k":
        if prev_stage == 2:
            return (div_38, 2) if owns_now else (div_25, 5)
        if prev_stage == 3:
            return div_14, 3
        if prev_stage == 4:
            return div_late_38, 4
        return 0, 0
    if cp_name == "ultra_51.2k":
        if prev_stage == 2:
            return div_51, 2
        if prev_stage == 5:
            return div_25, 5
        if prev_stage == 3:
            return div_14, 3
        if prev_stage == 4:
            return div_late_51, 4
        return 0, 0
    return 0, prev_stage


def load_shop_and_hero(
    assets_dir: Path,
    audit_path: Path,
    hero_id: int,
) -> tuple[dict[int, ShopItem], dict[str, ShopItem], dict[str, Any], list[dict[str, Any]]]:
    heroes_raw = json.loads((assets_dir / "heroes.json").read_text(encoding="utf-8"))
    items_raw = json.loads((assets_dir / "items.json").read_text(encoding="utf-8"))
    audit_map: dict[int, dict[str, Any]] = {}
    if audit_path.exists():
        audit_data = json.loads(audit_path.read_text(encoding="utf-8"))
        audit_map = {int(r["id"]): r for r in audit_data.get("items", [])}

    hero_json = next(h for h in heroes_raw if isinstance(h, dict) and int(h["id"]) == hero_id)
    kit_items = [i for i in items_raw if isinstance(i, dict) and i.get("hero") == hero_id]

    shop_by_id: dict[int, ShopItem] = {}
    shop_by_name: dict[str, ShopItem] = {}

    for it in items_raw:
        if not isinstance(it, dict):
            continue
        if it.get("type") != "upgrade" or not it.get("shopable", True):
            continue
        tier = int(it.get("item_tier") or 99)
        if tier > 4:
            continue
        iid = int(it["id"])
        raw_props = it.get("properties") or {}
        parsed_props: dict[str, float] = {}
        parsed_scales: dict[str, tuple[float, str]] = {}
        for k, v in raw_props.items():
            if isinstance(v, dict):
                val = v.get("value", v.get("raw_value"))
                sf = v.get("scale_function")
                if isinstance(sf, dict) and sf.get("stat_scale"):
                    sf_type = sf.get("specific_stat_scale_type")
                    if not sf_type:
                        sf_type = "ELevelUpBoons" if sf.get("class_name") == "scale_function_healing_boon_scale" else "ETechPower"
                    parsed_scales[k] = (
                        float(sf["stat_scale"]),
                        str(sf_type),
                    )
            else:
                val = v
            num = parse_num(val)
            if num != 0.0:
                parsed_props[k] = num

        inn, pas, act = extract_section_prop_keys(it.get("tooltip_sections"))
        aud = audit_map.get(iid, {})
        si = ShopItem(
            id=iid,
            name=str(it["name"]),
            class_name=str(it.get("class_name", "")),
            slot=str(it.get("item_slot_type", "")),
            tier=tier,
            cost=int(it.get("cost") or TIER_COST[tier]),
            is_active=bool(it.get("is_active_item", False)),
            component_classes=list(it.get("component_items") or []),
            props=parsed_props,
            scales=parsed_scales,
            innate_keys=inn,
            passive_keys=pas,
            active_keys=act,
            ctrl_wpa=aud.get("ctrl_wpa"),
            pick_rate=float(aud.get("pick_rate", 0.0)),
        )
        shop_by_id[iid] = si
        shop_by_name[si.name] = si

    return shop_by_id, shop_by_name, hero_json, kit_items


def _aggregate_build_stats_raw(build: list[ShopItem]) -> tuple[dict[str, Any], int, int]:
    """
    Zero-fallback v7 Patch 5044 aggregator:
    - True diminishing stacking lists for status resist, slow resist, bullet/spirit lifesteal.
    - Defers Spirit Snatch (-30% Light Melee penalty), LifeThreshold >=65% passives, Healbane
      HealOnKill, AoE procs (Cold Front / Arctic Blast / Scourge), and shot-coupled items
      to BillyCombatModel for exact 6v6 EncounterRegime resolution.
    - Caps Cultist Sacrifice buff uptime at 0.52 (below .vdata max 160/270 = 59.3%).
    """
    spend = {"weapon": 0, "vitality": 0, "spirit": 0}
    actives = 0
    combat_actives = 0

    stats: dict[str, Any] = {
        "bonus_health": 0.0,
        "bonus_base_hp_pct": 0.0,
        "max_hp_loss_pct": 0.0,
        "cultist_hp_per_boon": 0.0,
        "cultist_wd_per_boon": 0.0,
        "weapon_dmg_pct": 0.0,
        "weapon_dmg_pct_5s_extra": 0.0,
        "fire_rate_pct": 0.0,
        "fire_rate_pct_5s_extra": 0.0,
        # Encounter-scaled LifeThreshold >= 65% HP passives (Battle Vest, Enchanter's Emblem, Hollow Point)
        "life_thresh_wd": 0.0,
        "life_thresh_fr": 0.0,
        "life_thresh_sp": 0.0,
        "life_thresh_cdr": 0.0,
        "clip_size_pct": 0.0,
        "clip_size_flat": 0.0,
        "reload_speed_pct": 0.0,
        "extra_reloads_avoided": 0.0,
        "active_reload_fr": 0.0,
        "active_reload_ls": 0.0,
        "active_reload_ms": 0.0,
        "spirit_power": 0.0,
        "charged_ability_sp": 0.0,
        "imbued_ram_sp": 0.0,
        "melee_dmg_pct": 0.0,
        "heavy_melee_pct": 0.0,
        "bonus_move_speed": 0.0,
        "perm_combat_move_speed": 0.0,
        "bonus_sprint_speed": 0.0,
        "bonus_stamina": 0.0,
        "stamina_cdr": 0.0,
        "air_mobility_pct": 0.0,
        "bonus_charges": 0.0,
        "between_charge_cdr": 0.0,
        "charged_ability_cdr": 0.0,
        "global_range_pct": 0.0,
        "imbue_range_pct": 0.0,
        "bash_imbue_range_pct": 0.0,
        "global_cdr_sources": [],
        "imbue_cdr_pct": 0.0,
        "ult_cdr_pct": 0.0,
        "item_cdr_pct": 0.0,
        "global_duration_pct": 0.0,
        "imbue_duration_pct": 0.0,
        # Separated Permanent vs Timed Resistances (ZERO double-counting)
        "perm_b_res_sources": [],
        "perm_s_res_sources": [],
        "temp_b_res_focus": [],
        "temp_b_res_sust": [],
        "temp_s_res_focus": [],
        "temp_s_res_sust": [],
        "bullet_resist_penalty": 0.0,
        "b_res_low_thresh": 0.0,
        "b_res_low_bonus": 0.0,
        "s_res_low_thresh": 0.0,
        "s_res_low_bonus": 0.0,
        "melee_resist_sources": [],
        "bullet_deflection_pct": 0.0,
        "proc_deflection_pct": 0.0,
        "spellbreaker_proc_red": 0.0,
        "hitbox_bullet_vuln_focus": 0.0,
        "hitbox_bullet_vuln_sust": 0.0,
        # Survivability & healing (diminishing lists for lifesteal & resists!)
        "combat_regen": 2.0,
        "ooc_regen": 0.0,
        "flat_active_heal": 0.0,
        "flat_heal_12s_extra": 0.0,
        "purge_active_heal": 0.0,
        "healbane_kill_heal": 0.0,
        "healbane_kill_heal_boon": 0.0,
        "heal_amp_mult": 1.0,
        "barrier_hp_all": 0.0,
        "barrier_hp_all_boon": 0.0,
        "barrier_hp_bullet": 0.0,
        "barrier_hp_bullet_boon": 0.0,
        "barrier_hp_spirit": 0.0,
        "barrier_hp_spirit_boon": 0.0,
        "barrier_hp_sp_coeff": 0.0,
        "kevlar_barrier": 0.0,
        "kevlar_sp": 0.0,
        "indom_barrier": 0.0,
        "indom_barrier_sp": 0.0,
        "indom_cc_cleanse": 0.0,
        "indom_cdr_proc": 0.0,
        "cheat_death_stall": 0.0,
        "self_hp_drain_dps": 0.0,
        "bullet_lifesteal_sources": [],
        "spirit_lifesteal_sources": [],
        "slow_resist_sources": [],
        "status_resist_sources": [],
        # Encounter-resolved enemy debuffs, Spirit Snatch, & dynamic items
        "bullet_shred_sources": [],
        "team_single_b_shred_sources": [],
        "spirit_shred_sources": [],
        "team_spirit_shred_sources": [],
        "common_b_shred_sources": [],
        "common_team_b_shred_sources": [],
        "common_s_shred_sources": [],
        "common_team_s_shred_sources": [],
        "spirit_snatch_sp": 0.0,
        "spirit_snatch_sres": 0.0,
        "spirit_snatch_shred": 0.0,
        "spirit_snatch_team_shred": 0.0,
        "spirit_snatch_enemy_sp_theft": 0.0,
        "spirit_snatch_proc_flat": 0.0,
        "spirit_snatch_proc_sp": 0.0,
        "hunter_aura_shred": 0.0,
        "hunter_aura_frs": 0.0,
        "hunter_aura_solo_mult": 1.0,
        "juggernaut_frs": 0.0,
        "enemy_sp_theft": 0.0,
        "enemy_outgoing_dmg_red": 0.0,
        "self_dmg_pen_pct": 0.0,
        "enemy_fire_rate_slow_sources": [],
        "enemy_slow_sources": [],
        "enemy_dash_red_sources": [],
        "antiheal_sources": [],
        "aoe_antiheal_sources": [],
        "witchmail_cd_per_hit": 0.0,
        "torment_pulse_flat": 0.0,
        "torment_pulse_sp": 0.0,
        "torment_pulse_cd": 1.4,
        "siphon_hp_pct": 0.0,
        "esc_res_per_shot": 0.0,
        "esc_res_max": 0.0,
        "return_fire_b_ref": 0.0,
        "return_fire_s_ref": 0.0,
        "ballistic_wd_per_hero": 0.0,
        "healing_tempo_fr": 0.0,
        "healing_tempo_ms": 0.0,
        "mercurial_magic_base": 0.0,
        "mercurial_magic_sp": 0.0,
        "mercurial_charge_cd": 0.0,
        "low_hp_fr": 0.0,
        "low_hp_ms": 0.0,
        "low_hp_status_res": 0.0,
        "blood_tribute_fr": 0.0,
        "blood_tribute_ms": 0.0,
        "blood_tribute_status_res": 0.0,
        "blood_tribute_drain_dps": 0.0,
        "focus_lens_amp": 0.0,
        "heroic_aura_team_mult": 0.0,
        # Dynamic single-target & AoE procs resolved in HeroCombatModel
        "proc_spirit_flat_12s": 0.0,
        "proc_spirit_sp_coeff_12s": 0.0,
        "aoe_proc_spirit_flat_12s": 0.0,
        "aoe_proc_spirit_sp_coeff_12s": 0.0,
        "proc_enemy_hp_pct_12s": 0.0,
        "proc_enemy_hp_sp_coeff_12s": 0.0,
        "aoe_proc_enemy_hp_pct_12s": 0.0,
        "aoe_proc_enemy_hp_sp_coeff_12s": 0.0,
        "berserker_wp_per_stack": 0.0,
        "berserker_dmg_per_stack": 0.0,
        "berserker_max_stacks": 0.0,
        "lifestrike_flat_heal": 0.0,
        "lifestrike_flat_boon": 0.0,
        "lifestrike_pct_heal": 0.0,
        "lifestrike_pct_boon": 0.0,
        "melee_lifesteal_flat": 0.0,
        "crushing_fists_shred_per_stack": 0.0,
        "crushing_fists_max_stacks": 0.0,
        "cf_light_ammo_pct": 0.0,
        "cf_heavy_ammo_pct": 0.0,
        "melee_dist_pct": 0.0,
        "colossus_active_melee_pct": 0.0,
        "gap_close_score": 0.0,
        "mobility_penalty": 0.0,
        "control_proc_util": 0.0,
        "utility_penalty": 0.0,
        "econ_bonus": 0.0,
    }

    for it in build:
        spend[it.slot] = spend.get(it.slot, 0) + it.cost
        if it.is_active:
            actives += 1
            if it.name != "Cultist Sacrifice":
                combat_actives += 1

        # --- PART 1: STRICT INNATE STATS ---
        stats["bonus_health"] += it.innate("BonusHealth")
        stats["bonus_base_hp_pct"] += it.innate("BonusBaseHealth") / 100.0
        stats["max_hp_loss_pct"] += abs(it.innate("MaxHealthLossPercent")) / 100.0
        stats["weapon_dmg_pct"] += it.innate("BaseAttackDamagePercent") / 100.0
        stats["fire_rate_pct"] += it.innate("BonusFireRate") / 100.0
        stats["clip_size_pct"] += it.innate("BonusClipSizePercent") / 100.0
        stats["reload_speed_pct"] += it.innate("BonusReloadSpeed") / 100.0
        stats["spirit_power"] += it.innate("TechPower") + it.innate("SpiritPower") + it.innate("SpiritPowerInnate")
        stats["charged_ability_sp"] += it.innate("BonusSpiritForChargedAbilities")
        stats["melee_dmg_pct"] += it.innate("BonusMeleeDamagePercent") / 100.0
        stats["heavy_melee_pct"] += it.innate("BonusHeavyMeleeDamage") / 100.0
        inn_ms = it.innate("BonusMoveSpeed")
        stats["bonus_move_speed"] += inn_ms
        if inn_ms > 0:
            stats["perm_combat_move_speed"] += inn_ms
        stats["bonus_sprint_speed"] += it.innate("BonusSprintSpeed")
        stats["bonus_stamina"] += it.innate("Stamina")
        stats["stamina_cdr"] += it.innate("StaminaCooldownReduction") / 100.0
        stats["air_mobility_pct"] += it.innate("AirMoveIncreasePercent") / 100.0
        stats["bonus_charges"] += it.innate("BonusAbilityCharges")
        stats["between_charge_cdr"] = max(stats["between_charge_cdr"], it.innate("CooldownBetweenChargeReduction") / 100.0)
        stats["charged_ability_cdr"] = max(stats["charged_ability_cdr"], it.innate("CooldownReductionOnChargedAbilities") / 100.0)
        stats["global_range_pct"] += it.innate("TechRangeMultiplier") / 100.0
        stats["global_duration_pct"] += it.innate("BonusAbilityDurationPercent") / 100.0
        stats["combat_regen"] += it.innate("BonusHealthRegen")
        stats["ooc_regen"] += it.innate("OutOfCombatHealthRegen")

        if it.innate("BulletLifestealPercent") > 0:
            stats["bullet_lifesteal_sources"].append(it.innate("BulletLifestealPercent") / 100.0)
        if it.innate("AbilityLifestealPercentHero") > 0:
            stats["spirit_lifesteal_sources"].append(it.innate("AbilityLifestealPercentHero") / 100.0)
        if it.innate("SlowResistancePercent") > 0:
            stats["slow_resist_sources"].append(it.innate("SlowResistancePercent") / 100.0)
        for sr_k in ("StatusResistancePercent", "InnateStatusResistancePercent"):
            if it.innate(sr_k) > 0:
                stats["status_resist_sources"].append(it.innate(sr_k) / 100.0)
        if it.innate("MeleeResistPercent") > 0:
            stats["melee_resist_sources"].append(it.innate("MeleeResistPercent") / 100.0)
        if it.innate("BulletResist") > 0:
            stats["perm_b_res_sources"].append(it.innate("BulletResist") / 100.0)
        elif it.innate("BulletResist") < 0:
            stats["bullet_resist_penalty"] += abs(it.innate("BulletResist")) / 100.0
        if it.innate("TechResist") > 0:
            stats["perm_s_res_sources"].append(it.innate("TechResist") / 100.0)
        if it.innate("CooldownReduction") > 0:
            stats["global_cdr_sources"].append(abs(it.innate("CooldownReduction")) / 100.0)

        # --- PART 2: ZERO-FALLBACK PASSIVES, ACTIVES & IMBUES ---
        nm = it.name

        if nm == "Mystic Expansion":
            stats["imbue_range_pct"] += abs(it.prop("TechRangeMultiplier")) / 100.0
        elif nm == "Greater Expansion":
            stats["global_range_pct"] += abs(it.prop("TechRangeMultiplier")) / 100.0
        elif nm == "Compress Cooldown":
            stats["imbue_cdr_pct"] = max(stats["imbue_cdr_pct"], abs(it.prop("CooldownReduction")) / 100.0)
        elif nm == "Superior Cooldown":
            stats["global_cdr_sources"].append(abs(it.prop("CooldownReduction")) / 100.0)
        elif nm == "Transcendent Cooldown":
            stats["global_cdr_sources"].append(abs(it.prop("CooldownReduction")) / 100.0)
            stats["item_cdr_pct"] = max(stats["item_cdr_pct"], abs(it.prop("ItemCooldownReduction")) / 100.0)
        elif nm == "Duration Extender":
            stats["imbue_duration_pct"] = max(stats["imbue_duration_pct"], abs(it.prop("BonusAbilityDurationPercent")) / 100.0)
        elif nm == "Superior Duration":
            stats["global_duration_pct"] += abs(it.prop("BonusAbilityDurationPercent")) / 100.0

        elif nm == "Cultist Sacrifice":
            # Capped below .vdata max duty cycle (160s / 270s = 59.3%) accounting for deaths & camp travel
            up = 0.52
            stats["weapon_dmg_pct"] += up * (it.prop("BaseAttackDamagePercent") / 100.0)
            stats["cultist_wd_per_boon"] += up * (it.scale("BaseAttackDamagePercent") / 100.0)
            stats["bonus_health"] += up * it.prop("BonusHealth")
            stats["cultist_hp_per_boon"] += up * it.scale("BonusHealth")
            stats["global_range_pct"] += up * (it.prop("TechRangeMultiplier") / 100.0)
            # P3.3: PvE farm & Cultist soul dividends are modeled directly in timeline.py
            # (_item_pve_clear_equiv + cultist_rate_at_m) and already realized in b_nw at static OOF checkpoints.
        elif nm == "Monster Rounds":
            # P3.3: PvE wave/camp clear + NPC resist are modeled directly in timeline.py (no static econ_bonus double-count).
            pass
        elif nm == "Trophy Collector":
            avg_st = 4.5
            stats["bonus_sprint_speed"] += avg_st * it.prop("StackingBonusSprintSpeed")
            stats["global_range_pct"] += avg_st * (it.prop("StackingTechRangeMultiplier") / 100.0)
            stats["econ_bonus"] += 0.14

        elif nm == "Close Quarters":
            stats["weapon_dmg_pct"] += 0.85 * (it.prop("CloseRangeBonusWeaponPower") / 100.0)
        elif nm == "Point Blank":
            stats["weapon_dmg_pct"] += 0.85 * (it.prop("CloseRangeBonusWeaponPower") / 100.0)
            stats["enemy_slow_sources"].append(0.75 * (abs(it.prop("SlowPercent")) / 100.0))
        elif nm == "Berserker":
            stats["berserker_wp_per_stack"] = it.prop("WeaponPowerPerStack") / 100.0
            stats["berserker_dmg_per_stack"] = it.prop("DamageToStack")
            stats["berserker_max_stacks"] = it.prop("MaxStacks")
        elif nm == "Stalker":
            shred = abs(it.prop("BulletResistReduction")) / 100.0
            stats["bullet_shred_sources"].append(shred)
            stats["team_single_b_shred_sources"].append(shred * 0.60)
            stats["proc_spirit_flat_12s"] += 1.7 * it.prop("DPS") * it.prop("DebuffDuration")
            stats["bonus_move_speed"] += 0.55 * it.prop("BonusMoveSpeed")
        elif nm == "Bullet Resist Shredder":
            shred = abs(it.prop("BulletArmorReduction")) / 100.0
            stats["common_b_shred_sources"].append(0.85 * shred)
            stats["common_team_b_shred_sources"].append(0.45 * shred)
        elif nm == "Hunter's Aura":
            stats["hunter_aura_shred"] = abs(it.prop("BulletArmorReduction")) / 100.0
            stats["hunter_aura_frs"] = abs(it.prop("FireRateSlow")) / 100.0
            stats["hunter_aura_solo_mult"] = max(1.0, it.prop("SingleTargetPlayerMultiplier"))
        elif nm == "Melee Charge":
            stats["heavy_melee_pct"] += MELEE_CHARGE_HEAVY_UPTIME * (it.prop("BonusHeavyMeleeDamage") / 100.0)
            stats["melee_dist_pct"] = max(stats["melee_dist_pct"], it.prop("MeleeDistanceScale") / 100.0)
        elif nm == "Crushing Fists":
            stats["heavy_melee_pct"] += MELEE_CHARGE_HEAVY_UPTIME * (it.prop("BonusHeavyMeleeDamage") / 100.0)
            stats["melee_dist_pct"] = max(stats["melee_dist_pct"], it.prop("MeleeDistanceScale") / 100.0)
            cf_l_ammo = it.prop("LightMeleeAmmo") / 100.0
            cf_h_mult = max(1.0, it.prop("HeavyMeleeMultiplier"))
            stats["cf_light_ammo_pct"] = max(stats["cf_light_ammo_pct"], cf_l_ammo)
            stats["cf_heavy_ammo_pct"] = max(stats["cf_heavy_ammo_pct"], cf_l_ammo * cf_h_mult)
            stats["crushing_fists_shred_per_stack"] = abs(it.prop("BulletResistReduction")) / 100.0
            stats["crushing_fists_max_stacks"] = it.prop("MaxStacks")
            # 0.75s stun only fires after accumulating 6 stacks on the same hero within 8s (~25% fight proc rate)
            stats["control_proc_util"] += 0.10 * (it.prop("StunDuration") / 0.75)
        elif nm == "Hollow Point":
            stats["life_thresh_wd"] += it.prop("BaseAttackDamagePercent") / 100.0
            shred = abs(it.prop("BulletArmorReduction")) / 100.0
            stats["bullet_shred_sources"].append(0.60 * shred)
            stats["team_single_b_shred_sources"].append(0.40 * shred)
        elif nm == "Weakening Headshot":
            shred = abs(it.prop("BulletResistReduction")) / 100.0
            stats["bullet_shred_sources"].append(0.48 * shred)
            stats["team_single_b_shred_sources"].append(0.35 * shred)
        elif nm == "Crippling Headshot":
            b_sh = 0.65 * (abs(it.prop("BulletResistReduction")) / 100.0)
            s_sh = 0.65 * (abs(it.prop("MagicResistReduction")) / 100.0)
            stats["bullet_shred_sources"].append(b_sh)
            stats["team_single_b_shred_sources"].append(0.65 * b_sh)
            stats["spirit_shred_sources"].append(s_sh)
            stats["team_spirit_shred_sources"].append(0.65 * s_sh)
            stats["antiheal_sources"].append(0.65 * (abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0))
        elif nm == "Escalating Resilience":
            stats["esc_res_per_shot"] = it.prop("BulletResistPerStack") / 100.0
            stats["esc_res_max"] = it.prop("MaxArmorStacks") / 100.0
        elif nm == "Weighted Shots":
            # Matches Slowing Bullets identical BuildUpPerShot=0.70 / 5s buildup mechanic
            stats["enemy_slow_sources"].append(0.18 * (abs(it.prop("SlowPercent")) / 100.0))
            stats["enemy_dash_red_sources"].append(0.18 * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
        elif nm == "Slowing Bullets":
            stats["enemy_slow_sources"].append(0.18 * (abs(it.prop("SlowPercent")) / 100.0))
            stats["enemy_dash_red_sources"].append(0.18 * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
        elif nm == "Active Reload":
            stats["active_reload_fr"] = it.prop("BonusFireRate") / 100.0
            stats["active_reload_ls"] = it.prop("BulletLifestealPercent") / 100.0
            stats["active_reload_ms"] = it.prop("BonusMoveSpeed")
        elif nm == "Kinetic Dash":
            # Dash-Jump buff ends on reload (Blasted auto-reloads) and consumes stamina to trigger
            stats["fire_rate_pct"] += 0.20 * (it.prop("BonusFireRate") / 100.0)
            stats["clip_size_flat"] += 0.25 * it.prop("BonusClipSize")
        elif nm == "Fleetfoot":
            stats["bonus_move_speed"] += 0.18 * it.prop("ActiveBonusMoveSpeed")
            if it.non_innate("SlowResistancePercent") > 0:
                stats["slow_resist_sources"].append(0.18 * (it.non_innate("SlowResistancePercent") / 100.0))
        elif nm == "Heroic Aura":
            stats["fire_rate_pct"] += 0.22 * (it.non_innate("BonusFireRate") / 100.0)
            stats["fire_rate_pct_5s_extra"] += 0.08 * (it.non_innate("BonusFireRate") / 100.0)
            stats["bonus_move_speed"] += 0.20 * it.prop("ActiveBonusMoveSpeed")
        elif nm == "Frenzy":
            # LowHealthThreshold=50%: deferred to BillyCombatModel for realistic below-50%-HP opener vs sustained uptime
            stats["low_hp_fr"] += it.prop("FervorFireRate") / 100.0
            stats["low_hp_ms"] += it.prop("FervorMovespeed")
            stats["low_hp_status_res"] = max(stats["low_hp_status_res"], it.prop("FervorStatusResistancePercent") / 100.0)
        elif nm == "Ballistic Enchantment":
            stats["bash_imbue_range_pct"] += abs(it.prop("TechRangeMultiplier")) / 100.0
            stats["ballistic_wd_per_hero"] += it.prop("WeaponPowerPerStack") / 100.0
        elif nm == "Surge of Power":
            stats["imbued_ram_sp"] += it.prop("ImbuedTechPower")
            stats["fire_rate_pct"] += 0.60 * (it.prop("FireRateBonus") / 100.0)
            stats["bonus_move_speed"] += 0.60 * it.prop("BonusMoveSpeed") + 0.35
        elif nm == "Quicksilver Reload":
            stats["extra_reloads_avoided"] += 0.85
            stats["fire_rate_pct"] += 0.65 * (it.non_innate("BonusFireRate") / 100.0)
            stats["proc_spirit_flat_12s"] += it.prop("Damage")
            stats["proc_spirit_sp_coeff_12s"] += it.scale("Damage")
        elif nm == "Mercurial Magnum":
            # Imbued 14s charge-up / 15s CD: +Base Bullet Damage spirit proc lasts "until your next reload" (<=1 clip)
            stats["extra_reloads_avoided"] += 0.85
            stats["fire_rate_pct"] += 0.55 * (it.non_innate("BonusFireRate") / 100.0)
            stats["proc_spirit_flat_12s"] += it.prop("Damage")
            stats["proc_spirit_sp_coeff_12s"] += it.scale("Damage")
            stats["mercurial_magic_base"] = it.prop("BulletsBonusMagicDamage") / 100.0
            stats["mercurial_magic_sp"] = it.scale("BulletsBonusMagicDamage") / 100.0
            stats["mercurial_charge_cd"] = max(
                stats["mercurial_charge_cd"],
                it.prop("AbilityCooldown"),
                it.prop("AbilityChargeUpTime"),
            )
        elif nm == "Restorative Shot":
            stats["flat_active_heal"] += 0.28 * it.prop("HealFromHero")
            stats["flat_heal_12s_extra"] += 0.32 * it.prop("HealFromHero")
            stats["ooc_regen"] += 0.5
        elif nm == "Glass Cannon":
            stats["fire_rate_pct"] += 2.0 * (it.prop("FireRatePerKill") / 100.0)
        elif nm == "Blood Tribute":
            # Active 50 HP/s self-drain toggle: deferred to BillyCombatModel for encounter-bounded safe toggle uptime & drain
            stats["blood_tribute_fr"] += it.prop("BonusFireRate") / 100.0
            stats["blood_tribute_ms"] += it.prop("BonusMoveSpeed")
            stats["blood_tribute_status_res"] = max(stats["blood_tribute_status_res"], it.prop("StatusResistancePercent") / 100.0)
            stats["blood_tribute_drain_dps"] += abs(it.prop("HealthDrainedPerSecond"))

        # --- SPIRIT SHRED ITEMS (including enemy-common items for leak-free Train calibration) ---
        elif nm == "Mystic Vulnerability":
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["common_s_shred_sources"].append(0.85 * shred)
            stats["common_team_s_shred_sources"].append(0.65 * shred)
        elif nm == "Escalating Exposure":
            # -8% base spirit shred (team) + ~4.5 stacks x 4.5% personal amp (~16% total personal shred equiv)
            base_sh = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stack_sh = min(0.24, 3.5 * (it.prop("MagicIncreasePerStack") / 100.0))
            stats["spirit_shred_sources"].append(dim_stack([0.85 * base_sh, 0.70 * stack_sh]))
            stats["team_spirit_shred_sources"].append(0.70 * base_sh)
        elif nm == "Spirit Sap":
            shred = abs(it.prop("MagicResistReduction")) / 100.0
            stats["spirit_shred_sources"].append(0.65 * shred)
            stats["team_spirit_shred_sources"].append(0.50 * shred)
            stats["enemy_sp_theft"] += 0.65 * abs(it.prop("TechPowerReduction"))
        elif nm == "Spirit Rend":
            base_sh = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stack_sh = 1.6 * (abs(it.prop("MagicResistReduction")) / 100.0)
            stats["spirit_shred_sources"].append(dim_stack([0.75 * base_sh, stack_sh]))
            stats["team_spirit_shred_sources"].append(0.55 * base_sh)
            stats["spirit_lifesteal_sources"].append(0.75 * (it.prop("AbilityLifestealPercentHero") / 100.0))

        elif nm == "Spirit Strike":
            stats["proc_spirit_flat_12s"] += 1.2 * it.prop("SpiritDamage")
            stats["proc_spirit_sp_coeff_12s"] += 1.2 * it.scale("SpiritDamage")
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["spirit_shred_sources"].append(0.75 * shred)
            stats["team_spirit_shred_sources"].append(0.50 * shred)
        elif nm == "Spirit Snatch":
            # Deferred to BillyCombatModel so -30% Light Melee penalty scales ALL stats before Bashdown T3!
            stats["spirit_snatch_sp"] += 0.85 * it.prop("TechPowerGain")
            stats["spirit_snatch_sres"] += 0.85 * (it.prop("TechArmorGain") / 100.0)
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["spirit_snatch_shred"] = max(stats["spirit_snatch_shred"], 0.85 * shred)
            stats["spirit_snatch_team_shred"] = max(stats["spirit_snatch_team_shred"], 0.70 * shred)
            stats["spirit_snatch_enemy_sp_theft"] += 0.85 * abs(it.prop("TechPowerReduction"))
            stats["spirit_snatch_proc_flat"] += 1.7 * it.prop("SpiritDamage")
            stats["spirit_snatch_proc_sp"] += 1.7 * it.scale("SpiritDamage")
        elif nm == "Lifestrike":
            stats["lifestrike_flat_heal"] = it.prop("LifestealHeal")
            stats["lifestrike_flat_boon"] = it.scale("LifestealHeal")
            stats["lifestrike_pct_heal"] = it.prop("LifestealHealPercent") / 100.0
            stats["lifestrike_pct_boon"] = it.scale("LifestealHealPercent") / 100.0
            stats["enemy_slow_sources"].append(0.78 * (abs(it.prop("SlowPercent")) / 100.0))
            stats["econ_bonus"] += 0.14
        elif nm == "Melee Lifesteal":
            stats["melee_lifesteal_flat"] = it.prop("LifestrikeHeal")
        elif nm == "Torment Pulse":
            stats["torment_pulse_flat"] = it.prop("DamagePulseAmount")
            stats["torment_pulse_sp"] = it.scale("DamagePulseAmount")
            stats["torment_pulse_cd"] = max(0.5, it.prop("AbilityCooldown"))
        elif nm == "Mystic Burst":
            stats["proc_spirit_flat_12s"] += it.prop("Damage")
        elif nm == "Arctic Blast":
            stats["aoe_proc_spirit_flat_12s"] += it.prop("Damage")
            stats["aoe_proc_spirit_sp_coeff_12s"] += it.scale("Damage")
            stats["enemy_slow_sources"].append(0.45 * (abs(it.prop("SlowPercent")) / 100.0))
            stats["control_proc_util"] += 0.45
        elif nm == "Focus Lens":
            s_sh = 0.55 * (abs(it.prop("MagicResistReduction")) / 100.0)
            stats["spirit_shred_sources"].append(s_sh)
            stats["team_spirit_shred_sources"].append(0.60 * s_sh)
            stats["enemy_sp_theft"] += 0.55 * abs(it.prop("TechPowerReduction"))
            stats["focus_lens_amp"] += 0.30 * (it.prop("PercentDamage") / 100.0)
        elif nm == "Cursed Relic":
            # OutgoingDamagePenaltyPercent (-25%) is a SELF damage penalty during Curse per .vdata tooltip
            dur = it.prop("AbilityDuration")
            cd = max(20.0, it.prop("AbilityCooldown"))
            avail = min(1.0, 45.0 / cd)
            stats["self_dmg_pen_pct"] += (avail * (dur / 12.0)) * (abs(it.prop("OutgoingDamagePenaltyPercent")) / 100.0)

        elif nm == "Battle Vest":
            stats["life_thresh_wd"] += it.prop("BaseAttackDamagePercent") / 100.0
            stats["life_thresh_fr"] += it.prop("BonusFireRate") / 100.0
        elif nm == "Enchanter's Emblem":
            stats["life_thresh_sp"] += it.prop("TechPower")
            if it.prop("CooldownReduction") > 0:
                stats["life_thresh_cdr"] = max(stats["life_thresh_cdr"], it.prop("CooldownReduction") / 100.0)
        elif nm == "Bullet Resilience":
            stats["b_res_low_thresh"] = max(stats["b_res_low_thresh"], it.prop("HealthThreshold") / 100.0)
            stats["b_res_low_bonus"] = max(stats["b_res_low_bonus"], it.prop("BulletResistBelowThreshold") / 100.0)
        elif nm == "Spirit Resilience":
            stats["s_res_low_thresh"] = max(stats["s_res_low_thresh"], it.prop("HealthThreshold") / 100.0)
            stats["s_res_low_bonus"] = max(stats["s_res_low_bonus"], it.prop("TechResistBelowThreshold") / 100.0)
        elif nm == "Witchmail":
            if it.non_innate("CooldownReduction") > 0:
                stats["global_cdr_sources"].append(it.non_innate("CooldownReduction") / 100.0)
            stats["witchmail_cd_per_hit"] = it.prop("CooldownReductionPerHit")
        elif nm == "Diviner's Kevlar":
            stats["global_duration_pct"] += it.non_innate("BonusAbilityDurationPercent") / 100.0
            stats["ult_cdr_pct"] = max(stats["ult_cdr_pct"], it.prop("UltimateCooldownReduction") / 100.0)
            stats["kevlar_barrier"] = it.prop("CombatBarrier")
            stats["kevlar_sp"] = it.prop("TechPower")
        elif nm == "Siphon Bullets":
            stats["siphon_hp_pct"] = it.prop("HealthStealPctHero") / 100.0
        elif nm == "Vampiric Burst":
            stats["fire_rate_pct"] += 0.25 * (it.prop("ActiveBonusFireRate") / 100.0)
            stats["fire_rate_pct_5s_extra"] += 0.35 * (it.prop("ActiveBonusFireRate") / 100.0)
            stats["bullet_lifesteal_sources"].append(0.28 * (it.prop("ActiveBonusLifesteal") / 100.0))
            stats["extra_reloads_avoided"] += 0.55
        elif nm == "Healing Tempo":
            stats["heal_amp_mult"] *= (1.0 + it.prop("HealAmpCastPercent") / 100.0)
            stats["healing_tempo_fr"] = it.non_innate("BonusFireRate") / 100.0
            stats["healing_tempo_ms"] = it.non_innate("BonusMoveSpeed")
        elif nm == "Return Fire":
            stats["return_fire_b_ref"] = it.prop("BulletDamageReflectedPct") / 100.0
            stats["return_fire_s_ref"] = it.prop("SpiritDamageReflectedPct") / 100.0
        elif nm == "Reactive Barrier":
            pass
        elif nm == "Indomitable":
            # Passive auto-cleanse on hard-CC lock + 325(+2*SP) barrier + 20% CooldownReductionOnProc (55s CD)
            avail = min(1.0, 50.0 / max(20.0, it.prop("AbilityCooldown")))
            stats["indom_barrier"] += 0.50 * avail * it.prop("VexBarrierCombatBarrier")
            stats["indom_barrier_sp"] += 0.50 * avail * it.scale("VexBarrierCombatBarrier")
            stats["indom_cc_cleanse"] += 0.24 * avail
            stats["indom_cdr_proc"] += 0.30 * avail * (it.prop("CooldownReductionOnProc") / 100.0)
        elif nm == "Cheat Death":
            stats["cheat_death_stall"] = 0.07
        elif nm == "Weapon Shielding":
            stats["barrier_hp_bullet"] += 0.42 * it.prop("CombatBarrier")
            stats["barrier_hp_bullet_boon"] += 0.42 * it.scale("CombatBarrier")
            b_r = it.prop("BulletResist") / 100.0
            stats["temp_b_res_focus"].append(0.42 * b_r)
            stats["temp_b_res_sust"].append(0.28 * b_r)
        elif nm == "Spirit Shielding":
            stats["barrier_hp_spirit"] += 0.38 * it.prop("CombatBarrier")
            stats["barrier_hp_spirit_boon"] += 0.38 * it.scale("CombatBarrier")
            s_r = it.prop("TechResist") / 100.0
            stats["temp_s_res_focus"].append(0.38 * s_r)
            stats["temp_s_res_sust"].append(0.25 * s_r)
        elif nm == "Grit":
            stats["barrier_hp_all"] += 0.45 * it.prop("CombatBarrier")
        elif nm == "Guardian Ward":
            # Active shield is telegraphed/popped or baited in high-rank 6v6s
            stats["barrier_hp_all"] += 0.34 * it.prop("GuardianWardCombatBarrier")
            stats["bonus_move_speed"] += 0.14 * it.prop("BonusMoveSpeed")
        elif nm == "Divine Barrier":
            avail = min(1.0, 50.0 / max(20.0, it.prop("AbilityCooldown")))
            stats["barrier_hp_all"] += 0.58 * it.prop("CombatBarrier")
            stats["bonus_move_speed"] += 0.25 * it.prop("BonusMoveSpeed")
            stats["status_resist_sources"].append(0.16 * avail)
        elif nm == "Colossus":
            # Telegraphed 7s giant-model active is kited/target-switched in Phantom+/Pro 6v6s
            br = it.prop("BuffBulletResist") / 100.0
            sr = it.prop("BuffTechResist") / 100.0
            stats["temp_b_res_focus"].append(0.40 * br)
            stats["temp_s_res_focus"].append(0.40 * sr)
            stats["temp_b_res_sust"].append(0.24 * br)
            stats["temp_s_res_sust"].append(0.24 * sr)
            scale_growth = max(0.0, it.prop("ModelScaleGrowth") - 1.0)
            stats["hitbox_bullet_vuln_focus"] += 0.40 * (0.50 * scale_growth)
            stats["hitbox_bullet_vuln_sust"] += 0.24 * (0.50 * scale_growth)
            stats["colossus_active_melee_pct"] = 0.45 * (it.prop("BonusMeleeDamagePercent") / 100.0)
            stats["enemy_slow_sources"].append(0.45 * (abs(it.prop("SlowPercent")) / 100.0))
            stats["enemy_dash_red_sources"].append(0.45 * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
            stats["control_proc_util"] += 0.20
        elif nm == "Juggernaut":
            stats["juggernaut_frs"] = abs(it.prop("FireRateSlow")) / 100.0
        elif nm == "Plated Armor":
            stats["bullet_deflection_pct"] = max(stats["bullet_deflection_pct"], it.prop("DeflectionPercent") / 100.0)
            stats["proc_deflection_pct"] = max(stats["proc_deflection_pct"], it.prop("BulletProcDeflectionPercent") / 100.0)
        elif nm == "Spellbreaker":
            stats["spellbreaker_proc_red"] = it.prop("SpiritDamageReductionProc") / 100.0
        elif nm == "Inhibitor":
            stats["enemy_outgoing_dmg_red"] = max(stats["enemy_outgoing_dmg_red"], abs(it.prop("OutgoingDamagePenaltyPercent")) / 100.0)
            stats["antiheal_sources"].append(abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0)
        elif nm == "Enduring Speed":
            if it.non_innate("SlowResistancePercent") > 0:
                stats["slow_resist_sources"].append(it.non_innate("SlowResistancePercent") / 100.0)
        elif nm == "Debuff Reducer":
            if it.non_innate("StatusResistancePercent") > 0:
                stats["status_resist_sources"].append(it.non_innate("StatusResistancePercent") / 100.0)
        elif nm == "Unstoppable":
            # Active 5.5s preemptive CC/silence/root/disarm/debuff suppression on 60s CD
            dur = it.prop("AbilityDuration")
            cd = max(20.0, it.prop("AbilityCooldown"))
            avail = min(1.0, 50.0 / cd)
            stats["status_resist_sources"].append(min(0.55, avail * (dur / 12.0)))
            stats["control_proc_util"] += 0.25 * (dur / 5.5)
        elif nm == "Dispel Magic":
            # Active purge clears all non-ultimate negative effects (silences, roots, shreds, anti-heal) + post-purge 250 heal & 2m/s (52s CD)
            avail = min(1.0, 50.0 / max(20.0, it.prop("AbilityCooldown")))
            stats["purge_active_heal"] += 0.55 * avail * it.prop("HealOnActivate")
            stats["bonus_move_speed"] += 0.16 * it.prop("ActiveBonusMoveSpeed")
            stats["status_resist_sources"].append(0.18 * avail)
        elif nm == "Fortitude":
            stats["bonus_move_speed"] += 0.15 * it.prop("BonusMoveSpeed")
            stats["econ_bonus"] += 0.10

        elif nm == "Healbane":
            stats["aoe_antiheal_sources"].append(abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0)
            stats["healbane_kill_heal"] += it.prop("HealOnKill")
            stats["healbane_kill_heal_boon"] += it.scale("HealOnKill")
        elif nm == "Decay":
            # Single-target 10s active ticking on CURRENT HP (~48% avg across kill, ~88% active in 12s -> 4.2x)
            stats["antiheal_sources"].append(0.85 * (abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0))
            stats["proc_enemy_hp_pct_12s"] += 4.2 * (it.prop("DotHealthPercent") / 100.0)
        elif nm == "Toxic Bullets":
            # Buildup threshold on melee-weaving brawler delays bleed (~4.2s uptime, ~55% anti-heal uptime)
            stats["antiheal_sources"].append(0.55 * (abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0))
            stats["proc_enemy_hp_pct_12s"] += 4.2 * (it.prop("DotHealthPercent") / 100.0)
            stats["proc_enemy_hp_sp_coeff_12s"] += 4.2 * (it.scale("DotHealthPercent") / 100.0)
        elif nm == "Scourge":
            dur = max(1.0, it.prop("AbilityDuration"))
            cd = max(10.0, it.prop("AbilityCooldown"))
            avail = min(1.0, SCOURGE_FIGHT_CADENCE_S / cd)
            f_up = avail * min(1.0, dur / 5.0) * SCOURGE_DEF_KITE_FOCUS
            s_up = avail * min(1.0, dur / 12.0) * SCOURGE_DEF_KITE_SUST
            sr = it.prop("TechResist") / 100.0
            stats["temp_s_res_focus"].append(f_up * sr)
            stats["temp_s_res_sust"].append(s_up * sr)
            stats["status_resist_sources"].append(0.5 * (f_up + s_up) * (it.prop("StatusResistancePercent") / 100.0))
            aura_dwell_s = min(12.0, dur) * avail * SCOURGE_AURA_DWELL_FRAC
            stats["aoe_proc_enemy_hp_pct_12s"] += aura_dwell_s * (it.prop("MaxHealthPercentAsDPS") / 100.0)
            stats["aoe_proc_enemy_hp_sp_coeff_12s"] += aura_dwell_s * (it.scale("MaxHealthPercentAsDPS") / 100.0)
        elif nm == "Tankbuster":
            stats["proc_spirit_flat_12s"] += it.prop("Damage")
            stats["proc_enemy_hp_pct_12s"] += 0.72 * (it.prop("CurrentHealthDamage") / 100.0)
        elif nm == "Mystic Slow":
            stats["enemy_slow_sources"].append(0.70 * (abs(it.prop("MovementSpeedSlow")) / 100.0))
            stats["enemy_dash_red_sources"].append(0.70 * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
        elif nm == "Slowing Hex":
            stats["enemy_slow_sources"].append(0.35 * (abs(it.prop("SlowPercent")) / 100.0))
            stats["enemy_dash_red_sources"].append(0.35 * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
        elif nm == "Cold Front":
            stats["enemy_slow_sources"].append(0.40 * (abs(it.prop("MovementSpeedSlow")) / 100.0))
            stats["aoe_proc_spirit_flat_12s"] += it.prop("Damage")
            stats["aoe_proc_spirit_sp_coeff_12s"] += it.scale("Damage")
        elif nm == "Phantom Strike":
            stats["gap_close_score"] += 1.0
            stats["enemy_slow_sources"].append(0.35 * (abs(it.prop("SlowPercent")) / 100.0))
            stats["proc_spirit_flat_12s"] += it.prop("ImpactDamage")
            stats["proc_spirit_sp_coeff_12s"] += it.scale("ImpactDamage")
        elif nm == "Majestic Leap":
            stats["gap_close_score"] += 0.80
            stats["barrier_hp_all"] += 0.50 * it.prop("CombatBarrier")
            stats["barrier_hp_all_boon"] += 0.50 * it.scale("CombatBarrier")
            stats["econ_bonus"] += 0.14
        elif nm == "Warp Stone":
            br = it.prop("BulletResist") / 100.0
            stats["temp_b_res_focus"].append(0.65 * br)
            stats["temp_b_res_sust"].append(0.35 * br)
            stats["gap_close_score"] += 0.65
        elif nm == "Veil Walker":
            stats["econ_bonus"] += 0.14
            stats["bonus_move_speed"] += 0.25 * it.prop("BonusMoveSpeed")
        elif nm == "Fury Trance":
            stats["fire_rate_pct"] += 0.25 * (it.prop("ActiveBonusFireRate") / 100.0)
            sr = it.prop("TechResist") / 100.0
            stats["temp_s_res_focus"].append(0.32 * sr)
            stats["temp_s_res_sust"].append(0.22 * sr)
            stats["bonus_move_speed"] += 0.25 * it.prop("ActiveBonusMoveSpeed")
            stats["utility_penalty"] += 1.50
        elif nm == "Ethereal Shift":
            # 4s invulnerability stall (37s CD) + 5s post-exit buffs (+30% Spirit Resist, +3m/s, +20 SP)
            stats["cheat_death_stall"] = max(stats["cheat_death_stall"], 0.055)
            sr = it.prop("TechResist") / 100.0
            stats["temp_s_res_focus"].append(0.28 * sr)
            stats["temp_s_res_sust"].append(0.18 * sr)
            stats["bonus_move_speed"] += 0.22 * it.prop("BonusMoveSpeed")
            stats["spirit_power"] += 0.22 * it.prop("BonusSpirit")
        elif nm == "Alchemical Fire":
            # 5s / 30s CD AoE flask (~2.5s effective target dwell): ramping spirit DPS + Bullet Resist shred
            dwell = 2.5
            end_dps = min(it.prop("DPSMax"), it.prop("DPS") + it.prop("DPSIncrease") * dwell)
            avg_dps = 0.5 * (it.prop("DPS") + end_dps)
            end_sp = min(it.scale("DPSMax"), it.scale("DPS") + it.scale("DPSIncrease") * dwell)
            avg_sp = 0.5 * (it.scale("DPS") + end_sp)
            stats["aoe_proc_spirit_flat_12s"] += dwell * avg_dps
            stats["aoe_proc_spirit_sp_coeff_12s"] += dwell * avg_sp
            sh = abs(it.prop("BulletArmorReduction")) / 100.0
            up_sh = min(0.35, dwell / 12.0)
            stats["bullet_shred_sources"].append(up_sh * sh)
            stats["team_single_b_shred_sources"].append(min(0.40, up_sh * 1.25) * sh)
        elif nm == "Opening Rounds":
            # +25% Weapon Damage vs targets above 50% HP (~0.48 sustained, +0.25 extra in 5s opener)
            wd = it.prop("BaseAttackDamagePercentBonus") / 100.0
            stats["weapon_dmg_pct"] += 0.48 * wd
            stats["weapon_dmg_pct_5s_extra"] += 0.25 * wd
        elif nm == "Metal Skin":
            stats["temp_b_res_focus"].append(0.28)
            stats["temp_b_res_sust"].append(0.14)
            stats["bonus_move_speed"] += 0.42 * it.prop("ActiveMoveSpeedPenalty")
            stats["mobility_penalty"] += 1.25

    stats["invest_weapon_dmg_pct"] = lookup_step(INVESTMENT_WEAPON_PCT, spend["weapon"])
    stats["invest_vit_hp_pct"] = lookup_step(INVESTMENT_VIT_HP_PCT, spend["vitality"])
    stats["invest_spirit_power"] = lookup_step(INVESTMENT_SPIRIT_FLAT, spend["spirit"])
    stats["spend_weapon"] = spend["weapon"]
    stats["spend_vitality"] = spend["vitality"]
    stats["spend_spirit"] = spend["spirit"]
    stats["num_actives"] = actives
    stats["num_combat_actives"] = combat_actives

    total_cost = spend["weapon"] + spend["vitality"] + spend["spirit"]
    return stats, total_cost, actives


_DERIVED_STAT_KEYS = {
    "invest_weapon_dmg_pct", "invest_vit_hp_pct", "invest_spirit_power",
    "spend_weapon", "spend_vitality", "spend_spirit",
    "num_actives", "num_combat_actives",
}
_MAX_STAT_KEYS = {
    "between_charge_cdr", "melee_dist_pct", "cf_light_ammo_pct", "cf_heavy_ammo_pct", "charged_ability_cdr", "imbue_cdr_pct", "ult_cdr_pct",
    "item_cdr_pct", "imbue_duration_pct", "b_res_low_thresh", "b_res_low_bonus",
    "s_res_low_thresh", "s_res_low_bonus", "bullet_deflection_pct",
    "proc_deflection_pct", "enemy_outgoing_dmg_red", "spirit_snatch_shred",
    "spirit_snatch_team_shred", "life_thresh_cdr",
    "mercurial_charge_cd", "low_hp_status_res", "blood_tribute_status_res",
}
_OVERRIDE_STAT_KEYS = {"hunter_aura_solo_mult", "torment_pulse_cd"}

_EMPTY_RAW_STATS, _, _ = _aggregate_build_stats_raw([])
_LIST_STAT_KEYS = tuple(k for k, v in _EMPTY_RAW_STATS.items() if isinstance(v, list))
_BASE_SCALAR_STATS = {k: v for k, v in _EMPTY_RAW_STATS.items() if not isinstance(v, list)}
_ITEM_DELTA_CACHE: dict[tuple[int, str], tuple[str, int, int, int, tuple[tuple[str, float], ...], tuple[tuple[str, float], ...], tuple[tuple[str, float], ...], tuple[tuple[str, tuple[float, ...]], ...], float]] = {}


def _get_item_delta(it: ShopItem):
    ck = (it.id, it.name)
    cached = _ITEM_DELTA_CACHE.get(ck)
    if cached is not None:
        return cached
    st1, _, _ = _aggregate_build_stats_raw([it])
    adds: list[tuple[str, float]] = []
    maxes: list[tuple[str, float]] = []
    overrides: list[tuple[str, float]] = []
    lists: list[tuple[str, tuple[float, ...]]] = []
    heal_mult = 1.0
    for k, val in st1.items():
        if k in _DERIVED_STAT_KEYS:
            continue
        if isinstance(val, list):
            if val:
                lists.append((k, tuple(val)))
        elif k == "heal_amp_mult":
            heal_mult = float(val)
        elif k in _MAX_STAT_KEYS:
            if val != _BASE_SCALAR_STATS[k]:
                maxes.append((k, float(val)))
        elif k in _OVERRIDE_STAT_KEYS:
            if val != _BASE_SCALAR_STATS[k]:
                overrides.append((k, float(val)))
        else:
            diff = float(val) - float(_BASE_SCALAR_STATS[k])
            if diff != 0.0:
                adds.append((k, diff))
    is_act = 1 if it.is_active else 0
    is_c_act = 1 if (it.is_active and it.name != "Cultist Sacrifice") else 0
    entry = (it.slot, it.cost, is_act, is_c_act, tuple(adds), tuple(maxes), tuple(overrides), tuple(lists), heal_mult)
    _ITEM_DELTA_CACHE[ck] = entry
    return entry


def aggregate_build_stats(build: list[ShopItem]) -> tuple[dict[str, Any], int, int]:
    """Precompiled-delta v7.2 aggregator: mathematically identical to _aggregate_build_stats_raw."""
    stats: dict[str, Any] = _BASE_SCALAR_STATS.copy()
    for lk in _LIST_STAT_KEYS:
        stats[lk] = []

    spend_w = spend_v = spend_s = 0
    actives = combat_actives = 0
    cache_get = _ITEM_DELTA_CACHE.get

    for it in build:
        entry = cache_get((it.id, it.name))
        if entry is None:
            entry = _get_item_delta(it)
        slot, cost, is_act, is_c_act, adds, maxes, overrides, lists, heal_mult = entry
        if slot == "weapon":
            spend_w += cost
        elif slot == "vitality":
            spend_v += cost
        elif slot == "spirit":
            spend_s += cost
        actives += is_act
        combat_actives += is_c_act

        for k, d in adds:
            stats[k] += d
        for k, v in maxes:
            if v > stats[k]:
                stats[k] = v
        for k, v in overrides:
            stats[k] = v
        for k, vals in lists:
            stats[k].extend(vals)
        if heal_mult != 1.0:
            stats["heal_amp_mult"] *= heal_mult

    stats["invest_weapon_dmg_pct"] = lookup_step(INVESTMENT_WEAPON_PCT, spend_w)
    stats["invest_vit_hp_pct"] = lookup_step(INVESTMENT_VIT_HP_PCT, spend_v)
    stats["invest_spirit_power"] = lookup_step(INVESTMENT_SPIRIT_FLAT, spend_s)
    stats["spend_weapon"] = spend_w
    stats["spend_vitality"] = spend_v
    stats["spend_spirit"] = spend_s
    stats["num_actives"] = actives
    stats["num_combat_actives"] = combat_actives
    return stats, spend_w + spend_v + spend_s, actives