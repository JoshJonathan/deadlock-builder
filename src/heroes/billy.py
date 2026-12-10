from __future__ import annotations

import math
import re
from typing import Any

from items_v4 import boons_and_ap_at_souls, dim_stack, parse_level_curve
from .base import BuildMetrics, Checkpoint, EncounterRegime, HeroCombatModel, LobbyRegime


def _ds_keep(values: list[float]) -> float:
    acc = 1.0
    for v in values:
        if v > 0.0:
            acc *= 0.10 if v >= 0.90 else (1.0 - v)
    return acc


def _k1(v: float) -> float:
    return 1.0 if v <= 0.0 else (0.10 if v >= 0.90 else 1.0 - v)


def _pnum(raw: Any, default: float = 0.0) -> float:
    if raw is None or isinstance(raw, bool):
        return default
    if isinstance(raw, (int, float)):
        return float(raw)
    m = re.match(r"^[+-]?\d+(?:\.\d+)?", str(raw).strip())
    return float(m.group(0)) if m else default


def _ab_prop(ab: dict[str, Any], key: str, default: float = 0.0) -> tuple[float, float]:
    p = (ab.get("properties") or {}).get(key)
    if not isinstance(p, dict):
        return _pnum(p, default), 0.0
    val = _pnum(p.get("value", p.get("raw_value")), default)
    sf = p.get("scale_function")
    sc = _pnum(sf.get("stat_scale"), 0.0) if isinstance(sf, dict) else 0.0
    return val, sc


def _ab_upg(ab: dict[str, Any], tier_1idx: int, name: str, scale_only: bool = False, default: float = 0.0) -> float:
    upgs = ab.get("upgrades") or []
    if len(upgs) < tier_1idx:
        return default
    for pu in upgs[tier_1idx - 1].get("property_upgrades") or []:
        if pu.get("name") == name:
            is_sc = pu.get("upgrade_type") == "EAddToScale"
            if is_sc == scale_only:
                return _pnum(pu.get("bonus"), default)
    return default


PHANTOM_LOBBY_ENSEMBLE: list[LobbyRegime] = [
    LobbyRegime("spirit_heavy", 0.30, 0.34, -0.02, +0.04, 1.22, 1.05),
    LobbyRegime("balanced",     0.45, 0.48,  0.00,  0.00, 1.00, 1.00),
    LobbyRegime("gun_heavy",    0.25, 0.64, +0.04, -0.05, 0.80, 1.06),
]

# True skewed 6v6 counter drafts (used by Section 5 trigger-lobby payoffs)
SKEWED_TRIGGER_LOBBIES: dict[str, LobbyRegime] = {
    "spirit_skew": LobbyRegime("spirit_skew", 1.0, 0.24, -0.04, +0.06, 1.35, 1.08),
    "gun_skew":    LobbyRegime("gun_skew",    1.0, 0.76, +0.06, -0.06, 0.70, 1.08),
}

# True 6v6 Deadlock Encounter Regimes (5 allies / 6 enemies in full teamfights)
ENCOUNTER_REGIMES: dict[str, EncounterRegime] = {
    "duel_1v1": EncounterRegime(
        name="duel_1v1", is_duel=True,
        hunter_aura_coverage=0.95, juggernaut_uptime=0.84,
        primary_target_threat_share=0.90, allied_followup_mult=0.05,
        aoe_shred_mult=1.00, aoe_cleave_targets=1.00, aoe_targets_9m=1.00,
        ult_cast_prob=0.18, ult_pull_targets=1.00,
        above_65_uptime=0.38, kill_events_12s=0.35, antiheal_exposure=0.72,
        focus_dps_mult=0.55, ult_value_mult=0.35, focus_ehp_share=0.25,
    ),
    "skirmish_3v3": EncounterRegime(
        name="skirmish_3v3", is_duel=False,
        hunter_aura_coverage=0.70, juggernaut_uptime=0.76,
        primary_target_threat_share=0.45, allied_followup_mult=0.22,
        aoe_shred_mult=1.20, aoe_cleave_targets=1.32, aoe_targets_9m=1.55,
        ult_cast_prob=0.45, ult_pull_targets=1.45,
        above_65_uptime=0.25, kill_events_12s=0.85, antiheal_exposure=0.92,
        focus_dps_mult=0.92, ult_value_mult=0.90, focus_ehp_share=0.44,
    ),
    "teamfight_6v6": EncounterRegime(
        name="teamfight_6v6", is_duel=False,
        hunter_aura_coverage=0.42, juggernaut_uptime=0.68,
        primary_target_threat_share=0.20, allied_followup_mult=0.50,
        aoe_shred_mult=1.50, aoe_cleave_targets=1.65, aoe_targets_9m=1.95,
        ult_cast_prob=0.80, ult_pull_targets=2.10,
        above_65_uptime=0.14, kill_events_12s=1.45, antiheal_exposure=1.00,
        focus_dps_mult=1.36, ult_value_mult=1.55, focus_ehp_share=0.66,
    ),
}

ARCHETYPE_ENCOUNTER_MIX: dict[str, dict[str, float]] = {
    "bashdown_tempo":       {"duel_1v1": 0.25, "skirmish_3v3": 0.45, "teamfight_6v6": 0.30},
    "chain_gang_initiator": {"duel_1v1": 0.05, "skirmish_3v3": 0.25, "teamfight_6v6": 0.70},
    "close_range_duelist":  {"duel_1v1": 0.55, "skirmish_3v3": 0.35, "teamfight_6v6": 0.10},
}


