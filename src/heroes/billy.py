from __future__ import annotations

import math
import re
from typing import Any

from items_v4 import boons_and_ap_at_souls, dim_stack, parse_level_curve
from .base import BuildMetrics, Checkpoint, EncounterRegime, HeroCombatModel, LobbyRegime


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
            # Explicit discrete upgrade state: (bash_lvl, blasted_lvl, ram_lvl, cg_lvl) in {0..3}^4
            b_lvl, bl_lvl, r_lvl, cg_lvl = ability_levels
            bash_t1, bash_t2, bash_t3_f = (b_lvl >= 1), (b_lvl >= 2), (1.0 if b_lvl >= 3 else 0.0)
            blasted_t1, blasted_t2, blasted_t3 = (bl_lvl >= 1), (bl_lvl >= 2), (bl_lvl >= 3)
            ram_t1, ram_t2, ram_t3_f = (r_lvl >= 1), (r_lvl >= 2), (1.0 if r_lvl >= 3 else 0.0)
            cg_t1, cg_t2, cg_t3_f = (cg_lvl >= 1), (cg_lvl >= 2), (1.0 if cg_lvl >= 3 else 0.0)
        else:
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
        status_resist_base = dim_stack(stats["status_resist_sources"])
        base_bullet_ls = dim_stack(stats["bullet_lifesteal_sources"])
        spirit_lifesteal = dim_stack(stats["spirit_lifesteal_sources"])
        low_hp_up_5 = 0.10 if (stats["low_hp_fr"] > 0 or stats["low_hp_ms"] > 0 or stats["low_hp_status_res"] > 0) else 0.0
        low_hp_up_12 = 0.25 if (stats["low_hp_fr"] > 0 or stats["low_hp_ms"] > 0 or stats["low_hp_status_res"] > 0) else 0.0

        # Healing Tempo activates reliably only if Billy has a non-innate healing source
        has_active_heal = (
            stats["lifestrike_flat_heal"] > 0
            or stats["melee_lifesteal_flat"] > 0
            or base_bullet_ls > 0
            or spirit_lifesteal > 0
            or stats["flat_active_heal"] > 0
            or stats["purge_active_heal"] > 0
            or "Dispel Magic" in item_names
        )
        ht_uptime = 0.75 if has_active_heal else 0.15
        ht_fr = ht_uptime * stats["healing_tempo_fr"]
        ht_ms = ht_uptime * stats["healing_tempo_ms"]

        # Shared range & duration invariants
        ram_dur_mult = 1.0 + stats["global_duration_pct"] + (stats["imbue_duration_pct"] if archetype != "chain_gang_initiator" else 0.0)
        ult_dur_mult = 1.0 + stats["global_duration_pct"] + (stats["imbue_duration_pct"] if archetype == "chain_gang_initiator" else 0.0)
        if archetype == "chain_gang_initiator" or ap >= 18:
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

        enemy_slow = dim_stack(stats["enemy_slow_sources"])
        enemy_dash_red = dim_stack(stats["enemy_dash_red_sources"])
        stickiness_base_terms = (
            0.042 * stats["bonus_stamina"]
            + 0.08 * stats["stamina_cdr"]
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
        reload_t = self.base_reload / max(0.5, 1.0 + stats["reload_speed_pct"])
        # Pro/Eternus headshot gun-weaving calibration (~22% headshot share)
        acc_crit = 0.68 * (1.0 + 0.22 * 0.65)

        melee_mult = 1.0 + stats["melee_dmg_pct"] + stats["colossus_active_melee_pct"]
        heavy_mult = 1.0 + stats["heavy_melee_pct"]
        light_raw = (self.base_light_melee + boons * self.melee_per_boon) * melee_mult
        heavy_raw = (self.base_heavy_melee + boons * self.melee_per_boon * 1.5) * melee_mult * heavy_mult
        bash_melee_raw = (self.bash_heavy_mult * heavy_raw) if bash_t3 else (self.bash_light_mult * light_raw)

        eff_enemy_hps = hps_override if hps_override is not None else cp.enemy_target_hps

        perm_s_with_snatch = list(stats["perm_s_res_sources"]) + (
            [snatch_scale * stats["spirit_snatch_sres"]] if stats["spirit_snatch_sres"] > 0 else []
        )
        b_pos_sust = dim_stack(stats["perm_b_res_sources"] + stats["temp_b_res_sust"])
        s_pos_sust = dim_stack(perm_s_with_snatch + stats["temp_s_res_sust"])

        deflect_mult = 1.0 - stats["bullet_deflection_pct"]
        # Move speed (including Blasted T1 speed delta) + bonus stamina both grant real skillshot/tracking evasion
        stamina_evasion = min(0.030, 0.008 * stats["bonus_stamina"] + 0.010 * stats["stamina_cdr"])
        evasion_mult = 1.0 - max(
            -0.04,
            min(0.10, (0.018 / ms_denom) * (stats["perm_combat_move_speed"] + blasted_ms_delta) + stamina_evasion),
        )
        hitbox_b_sust = (1.0 + stats["hitbox_bullet_vuln_sust"]) * evasion_mult
        hitbox_b_focus = (1.0 + stats["hitbox_bullet_vuln_focus"]) * evasion_mult
        sb_focus_red = 0.29 * stats["spellbreaker_proc_red"] if stats["spellbreaker_proc_red"] > 0 else 0.0
        sb_sust_red = 0.22 * stats["spellbreaker_proc_red"] if stats["spellbreaker_proc_red"] > 0 else 0.0
        melee_res = dim_stack(stats["melee_resist_sources"])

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
        b_th = stats["b_res_low_thresh"] if b_low_bonus > 0 else 0.0
        s_th = stats["s_res_low_thresh"] if s_low_bonus > 0 else 0.0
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
        enc_mix = ARCHETYPE_ENCOUNTER_MIX[archetype]
        lobby_scores = {reg.name: 0.0 for reg in lobbies}
        lobby_fehps = {reg.name: 0.0 for reg in lobbies}
        exp_dps = exp_burst = exp_fehp = exp_sehp = exp_util = exp_team_shred = exp_b_shred = exp_stickiness = 0.0
        best_cdr_seen = dim_stack(stats["global_cdr_sources"])

        for enc_name, enc_w in enc_mix.items():
            enc = ENCOUNTER_REGIMES[enc_name]

            # Encounter-bounded safe toggle uptime for self-drain Blood Tribute, below-50%-HP Frenzy, & Indomitable auto-cleanse
            has_bt = stats["blood_tribute_drain_dps"] > 0
            bt_up_12 = (0.40 if enc.is_duel else (0.30 if enc.name == "skirmish_3v3" else 0.22)) if has_bt else 0.0
            bt_up_focus = 0.20 if has_bt else 0.0
            has_indom = stats["indom_cc_cleanse"] > 0 or stats["indom_barrier"] > 0
            ind_trig = ((0.25 if enc.is_duel else (0.48 if enc.name == "skirmish_3v3" else 0.65)) * min(1.25, item_cdr_boost)) if has_indom else 0.0

            # Chain Gang T3 grants UnstoppablePerHero (1.3s/hero) during Chain Gang teamfights
            cg_t3_unstop = 0.0
            if cg_t3_f > 0.0 and self.ult_unstop_t3 > 0.0:
                est_pulls = min(2.8, enc.ult_pull_targets * (1.0 + 0.22 * raw_radius_gain))
                base_ult_avail = min(1.0, 125.0 / max(60.0, self.ult_cd_base + (self.ult_cd_t2 if cg_t2 else 0.0)))
                cg_t3_unstop = min(0.45, cg_t3_f * ult_phase_w * base_ult_avail * enc.ult_cast_prob * min(1.0, (self.ult_unstop_t3 * est_pulls) / 10.0))

            if stats["low_hp_status_res"] > 0 or has_bt or has_indom or cg_t3_unstop > 0.0:
                sr_sust_srcs = list(stats["status_resist_sources"])
                sr_focus_srcs = list(stats["status_resist_sources"])
                if cg_t3_unstop > 0.0:
                    sr_sust_srcs.append(0.75 * cg_t3_unstop)
                    sr_focus_srcs.append(cg_t3_unstop)
                if stats["low_hp_status_res"] > 0:
                    sr_sust_srcs.append(low_hp_up_12 * stats["low_hp_status_res"])
                    sr_focus_srcs.append(low_hp_up_5 * stats["low_hp_status_res"])
                if has_bt and stats["blood_tribute_status_res"] > 0:
                    sr_sust_srcs.append(bt_up_12 * stats["blood_tribute_status_res"])
                    # Cannot toggle on while CC'd on engage; unsafe to hold under focus burst
                    sr_focus_srcs.append(0.50 * bt_up_focus * stats["blood_tribute_status_res"])
                if has_indom and stats["indom_cc_cleanse"] > 0:
                    sr_sust_srcs.append(ind_trig * stats["indom_cc_cleanse"])
                    sr_focus_srcs.append(ind_trig * stats["indom_cc_cleanse"])
                status_resist_sust = dim_stack(sr_sust_srcs)
                status_resist_focus = dim_stack(sr_focus_srcs)
            else:
                status_resist_sust = status_resist_base
                status_resist_focus = status_resist_base

            eff_slow_res_srcs = list(stats["slow_resist_sources"]) + ([0.55 * status_resist_sust] if status_resist_sust > 0 else [])
            slow_resist_pct = dim_stack(eff_slow_res_srcs)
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
                + low_hp_up_12 * stats["low_hp_ms"]
                + bt_up_12 * stats["blood_tribute_ms"]
            )
            stickiness_raw = (0.044 / ms_denom) * combat_ms_enc + 0.12 * slow_resist_pct + stickiness_base_terms
            if stickiness_raw >= 0.0:
                stickiness_mult = 1.00 + 0.26 * (1.0 - math.exp(-stickiness_raw / 0.25))
            else:
                stickiness_mult = max(0.84, 1.00 + 0.35 * stickiness_raw)
            los_hold_util = 2.5 * max(0.0, stickiness_mult - 1.0)
            cc_resist_util = 0.25 * status_resist_sust

            # Encounter-exact LifeThreshold >= 65% HP uptime (14% in 6v6, 25% in 3v3, 38% in 1v1; self-drain drops HP below 65% faster)
            up65_12 = enc.above_65_uptime * (0.65 if has_bt else 1.0)
            up65_5 = min(0.55, enc.above_65_uptime * 1.45) * (0.70 if has_bt else 1.0)

            # Encounter-exact Hunter's Aura & Juggernaut with verified -50% fire-rate-slow cap
            ha_mult = stats["hunter_aura_solo_mult"] if enc.is_duel else 1.0
            ha_shred_p = stats["hunter_aura_shred"] * ha_mult * enc.hunter_aura_coverage
            ha_frs = stats["hunter_aura_frs"] * ha_mult * enc.hunter_aura_coverage
            jug_frs = stats["juggernaut_frs"] * enc.juggernaut_uptime

            frs_list = list(stats["enemy_fire_rate_slow_sources"])
            if ha_frs > 0:
                frs_list.append(ha_frs)
            if jug_frs > 0:
                frs_list.append(jug_frs)
            eff_fr_slow = min(0.50, dim_stack(frs_list))

            kevlar_up = enc.ult_cast_prob * ult_phase_w
            spirit_power = base_sp_core + up65_12 * stats["life_thresh_sp"] + kevlar_up * stats["kevlar_sp"]
            bash_sp = spirit_power + stats["charged_ability_sp"]
            ram_sp = spirit_power + stats["imbued_ram_sp"]

            # Chain Gang T1 (+40% resists during 2.8s tether dive)
            cg_t1_focus = (enc.ult_cast_prob * self.ult_res_t1 * min(1.0, ult_phase_w / 0.35)) if cg_t1 else 0.0
            temp_b_f = [min(0.85, x * item_cdr_boost) for x in stats["temp_b_res_focus"]]
            temp_s_f = [min(0.85, x * item_cdr_boost) for x in stats["temp_s_res_focus"]]
            if cg_t1_focus > 0:
                temp_b_f.append(cg_t1_focus)
                temp_s_f.append(cg_t1_focus)
            b_pos_focus = dim_stack(stats["perm_b_res_sources"] + temp_b_f)
            s_pos_focus = dim_stack(perm_s_with_snatch + temp_s_f)

            inhib_dmg_red = enc.primary_target_threat_share * 0.85 * stats["enemy_outgoing_dmg_red"]
            melee_res_bonus = 1.0 + (0.065 if enc.is_duel else 0.032) * melee_res
            ballistic_wd = stats["ballistic_wd_per_hero"] * min(1.6, enc.aoe_cleave_targets) * 0.55

            # 6v6 Teammate debuff, resist-shred & anti-heal redundancy (0% in 1v1, scales with fight size & match phase)
            phase_ov = 0.20 if cp.budget <= 4800 else (0.60 if cp.budget <= 14400 else 1.00)
            ally_debuff_ov = 0.0 if enc.is_duel else ((0.28 if enc.name == "skirmish_3v3" else 0.48) * phase_ov)
            ally_ah_base = 0.0 if enc.is_duel else ((0.22 if enc.name == "skirmish_3v3" else 0.40) * phase_ov)
            if hps_override is not None:
                ally_ah_base *= 0.65
            # Symmetric 6v6 ally resist-shred baseline from Train-calibrated lobby shred (0 in 1v1)
            ally_shred_w = 0.0 if enc.is_duel else (0.50 if enc.name == "skirmish_3v3" else 0.85)
            ally_b_shred = cp.enemy_bullet_shred * ally_shred_w
            ally_s_shred = cp.enemy_spirit_shred * ally_shred_w

            # Marginal anti-heal gain above baseline ally anti-heal (diminishing stacking across 6v6 team)
            single_ah = dim_stack(stats["antiheal_sources"])
            aoe_ah = dim_stack(stats["aoe_antiheal_sources"])
            eff_ah_primary = dim_stack([single_ah, aoe_ah])
            marg_ah_primary = dim_stack([ally_ah_base, eff_ah_primary]) - ally_ah_base
            marg_ah_aoe = dim_stack([ally_ah_base * 0.70, aoe_ah]) - (ally_ah_base * 0.70)
            virtual_antiheal_dps = eff_enemy_hps * (
                marg_ah_primary * 0.55 + marg_ah_aoe * max(0.0, enc.aoe_cleave_targets - 1.0) * 0.40
            )

            # Encounter-scaled enemy anti-heal on Billy (less uptime in 1v1 than 6v6; Plated Armor cuts Toxic Bullets; Debuff Resist shortens debuff duration)
            raw_ah_pen_base = (1.0 - cp.enemy_antiheal_mult) * enc.antiheal_exposure * (1.0 - 0.14 * stats["proc_deflection_pct"])
            eff_antiheal_sust = max(0.45, min(0.95, 1.0 - raw_ah_pen_base * debuff_linger_sust))
            eff_antiheal_focus = max(0.45, min(0.95, 1.0 - raw_ah_pen_base * debuff_linger_focus))

            # Siphon Bullets
            siphon_dmg_12s = siphon_hp_focus = siphon_hp_sust = 0.0
            if stats["siphon_hp_pct"] > 0:
                st_12 = min(4.2, 3.0 * stickiness_mult)
                siphon_dmg_12s = st_12 * stats["siphon_hp_pct"] * cp.enemy_hp
                siphon_hp_focus = 0.85 * stats["siphon_hp_pct"] * cp.enemy_hp
                siphon_hp_sust = 0.50 * st_12 * stats["siphon_hp_pct"] * cp.enemy_hp

            # Real 6v6 CC exposure mitigated by Status Resistance (Debuff Reducer / Dispel / Scourge / Spellbreaker)
            cc_phase = 0.50 if cp.budget <= 4800 else (0.78 if cp.budget <= 14400 else 1.00)
            cc_base = (0.04 if enc.is_duel else (0.11 if enc.name == "skirmish_3v3" else 0.18)) * cc_phase
            eff_cc_lock = cc_base * (1.0 - status_resist_sust)
            eff_cc_lock_focus = cc_base * (1.0 - status_resist_focus)
            cc_act_mult = 1.0 - eff_cc_lock
            cc_vuln_sust = 1.0 + 0.45 * eff_cc_lock
            cc_vuln_focus = 1.0 + 0.45 * eff_cc_lock_focus

            # AoE multi-target multipliers (single-counted sub-linear ult pull scaling)
            cleave_t = enc.aoe_cleave_targets
            ult_t = min(2.8, enc.ult_pull_targets * (1.0 + 0.22 * raw_radius_gain))

            for reg in lobbies:
                reg_w_norm = 1.0 if lobby_override else reg.weight
                cell_w = enc_w * reg_w_norm
                b_share = reg.bullet_dmg_share
                s_share = 1.0 - b_share

                # Dynamic CDR (base + LifeThreshold Enchanter's + Witchmail)
                wm_cdr = min(0.24, (stats["witchmail_cd_per_hit"] / 4.0) * 0.26 * s_share) if stats["witchmail_cd_per_hit"] > 0 else 0.0
                cdr_srcs = list(stats["global_cdr_sources"])
                if stats["life_thresh_cdr"] > 0:
                    cdr_srcs.append(up65_12 * stats["life_thresh_cdr"])
                if wm_cdr > 0:
                    cdr_srcs.append(wm_cdr)
                if has_indom and stats["indom_cdr_proc"] > 0:
                    cdr_srcs.append(ind_trig * stats["indom_cdr_proc"])
                global_cdr = dim_stack(cdr_srcs)
                ram_cdr = dim_stack([global_cdr, stats["imbue_cdr_pct"]]) if archetype != "chain_gang_initiator" else global_cdr
                ult_cdr = dim_stack([global_cdr, stats["ult_cdr_pct"], stats["imbue_cdr_pct"] if archetype == "chain_gang_initiator" else 0.0])
                bash_cdr = dim_stack([global_cdr, stats["charged_ability_cdr"]])
                best_cdr_seen = max(best_cdr_seen, global_cdr, ram_cdr, ult_cdr)

                ram_cdr_mult = max(0.50, 1.0 - ram_cdr)
                ult_cdr_mult = max(0.50, 1.0 - ult_cdr)
                bash_cdr_mult = max(0.50, 1.0 - bash_cdr)

                ram_cd = (self.ram_cd_base + self.ram_cd_t3 * ram_t3_f) * self.ram_hit_cd_mult * ram_cdr_mult
                ram_casts_12s = min(2.0, 1.0 + max(0.0, (12.0 - ram_cd) / max(ram_cd, 4.0)))
                max_hp = base_max_hp * (1.0 + ram_t3_f * self.ram_hp_t3 * min(1.0, (0.65 * ram_dur_mult) / max(ram_cdr_mult, 0.55)))

                # Exact .vdata Chain Gang cooldown (175s base, -40s at T2 = 135s)
                ult_cd_eff = (self.ult_cd_base + (self.ult_cd_t2 if cg_t2 else 0.0)) * ult_cdr_mult
                ult_avail = min(1.0, 125.0 / max(60.0, ult_cd_eff))
                eff_ult_cast_prob = enc.ult_cast_prob * ult_avail

                # Realistic Bashdown Charge Queue (Billy enters ~88% loaded on base charges; 3.7 practical 12s cap)
                base_charges = self.bash_charges_base + (self.bash_charges_t2 if bash_t2 else 0.0)
                start_charges = 0.88 * base_charges + 0.55 * stats["bonus_charges"] + (self.blasted_slam_t2 if blasted_t2 else 0.0)
                between_cd = (self.bash_between_base + (self.bash_between_t3 if bash_t3 else 0.0)) * (1.0 - stats["between_charge_cdr"]) * max(0.65, 1.0 - global_cdr)
                recharge_cd = (self.bash_cd_base + (self.bash_cd_t1 if bash_t1 else 0.0)) * bash_cdr_mult
                silence_mult = 0.65 if "Fury Trance" in item_names else 1.0

                bashdowns_12s = min(start_charges + (12.0 / max(recharge_cd, 8.0)), 1.0 + (11.0 / max(between_cd, 2.0)), 3.7) * silence_mult * cc_act_mult
                bashdowns_5s = min(start_charges + (4.5 / max(recharge_cd, 8.0)), 1.0 + (4.5 / max(between_cd, 2.0)), 2.6) * silence_mult * cc_act_mult

                bash_hit_rate = min(0.95, (0.82 + 0.08 * min(0.5, bash_range_pct)) * (0.55 + 0.45 * stickiness_mult))
                eff_bash_12s = bashdowns_12s * bash_hit_rate
                eff_bash_5s = bashdowns_5s * bash_hit_rate
                # Pro/Eternus parry discipline: tighter raw manual melees; parry-safe Bashdown T3 carries melee load
                manual_light_12s = 0.95 * stickiness_mult * cc_act_mult
                manual_heavy_12s = (0.35 if "Crushing Fists" in item_names else 0.18) * (0.7 + 0.3 * stickiness_mult) * 0.72 * cc_act_mult

                # Realistic Blasted uptime (8s base + melee extensions vs 25s CD)
                blasted_dur_eff = self.blasted_dur * (1.0 + stats["global_duration_pct"]) + eff_bash_12s * (4.5 if bash_t3 else 2.8)
                blasted_uptime = min(0.96, max(0.75, blasted_dur_eff / max(12.0, self.blasted_cd * max(0.55, 1.0 - global_cdr) * 0.65)))
                gun_amp_mult = 1.0 + blasted_uptime * (self.blasted_amp_base + (self.blasted_amp_t2 if blasted_t2 else 0.0))

                # Conservation of Time (Exact 12.0s & 5.0s animation-lock + CC-lock accounting)
                anim_12s = (
                    bashdowns_12s * self.bash_anim_lock
                    + ram_casts_12s * self.ram_anim_lock
                    + self.blasted_cast_lock
                    + eff_ult_cast_prob * ult_phase_w * self.ult_anim_lock
                    + manual_light_12s * 0.55
                    + manual_heavy_12s * 0.95
                )
                anim_5s = (
                    bashdowns_5s * self.bash_anim_lock
                    + self.ram_anim_lock
                    + self.blasted_cast_lock
                    + 0.6 * 0.55
                )
                shoot_window_12s = max(3.0, (12.0 - min(5.6, anim_12s)) * min(0.96, 0.86 * stickiness_mult) * cc_act_mult)
                shoot_window_5s = max(1.8, (5.0 - min(2.2, anim_5s)) * min(0.96, 0.90 * (0.55 + 0.45 * stickiness_mult)) * cc_act_mult)

                # Blasted Bonus Max HP (cleave hits in 3v3/6v6 ramp Blasted faster!)
                hp_per_heavy = (
                    (self.blasted_hp_base + self.blasted_hp_t3_flat) + (self.blasted_hp_sp + self.blasted_hp_t3_sp) * spirit_power
                    if blasted_t3
                    else self.blasted_hp_base + self.blasted_hp_sp * spirit_power
                )
                hp_per_light = hp_per_heavy * self.blasted_light_scale
                cleave_hp_mult = 1.0 + 0.55 * (cleave_t - 1.0)
                if bash_t3:
                    blasted_hp_3_5s = min(1150.0, blasted_uptime * (hp_per_heavy * min(eff_bash_5s * cleave_hp_mult, 2.8) + hp_per_light * 0.6))
                    blasted_hp_12s = min(1700.0, blasted_uptime * (hp_per_heavy * min((eff_bash_12s + manual_heavy_12s) * cleave_hp_mult, 4.2) + hp_per_light * manual_light_12s))
                else:
                    blasted_hp_3_5s = min(1150.0, blasted_uptime * (hp_per_light * min((eff_bash_5s * cleave_hp_mult) + 0.8, 3.0) + hp_per_heavy * 0.20))
                    blasted_hp_12s = min(1700.0, blasted_uptime * (hp_per_light * (eff_bash_12s * cleave_hp_mult + manual_light_12s) + hp_per_heavy * manual_heavy_12s))

                # Shreds (piecewise-linear Crushing Fists ramp from 0 stacks + 6v6 symmetric ally shred diminishing stacking!)
                cf_shred_12 = cf_shred_5 = 0.0
                if stats["crushing_fists_shred_per_stack"] > 0:
                    cf_cap = stats["crushing_fists_max_stacks"]
                    focus_ret = 1.0 if enc.is_duel else (0.78 if enc.name == "skirmish_3v3" else 0.65)
                    st_gen_5 = ((2.0 if bash_t3 else 1.0) * eff_bash_5s + 0.6) * focus_ret
                    st_gen_12 = ((2.0 if bash_t3 else 1.0) * eff_bash_12s + 2.0 * manual_heavy_12s + manual_light_12s) * focus_ret
                    avg_st_5 = (0.5 * st_gen_5) if st_gen_5 <= cf_cap else cf_cap * (1.0 - 0.5 * cf_cap / st_gen_5)
                    avg_st_12 = (0.5 * st_gen_12) if st_gen_12 <= cf_cap else cf_cap * (1.0 - 0.5 * cf_cap / st_gen_12)
                    cf_shred_5 = stats["crushing_fists_shred_per_stack"] * avg_st_5
                    cf_shred_12 = stats["crushing_fists_shred_per_stack"] * avg_st_12
                non_ov = 1.0 - ally_debuff_ov
                c_b_sh = [x * non_ov for x in stats["common_b_shred_sources"]] if stats["common_b_shred_sources"] else []
                c_tb_sh = [x * non_ov for x in stats["common_team_b_shred_sources"]] if stats["common_team_b_shred_sources"] else []
                c_s_sh = [x * non_ov for x in stats["common_s_shred_sources"]] if stats["common_s_shred_sources"] else []
                c_ts_sh = [x * non_ov for x in stats["common_team_s_shred_sources"]] if stats["common_team_s_shred_sources"] else []

                b_shreds_12 = list(stats["bullet_shred_sources"]) + c_b_sh + ([cf_shred_12] if cf_shred_12 > 0 else []) + ([ha_shred_p] if ha_shred_p > 0 else [])
                b_shreds_5 = list(stats["bullet_shred_sources"]) + c_b_sh + ([cf_shred_5] if cf_shred_5 > 0 else []) + ([ha_shred_p] if ha_shred_p > 0 else [])
                billy_b_12 = dim_stack(b_shreds_12)
                billy_b_5 = dim_stack(b_shreds_5)
                team_b_srcs = list(stats["team_single_b_shred_sources"]) + c_tb_sh + ([cf_shred_12 * 0.35] if cf_shred_12 > 0 else []) + ([stats["hunter_aura_shred"] * enc.aoe_shred_mult] if stats["hunter_aura_shred"] > 0 else [])
                billy_tb = dim_stack(team_b_srcs)

                s_shreds_enc = list(stats["spirit_shred_sources"]) + c_s_sh + ([snatch_scale * stats["spirit_snatch_shred"]] if stats["spirit_snatch_shred"] > 0 else [])
                team_s_srcs = list(stats["team_spirit_shred_sources"]) + c_ts_sh + ([snatch_scale * stats["spirit_snatch_team_shred"]] if stats["spirit_snatch_team_shred"] > 0 else [])
                billy_s = dim_stack(s_shreds_enc)
                billy_ts = dim_stack(team_s_srcs)

                total_b_shred = dim_stack([ally_b_shred, billy_b_12]) if ally_b_shred > 0 else billy_b_12
                total_b_shred_5 = dim_stack([ally_b_shred, billy_b_5]) if ally_b_shred > 0 else billy_b_5
                total_s_shred = dim_stack([ally_s_shred, billy_s]) if ally_s_shred > 0 else billy_s
                team_b_shred = (dim_stack([ally_b_shred, billy_tb]) - ally_b_shred) if ally_b_shred > 0 else billy_tb
                team_s_shred = (dim_stack([ally_s_shred, billy_ts]) - ally_s_shred) if ally_s_shred > 0 else billy_ts

                enemy_b_res = max(0.0, cp.enemy_bullet_resist + reg.enemy_bullet_resist_adj)
                enemy_s_res = max(0.0, cp.enemy_spirit_resist + reg.enemy_spirit_resist_adj)
                b_res_mult = 1.0 - (enemy_b_res - total_b_shred)
                b_res_mult_5 = 1.0 - (enemy_b_res - total_b_shred_5)
                s_res_mult = 1.0 - (enemy_s_res - total_s_shred)

                # Post-mitigation Berserker ramp
                berserker_wp_12s = berserker_wp_5s = 0.0
                if stats["berserker_dmg_per_stack"] > 0:
                    mit_mult = max(
                        0.22,
                        b_share * max(0.14, 1.0 - (b_pos_sust - b_shred_in_sust)) * (1.0 - eff_fr_slow) * deflect_mult
                        + s_share * max(0.14, 1.0 - (s_pos_sust - s_shred_in_sust)),
                    )
                    hp_dps_in = cp.focus_fire_dps * reg.focus_dps_mult * enc.focus_dps_mult * 0.30 * mit_mult
                    max_st = stats["berserker_max_stacks"]
                    dmg_per_st = stats["berserker_dmg_per_stack"]
                    t_sat = (max_st * dmg_per_st) / max(hp_dps_in, 1.0)
                    avg_5 = (0.5 * hp_dps_in * 5.0 / dmg_per_st) if 5.0 <= t_sat else max_st * (1.0 - 0.5 * t_sat / 5.0)
                    avg_12 = (0.5 * hp_dps_in * 12.0 / dmg_per_st) if 12.0 <= t_sat else max_st * (1.0 - 0.5 * t_sat / 12.0)
                    berserker_wp_5s = avg_5 * stats["berserker_wp_per_stack"]
                    berserker_wp_12s = 0.85 * avg_12 * stats["berserker_wp_per_stack"]

                # Gun DPS (strictly 1.0x single-target!)
                base_fr_12 = (
                    stats["fire_rate_pct"]
                    + up65_12 * stats["life_thresh_fr"]
                    + ht_fr
                    + low_hp_up_12 * stats["low_hp_fr"]
                    + bt_up_12 * stats["blood_tribute_fr"]
                )
                base_fr_5 = (
                    stats["fire_rate_pct"]
                    + up65_5 * stats["life_thresh_fr"]
                    + ht_fr
                    + stats["fire_rate_pct_5s_extra"]
                    + low_hp_up_5 * stats["low_hp_fr"]
                    + bt_up_focus * stats["blood_tribute_fr"]
                )
                base_rps_12 = self.base_rps * max(0.5, 1.0 + base_fr_12)
                reloads_avoided = (
                    eff_bash_12s * (self.blasted_reload_heavy if bash_t3 else self.blasted_reload_light)
                    + manual_light_12s * self.blasted_reload_light
                    + stats["extra_reloads_avoided"]
                    + (0.25 if "Crushing Fists" in item_names else 0.0)
                )
                shortfall_12s = max(0.0, (base_rps_12 * shoot_window_12s) - clip * (1.0 + reloads_avoided))
                manual_reloads_12s = shortfall_12s / max(clip, 1.0)
                ar_uptime = min(0.45, 0.04 + 0.38 * manual_reloads_12s) if stats["active_reload_fr"] > 0 else 0.0

                rps_12 = self.base_rps * max(0.5, 1.0 + base_fr_12 + ar_uptime * stats["active_reload_fr"])
                rps_5 = self.base_rps * max(0.5, 1.0 + base_fr_5 + 0.5 * ar_uptime * stats["active_reload_fr"])
                eff_reload_t = reload_t * (0.55 if stats["active_reload_fr"] > 0 else 1.0)

                sf_12_adj = max(0.0, (rps_12 * shoot_window_12s) - clip * (1.0 + reloads_avoided))
                firing_12s = max(1.8, shoot_window_12s * (shoot_window_12s / (shoot_window_12s + (sf_12_adj / max(clip, 1.0)) * eff_reload_t)))
                sf_5_adj = max(0.0, (rps_5 * shoot_window_5s) - clip * (1.0 + eff_bash_5s * (self.blasted_reload_heavy if bash_t3 else self.blasted_reload_light)))
                firing_5s = max(1.0, shoot_window_5s * (shoot_window_5s / (shoot_window_5s + (sf_5_adj / max(clip, 1.0)) * eff_reload_t)))

                ram_wd_up = min(1.0, (self.ram_wd_dur_t1 * ram_dur_mult * ram_casts_12s) / 12.0) if ram_t1 else 0.0
                wd_5s = wd_base_core + up65_5 * stats["life_thresh_wd"] + ballistic_wd + stats["weapon_dmg_pct_5s_extra"] + berserker_wp_5s + (self.ram_wd_t1 if ram_t1 else 0.0)
                wd_12s = wd_base_core + up65_12 * stats["life_thresh_wd"] + ballistic_wd + berserker_wp_12s + (self.ram_wd_t1 * ram_wd_up)

                raw_gun_12s = rps_12 * firing_12s * bullet_base * (1.0 + wd_12s) * gun_amp_mult * acc_crit
                raw_gun_5s = rps_5 * firing_5s * bullet_base * (1.0 + wd_5s) * gun_amp_mult * acc_crit
                gun_dmg_12s = raw_gun_12s * b_res_mult
                gun_dmg_5s = raw_gun_5s * b_res_mult_5

                merc_spirit_12s = 0.0
                if stats["mercurial_magic_base"] > 0:
                    # Exact .vdata: label="Base Bullet Damage", lasts "until your next reload" (<=1 clip per 14s/15s CD; spirit dmg cannot crit or scale with WD%)
                    merc_duty = min(1.0, 12.0 / max(12.0, stats["mercurial_charge_cd"]))
                    merc_bullets = min(rps_12 * firing_12s, clip * merc_duty)
                    merc_pct = stats["mercurial_magic_base"] + stats["mercurial_magic_sp"] * spirit_power
                    merc_spirit_12s = merc_bullets * 0.68 * bullet_base * merc_pct * s_res_mult

                # AoE-Scaled Bruiser Abilities + Melee + Procs (secondary targets weighted 0.65x vs primary focus target!)
                eff_cleave_dps_mult = 1.0 + 0.65 * (cleave_t - 1.0)
                eff_ult_dps_mult = 1.0 + 0.65 * (ult_t - 1.0)
                eff_aoe9_mult = 1.0 + 0.65 * (enc.aoe_targets_9m - 1.0)

                light_dmg = light_raw * b_res_mult
                light_dmg_5 = light_raw * b_res_mult_5
                heavy_dmg = heavy_raw * b_res_mult * eff_cleave_dps_mult
                bash_melee = bash_melee_raw * b_res_mult * eff_cleave_dps_mult
                bash_melee_5 = bash_melee_raw * b_res_mult_5 * eff_cleave_dps_mult
                bash_spirit = (self.bash_dmg_base + self.bash_dmg_sp * bash_sp) * s_res_mult * eff_cleave_dps_mult
                ram_dmg = (self.ram_dmg_base + self.ram_dmg_sp * ram_sp) * s_res_mult * (1.0 + 0.45 * (cleave_t - 1.0))
                ult_full = ((self.ult_dmg_base + self.ult_dmg_sp * spirit_power) + self.ult_dur * ult_dur_mult * (self.ult_dps_base + self.ult_dps_sp * spirit_power)) * s_res_mult * eff_ult_dps_mult

                snatch_proc_raw = snatch_scale * (stats["spirit_snatch_proc_flat"] + stats["spirit_snatch_proc_sp"] * spirit_power)
                proc_spirit_raw = stats["proc_spirit_flat_12s"] + stats["proc_spirit_sp_coeff_12s"] * spirit_power + snatch_proc_raw
                aoe_proc_spirit_raw = (stats["aoe_proc_spirit_flat_12s"] + stats["aoe_proc_spirit_sp_coeff_12s"] * spirit_power) * eff_cleave_dps_mult
                proc_hp_pct_raw = (stats["proc_enemy_hp_pct_12s"] + stats["proc_enemy_hp_sp_coeff_12s"] * spirit_power) * cp.enemy_hp
                aoe_proc_hp_pct_raw = (stats["aoe_proc_enemy_hp_pct_12s"] + stats["aoe_proc_enemy_hp_sp_coeff_12s"] * spirit_power) * cp.enemy_hp * eff_aoe9_mult

                tp_raw = 0.0
                if stats["torment_pulse_flat"] > 0:
                    pulses_12s = (12.0 / stats["torment_pulse_cd"]) * 0.50 * eff_aoe9_mult
                    tp_raw = pulses_12s * (stats["torment_pulse_flat"] + stats["torment_pulse_sp"] * spirit_power)

                rf_dmg_12s = 0.0
                if stats["return_fire_b_ref"] > 0:
                    mit_rf = max(
                        0.22,
                        b_share * max(0.14, 1.0 - (b_pos_sust - b_shred_in_sust)) * (1.0 - eff_fr_slow) * deflect_mult
                        + s_share * max(0.14, 1.0 - (s_pos_sust - s_shred_in_sust)),
                    )
                    inc_post_12 = cp.focus_fire_dps * reg.focus_dps_mult * enc.focus_dps_mult * 0.30 * mit_rf * 12.0
                    rf_dmg_12s = 0.03 * inc_post_12 * (b_share * stats["return_fire_b_ref"] * b_res_mult + s_share * stats["return_fire_s_ref"] * s_res_mult)

                proc_spirit_12s = (proc_spirit_raw + aoe_proc_spirit_raw + proc_hp_pct_raw + aoe_proc_hp_pct_raw + tp_raw) * s_res_mult + merc_spirit_12s

                melee_ab_12s = (
                    eff_bash_12s * (bash_spirit + bash_melee)
                    + manual_light_12s * light_dmg
                    + manual_heavy_12s * heavy_dmg
                    + ram_casts_12s * ram_dmg
                    + (eff_ult_cast_prob * ult_phase_w * 0.85) * ult_full
                    + proc_spirit_12s
                    + siphon_dmg_12s
                    + rf_dmg_12s
                )
                melee_ab_5s = (
                    eff_bash_5s * (bash_spirit + bash_melee_5)
                    + 0.6 * light_dmg_5
                    + 1.0 * ram_dmg
                    + 0.4 * proc_spirit_12s
                    + 0.35 * siphon_dmg_12s
                )

                fl_mult = 1.0 + stats["focus_lens_amp"]
                cd_dmg_pen = (1.0 - 0.60 * stats["cheat_death_stall"]) * max(0.50, 1.0 - stats["self_dmg_pen_pct"])
                # Sustained allied follow-up DPS (lobby-consistent bullet/spirit split, marginal above baseline ally shred)
                allied_base_dps = cp.focus_fire_dps * 0.52 * enc.allied_followup_mult
                team_shred_dps = (
                    allied_base_dps * b_share * (team_b_shred / max(0.55, 1.0 - (enemy_b_res - ally_b_shred)))
                    + allied_base_dps * s_share * (team_s_shred / max(0.50, 1.0 - (enemy_s_res - ally_s_shred)))
                    + allied_base_dps * stats["heroic_aura_team_mult"]
                )
                skirmish_dps = ((gun_dmg_12s + melee_ab_12s) * fl_mult * cd_dmg_pen) / 12.0 + virtual_antiheal_dps + team_shred_dps
                burst_5s = (gun_dmg_5s + melee_ab_5s) * fl_mult * cd_dmg_pen + (virtual_antiheal_dps + team_shred_dps) * 5.0

                # --- SURVIVABILITY: EXACT SHARED-HP-BAR PIECEWISE INTEGRATION ---
                eff_enemy_sp = cp.enemy_sp * reg.enemy_sp_mult
                sp_theft_eff = stats["enemy_sp_theft"] + snatch_scale * stats["spirit_snatch_enemy_sp_theft"]
                enemy_sp_supp = min(0.28, enc.primary_target_threat_share * (sp_theft_eff / (80.0 + eff_enemy_sp)))

                er_focus = er_sust = 0.0
                if stats["esc_res_per_shot"] > 0:
                    shots_f = max(0.0, rps_5 * firing_5s * 0.65 * 0.68)
                    shots_s = max(0.0, rps_12 * firing_12s * 0.68)
                    er_ps = stats["esc_res_per_shot"]
                    n_cap = stats["esc_res_max"] / max(er_ps, 1e-6)
                    er_focus = er_ps * (0.5 * shots_f if shots_f <= n_cap else n_cap * (1.0 - 0.5 * n_cap / shots_f))
                    er_sust = er_ps * (0.5 * shots_s if shots_s <= n_cap else n_cap * (1.0 - 0.5 * n_cap / shots_s))

                b_pos_sust_eff = dim_stack([b_pos_sust, er_sust]) if er_sust > 0 else b_pos_sust
                b_pos_focus_eff = dim_stack([b_pos_focus, er_focus]) if er_focus > 0 else b_pos_focus

                b_ex_sust = (1.0 - eff_fr_slow) * (1.0 - inhib_dmg_red) * hitbox_b_sust * deflect_mult * cc_vuln_sust
                s_ex_sust = (1.0 - enemy_sp_supp) * (1.0 - inhib_dmg_red) * (1.0 - sb_sust_red) * (0.5 + 0.5 * evasion_mult) * cc_vuln_sust
                ehp_mult_sust, bar_mult_sust = shared_bar_ehp_and_barrier(
                    b_pos_sust_eff, s_pos_sust, b_share, s_share, b_ex_sust, s_ex_sust, b_shred_in_sust, s_shred_in_sust
                )

                b_ex_f = (1.0 - eff_fr_slow) * (1.0 - 0.70 * inhib_dmg_red) * hitbox_b_focus * deflect_mult * cc_vuln_focus
                s_ex_f = (1.0 - enemy_sp_supp) * (1.0 - 0.70 * inhib_dmg_red) * (1.0 - sb_focus_red) * (0.5 + 0.5 * evasion_mult) * cc_vuln_focus
                ehp_mult_focus, bar_mult_focus = shared_bar_ehp_and_barrier(
                    b_pos_focus_eff, s_pos_focus, b_share, s_share, b_ex_f, s_ex_f, b_shred_in_focus, s_shred_in_focus
                )

                # Healing (exact .vdata boon-scaled & CD-bounded Lifestrike cleave + Healbane HealOnKill)
                hb_heal = stats["healbane_kill_heal"] + stats["healbane_kill_heal_boon"] * boons
                kill_heal_12s = enc.kill_events_12s * hb_heal
                kill_heal_3_5s = min(0.35, 0.30 * enc.kill_events_12s) * hb_heal
                raw_heal_3_5s = stats["combat_regen"] * 3.5 + stats["flat_active_heal"] + kill_heal_3_5s
                raw_heal_12s = stats["combat_regen"] * 12.0 + stats["flat_active_heal"] + stats["flat_heal_12s_extra"] + kill_heal_12s

                if stats["lifestrike_flat_heal"] > 0:
                    ls_flat = stats["lifestrike_flat_heal"] + stats["lifestrike_flat_boon"] * boons
                    ls_pct = stats["lifestrike_pct_heal"] + stats["lifestrike_pct_boon"] * boons
                    # 4.0s CD on Heavy/T3 Bashdown (6.0s on Light): max 1 proc in 3.5s burst window
                    ls_p_burst = min(1.0, eff_bash_5s)
                    raw_heal_3_5s += ls_p_burst * (ls_flat + ls_pct * bash_melee_5)
                    # 12s sustained procs bounded by both cooldown (with item CDR) and landed melee hits
                    rem_p = (2.4 if bash_t3 else 1.7) * item_cdr_boost
                    p_heavy = min(manual_heavy_12s, rem_p)
                    rem_p -= p_heavy
                    p_bash = min(eff_bash_12s, rem_p)
                    rem_p -= p_bash
                    p_light = min(manual_light_12s, rem_p)
                    raw_heal_12s += (p_heavy + p_bash + p_light) * ls_flat + ls_pct * (
                        p_heavy * heavy_dmg + p_bash * bash_melee + p_light * light_dmg
                    )
                elif stats["melee_lifesteal_flat"] > 0:
                    raw_heal_3_5s += 0.8 * stats["melee_lifesteal_flat"]
                    raw_heal_12s += 1.4 * stats["melee_lifesteal_flat"]

                eff_bullet_ls = dim_stack([base_bullet_ls, ar_uptime * stats["active_reload_ls"]]) if ar_uptime > 0 else base_bullet_ls
                raw_heal_12s += eff_bullet_ls * gun_dmg_12s + spirit_lifesteal * (melee_ab_12s * 0.55)
                raw_heal_3_5s += 0.28 * (eff_bullet_ls * gun_dmg_5s + spirit_lifesteal * (melee_ab_5s * 0.50))

                bt_drain_3_5 = bt_up_focus * stats["blood_tribute_drain_dps"] * 3.5
                bt_drain_12 = bt_up_12 * stats["blood_tribute_drain_dps"] * 12.0
                # Post-purge heal (Dispel Magic) resolves after clearing active anti-heal debuffs
                purge_heal = stats["purge_active_heal"] * min(1.25, item_cdr_boost) * stats["heal_amp_mult"]
                eff_heal_3_5s = raw_heal_3_5s * cc_act_mult * stats["heal_amp_mult"] * eff_antiheal_focus + purge_heal - stats["self_hp_drain_dps"] * 3.5 - bt_drain_3_5
                eff_heal_12s = raw_heal_12s * cc_act_mult * stats["heal_amp_mult"] * eff_antiheal_sust + purge_heal - stats["self_hp_drain_dps"] * 12.0 - bt_drain_12

                eff_barrier = (
                    (stats["barrier_hp_all"] + stats["barrier_hp_all_boon"] * boons + stats["barrier_hp_sp_coeff"] * spirit_power) * min(1.25, item_cdr_boost)
                    + (stats["barrier_hp_bullet"] + stats["barrier_hp_bullet_boon"] * boons) * min(1.0, b_share / 0.45)
                    + (stats["barrier_hp_spirit"] + stats["barrier_hp_spirit_boon"] * boons) * min(1.0, s_share / 0.45)
                    + kevlar_up * stats["kevlar_barrier"]
                    + ind_trig * (stats["indom_barrier"] + stats["indom_barrier_sp"] * spirit_power)
                )

                cd_mult = 1.0 + stats["cheat_death_stall"]
                hp_pool_f = max(400.0, max_hp + blasted_hp_3_5s + siphon_hp_focus + eff_heal_3_5s)
                hp_pool_s = max(400.0, max_hp + blasted_hp_12s + siphon_hp_sust + eff_heal_12s)
                ehp_focus = (hp_pool_f * ehp_mult_focus + eff_barrier * bar_mult_focus) * melee_res_bonus * cd_mult
                ehp_sustained = (hp_pool_s * ehp_mult_sust + eff_barrier * bar_mult_sust) * melee_res_bonus * (1.0 + 0.5 * stats["cheat_death_stall"])

                # Engage utility (LoS-realistic Chain Gang radius scaled by 175s ult availability)
                eff_radius_util = item_range_gain + (0.55 * enc.ult_cast_prob) * cg_t3_range_gain
                attach_area_gain = ult_phase_w * ult_avail * enc.ult_value_mult * eff_radius_util
                ult_cdr_util = ult_phase_w * enc.ult_value_mult * 0.75 * ((1.0 / ult_cdr_mult) - 1.0)
                bash_cc_util = 0.24 * eff_bash_12s * (1.0 + 0.45 * (cleave_t - 1.0))
                ram_t2_util = 0.08 * (self.ram_dur_t2 / 0.4) if ram_t2 else 0.0
                bash_t2_util = 0.05 * (self.bash_range_t2 / 2.0) if bash_t2 else 0.0
                engage_utility = max(
                    0.0,
                    1.30 * attach_area_gain
                    + ult_cdr_util
                    + los_hold_util
                    + bash_cc_util
                    + ram_t2_util
                    + bash_t2_util
                    + cc_resist_util
                    + stats["control_proc_util"]
                    - stats["utility_penalty"],
                )
                util_n = 1.0 + 0.45 * (engage_utility ** 0.78)

                # --- SATURATING SURVIVAL SCORING + LANE VIABILITY FLOOR ---
                min_ehp_floor = cp.focus_fire_dps * reg.focus_dps_mult * enc.focus_dps_mult * 3.5
                if archetype == "chain_gang_initiator":
                    min_ehp_floor *= 1.10
                surv_factor = (ehp_focus / min_ehp_floor) ** 1.8 if ehp_focus < min_ehp_floor else 1.0

                # Gentle saturation once FocusEHP clears 2.15x the burst floor (stops 6-tank low-DPS walls)
                comfort_ehp = min_ehp_floor * 2.15
                eff_fehp_for_score = ehp_focus if ehp_focus <= comfort_ehp else comfort_ehp * ((ehp_focus / comfort_ehp) ** 0.62)

                # Lane viability floor at early_4.8k (prevents unplayable 0-Weapon 55-DPS wave-stall starts)
                lane_dps_factor = 1.0
                if cp.budget <= 4800 and skirmish_dps < 100.0:
                    lane_dps_factor = (max(40.0, skirmish_dps) / 100.0) ** 1.8

                dps_n = max(0.15, skirmish_dps / 250.0)
                burst_n = max(0.15, burst_5s / 1350.0)
                ehp_f_n = max(0.15, eff_fehp_for_score / 4500.0)
                ehp_s_n = max(0.15, ehp_sustained / 5500.0)

                f_sh = enc.focus_ehp_share
                s_sh = 1.0 - f_sh
                if archetype == "bashdown_tempo":
                    if cp.budget <= 15000:
                        dps_w, ehp_w, util_w, econ_w = 0.36, 0.64, 0.50, 0.55
                    else:
                        dps_w, ehp_w, util_w, econ_w = 0.44, 0.56, 0.48, 0.45
                    sc = (dps_n ** dps_w) * (ehp_f_n ** (ehp_w * f_sh)) * (ehp_s_n ** (ehp_w * s_sh)) * (util_n ** util_w) * (econ_n ** econ_w)
                elif archetype == "chain_gang_initiator":
                    dps_w, ehp_w, util_w, econ_w = 0.28, 0.72, 0.85, 0.40
                    sc = (dps_n ** dps_w) * (ehp_f_n ** (ehp_w * f_sh)) * (ehp_s_n ** (ehp_w * s_sh)) * (util_n ** util_w) * (econ_n ** econ_w)
                else:
                    dps_w, burst_w, ehp_w, util_w, econ_w = 0.40, 0.16, 0.44, 0.35, 0.40
                    sc = (dps_n ** dps_w) * (burst_n ** burst_w) * (ehp_f_n ** (ehp_w * f_sh)) * (ehp_s_n ** (ehp_w * s_sh)) * (util_n ** util_w) * (econ_n ** econ_w)

                sc *= surv_factor * lane_dps_factor * active_tax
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