class BillyCombatModel(HeroCombatModel):
    hero_id = 72
    hero_name = "Billy"
    archetypes = [
        "bashdown_tempo",
        "chain_gang_initiator",
        "close_range_duelist",
    ]

    def __init__(self, hero_json: dict[str, Any], kit_items: list[dict[str, Any]]) -> None:
        ss = hero_json["starting_stats"]
        lvl = hero_json["standard_level_up_upgrades"]

        self.level_curve = parse_level_curve(hero_json)
        self._boon_cache: dict[float, tuple[float, int, float]] = {}
        self.base_hp = float(ss["max_health"]["value"])
        self.hp_per_boon = float(lvl["MODIFIER_VALUE_BASE_HEALTH_FROM_LEVEL"])
        self.base_move_speed = float(ss["max_move_speed"]["value"])
        self.base_light_melee = float(ss["light_melee_damage"]["value"])
        self.base_heavy_melee = float(ss["heavy_melee_damage"]["value"])
        self.melee_per_boon = float(lvl["MODIFIER_VALUE_BASE_MELEE_DAMAGE_FROM_LEVEL"])
        self.sp_per_boon = float(lvl["MODIFIER_VALUE_TECH_POWER"])

        weapon = next(i for i in kit_items if i.get("type") == "weapon")
        wi = weapon["weapon_info"]
        self.base_bullet_dmg = float(wi["bullet_damage"])
        self.bullet_per_boon = float(lvl["MODIFIER_VALUE_BASE_BULLET_DAMAGE_FROM_LEVEL"])
        self.base_rps = float(wi["shots_per_second"])
        self.base_clip = float(wi["clip_size"])
        self.base_reload = float(wi["reload_duration"])

        # Parse ALL 4 Billy abilities directly from Patch 5044 kit_items .vdata
        by_ab = {str(i.get("name")): i for i in kit_items if i.get("type") == "ability"}
        blasted = by_ab["Blasted"]
        cg = by_ab["Chain Gang"]
        ram = by_ab["Rising Ram"]
        bash = by_ab["Bashdown"]

        # Blasted
        self.blasted_cd = _ab_prop(blasted, "AbilityCooldown", 25.0)[0]
        self.blasted_dur = _ab_prop(blasted, "AbilityDuration", 8.0)[0]
        self.blasted_cast_lock = _ab_prop(blasted, "AbilityCastDelay", 0.28)[0]
        self.blasted_light_scale = _ab_prop(blasted, "LightMeleeScalePct", 40.0)[0] / 100.0
        self.blasted_reload_light = _ab_prop(blasted, "BulletsReloadedPerLightMeleePct", 35.0)[0] / 100.0
        self.blasted_reload_heavy = _ab_prop(blasted, "BulletsReloadedPerHeavyMeleePct", 100.0)[0] / 100.0
        self.blasted_ms_t1 = _ab_upg(blasted, 1, "BonusMoveSpeed", False, 2.25)
        self.blasted_amp_base = _ab_prop(blasted, "BulletDamageAmp", 10.0)[0] / 100.0
        self.blasted_amp_t2 = _ab_upg(blasted, 2, "BulletDamageAmp", False, 7.0) / 100.0
        self.blasted_slam_t2 = _ab_upg(blasted, 2, "GainSlamOnUse", False, 1.0)
        self.blasted_hp_base, self.blasted_hp_sp = _ab_prop(blasted, "MaxHealthMelee", 70.0)
        self.blasted_hp_t3_flat = _ab_upg(blasted, 3, "MaxHealthMelee", False, 50.0)
        self.blasted_hp_t3_sp = _ab_upg(blasted, 3, "MaxHealthMelee", True, 0.6)

        # Bashdown
        self.bash_cd_base = _ab_prop(bash, "AbilityCooldown", 35.0)[0]
        self.bash_cd_t1 = _ab_upg(bash, 1, "AbilityCooldown", False, -10.0)
        self.bash_charges_base = _ab_prop(bash, "AbilityCharges", 1.0)[0]
        self.bash_charges_t2 = _ab_upg(bash, 2, "AbilityCharges", False, 1.0)
        self.bash_range_t2 = _ab_upg(bash, 2, "AbilityCastRange", False, 2.0)
        self.bash_between_base = _ab_prop(bash, "AbilityCooldownBetweenCharge", 8.0)[0]
        self.bash_between_t3 = _ab_upg(bash, 3, "AbilityCooldownBetweenCharge", False, -3.0)
        self.bash_anim_lock = _ab_prop(bash, "AbilityChannelTime", 0.3)[0] + _ab_prop(bash, "AbilityPostCastDuration", 0.3)[0]
        self.bash_dmg_base, self.bash_dmg_sp = _ab_prop(bash, "Damage", 35.0)
        self.bash_light_mult = _ab_prop(bash, "MeleeDamage", 0.0)[1] or 0.90
        self.bash_heavy_mult = _ab_upg(bash, 3, "HeavyMeleeDamage", True, 0.50)

        # Rising Ram
        self.ram_cd_base = _ab_prop(ram, "AbilityCooldown", 32.0)[0]
        self.ram_cd_t3 = _ab_upg(ram, 3, "AbilityCooldown", False, -13.0)
        self.ram_hit_cd_mult = 1.0 - (_ab_prop(ram, "ReduceCooldownOnHitPct", 50.0)[0] / 100.0)
        self.ram_anim_lock = _ab_prop(ram, "AbilityCastDelay", 0.35)[0] + _ab_prop(ram, "AbilityDuration", 0.30)[0] + 0.20
        self.ram_dmg_base, self.ram_dmg_sp = _ab_prop(ram, "Damage", 40.0)
        self.ram_wd_t1 = _ab_upg(ram, 1, "WeaponDamageBurst", False, 25.0) / 100.0
        self.ram_wd_dur_t1 = _ab_upg(ram, 1, "WeaponDamageBurstDuration", False, 5.0)
        self.ram_dur_t2 = _ab_upg(ram, 2, "AbilityDuration", False, 0.4)
        self.ram_hp_t3 = _ab_upg(ram, 3, "MaxHealthBuffPct", False, 15.0) / 100.0

        # Chain Gang
        self.ult_cd_base = _ab_prop(cg, "AbilityCooldown", 175.0)[0]
        self.ult_cd_t2 = _ab_upg(cg, 2, "AbilityCooldown", False, -40.0)
        self.ult_dur = _ab_prop(cg, "AbilityDuration", 2.8)[0]
        self.ult_range_base = _ab_prop(cg, "AbilityCastRange", 12.0)[0]
        self.ult_range_t3 = _ab_upg(cg, 3, "AbilityCastRange", False, 5.0)
        self.ult_anim_lock = _ab_prop(cg, "AbilityPostCastDuration", 0.20)[0] + 0.15
        self.ult_dmg_base, self.ult_dmg_sp = _ab_prop(cg, "Damage", 120.0)
        self.ult_dps_base, self.ult_dps_sp = _ab_prop(cg, "DPS", 45.0)
        self.ult_res_t1 = _ab_upg(cg, 1, "BulletResist", False, 40.0) / 100.0
        self.ult_unstop_t3 = _ab_upg(cg, 3, "UnstoppablePerHero", False, 1.3)

    def evaluate_build(
        self,
        stats: dict[str, Any],
        item_names: set[str],
        cp: Checkpoint,
        archetype: str,
        total_souls: float | None = None,
        lobby_override: str | None = None,
        hps_override: float | None = None,
        skill_order: str | None = None,
        ability_levels: tuple[int, int, int, int] | None = None,
    ) -> BuildMetrics:
        if archetype not in ARCHETYPE_ENCOUNTER_MIX:
            raise ValueError(f"Unknown Billy archetype: {archetype}")

        # Exact deterministic .vdata Boons & AP (plus exact interpolated AP) from heroes.json level_info
        eff_souls = float(cp.budget) if total_souls is None else float(total_souls)
        cached_ba = self._boon_cache.get(eff_souls)
        if cached_ba is None:
            b_val, ap_int = boons_and_ap_at_souls(self.level_curve, eff_souls)
            if not self.level_curve:
                ap_flt = float(ap_int)
            elif eff_souls <= self.level_curve[0][0]:
                ap_flt = float(self.level_curve[0][2])
            else:
                ap_flt = float(self.level_curve[-1][2])
                for i in range(len(self.level_curve) - 1):
                    g0, _, a0 = self.level_curve[i]
                    g1, _, a1 = self.level_curve[i + 1]
                    if g0 <= eff_souls < g1:
                        ap_flt = a0 + ((eff_souls - g0) / max(1, g1 - g0)) * (a1 - a0)
                        break
            cached_ba = (b_val, ap_int, ap_flt)
            self._boon_cache[eff_souls] = cached_ba
        boons, ap, ap_f = cached_ba
        # Match-phase Chain Gang weight (fixes early ap>=18 spike at 14.4k-25.6k)
        ult_phase_w = 0.12 if cp.budget <= 4800 else (0.35 if cp.budget <= 14400 else (0.72 if cp.budget <= 25600 else 1.00))

        # Smooth AP transition around T3 thresholds (prevents Cultist boundary cliffs)
        def smooth_t(thr: float, hw: float = 1.5) -> float:
            return max(0.0, min(1.0, (ap_f - (thr - hw)) / (2.0 * hw)))

        if ability_levels is not None:
            # Explicit discrete state: (bash_lvl, blasted_lvl, ram_lvl, cg_lvl) in {-1..3}^4 (-1 = locked, 0 = unlocked)
            b_lvl, bl_lvl, r_lvl, cg_lvl = ability_levels
            bash_unlocked = b_lvl >= 0
            blasted_unlocked = bl_lvl >= 0
            ram_unlocked = r_lvl >= 0
            cg_unlocked = cg_lvl >= 0
            bash_t1, bash_t2, bash_t3_f = (b_lvl >= 1), (b_lvl >= 2), (1.0 if b_lvl >= 3 else 0.0)
            blasted_t1, blasted_t2, blasted_t3 = (bl_lvl >= 1), (bl_lvl >= 2), (bl_lvl >= 3)
            ram_t1, ram_t2, ram_t3_f = (r_lvl >= 1), (r_lvl >= 2), (1.0 if r_lvl >= 3 else 0.0)
            cg_t1, cg_t2, cg_t3_f = (cg_lvl >= 1), (cg_lvl >= 2), (1.0 if cg_lvl >= 3 else 0.0)
        else:
            bash_unlocked = blasted_unlocked = ram_unlocked = cg_unlocked = True
            eff_order = skill_order or ("chain_gang_first" if archetype == "chain_gang_initiator" else "bashdown_first")
            if eff_order == "chain_gang_first":
                # Blasted T3 (9) -> CG T1 (10) -> CG T2 -40s CD (12) -> CG T3 (17) -> Bashdown T3 (25) -> Ram T3 (31)
                ram_t1 = ap >= 1
                blasted_t1 = ap >= 2
                blasted_t2 = ap >= 4
                blasted_t3 = ap >= 9
                cg_t1 = ap >= 10
                cg_t2 = ap >= 12
                cg_t3_f = smooth_t(17.5)
                bash_t1 = ap >= 18
                bash_t2 = ap >= 20
                bash_t3_f = smooth_t(25.0)
                ram_t2 = ap >= 27
                ram_t3_f = smooth_t(31.0)
            elif eff_order == "blasted_first":
                # Legacy Blasted T3 (9) -> CG T1 (10) -> Bashdown T3 (18) -> CG T2 (20) -> Ram T3 (25) -> CG T3 (29)
                ram_t1 = ap >= 1
                blasted_t1 = ap >= 2
                blasted_t2 = ap >= 4
                blasted_t3 = ap >= 9
                cg_t1 = ap >= 10
                bash_t1 = ap >= 11
                bash_t2 = ap >= 13
                bash_t3_f = smooth_t(18.0)
                cg_t2 = ap >= 20
                ram_t2 = ap >= 22
                ram_t3_f = smooth_t(25.0)
                cg_t3_f = smooth_t(29.0)
            else:
                # Live Eternus/Phantom Patch 5044 default (Train n=5,048): Bashdown T3 -> Blasted T3 & Rising Ram T3 (87.3% Eternus owned by 25.6k) -> Chain Gang T3 last (3.6% @ 25.6k)
                ram_t1 = ap >= 1
                blasted_t1 = ap >= 2
                bash_t1 = ap >= 3
                bash_t2 = ap >= 5
                bash_t3_f = smooth_t(10.0)
                cg_t1 = ap >= 11
                blasted_t2 = ap >= 13
                blasted_t3 = ap >= 18
                cg_t2 = ap >= 20
                ram_t2 = ap >= 19
                ram_t3_f = smooth_t(21.5, 2.0)
                cg_t3_f = smooth_t(28.5)
        cg_t3 = cg_t3_f >= 0.5
        bash_t3 = bash_t3_f >= 0.5
        ram_t3 = ram_t3_f >= 0.5

        # Smooth -30% Light Melee penalty on ALL Spirit Snatch effects before Bashdown T3
        snatch_scale = 0.70 + 0.30 * bash_t3_f

        # True diminishing stacking for base status resist and lifesteal
        # In Deadlock, Debuff Resist (StatusResistancePercent) shortens ALL negative debuffs
        # (hard CC, movement slows, anti-heal, and enemy resist shreds).
        sr_base_keep = _ds_keep(stats["status_resist_sources"])
        status_resist_base = 1.0 - sr_base_keep
        base_bullet_ls = 1.0 - _ds_keep(stats["bullet_lifesteal_sources"])
        spirit_lifesteal = 1.0 - _ds_keep(stats["spirit_lifesteal_sources"])
        low_hp_fr = stats["low_hp_fr"]
        low_hp_ms = stats["low_hp_ms"]
        low_hp_sr = stats["low_hp_status_res"]
        has_low_hp = low_hp_fr > 0.0 or low_hp_ms > 0.0 or low_hp_sr > 0.0
        low_hp_up_5 = 0.10 if has_low_hp else 0.0
        low_hp_up_12 = 0.25 if has_low_hp else 0.0

        # Healing Tempo activates reliably only if Billy has a non-innate healing source
        lifestrike_flat_heal = stats["lifestrike_flat_heal"]
        melee_lifesteal_flat = stats["melee_lifesteal_flat"]
        flat_active_heal = stats["flat_active_heal"]
        purge_active_heal = stats["purge_active_heal"]
        has_active_heal = (
            lifestrike_flat_heal > 0.0
            or melee_lifesteal_flat > 0.0
            or base_bullet_ls > 0.0
            or spirit_lifesteal > 0.0
            or flat_active_heal > 0.0
            or purge_active_heal > 0.0
            or "Dispel Magic" in item_names
        )
        ht_uptime = 0.75 if has_active_heal else 0.15
        ht_fr = ht_uptime * stats["healing_tempo_fr"]
        ht_ms = ht_uptime * stats["healing_tempo_ms"]

        # Shared range & duration invariants
        is_cg_arch = archetype == "chain_gang_initiator"
        is_bd_arch = archetype == "bashdown_tempo"
        global_dur_pct = stats["global_duration_pct"]
        ram_dur_mult = 1.0 + global_dur_pct + (0.0 if is_cg_arch else stats["imbue_duration_pct"])
        ult_dur_mult = 1.0 + global_dur_pct + (stats["imbue_duration_pct"] if is_cg_arch else 0.0)
        if is_cg_arch or ap >= 18:
            ult_range_pct = stats["global_range_pct"] + stats["imbue_range_pct"]
            bash_range_pct = stats["global_range_pct"] + stats["bash_imbue_range_pct"]
        else:
            ult_range_pct = stats["global_range_pct"]
            bash_range_pct = stats["global_range_pct"] + stats["imbue_range_pct"] + stats["bash_imbue_range_pct"]

        # Blasted T1 (+2.25 m/s while Blasted) defines Billy's baseline combat speed reference;
        # when Blasted T1 is not yet unlocked, Billy loses that speed in both evasion and stickiness.
        blasted_ms_ref = self.blasted_ms_t1 * 0.85
        ms_denom = max(1.0, (self.base_move_speed + blasted_ms_ref) / self.base_move_speed)
        blasted_ms_delta = 0.0 if blasted_t1 else (-blasted_ms_ref)

        item_cdr_boost = 1.0 + 0.50 * stats["item_cdr_pct"]
        item_cdr_cap125 = 1.25 if item_cdr_boost > 1.25 else item_cdr_boost

        enemy_slow = 1.0 - _ds_keep(stats["enemy_slow_sources"])
        enemy_dash_red = 1.0 - _ds_keep(stats["enemy_dash_red_sources"])
        stickiness_base_terms = (
            0.018 * stats["bonus_stamina"]
            + 0.035 * stats["stamina_cdr"]
            + 0.06 * stats["air_mobility_pct"]
            + 0.18 * enemy_slow
            + 0.12 * enemy_dash_red
            + 0.06 * stats["gap_close_score"]
            - 0.12 * stats["mobility_penalty"]
        )

        base_sp_core = (
            boons * self.sp_per_boon
            + stats["spirit_power"]
            + stats["invest_spirit_power"]
            + snatch_scale * stats["spirit_snatch_sp"]
        )
        base_hp_lvl = self.base_hp + boons * self.hp_per_boon
        base_max_hp = (
            base_hp_lvl * (1.0 + stats["invest_vit_hp_pct"] + stats["bonus_base_hp_pct"])
            + stats["bonus_health"]
            + stats["cultist_hp_per_boon"] * boons
        ) * max(0.55, 1.0 - stats["max_hp_loss_pct"])

        bullet_base = self.base_bullet_dmg + boons * self.bullet_per_boon
        wd_base_core = stats["weapon_dmg_pct"] + stats["invest_weapon_dmg_pct"] + stats["cultist_wd_per_boon"] * boons
        clip = self.base_clip * max(0.5, 1.0 + stats["clip_size_pct"]) + stats["clip_size_flat"]
        inv_clip = 1.0 / (1.0 if clip < 1.0 else clip)
        reload_t = self.base_reload / max(0.5, 1.0 + stats["reload_speed_pct"])
        active_reload_fr = stats["active_reload_fr"]
        active_reload_ls = stats["active_reload_ls"]
        eff_reload_t = reload_t * (0.55 if active_reload_fr > 0.0 else 1.0)
        # Pro/Eternus headshot gun-weaving calibration (~22% headshot share)
        acc_crit = 0.68 * (1.0 + 0.22 * 0.65)

        melee_mult_base = 1.0 + stats["melee_dmg_pct"] + stats["colossus_active_melee_pct"]
        heavy_mult = 1.0 + stats["heavy_melee_pct"]
        # Deadlock engine: Heavy Melee scales with MODIFIER_VALUE_BASE_MELEE_DAMAGE_FROM_LEVEL
        # at the hero's heavy/light base ratio (116 / 50 = 2.32 for Billy), and all Melee
        # attacks (including Bashdown's ELightMeleeDamage/EHeavyMeleeDamage scaling) dual-scale
        # at 100% Melee Damage + 50% Weapon Damage.
        heavy_boon_ratio = self.base_heavy_melee / max(1.0, self.base_light_melee)
        light_lvl_base = self.base_light_melee + boons * self.melee_per_boon
        heavy_lvl_base = (self.base_heavy_melee + boons * self.melee_per_boon * heavy_boon_ratio) * heavy_mult
        bash_lvl_base = (self.bash_heavy_mult * heavy_lvl_base) if bash_t3 else (self.bash_light_mult * light_lvl_base)

        eff_enemy_hps = hps_override if hps_override is not None else cp.enemy_target_hps

        perm_b_keep = _ds_keep(stats["perm_b_res_sources"])
        perm_s_keep = _ds_keep(stats["perm_s_res_sources"])
        if stats["spirit_snatch_sres"] > 0.0:
            perm_s_keep *= _k1(snatch_scale * stats["spirit_snatch_sres"])
        b_pos_sust = 1.0 - perm_b_keep * _ds_keep(stats["temp_b_res_sust"])
        s_pos_sust = 1.0 - perm_s_keep * _ds_keep(stats["temp_s_res_sust"])
        b_pos_sust_k = _k1(b_pos_sust)

        temp_b_f_keep = 1.0
        for x in stats["temp_b_res_focus"]:
            vx = x * item_cdr_boost
            if vx > 0.85:
                vx = 0.85
            if vx > 0.0:
                temp_b_f_keep *= 1.0 - vx
        temp_s_f_keep = 1.0
        for x in stats["temp_s_res_focus"]:
            vx = x * item_cdr_boost
            if vx > 0.85:
                vx = 0.85
            if vx > 0.0:
                temp_s_f_keep *= 1.0 - vx

        deflect_mult = 1.0 - stats["bullet_deflection_pct"]
        # Move speed (including Blasted T1 speed delta) + bonus stamina both grant real skillshot/tracking evasion
        stamina_evasion = min(0.030, 0.008 * stats["bonus_stamina"] + 0.010 * stats["stamina_cdr"])
        evasion_mult = 1.0 - max(
            -0.04,
            min(0.10, (0.018 / ms_denom) * (stats["perm_combat_move_speed"] + blasted_ms_delta) + stamina_evasion),
        )
        evasion_s_term = 0.5 + 0.5 * evasion_mult
        hitbox_b_sust = (1.0 + stats["hitbox_bullet_vuln_sust"]) * evasion_mult
        hitbox_b_focus = (1.0 + stats["hitbox_bullet_vuln_focus"]) * evasion_mult
        sb_focus_red = 0.29 * stats["spellbreaker_proc_red"] if stats["spellbreaker_proc_red"] > 0.0 else 0.0
        sb_sust_red = 0.22 * stats["spellbreaker_proc_red"] if stats["spellbreaker_proc_red"] > 0.0 else 0.0
        melee_res = 1.0 - _ds_keep(stats["melee_resist_sources"])

        base_ult_r = self.ult_range_base + cg_t3_f * self.ult_range_t3
        eff_ult_r = base_ult_r * (1.0 + ult_range_pct)
        # LoS-bounded sub-linear radius scaling: separate all-ability item range vs ult-only Chain Gang T3 +5m
        raw_radius_gain = min(1.15, (eff_ult_r / self.ult_range_base) ** 1.15 - 1.0)
        item_range_gain = min(0.95, (1.0 + ult_range_pct) ** 1.15 - 1.0)
        cg_t3_range_gain = max(0.0, raw_radius_gain - item_range_gain)

        # Out-of-combat map rotation / farming speed: ONLY permanent move speed, sprint speed, and stamina
        # (never combat-only, low-HP, self-drain, or active-proc move speed buffs)
        map_speed_bonus = min(
            0.35,
            0.060 * max(0.0, stats["perm_combat_move_speed"]) + 0.045 * stats["bonus_sprint_speed"] + 0.03 * stats["bonus_stamina"],
        )
        lane_ooc_sustain = min(0.22, 0.03 * stats["ooc_regen"]) if cp.budget <= 14400 else 0.0
        econ_phase_w = 1.00 if cp.budget <= 15000 else (0.45 if cp.budget <= 26000 else 0.12)
        econ_tempo = stats["econ_bonus"] * econ_phase_w + map_speed_bonus * (1.0 if cp.budget <= 26000 else 0.45) + lane_ooc_sustain
        econ_n = 1.0 + 0.22 * min(econ_tempo, 1.6)
        # Smooth per-active execution cost (no artificial step cliff at >=3)
        active_tax = 0.985 ** max(0, stats["num_combat_actives"] - 1)

        b_low_bonus = stats["b_res_low_bonus"]
        s_low_bonus = stats["s_res_low_bonus"]
        b_th = stats["b_res_low_thresh"] if b_low_bonus > 0.0 else 0.0
        s_th = stats["s_res_low_thresh"] if s_low_bonus > 0.0 else 0.0
        has_b_th = 0.0 < b_th < 1.0
        has_s_th = 0.0 < s_th < 1.0
        b_low_keep = 0.10 if b_low_bonus >= 0.90 else (1.0 - b_low_bonus)
        s_low_keep = 0.10 if s_low_bonus >= 0.90 else (1.0 - s_low_bonus)

        def shared_bar_ehp_and_barrier(
            b_pos: float,
            s_pos: float,
            b_share: float,
            s_share: float,
            b_ex: float,
            s_ex: float,
            b_shred_eff: float,
            s_shred_eff: float,
        ) -> tuple[float, float]:
            """Allocation-free exact shared-HP-bar piecewise integration + r0-only Combat Barrier factor."""
            b_r0 = b_pos - b_shred_eff
            s_r0 = s_pos - s_shred_eff
            b_ex_c = 0.25 if b_ex < 0.25 else b_ex
            s_ex_c = 0.25 if s_ex < 0.25 else s_ex

            mb0_bar = 1.0 - b_r0
            if mb0_bar < 0.14:
                mb0_bar = 0.14
            ms0_bar = 1.0 - s_r0
            if ms0_bar < 0.14:
                ms0_bar = 0.14
            rate_bar = b_share * mb0_bar * b_ex_c + s_share * ms0_bar * s_ex_c
            bar_mult = 1.0 / (0.12 if rate_bar < 0.12 else rate_bar)

            mb0 = 1.0 - b_r0
            if mb0 < 0.12:
                mb0 = 0.12
            ms0 = 1.0 - s_r0
            if ms0 < 0.12:
                ms0 = 0.12
            rb0 = b_share * mb0 * b_ex_c
            rs0 = s_share * ms0 * s_ex_c
            r00 = rb0 + rs0
            if r00 < 0.10:
                r00 = 0.10

            if not has_b_th and not has_s_th:
                return 1.0 / r00, bar_mult

            if has_b_th:
                bp_k = 1.0 if b_pos <= 0.0 else (0.10 if b_pos >= 0.90 else 1.0 - b_pos)
                mb1 = 1.0 - ((1.0 - bp_k * b_low_keep) - b_shred_eff)
                if mb1 < 0.12:
                    mb1 = 0.12
                rb1 = b_share * mb1 * b_ex_c
            else:
                rb1 = rb0

            if has_s_th:
                sp_k = 1.0 if s_pos <= 0.0 else (0.10 if s_pos >= 0.90 else 1.0 - s_pos)
                ms1 = 1.0 - ((1.0 - sp_k * s_low_keep) - s_shred_eff)
                if ms1 < 0.12:
                    ms1 = 0.12
                rs1 = s_share * ms1 * s_ex_c
            else:
                rs1 = rs0

            if has_b_th and not has_s_th:
                r10 = rb1 + rs0
                return (1.0 - b_th) / r00 + b_th / (0.10 if r10 < 0.10 else r10), bar_mult
            if has_s_th and not has_b_th:
                r01 = rb0 + rs1
                return (1.0 - s_th) / r00 + s_th / (0.10 if r01 < 0.10 else r01), bar_mult
            r11 = rb1 + rs1
            if r11 < 0.10:
                r11 = 0.10
            if b_th == s_th:
                return (1.0 - b_th) / r00 + b_th / r11, bar_mult
            if b_th < s_th:
                r01 = rb0 + rs1
                return (1.0 - s_th) / r00 + (s_th - b_th) / (0.10 if r01 < 0.10 else r01) + b_th / r11, bar_mult
            r10 = rb1 + rs0
            return (1.0 - b_th) / r00 + (b_th - s_th) / (0.10 if r10 < 0.10 else r10) + s_th / r11, bar_mult

        if lobby_override in SKEWED_TRIGGER_LOBBIES:
            lobbies = [SKEWED_TRIGGER_LOBBIES[lobby_override]]
        elif lobby_override:
            lobbies = [r for r in PHANTOM_LOBBY_ENSEMBLE if r.name == lobby_override]
        else:
            lobbies = PHANTOM_LOBBY_ENSEMBLE
        enc_mix_items = tuple(ARCHETYPE_ENCOUNTER_MIX[archetype].items())
        lobby_scores = {reg.name: 0.0 for reg in lobbies}
        lobby_fehps = {reg.name: 0.0 for reg in lobbies}
        exp_dps = exp_burst = exp_fehp = exp_sehp = exp_util = exp_team_shred = exp_b_shred = exp_stickiness = 0.0

        # Hoist lobby- and encounter-invariant scalars & dim_stack bases
        cdr_base_keep = _ds_keep(stats["global_cdr_sources"])
        best_cdr_seen = 1.0 - cdr_base_keep
        slow_res_base_keep = _ds_keep(stats["slow_resist_sources"])
        frs_base_keep = _ds_keep(stats["enemy_fire_rate_slow_sources"])
        b_shred_base_keep = _ds_keep(stats["bullet_shred_sources"])
        team_b_base_keep = _ds_keep(stats["team_single_b_shred_sources"])
        s_shred_base_keep = _ds_keep(stats["spirit_shred_sources"])
        team_s_base_keep = _ds_keep(stats["team_spirit_shred_sources"])

        single_ah = 1.0 - _ds_keep(stats["antiheal_sources"])
        aoe_ah = 1.0 - _ds_keep(stats["aoe_antiheal_sources"])
        eff_ah_primary_k = _k1(1.0 - _k1(single_ah) * _k1(aoe_ah))
        aoe_ah_k = _k1(aoe_ah)

        imbue_cdr_k = _k1(stats["imbue_cdr_pct"])
        ult_cdr_k = _k1(stats["ult_cdr_pct"])
        charged_cdr_k = _k1(stats["charged_ability_cdr"])
        life_thresh_cdr = stats["life_thresh_cdr"]
        indom_cdr_proc = stats["indom_cdr_proc"]
        wm_cd_per_hit = stats["witchmail_cd_per_hit"]
        has_wm = wm_cd_per_hit > 0.0
        has_bt = stats["blood_tribute_drain_dps"] > 0.0
        has_indom = stats["indom_cc_cleanse"] > 0.0 or stats["indom_barrier"] > 0.0
        has_fury_trance = "Fury Trance" in item_names
        has_crushing_fists = "Crushing Fists" in item_names
        has_berserker = stats["berserker_dmg_per_stack"] > 0.0
        has_rf = stats["return_fire_b_ref"] > 0.0
        has_merc = stats["mercurial_magic_base"] > 0.0
        has_tp = stats["torment_pulse_flat"] > 0.0
        has_er = stats["esc_res_per_shot"] > 0.0
        has_siphon = stats["siphon_hp_pct"] > 0.0

        common_b_sh = stats["common_b_shred_sources"]
        common_tb_sh = stats["common_team_b_shred_sources"]
        common_s_sh = stats["common_s_shred_sources"]
        common_ts_sh = stats["common_team_s_shred_sources"]
        cf_shred_ps = stats["crushing_fists_shred_per_stack"]
        cf_cap = stats["crushing_fists_max_stacks"]
        ha_shred_base = stats["hunter_aura_shred"]
        ha_frs_base = stats["hunter_aura_frs"]
        ha_solo_mult = stats["hunter_aura_solo_mult"]
        jug_frs_base = stats["juggernaut_frs"]
        snatch_s_shred = snatch_scale * stats["spirit_snatch_shred"] if stats["spirit_snatch_shred"] > 0.0 else 0.0
        snatch_ts_shred = snatch_scale * stats["spirit_snatch_team_shred"] if stats["spirit_snatch_team_shred"] > 0.0 else 0.0
        snatch_s_k = _k1(snatch_s_shred)
        snatch_ts_k = _k1(snatch_ts_shred)

        base_ult_cd = self.ult_cd_base + (self.ult_cd_t2 if cg_t2 else 0.0)
        base_ult_avail_const = min(1.0, 125.0 / max(60.0, base_ult_cd))
        base_ram_cd = (self.ram_cd_base + self.ram_cd_t3 * ram_t3_f) * self.ram_hit_cd_mult
        base_charges = self.bash_charges_base + (self.bash_charges_t2 if bash_t2 else 0.0)
        start_charges = 0.88 * base_charges + 0.55 * stats["bonus_charges"] + (self.blasted_slam_t2 if blasted_t2 else 0.0)
        base_between_cd = (self.bash_between_base + (self.bash_between_t3 if bash_t3 else 0.0)) * (1.0 - stats["between_charge_cdr"])
        base_bash_cd = self.bash_cd_base + (self.bash_cd_t1 if bash_t1 else 0.0)
        silence_mult = 0.65 if has_fury_trance else 1.0
        blasted_dur_base = self.blasted_dur * (1.0 + global_dur_pct)
        bash_ext_dur = 4.5 if bash_t3 else 2.8
        blasted_amp = self.blasted_amp_base + (self.blasted_amp_t2 if blasted_t2 else 0.0)
        blasted_reload_bash = self.blasted_reload_heavy if bash_t3 else self.blasted_reload_light
        extra_reloads_const = stats["extra_reloads_avoided"] + (0.25 if has_crushing_fists else 0.0)
        cf_manual_heavy_base = (0.35 if has_crushing_fists else 0.18) * 0.72
        bash_hit_prefix = 0.82 + 0.08 * min(0.5, bash_range_pct)
        fl_cd_mult = (1.0 + stats["focus_lens_amp"]) * (1.0 - 0.60 * stats["cheat_death_stall"]) * max(0.50, 1.0 - stats["self_dmg_pen_pct"])
        sp_theft_eff = stats["enemy_sp_theft"] + snatch_scale * stats["spirit_snatch_enemy_sp_theft"]

        hb_heal = stats["healbane_kill_heal"] + stats["healbane_kill_heal_boon"] * boons
        heal_amp_mult = stats["heal_amp_mult"]
        purge_heal = purge_active_heal * item_cdr_cap125 * heal_amp_mult
        self_drain_3_5 = stats["self_hp_drain_dps"] * 3.5
        self_drain_12 = stats["self_hp_drain_dps"] * 12.0
        combat_regen_3_5 = stats["combat_regen"] * 3.5 + flat_active_heal
        combat_regen_12 = stats["combat_regen"] * 12.0 + flat_active_heal + stats["flat_heal_12s_extra"]
        ls_flat = lifestrike_flat_heal + stats["lifestrike_flat_boon"] * boons if lifestrike_flat_heal > 0.0 else 0.0
        ls_pct = stats["lifestrike_pct_heal"] + stats["lifestrike_pct_boon"] * boons if lifestrike_flat_heal > 0.0 else 0.0
        ls_rem_p_base = (2.4 if bash_t3 else 1.7) * item_cdr_boost
        base_bullet_ls_k = _k1(base_bullet_ls)
        bar_b_amt = stats["barrier_hp_bullet"] + stats["barrier_hp_bullet_boon"] * boons
        bar_s_amt = stats["barrier_hp_spirit"] + stats["barrier_hp_spirit_boon"] * boons
        bar_all_base = stats["barrier_hp_all"] + stats["barrier_hp_all_boon"] * boons
        cd_mult = 1.0 + stats["cheat_death_stall"]
        cd_mult_s = 1.0 + 0.5 * stats["cheat_death_stall"]
        ram_t2_util = 0.08 * (self.ram_dur_t2 / 0.4) if ram_t2 else 0.0
        bash_t2_util = 0.05 * (self.bash_range_t2 / 2.0) if bash_t2 else 0.0
        static_util_offset = ram_t2_util + bash_t2_util + stats["control_proc_util"] - stats["utility_penalty"]

        phase_ov = 0.20 if cp.budget <= 4800 else (0.60 if cp.budget <= 14400 else 1.00)
        cc_phase = 0.50 if cp.budget <= 4800 else (0.78 if cp.budget <= 14400 else 1.00)
        is_early_budget = cp.budget <= 4800

        if is_bd_arch:
            if cp.budget <= 15000:
                dps_w, burst_w, ehp_w, util_w, econ_w = 0.36, 0.0, 0.64, 0.50, 0.55
            else:
                dps_w, burst_w, ehp_w, util_w, econ_w = 0.44, 0.0, 0.56, 0.48, 0.45
        elif is_cg_arch:
            dps_w, burst_w, ehp_w, util_w, econ_w = 0.28, 0.0, 0.72, 0.85, 0.40
        else:
            dps_w, burst_w, ehp_w, util_w, econ_w = 0.40, 0.16, 0.44, 0.35, 0.40
        econ_active_factor = (econ_n ** econ_w) * active_tax
        min_ehp_arch_mult = 3.85 if is_cg_arch else 3.5

        for enc_name, enc_w in enc_mix_items:
            enc = ENCOUNTER_REGIMES[enc_name]

            # Encounter-bounded safe toggle uptime for self-drain Blood Tribute, below-50%-HP Frenzy, & Indomitable auto-cleanse
            bt_up_12 = (0.40 if enc.is_duel else (0.30 if enc.name == "skirmish_3v3" else 0.22)) if has_bt else 0.0
            bt_up_focus = 0.20 if has_bt else 0.0
            ind_trig = ((0.25 if enc.is_duel else (0.48 if enc.name == "skirmish_3v3" else 0.65)) * item_cdr_cap125) if has_indom else 0.0

            # Chain Gang T3 grants UnstoppablePerHero (1.3s/hero) during Chain Gang teamfights
            ult_t = min(2.8, enc.ult_pull_targets * (1.0 + 0.22 * raw_radius_gain))
            cg_t3_unstop = 0.0
            if cg_t3_f > 0.0 and self.ult_unstop_t3 > 0.0:
                cg_t3_unstop = min(0.45, cg_t3_f * ult_phase_w * base_ult_avail_const * enc.ult_cast_prob * min(1.0, (self.ult_unstop_t3 * ult_t) / 10.0))

            if low_hp_sr > 0.0 or has_bt or has_indom or cg_t3_unstop > 0.0:
                sr_s_k = sr_base_keep
                sr_f_k = sr_base_keep
                if cg_t3_unstop > 0.0:
                    sr_s_k *= _k1(0.75 * cg_t3_unstop)
                    sr_f_k *= _k1(cg_t3_unstop)
                if low_hp_sr > 0.0:
                    sr_s_k *= _k1(low_hp_up_12 * low_hp_sr)
                    sr_f_k *= _k1(low_hp_up_5 * low_hp_sr)
                if has_bt and stats["blood_tribute_status_res"] > 0.0:
                    bt_sr = stats["blood_tribute_status_res"]
                    sr_s_k *= _k1(bt_up_12 * bt_sr)
                    # Cannot toggle on while CC'd on engage; unsafe to hold under focus burst
                    sr_f_k *= _k1(0.50 * bt_up_focus * bt_sr)
                if has_indom and stats["indom_cc_cleanse"] > 0.0:
                    ik = _k1(ind_trig * stats["indom_cc_cleanse"])
                    sr_s_k *= ik
                    sr_f_k *= ik
                status_resist_sust = 1.0 - sr_s_k
                status_resist_focus = 1.0 - sr_f_k
            else:
                status_resist_sust = status_resist_base
                status_resist_focus = status_resist_base

            slow_resist_pct = 1.0 - (slow_res_base_keep * _k1(0.55 * status_resist_sust) if status_resist_sust > 0.0 else slow_res_base_keep)
            debuff_linger_sust = 1.0 - 0.50 * status_resist_sust
            debuff_linger_focus = 1.0 - 0.50 * status_resist_focus
            b_shred_in_sust = cp.enemy_bullet_shred * debuff_linger_sust + stats["bullet_resist_penalty"]
            s_shred_in_sust = cp.enemy_spirit_shred * debuff_linger_sust
            b_shred_in_focus = cp.enemy_bullet_shred * debuff_linger_focus + stats["bullet_resist_penalty"]
            s_shred_in_focus = cp.enemy_spirit_shred * debuff_linger_focus

            combat_ms_enc = (
                blasted_ms_delta
                + stats["bonus_move_speed"]
                + ht_ms
                + low_hp_up_12 * low_hp_ms
                + bt_up_12 * stats["blood_tribute_ms"]
            )
            stickiness_raw = (0.044 / ms_denom) * combat_ms_enc + 0.12 * slow_resist_pct + stickiness_base_terms
            if stickiness_raw >= 0.0:
                stickiness_mult = 1.00 + 0.26 * (1.0 - math.exp(-stickiness_raw / 0.25))
            else:
                stickiness_mult = max(0.84, 1.00 + 0.35 * stickiness_raw)
            los_hold_util = 2.5 * (stickiness_mult - 1.0) if stickiness_mult > 1.0 else 0.0
            cc_resist_util = 0.25 * status_resist_sust

            # Encounter-exact LifeThreshold >= 65% HP uptime (14% in 6v6, 25% in 3v3, 38% in 1v1; self-drain drops HP below 65% faster)
            up65_12 = enc.above_65_uptime * (0.65 if has_bt else 1.0)
            up65_5 = min(0.55, enc.above_65_uptime * 1.45) * (0.70 if has_bt else 1.0)

            # Encounter-exact Hunter's Aura & Juggernaut with verified -50% fire-rate-slow cap
            ha_mult = ha_solo_mult if enc.is_duel else 1.0
            ha_shred_p = ha_shred_base * ha_mult * enc.hunter_aura_coverage
            ha_frs = ha_frs_base * ha_mult * enc.hunter_aura_coverage
            jug_frs = jug_frs_base * enc.juggernaut_uptime

            frs_k = frs_base_keep
            if ha_frs > 0.0:
                frs_k *= _k1(ha_frs)
            if jug_frs > 0.0:
                frs_k *= _k1(jug_frs)
            eff_fr_slow = 1.0 - frs_k
            if eff_fr_slow > 0.50:
                eff_fr_slow = 0.50

            kevlar_up = (enc.ult_cast_prob * base_ult_avail_const * ult_phase_w) if cg_unlocked else 0.0
            spirit_power = base_sp_core + up65_12 * stats["life_thresh_sp"] + kevlar_up * stats["kevlar_sp"]
            bash_sp = spirit_power + stats["charged_ability_sp"]
            ram_sp = spirit_power + stats["imbued_ram_sp"]

            # Chain Gang T1 (+40% resists during 2.8s tether dive)
            cg_t1_focus = (enc.ult_cast_prob * self.ult_res_t1 * min(1.0, ult_phase_w / 0.35)) if cg_t1 else 0.0
            cg_k = _k1(cg_t1_focus) if cg_t1_focus > 0.0 else 1.0
            b_pos_focus = 1.0 - perm_b_keep * temp_b_f_keep * cg_k
            s_pos_focus = 1.0 - perm_s_keep * temp_s_f_keep * cg_k
            b_pos_focus_k = _k1(b_pos_focus)

            inhib_dmg_red = enc.primary_target_threat_share * 0.85 * stats["enemy_outgoing_dmg_red"]
            melee_res_bonus = 1.0 + (0.065 if enc.is_duel else 0.032) * melee_res
            ballistic_wd = stats["ballistic_wd_per_hero"] * min(1.6, enc.aoe_cleave_targets) * 0.55

            # 6v6 Teammate debuff, resist-shred & anti-heal redundancy (0% in 1v1, scales with fight size & match phase)
            ally_debuff_ov = 0.0 if enc.is_duel else ((0.28 if enc.name == "skirmish_3v3" else 0.48) * phase_ov)
            ally_ah_base = 0.0 if enc.is_duel else ((0.22 if enc.name == "skirmish_3v3" else 0.40) * phase_ov)
            if hps_override is not None:
                ally_ah_base *= 0.65
            # Symmetric 6v6 ally resist-shred baseline from Train-calibrated lobby shred (0 in 1v1)
            ally_shred_w = 0.0 if enc.is_duel else (0.50 if enc.name == "skirmish_3v3" else 0.85)
            ally_b_shred = cp.enemy_bullet_shred * ally_shred_w
            ally_s_shred = cp.enemy_spirit_shred * ally_shred_w
            ally_b_k = _k1(ally_b_shred)
            ally_s_k = _k1(ally_s_shred)

            # Marginal anti-heal gain above baseline ally anti-heal (diminishing stacking across 6v6 team)
            marg_ah_primary = (1.0 - _k1(ally_ah_base) * eff_ah_primary_k) - ally_ah_base
            ally_ah_70 = ally_ah_base * 0.70
            marg_ah_aoe = (1.0 - _k1(ally_ah_70) * aoe_ah_k) - ally_ah_70
            virtual_antiheal_dps = eff_enemy_hps * (
                marg_ah_primary * 0.55 + marg_ah_aoe * max(0.0, enc.aoe_cleave_targets - 1.0) * 0.40
            )

            # Encounter-scaled enemy anti-heal on Billy
            raw_ah_pen_base = (1.0 - cp.enemy_antiheal_mult) * enc.antiheal_exposure * (1.0 - 0.14 * stats["proc_deflection_pct"])
            eff_antiheal_sust = max(0.45, min(0.95, 1.0 - raw_ah_pen_base * debuff_linger_sust))
            eff_antiheal_focus = max(0.45, min(0.95, 1.0 - raw_ah_pen_base * debuff_linger_focus))

            # Siphon Bullets
            siphon_dmg_12s = siphon_hp_focus = siphon_hp_sust = 0.0
            if has_siphon:
                st_12 = min(4.2, 3.0 * stickiness_mult)
                siphon_dmg_12s = st_12 * stats["siphon_hp_pct"] * cp.enemy_hp
                siphon_hp_focus = 0.85 * stats["siphon_hp_pct"] * cp.enemy_hp
                siphon_hp_sust = 0.50 * st_12 * stats["siphon_hp_pct"] * cp.enemy_hp

            # Real 6v6 CC exposure mitigated by Status Resistance
            cc_base = (0.04 if enc.is_duel else (0.11 if enc.name == "skirmish_3v3" else 0.18)) * cc_phase
            eff_cc_lock = cc_base * (1.0 - status_resist_sust)
            eff_cc_lock_focus = cc_base * (1.0 - status_resist_focus)
            cc_act_mult = 1.0 - eff_cc_lock
            cc_vuln_sust = 1.0 + 0.45 * eff_cc_lock
            cc_vuln_focus = 1.0 + 0.45 * eff_cc_lock_focus

            # AoE multi-target multipliers (single-counted sub-linear ult pull scaling)
            cleave_t = enc.aoe_cleave_targets
            eff_cleave_dps_mult = 1.0 + 0.65 * (cleave_t - 1.0)
            eff_ult_dps_mult = 1.0 + 0.65 * (ult_t - 1.0)
            eff_aoe9_mult = 1.0 + 0.65 * (enc.aoe_targets_9m - 1.0)
            cleave_hp_mult = 1.0 + 0.55 * (cleave_t - 1.0)

            # Encounter-level invariants reused across lobbies
            bash_hit_rate = min(0.95, bash_hit_prefix * (0.55 + 0.45 * stickiness_mult))
            manual_light_12s = 0.95 * stickiness_mult * cc_act_mult
            manual_heavy_12s = cf_manual_heavy_base * (0.7 + 0.3 * stickiness_mult) * cc_act_mult
            shoot_mult_12 = min(0.96, 0.86 * stickiness_mult) * cc_act_mult
            shoot_mult_5 = min(0.96, 0.90 * (0.55 + 0.45 * stickiness_mult)) * cc_act_mult

            hp_per_heavy = (
                (self.blasted_hp_base + self.blasted_hp_t3_flat) + (self.blasted_hp_sp + self.blasted_hp_t3_sp) * spirit_power
                if blasted_t3
                else self.blasted_hp_base + self.blasted_hp_sp * spirit_power
            )
            hp_per_light = hp_per_heavy * self.blasted_light_scale

            non_ov = 1.0 - ally_debuff_ov
            c_b_k = 1.0
            if common_b_sh:
                for x in common_b_sh:
                    c_b_k *= _k1(x * non_ov)
            c_tb_k = 1.0
            if common_tb_sh:
                for x in common_tb_sh:
                    c_tb_k *= _k1(x * non_ov)
            c_s_k = 1.0
            if common_s_sh:
                for x in common_s_sh:
                    c_s_k *= _k1(x * non_ov)
            c_ts_k = 1.0
            if common_ts_sh:
                for x in common_ts_sh:
                    c_ts_k *= _k1(x * non_ov)

            billy_s = 1.0 - s_shred_base_keep * c_s_k * snatch_s_k
            billy_ts = 1.0 - team_s_base_keep * c_ts_k * snatch_ts_k
            total_s_shred = (1.0 - ally_s_k * _k1(billy_s)) if ally_s_shred > 0.0 else billy_s
            team_s_shred = ((1.0 - ally_s_k * _k1(billy_ts)) - ally_s_shred) if ally_s_shred > 0.0 else billy_ts
            ha_shred_p_k = _k1(ha_shred_p) if ha_shred_p > 0.0 else 1.0
            ha_team_k = _k1(ha_shred_base * enc.aoe_shred_mult) if ha_shred_base > 0.0 else 1.0
            focus_ret = 1.0 if enc.is_duel else (0.78 if enc.name == "skirmish_3v3" else 0.65)

            base_fr_12 = (
                stats["fire_rate_pct"]
                + up65_12 * stats["life_thresh_fr"]
                + ht_fr
                + low_hp_up_12 * low_hp_fr
                + bt_up_12 * stats["blood_tribute_fr"]
            )
            base_fr_5 = (
                stats["fire_rate_pct"]
                + up65_5 * stats["life_thresh_fr"]
                + ht_fr
                + stats["fire_rate_pct_5s_extra"]
                + low_hp_up_5 * low_hp_fr
                + bt_up_focus * stats["blood_tribute_fr"]
            )
            base_rps_12 = self.base_rps * max(0.5, 1.0 + base_fr_12)
            wd_5s_base = wd_base_core + up65_5 * stats["life_thresh_wd"] + ballistic_wd + stats["weapon_dmg_pct_5s_extra"] + (self.ram_wd_t1 if ram_t1 else 0.0)
            wd_12s_base = wd_base_core + up65_12 * stats["life_thresh_wd"] + ballistic_wd

            bash_spirit_raw = (self.bash_dmg_base + self.bash_dmg_sp * bash_sp) * eff_cleave_dps_mult
            ram_dmg_raw = ((self.ram_dmg_base + self.ram_dmg_sp * ram_sp) * (1.0 + 0.45 * (cleave_t - 1.0))) if ram_unlocked else 0.0
            ult_full_raw = ((self.ult_dmg_base + self.ult_dmg_sp * spirit_power) + self.ult_dur * ult_dur_mult * (self.ult_dps_base + self.ult_dps_sp * spirit_power)) * eff_ult_dps_mult
            snatch_proc_raw = snatch_scale * (stats["spirit_snatch_proc_flat"] + stats["spirit_snatch_proc_sp"] * spirit_power)
            proc_spirit_raw = stats["proc_spirit_flat_12s"] + stats["proc_spirit_sp_coeff_12s"] * spirit_power + snatch_proc_raw
            aoe_proc_spirit_raw = (stats["aoe_proc_spirit_flat_12s"] + stats["aoe_proc_spirit_sp_coeff_12s"] * spirit_power) * eff_cleave_dps_mult
            proc_hp_pct_raw = (stats["proc_enemy_hp_pct_12s"] + stats["proc_enemy_hp_sp_coeff_12s"] * spirit_power) * cp.enemy_hp
            aoe_proc_hp_pct_raw = (stats["aoe_proc_enemy_hp_pct_12s"] + stats["aoe_proc_enemy_hp_sp_coeff_12s"] * spirit_power) * cp.enemy_hp * eff_aoe9_mult
            tp_raw = ((12.0 / stats["torment_pulse_cd"]) * 0.50 * eff_aoe9_mult * (stats["torment_pulse_flat"] + stats["torment_pulse_sp"] * spirit_power)) if has_tp else 0.0
            proc_spirit_sum_raw = proc_spirit_raw + aoe_proc_spirit_raw + proc_hp_pct_raw + aoe_proc_hp_pct_raw + tp_raw

            allied_base_dps = cp.focus_fire_dps * 0.52 * enc.allied_followup_mult
            heroic_team_dps = allied_base_dps * stats["heroic_aura_team_mult"]

            b_ex_sust = (1.0 - eff_fr_slow) * (1.0 - inhib_dmg_red) * hitbox_b_sust * deflect_mult * cc_vuln_sust
            b_ex_f = (1.0 - eff_fr_slow) * (1.0 - 0.70 * inhib_dmg_red) * hitbox_b_focus * deflect_mult * cc_vuln_focus
            s_ex_sust_pre = (1.0 - inhib_dmg_red) * (1.0 - sb_sust_red) * evasion_s_term * cc_vuln_sust
            s_ex_f_pre = (1.0 - 0.70 * inhib_dmg_red) * (1.0 - sb_focus_red) * evasion_s_term * cc_vuln_focus

            kill_heal_12s = enc.kill_events_12s * hb_heal
            kill_heal_3_5s = min(0.35, 0.30 * enc.kill_events_12s) * hb_heal
            base_raw_heal_3_5s = combat_regen_3_5 + kill_heal_3_5s + (0.8 * melee_lifesteal_flat if (lifestrike_flat_heal <= 0.0 and melee_lifesteal_flat > 0.0) else 0.0)
            base_raw_heal_12s = combat_regen_12 + kill_heal_12s + (1.4 * melee_lifesteal_flat if (lifestrike_flat_heal <= 0.0 and melee_lifesteal_flat > 0.0) else 0.0)
            heal_mult_3_5 = cc_act_mult * heal_amp_mult * eff_antiheal_focus
            heal_mult_12 = cc_act_mult * heal_amp_mult * eff_antiheal_sust
            drain_3_5 = purge_heal - self_drain_3_5 - bt_up_focus * stats["blood_tribute_drain_dps"] * 3.5
            drain_12 = purge_heal - self_drain_12 - bt_up_12 * stats["blood_tribute_drain_dps"] * 12.0
            eff_barrier_base = (
                (bar_all_base + stats["barrier_hp_sp_coeff"] * spirit_power) * item_cdr_cap125
                + kevlar_up * stats["kevlar_barrier"]
                + ind_trig * (stats["indom_barrier"] + stats["indom_barrier_sp"] * spirit_power)
            )
            eff_radius_util = item_range_gain + (0.55 * enc.ult_cast_prob) * cg_t3_range_gain
            cdr_enc_base_k = cdr_base_keep
            if life_thresh_cdr > 0.0:
                cdr_enc_base_k *= _k1(up65_12 * life_thresh_cdr)
            if has_indom and indom_cdr_proc > 0.0:
                cdr_enc_base_k *= _k1(ind_trig * indom_cdr_proc)

            f_sh = enc.focus_ehp_share
            ehp_f_exp = ehp_w * f_sh
            ehp_s_exp = ehp_w * (1.0 - f_sh)
            enc_focus_dps_30 = cp.focus_fire_dps * enc.focus_dps_mult * 0.30
            enc_min_ehp_base = cp.focus_fire_dps * enc.focus_dps_mult * min_ehp_arch_mult
            mit_b_term = max(0.14, 1.0 - (b_pos_sust - b_shred_in_sust)) * (1.0 - eff_fr_slow) * deflect_mult
            mit_s_term = max(0.14, 1.0 - (s_pos_sust - s_shred_in_sust))

            for reg_idx, reg in enumerate(lobbies):
                reg_w_norm = 1.0 if lobby_override else reg.weight
                cell_w = enc_w * reg_w_norm
                b_share = reg.bullet_dmg_share
                s_share = 1.0 - b_share

                # Hoisted across lobbies whenever Witchmail is absent (97%+ of evaluations)
                if reg_idx == 0 or has_wm:
                    wm_cdr = min(0.24, (wm_cd_per_hit / 4.0) * 0.26 * s_share) if has_wm else 0.0
                    global_cdr = 1.0 - (cdr_enc_base_k * _k1(wm_cdr) if wm_cdr > 0.0 else cdr_enc_base_k)
                    g_cdr_k = _k1(global_cdr)
                    ram_cdr = global_cdr if is_cg_arch else (1.0 - g_cdr_k * imbue_cdr_k)
                    ult_cdr = 1.0 - g_cdr_k * ult_cdr_k * (imbue_cdr_k if is_cg_arch else 1.0)
                    bash_cdr = 1.0 - g_cdr_k * charged_cdr_k
                    if global_cdr > best_cdr_seen:
                        best_cdr_seen = global_cdr
                    if ram_cdr > best_cdr_seen:
                        best_cdr_seen = ram_cdr
                    if ult_cdr > best_cdr_seen:
                        best_cdr_seen = ult_cdr

                    ram_cdr_mult = max(0.50, 1.0 - ram_cdr)
                    ult_cdr_mult = max(0.50, 1.0 - ult_cdr)
                    bash_cdr_mult = max(0.50, 1.0 - bash_cdr)

                    ram_cd = base_ram_cd * ram_cdr_mult
                    ram_casts_12s = min(2.0, 1.0 + max(0.0, (12.0 - ram_cd) / max(ram_cd, 4.0))) if ram_unlocked else 0.0
                    max_hp = base_max_hp * (1.0 + ram_t3_f * self.ram_hp_t3 * min(1.0, (0.65 * ram_dur_mult) / max(ram_cdr_mult, 0.55)))

                    ult_cd_eff = base_ult_cd * ult_cdr_mult
                    ult_avail = min(1.0, 125.0 / max(60.0, ult_cd_eff)) if cg_unlocked else 0.0
                    eff_ult_cast_prob = enc.ult_cast_prob * ult_avail

                    if bash_unlocked:
                        between_cd = base_between_cd * max(0.65, 1.0 - global_cdr)
                        recharge_cd = base_bash_cd * bash_cdr_mult
                        bashdowns_12s = min(start_charges + (12.0 / max(recharge_cd, 8.0)), 1.0 + (11.0 / max(between_cd, 2.0)), 3.7) * silence_mult * cc_act_mult
                        bashdowns_5s = min(start_charges + (4.5 / max(recharge_cd, 8.0)), 1.0 + (4.5 / max(between_cd, 2.0)), 2.6) * silence_mult * cc_act_mult
                        eff_bash_12s = bashdowns_12s * bash_hit_rate
                        eff_bash_5s = bashdowns_5s * bash_hit_rate
                    else:
                        bashdowns_12s = bashdowns_5s = eff_bash_12s = eff_bash_5s = 0.0

                    if blasted_unlocked:
                        blasted_dur_eff = blasted_dur_base + eff_bash_12s * bash_ext_dur
                        blasted_uptime = min(0.96, max(0.75, blasted_dur_eff / max(12.0, self.blasted_cd * max(0.55, 1.0 - global_cdr) * 0.65)))
                        gun_amp_mult = 1.0 + blasted_uptime * blasted_amp
                    else:
                        blasted_uptime = 0.0
                        gun_amp_mult = 1.0

                    bl_lock = self.blasted_cast_lock if blasted_unlocked else 0.0
                    ram_lock_5 = self.ram_anim_lock if ram_unlocked else 0.0
                    anim_12s = (
                        bashdowns_12s * self.bash_anim_lock
                        + ram_casts_12s * self.ram_anim_lock
                        + bl_lock
                        + eff_ult_cast_prob * ult_phase_w * self.ult_anim_lock
                        + manual_light_12s * 0.55
                        + manual_heavy_12s * 0.95
                    )
                    anim_5s = bashdowns_5s * self.bash_anim_lock + ram_lock_5 + bl_lock + 0.6 * 0.55
                    shoot_window_12s = max(3.0, (12.0 - min(5.6, anim_12s)) * shoot_mult_12)
                    shoot_window_5s = max(1.8, (5.0 - min(2.2, anim_5s)) * shoot_mult_5)

                    if bash_t3:
                        blasted_hp_3_5s = min(1150.0, blasted_uptime * (hp_per_heavy * min(eff_bash_5s * cleave_hp_mult, 2.8) + hp_per_light * 0.6))
                        blasted_hp_12s = min(1700.0, blasted_uptime * (hp_per_heavy * min((eff_bash_12s + manual_heavy_12s) * cleave_hp_mult, 4.2) + hp_per_light * manual_light_12s))
                    else:
                        blasted_hp_3_5s = min(1150.0, blasted_uptime * (hp_per_light * min((eff_bash_5s * cleave_hp_mult) + 0.8, 3.0) + hp_per_heavy * 0.20))
                        blasted_hp_12s = min(1700.0, blasted_uptime * (hp_per_light * (eff_bash_12s * cleave_hp_mult + manual_light_12s) + hp_per_heavy * manual_heavy_12s))

                    cf_shred_12 = cf_shred_5 = 0.0
                    if cf_shred_ps > 0.0:
                        st_gen_5 = ((2.0 if bash_t3 else 1.0) * eff_bash_5s + 0.6) * focus_ret
                        st_gen_12 = ((2.0 if bash_t3 else 1.0) * eff_bash_12s + 2.0 * manual_heavy_12s + manual_light_12s) * focus_ret
                        avg_st_5 = (0.5 * st_gen_5) if st_gen_5 <= cf_cap else cf_cap * (1.0 - 0.5 * cf_cap / st_gen_5)
                        avg_st_12 = (0.5 * st_gen_12) if st_gen_12 <= cf_cap else cf_cap * (1.0 - 0.5 * cf_cap / st_gen_12)
                        cf_shred_5 = cf_shred_ps * avg_st_5
                        cf_shred_12 = cf_shred_ps * avg_st_12

                    b_base_c_k = b_shred_base_keep * c_b_k * ha_shred_p_k
                    billy_b_12 = 1.0 - (b_base_c_k * _k1(cf_shred_12) if cf_shred_12 > 0.0 else b_base_c_k)
                    billy_b_5 = 1.0 - (b_base_c_k * _k1(cf_shred_5) if cf_shred_5 > 0.0 else b_base_c_k)
                    tb_base_c_k = team_b_base_keep * c_tb_k * ha_team_k
                    billy_tb = 1.0 - (tb_base_c_k * _k1(cf_shred_12 * 0.35) if cf_shred_12 > 0.0 else tb_base_c_k)

                    total_b_shred = (1.0 - ally_b_k * _k1(billy_b_12)) if ally_b_shred > 0.0 else billy_b_12
                    total_b_shred_5 = (1.0 - ally_b_k * _k1(billy_b_5)) if ally_b_shred > 0.0 else billy_b_5
                    team_b_shred = ((1.0 - ally_b_k * _k1(billy_tb)) - ally_b_shred) if ally_b_shred > 0.0 else billy_tb

                    if blasted_unlocked and blasted_uptime > 0.0:
                        n_l_12 = blasted_uptime * (manual_light_12s + (0.0 if bash_t3 else eff_bash_12s))
                        n_h_12 = blasted_uptime * (manual_heavy_12s + (eff_bash_12s if bash_t3 else 0.0))
                        n_l_5 = blasted_uptime * (0.6 + (0.0 if bash_t3 else eff_bash_5s))
                        n_h_5 = blasted_uptime * (eff_bash_5s if bash_t3 else 0.0)
                    else:
                        n_l_12 = n_h_12 = n_l_5 = n_h_5 = 0.0
                    ref_l_cap = self.blasted_reload_light * clip
                    ref_h_cap = self.blasted_reload_heavy * clip
                    extra_free_12 = clip * (1.0 + extra_reloads_const)
                    n_tot_12 = n_l_12 + n_h_12
                    n_tot_5 = n_l_5 + n_h_5

                    # Exact reload time conservation: t_fire + t_R * max(0, rps*t_fire - c_free)/clip = T
                    # with woven-interval Blasted overfill cap (cannot refill bullets not yet fired).
                    t_b12 = shoot_window_12s
                    c_free_b12 = extra_free_12
                    for _ in range(2):
                        if n_tot_12 > 0.0:
                            gap_b = (base_rps_12 * t_b12) / (n_tot_12 + 0.5)
                            rl = ref_l_cap if ref_l_cap < gap_b else gap_b
                            rh = ref_h_cap if ref_h_cap < gap_b else gap_b
                            c_free_b12 = extra_free_12 + n_l_12 * rl + n_h_12 * rh
                        if base_rps_12 * shoot_window_12s <= c_free_b12:
                            t_b12 = shoot_window_12s
                        else:
                            t_b12 = (shoot_window_12s * clip + c_free_b12 * eff_reload_t) / (clip + base_rps_12 * eff_reload_t)
                    manual_reloads_12s = max(0.0, (base_rps_12 * t_b12 - c_free_b12) * inv_clip)
                    ar_uptime = min(0.45, 0.04 + 0.38 * manual_reloads_12s) if active_reload_fr > 0.0 else 0.0

                    rps_12 = self.base_rps * max(0.5, 1.0 + base_fr_12 + ar_uptime * active_reload_fr)
                    rps_5 = self.base_rps * max(0.5, 1.0 + base_fr_5 + 0.5 * ar_uptime * active_reload_fr)

                    if ar_uptime > 0.0:
                        t_f12 = shoot_window_12s
                        c_free_12 = extra_free_12
                        for _ in range(2):
                            if n_tot_12 > 0.0:
                                gap_12 = (rps_12 * t_f12) / (n_tot_12 + 0.5)
                                rl = ref_l_cap if ref_l_cap < gap_12 else gap_12
                                rh = ref_h_cap if ref_h_cap < gap_12 else gap_12
                                c_free_12 = extra_free_12 + n_l_12 * rl + n_h_12 * rh
                            if rps_12 * shoot_window_12s <= c_free_12:
                                t_f12 = shoot_window_12s
                            else:
                                t_f12 = (shoot_window_12s * clip + c_free_12 * eff_reload_t) / (clip + rps_12 * eff_reload_t)
                    else:
                        t_f12 = t_b12
                    firing_12s = 1.8 if t_f12 < 1.8 else t_f12

                    t_f5 = shoot_window_5s
                    c_free_5 = clip
                    for _ in range(2):
                        if n_tot_5 > 0.0:
                            gap_5 = (rps_5 * t_f5) / (n_tot_5 + 0.75)
                            rl5 = ref_l_cap if ref_l_cap < gap_5 else gap_5
                            rh5 = ref_h_cap if ref_h_cap < gap_5 else gap_5
                            c_free_5 = clip + n_l_5 * rl5 + n_h_5 * rh5
                        if rps_5 * shoot_window_5s <= c_free_5:
                            t_f5 = shoot_window_5s
                        else:
                            t_f5 = (shoot_window_5s * clip + c_free_5 * eff_reload_t) / (clip + rps_5 * eff_reload_t)
                    firing_5s = 1.0 if t_f5 < 1.0 else t_f5

                    ram_wd_up = min(1.0, (self.ram_wd_dur_t1 * ram_dur_mult * ram_casts_12s) / 12.0) if ram_t1 else 0.0
                    wd_12s_no_berk = wd_12s_base + (self.ram_wd_t1 * ram_wd_up)
                    gun_pre_12 = rps_12 * firing_12s * bullet_base * gun_amp_mult * acc_crit
                    gun_pre_5 = rps_5 * firing_5s * bullet_base * gun_amp_mult * acc_crit

                    merc_spirit_raw = 0.0
                    if has_merc:
                        merc_duty = min(1.0, 12.0 / max(12.0, stats["mercurial_charge_cd"]))
                        merc_bullets = min(rps_12 * firing_12s, clip * merc_duty)
                        merc_pct = stats["mercurial_magic_base"] + stats["mercurial_magic_sp"] * spirit_power
                        merc_spirit_raw = merc_bullets * 0.68 * bullet_base * merc_pct

                    proc_spirit_all_raw = proc_spirit_sum_raw + merc_spirit_raw
                    bash_melee_cleave_base = bash_lvl_base * eff_cleave_dps_mult
                    heavy_cleave_base = heavy_lvl_base * eff_cleave_dps_mult
                    melee_b_12_base = eff_bash_12s * bash_melee_cleave_base + manual_light_12s * light_lvl_base + manual_heavy_12s * heavy_cleave_base
                    melee_b_5_base = eff_bash_5s * bash_melee_cleave_base + 0.6 * light_lvl_base
                    melee_s_12_raw = eff_bash_12s * bash_spirit_raw + ram_casts_12s * ram_dmg_raw + (eff_ult_cast_prob * ult_phase_w * 0.85) * ult_full_raw + proc_spirit_all_raw
                    melee_s_5_raw = eff_bash_5s * bash_spirit_raw + ram_dmg_raw + 0.4 * proc_spirit_all_raw

                    er_focus = er_sust = 0.0
                    if has_er:
                        shots_f = max(0.0, rps_5 * firing_5s * 0.65 * 0.68)
                        shots_s = max(0.0, rps_12 * firing_12s * 0.68)
                        er_ps = stats["esc_res_per_shot"]
                        n_cap = stats["esc_res_max"] / max(er_ps, 1e-6)
                        er_focus = er_ps * (0.5 * shots_f if shots_f <= n_cap else n_cap * (1.0 - 0.5 * n_cap / shots_f))
                        er_sust = er_ps * (0.5 * shots_s if shots_s <= n_cap else n_cap * (1.0 - 0.5 * n_cap / shots_s))

                    b_pos_sust_eff = (1.0 - b_pos_sust_k * _k1(er_sust)) if er_sust > 0.0 else b_pos_sust
                    b_pos_focus_eff = (1.0 - b_pos_focus_k * _k1(er_focus)) if er_focus > 0.0 else b_pos_focus

                    ls_flat_3_5 = ls_flat_12 = ls_b5_base = ls_b12_base = 0.0
                    if lifestrike_flat_heal > 0.0:
                        ls_p_burst = min(1.0, eff_bash_5s)
                        ls_flat_3_5 = ls_p_burst * ls_flat
                        ls_b5_base = ls_p_burst * ls_pct * bash_melee_cleave_base
                        rem_p = ls_rem_p_base
                        p_heavy = manual_heavy_12s if manual_heavy_12s < rem_p else rem_p
                        rem_p -= p_heavy
                        p_bash = eff_bash_12s if eff_bash_12s < rem_p else rem_p
                        rem_p -= p_bash
                        p_light = manual_light_12s if manual_light_12s < rem_p else rem_p
                        ls_flat_12 = (p_heavy + p_bash + p_light) * ls_flat
                        ls_b12_base = ls_pct * (p_heavy * heavy_cleave_base + p_bash * bash_melee_cleave_base + p_light * light_lvl_base)

                    eff_bullet_ls = (1.0 - base_bullet_ls_k * _k1(ar_uptime * active_reload_ls)) if ar_uptime > 0.0 else base_bullet_ls
                    raw_heal_fixed_3_5 = base_raw_heal_3_5s + ls_flat_3_5
                    raw_heal_fixed_12 = base_raw_heal_12s + ls_flat_12
                    hp_base_f = max_hp + blasted_hp_3_5s + siphon_hp_focus
                    hp_base_s = max_hp + blasted_hp_12s + siphon_hp_sust

                    attach_area_gain = ult_phase_w * ult_avail * enc.ult_value_mult * eff_radius_util
                    ult_cdr_util = (ult_phase_w * enc.ult_value_mult * 0.75 * ((1.0 / ult_cdr_mult) - 1.0)) if cg_unlocked else 0.0
                    bash_cc_util = 0.24 * eff_bash_12s * (1.0 + 0.45 * (cleave_t - 1.0))
                    engage_utility = max(
                        0.0,
                        1.30 * attach_area_gain
                        + ult_cdr_util
                        + los_hold_util
                        + bash_cc_util
                        + cc_resist_util
                        + static_util_offset,
                    )
                    util_n = 1.0 + 0.45 * (engage_utility ** 0.78)
                    util_econ_active = (util_n ** util_w) * econ_active_factor

                # --- Lobby-specific resistance, Berserker/Return Fire, EHP & scoring ---
                enemy_b_res = max(0.0, cp.enemy_bullet_resist + reg.enemy_bullet_resist_adj)
                enemy_s_res = max(0.0, cp.enemy_spirit_resist + reg.enemy_spirit_resist_adj)
                b_res_mult = 1.0 - (enemy_b_res - total_b_shred)
                b_res_mult_5 = 1.0 - (enemy_b_res - total_b_shred_5)
                s_res_mult = 1.0 - (enemy_s_res - total_s_shred)

                berserker_wp_12s = berserker_wp_5s = 0.0
                if has_berserker:
                    mit_mult = max(0.22, b_share * mit_b_term + s_share * mit_s_term)
                    hp_dps_in = enc_focus_dps_30 * reg.focus_dps_mult * mit_mult
                    max_st = stats["berserker_max_stacks"]
                    dmg_per_st = stats["berserker_dmg_per_stack"]
                    t_sat = (max_st * dmg_per_st) / max(hp_dps_in, 1.0)
                    avg_5 = (0.5 * hp_dps_in * 5.0 / dmg_per_st) if 5.0 <= t_sat else max_st * (1.0 - 0.5 * t_sat / 5.0)
                    avg_12 = (0.5 * hp_dps_in * 12.0 / dmg_per_st) if 12.0 <= t_sat else max_st * (1.0 - 0.5 * t_sat / 12.0)
                    berserker_wp_5s = avg_5 * stats["berserker_wp_per_stack"]
                    berserker_wp_12s = 0.85 * avg_12 * stats["berserker_wp_per_stack"]

                wd_12s_tot = wd_12s_no_berk + berserker_wp_12s
                wd_5s_tot = wd_5s_base + berserker_wp_5s
                gun_dmg_12s = gun_pre_12 * (1.0 + wd_12s_tot) * b_res_mult
                gun_dmg_5s = gun_pre_5 * (1.0 + wd_5s_tot) * b_res_mult_5
                melee_mult_12 = melee_mult_base + 0.50 * wd_12s_tot
                melee_mult_5 = melee_mult_base + 0.50 * wd_5s_tot

                rf_dmg_12s = 0.0
                if has_rf:
                    mit_rf = max(0.22, b_share * mit_b_term + s_share * mit_s_term)
                    inc_post_12 = enc_focus_dps_30 * reg.focus_dps_mult * mit_rf * 12.0
                    rf_dmg_12s = 0.03 * inc_post_12 * (b_share * stats["return_fire_b_ref"] * b_res_mult + s_share * stats["return_fire_s_ref"] * s_res_mult)

                melee_ab_12s = melee_b_12_base * melee_mult_12 * b_res_mult + melee_s_12_raw * s_res_mult + siphon_dmg_12s + rf_dmg_12s
                melee_ab_5s = melee_b_5_base * melee_mult_5 * b_res_mult_5 + melee_s_5_raw * s_res_mult + 0.35 * siphon_dmg_12s

                team_shred_dps = (
                    allied_base_dps * b_share * (team_b_shred / max(0.55, 1.0 - (enemy_b_res - ally_b_shred)))
                    + allied_base_dps * s_share * (team_s_shred / max(0.50, 1.0 - (enemy_s_res - ally_s_shred)))
                    + heroic_team_dps
                )
                skirmish_dps = ((gun_dmg_12s + melee_ab_12s) * fl_cd_mult) / 12.0 + virtual_antiheal_dps + team_shred_dps
                burst_5s = (gun_dmg_5s + melee_ab_5s) * fl_cd_mult + (virtual_antiheal_dps + team_shred_dps) * 5.0

                eff_enemy_sp = cp.enemy_sp * reg.enemy_sp_mult
                enemy_sp_supp = min(0.28, enc.primary_target_threat_share * (sp_theft_eff / (80.0 + eff_enemy_sp)))
                s_ex_sust = (1.0 - enemy_sp_supp) * s_ex_sust_pre
                s_ex_f = (1.0 - enemy_sp_supp) * s_ex_f_pre

                ehp_mult_sust, bar_mult_sust = shared_bar_ehp_and_barrier(
                    b_pos_sust_eff, s_pos_sust, b_share, s_share, b_ex_sust, s_ex_sust, b_shred_in_sust, s_shred_in_sust
                )
                ehp_mult_focus, bar_mult_focus = shared_bar_ehp_and_barrier(
                    b_pos_focus_eff, s_pos_focus, b_share, s_share, b_ex_f, s_ex_f, b_shred_in_focus, s_shred_in_focus
                )

                raw_heal_12s = raw_heal_fixed_12 + ls_b12_base * melee_mult_12 * b_res_mult + eff_bullet_ls * gun_dmg_12s + spirit_lifesteal * (melee_ab_12s * 0.55)
                raw_heal_3_5s = raw_heal_fixed_3_5 + ls_b5_base * melee_mult_5 * b_res_mult_5 + 0.28 * (eff_bullet_ls * gun_dmg_5s + spirit_lifesteal * (melee_ab_5s * 0.50))
                eff_heal_3_5s = raw_heal_3_5s * heal_mult_3_5 + drain_3_5
                eff_heal_12s = raw_heal_12s * heal_mult_12 + drain_12

                eff_barrier = eff_barrier_base
                if bar_b_amt > 0.0:
                    eff_barrier += bar_b_amt * (1.0 if b_share >= 0.45 else b_share / 0.45)
                if bar_s_amt > 0.0:
                    eff_barrier += bar_s_amt * (1.0 if s_share >= 0.45 else s_share / 0.45)

                hp_pool_f = hp_base_f + eff_heal_3_5s
                if hp_pool_f < 400.0:
                    hp_pool_f = 400.0
                hp_pool_s = hp_base_s + eff_heal_12s
                if hp_pool_s < 400.0:
                    hp_pool_s = 400.0
                ehp_focus = (hp_pool_f * ehp_mult_focus + eff_barrier * bar_mult_focus) * melee_res_bonus * cd_mult
                ehp_sustained = (hp_pool_s * ehp_mult_sust + eff_barrier * bar_mult_sust) * melee_res_bonus * cd_mult_s

                min_ehp_floor = enc_min_ehp_base * reg.focus_dps_mult
                surv_factor = (ehp_focus / min_ehp_floor) ** 1.8 if ehp_focus < min_ehp_floor else 1.0
                comfort_ehp = min_ehp_floor * 2.15
                eff_fehp_for_score = ehp_focus if ehp_focus <= comfort_ehp else comfort_ehp * ((ehp_focus / comfort_ehp) ** 0.62)

                lane_dps_factor = ((40.0 if skirmish_dps < 40.0 else skirmish_dps) / 100.0) ** 1.8 if (is_early_budget and skirmish_dps < 100.0) else 1.0

                dps_n = skirmish_dps / 250.0
                if dps_n < 0.15:
                    dps_n = 0.15
                ehp_f_n = eff_fehp_for_score / 4500.0
                if ehp_f_n < 0.15:
                    ehp_f_n = 0.15
                ehp_s_n = ehp_sustained / 5500.0
                if ehp_s_n < 0.15:
                    ehp_s_n = 0.15

                if burst_w > 0.0:
                    burst_n = burst_5s / 1350.0
                    if burst_n < 0.15:
                        burst_n = 0.15
                    sc = (dps_n ** dps_w) * (burst_n ** burst_w) * (ehp_f_n ** ehp_f_exp) * (ehp_s_n ** ehp_s_exp) * util_econ_active * surv_factor * lane_dps_factor
                else:
                    sc = (dps_n ** dps_w) * (ehp_f_n ** ehp_f_exp) * (ehp_s_n ** ehp_s_exp) * util_econ_active * surv_factor * lane_dps_factor

                lobby_scores[reg.name] += enc_w * sc
                lobby_fehps[reg.name] += enc_w * ehp_focus

                exp_dps += cell_w * skirmish_dps
                exp_burst += cell_w * burst_5s
                exp_fehp += cell_w * ehp_focus
                exp_sehp += cell_w * ehp_sustained
                exp_util += cell_w * engage_utility
                exp_team_shred += cell_w * team_shred_dps
                exp_b_shred += cell_w * billy_b_12
                exp_stickiness += cell_w * stickiness_mult

        if lobby_override:
            final_obj = lobby_scores[lobby_override]
        else:
            exp_score = sum(reg.weight * lobby_scores[reg.name] for reg in lobbies)
            worst_score = min(lobby_scores.values())
            final_obj = 0.75 * exp_score + 0.25 * worst_score

        return BuildMetrics(
            skirmish_dps=exp_dps,
            burst_5s_dmg=exp_burst,
            effective_hp_focus=exp_fehp,
            effective_hp_sustained=exp_sehp,
            engage_utility_score=exp_util,
            econ_tempo_score=econ_tempo,
            investment_bonus_value=stats["invest_weapon_dmg_pct"] + stats["invest_vit_hp_pct"] + stats["invest_spirit_power"] / 100.0,
            objective_score=final_obj,
            details={
                "boons": round(boons, 1),
                "ap": ap,
                "stickiness": round(exp_stickiness, 3),
                "cdr": round(best_cdr_seen, 3),
                "antiheal_dps": round(virtual_antiheal_dps, 1),
                "team_shred_dps": round(exp_team_shred, 1),
                "bullet_shred": round(exp_b_shred, 3),
                "ult_radius_m": round(eff_ult_r, 1),
                "fehp_spirit": round(lobby_fehps.get("spirit_heavy", exp_fehp), 0),
                "fehp_bal": round(lobby_fehps.get("balanced", exp_fehp), 0),
                "fehp_gun": round(lobby_fehps.get("gun_heavy", exp_fehp), 0),
                "score_spirit": round(lobby_scores.get("spirit_heavy", final_obj), 3),
                "score_gun": round(lobby_scores.get("gun_heavy", final_obj), 3),
            },
        )