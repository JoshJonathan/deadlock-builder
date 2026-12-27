from __future__ import annotations

import math
import re
from typing import Any

from items_v4 import (
    SLOWHEX_MOVE_SIL_UTIL,
    boons_and_ap_at_souls, dim_stack, parse_level_curve,
)
from .base import BuildMetrics, Checkpoint, EncounterRegime, HeroCombatModel, LobbyRegime

_EXP = math.exp

# P3.2 Escalating Resilience fight windows & close-brawl hero-hit velocity
ER_FOCUS_WINDOW_S = 3.5
ER_SUST_WINDOW_S = 12.0
ER_HERO_HIT_RATE_FOCUS = 0.52
ER_HERO_HIT_RATE_SUST = 0.55

# P3.4 Bashdown multi-skirmish charge banking (physical shared clock replaces fixed anim budgets)
BASH_BANK_FRESH_PROB = 0.35
BASH_BANK_POST_CAMP_PROB = 0.40
BASH_BANK_POST_CAMP_IDLE_S = 12.0
BASH_BANK_CHAIN_PROB = 0.25
BASH_BANK_CHAIN_IDLE_S = 15.0

# P3.5a Crushing Fists / Melee Charge lunge stickiness, manual heavy cadence & team shred parity
MELEE_LUNGE_STICKINESS_COEFF = 0.08
MANUAL_HEAVY_BASE = 0.18
MANUAL_HEAVY_LUNGE_GAIN = 0.17
MANUAL_HEAVY_LAND_RATE = 0.72
CF_TEAM_SHRED_FACTOR = 0.60

# P3.5b Softened early-lane DPS floor (Melee Lifesteal / T1 sustain parity)
EARLY_DPS_FLOOR_4800 = 90.0
EARLY_DPS_FLOOR_EXP = 1.2

# --- P3G First-Principles Billy Ability & 12-Tier Constants ---
# Source2 Hammer units -> meters (ChargeSpeed 1200 hu/s -> 30.48 m/s)
SOURCE2_HU_TO_M = 0.0254

# Rising Ram: ground gap-close (T2-referenced), 3D vertical AA, stop-on-hit reliability, disengage & T3 20s HP
RAM_GAP_REACH_SCALE_M = 12.0       # Ground gap-close diminishing returns scale
RAM_GAP_STICKINESS_WEIGHT = 0.14   # Stickiness raw-term weight for Ram gap-close reach
RAM_AA_FLYING_FRAC = 0.45          # Fraction of time airborne heroes are flying when targeted
RAM_AA_BASE_HIT_RATE = 0.34        # Lower connect rate vs airborne targets
RAM_AA_REACH_SCALE_M = 14.0        # Vertical reach diminishing returns (angle limit + distance accuracy dropoff)
RAM_AA_UTIL_WEIGHT = 0.40          # Utility of vertical anti-air intercept / Bashdown setup
RAM_AA_MISS_PEN = 0.35             # Additional miss penalty when charging an airborne target
RAM_HIT_RATE_BASE = 0.65           # Base impact reliability at minimum reach
RAM_HIT_RATE_REACH_SPAN = 0.25     # Connect-rate gain from T2/Duration steering & reach
RAM_HIT_REACH_FLOOR_M = 5.0        # Minimum effective reach offset
RAM_HIT_REACH_SCALE_M = 10.0       # Reach scale for connect-rate improvement
RAM_STACK_CLEAVE_FRAC = 0.12       # Ram stops on first impact; only stacked <=1.5m heroes take multi-hit
RAM_KNOCKUP_UTIL_PER_HIT = 0.11    # Knock-up + 1.5s air-control (-70% air dash) disruption utility
RAM_DISENGAGE_OPP_PROB = 0.18      # Share of fights where Ram is used to disengage (eats full CD)
RAM_DISENGAGE_CADENCE_S = 22.0     # Reference skirmish cadence for disengage availability
RAM_DISENGAGE_REACH_SCALE_M = 14.0 # Retreat reach diminishing-returns scale
RAM_DISENGAGE_EHP_GAIN = 0.14      # Multiplicative survival gain when disengage succeeds
RAM_DISENGAGE_UTIL_GAIN = 0.12     # Escape / reset utility
RAM_SKIRMISH_CADENCE_S = 24.0      # Cadence for T3 20s Max HP pre-fight carryover
RAM_PREFIGHT_CARRY_WEIGHT = 0.35   # Probability of entering fight with active 20s T3 HP carryover
RAM_ENGAGE_DELAY_S = 0.85          # Time until first Ram hero impact in an active fight

# Chain Gang: tether-vs-LOS trade-off, Bashdown & allied AoE clumping, live-avail T1 resists & Mid-Boss T3
CG_BASE_YANK_COMPLETION = 0.78     # Yank completion rate at base 2.8s tether & baseline stickiness
CG_DUR_LOS_DECAY_PER_S = 0.08      # Longer pre-yank delay gives enemies more time to snap 0.5s LOS
CG_STICKINESS_LOS_SAVE = 0.35      # Stickiness helps hold chains in 1v1/3v3; fades in 6v6 scatter
CG_TETHER_LOCK_UTIL = 0.14         # Base anti-escape movement-ability lock + pull-slow utility
CG_CLUMP_ALLY_AOE_UTIL = 0.18      # Clumping value for all allied AoE spells & ults
CG_BASH_COMBO_SHARE = 0.55         # Share of post-yank Bashdowns hitting the Chain Gang clump
CG_T3_MIDBOSS_UTIL = 0.28          # Late-game Mid-Boss / Rejuv parry-immune secure utility

# Bashdown: 4m->6m melee slam vs 8m shockwave split, shared mobility escape, airborne hold/complete-miss
BASH_SLAM_GEO_BASE = 0.72          # Base geometric slam connect rate at 4m radius
BASH_SLAM_GEO_RADIUS_SPAN = 0.22   # Slam hit-rate gain from T2 (+2m) and Range items
BASH_SLAM_GEO_SCALE_M = 4.5        # Slam radius gain scale
BASH_WAVE_GEO_BASE = 0.88          # Base geometric shockwave connect rate at 8m radius
BASH_WAVE_GEO_RADIUS_SPAN = 0.10   # Shockwave hit-rate gain from Range items
BASH_WAVE_GEO_SCALE_M = 6.0        # Shockwave radius gain scale
BASH_MOBILITY_BASE = 0.62          # Shared mobility survival base (mobile heroes dodge both slam & wave)
BASH_MOBILITY_STICK_SLOPE = 0.38   # Stickiness counter-scaling against mobile escapes
BASH_AA_FLYING_FRAC = 0.45         # Fraction of time airborne heroes are flying when targeted
BASH_AA_HOLD_FRAC = 0.35           # Fraction of airborne attempts where Billy holds Bashdown for altitude
BASH_AA_HOLD_EXTRA_LOCK_S = 0.30   # Extra animation time when holding Bashdown
BASH_AA_COMPLETE_MISS = 0.35       # Complete whiff rate due to altitude (misses both slam and shockwave)

# Blasted: HealthBoostDuration=11s retention (no arbitrary HP/hit caps) & wrecked coverage
BLASTED_HP_RETENTION_12S = 0.92    # Effective 12s EHP retention of melee bonus HP stacks
BLASTED_HP_FOCUS_HIT_FRAC = 0.90   # Share of 5s melee hits landing inside the 3.5s focus window
BLASTED_HP_DECAY_PAD_S = 0.8       # Decay pad relative to HealthBoostDuration (11s * dur_mult)

# --- P3E Unified First-Principles Subsystem Constants (S0..S6) ---
# S0: Secondary innate physics
BULLET_SPEED_ACC_COEFF = 0.006
BULLET_SPEED_ORB_ECON = 0.015
ATTACK_RANGE_FALLOFF_COEFF = 0.035
SLIDE_EVASION_COEFF = 0.004
SLIDE_STICKINESS_COEFF = 0.008
SLIDE_AMMO_RELOAD_COEFF = 0.03
ZOOM_ACC_COEFF = 0.005
FOOTSTEP_FLANK_GAP_COEFF = 0.025
PARRY_BASE_CD_S = 5.0

# S1: Weapon on-hit, ramp, crit, pierce & cleave
GUN_HIT_RATE = 0.55
BILLY_SPREAD_HS_PROB = 0.045
HS_PROC_RELIABILITY = 0.72
HS_WAIT_EST_S = 2.60
SPELLSLINGER_RAMP_FRAC = 0.36
BURST_FIRE_POST_ENGAGE_MS_EFF = 0.40
INTENSIFYING_INTERRUPT_WEIGHT = 0.55
BURST_FIRE_FIRST_HIT_PAD_S = 0.45
BURST_FIRE_RETRIGGER_DELAY_S = 0.75
OVERFLOW_HERO_HIT_RATE = 0.55
RR_FIGHT_CADENCE_S = 25.0
RR_UNCAP_USE_FRAC = 0.45
MYSTIC_SHOT_FIRST_DELAY_S = 0.85
MYSTIC_SHOT_RETRIGGER_PAD_S = 0.75
CHAIN_LT_JUMP_SCALE = 1.40
ARMOR_PIERCE_DEFLECT_BONUS = 0.04
RICOCHET_CLEAVE_SCALE = 1.60
RICOCHET_SECONDARY_VALUE = 0.72
SPLIT_SHOT_FIGHT_CADENCE_S = 25.0
SPLIT_SHOT_CLEAVE_EFF = 0.55
SPLIT_SHOT_AVG_STACKS_MULTI = 2.2
BILLY_LONG_RANGE_UPTIME = 0.14

# S2: Spirit procs, imbues & resets
REVERB_DELAY_LAND_RATE = 0.72
SPIRIT_BURN_RAMP_START_FRAC = 0.55
LSCROLL_DELAY_LAND_RATE = 0.72
ARCANE_SURGE_BASE_UPTIME = 0.24
ARCANE_SURGE_STAM_COEFF = 0.06
ARCANE_SURGE_STAM_CDR_COEFF = 0.08
INFUSER_FIGHT_CADENCE_S = 25.0
ECHO_SHARD_FIGHT_CADENCE_S = 25.0
REFRESHER_FIGHT_CADENCE_S = 45.0
REFRESHER_ULT_READINESS_GAIN = 0.65
REFRESHER_MIDBOSS_UTIL = 0.30

# S3: Unified control, disarm, silence & anti-air (Dispel vs Unstoppable/Indomitable split)
CTRL_DISPEL_TAX_LATE = 0.15
CTRL_IMMUNITY_TAX_LATE = 0.14
CTRL_TARGET_MATCH_EFF = 0.50
DISARM_MIT_EFF = 0.55
DISARM_FOCUS_MULT = 1.25
SILENCE_MIT_EFF = 0.45
SILENCE_FOCUS_MULT = 1.20
AIRBORNE_DRAFT_PREVALENCE = 0.20
AA_GROUND_STICKINESS_GAIN = 0.20
AA_GROUND_UTIL_GAIN = 0.45
AA_KD_UTIL_GAIN = 0.35
LSCROLL_STUN_UTIL = 0.22

# S4: Healing, regen & sustain
MYSTIC_REGEN_UPTIME = 0.72
LOCKET_FIGHT_CADENCE_S = 25.0
LOCKET_PREFIGHT_BANK_STACKS = 3.5
LOCKET_DUEL_ENEMY_CASTS = 2.2
LOCKET_SKIRM_ENEMY_CASTS = 5.5
LOCKET_TF_ENEMY_CASTS = 9.5
LOCKET_STAMINA_PER_5_STACKS = 0.60
NOVA_FIGHT_CADENCE_S = 30.0
NOVA_ALLY_UTIL = 0.35
RESCUE_FIGHT_CADENCE_S = 30.0
RESCUE_CHANNEL_LOCK_FRAC = 0.85
RESCUE_ALLY_SAVE_UTIL = 0.45

# S5: Reactive parries (conservative high-rank bait/whiff physics)
CS_FIGHT_CADENCE_S = 25.0
CS_SPELL_OPP_PROB_12S = 0.35
CS_PARRY_RATE_GIVEN_OPP = 0.46
CS_UNCOND_PARRY_RATE = CS_SPELL_OPP_PROB_12S * CS_PARRY_RATE_GIVEN_OPP
CS_SPELL_MIT_FOCUS = 0.16
CS_SPELL_MIT_SUST = 0.07
CS_PARRY_WHIFF_LOCK_S = 0.30
REBUTTAL_MELEE_OPP_PROB_12S = 0.10
REBUTTAL_PARRY_RATE_GIVEN_OPP = 0.45
REBUTTAL_UNCOND_PARRY_RATE = REBUTTAL_MELEE_OPP_PROB_12S * REBUTTAL_PARRY_RATE_GIVEN_OPP
REBUTTAL_PARRY_HEAL_REF_DMG = 140.0
REBUTTAL_PARRY_BAIT_TAX = 0.030

# S6: Stealth / ambush
SHADOW_WEAVE_FIGHT_CADENCE_S = 30.0
SHADOW_WEAVE_AMBUSH_RELIABILITY = 0.38

# --- Phase 3H: Legacy .vdata Parity & Item-Ability Synergy Constants ---
# Gun buildup, SMG headshot shred, Heroic Aura overlap, Kinetic Dash, Ballistic non-hero stacks
HS_SHRED_TEAM_FACTOR = 0.65            # Team share on single-target headshot shred
HEROIC_AURA_ALLY_OVERLAP_KEEP = 0.78   # Non-stacking ally-copy discount on Heroic Aura passive +17% BRes
BALLISTIC_NONHERO_AVG_STACKS = 2.5     # Realistic trooper/neutral stacks carried into fight (max 8, 20s dur)
KDASH_BASE_UPTIME = 0.28               # Dash-Jump Fire Rate / clip uptime at base stamina
KDASH_STAM_COEFF = 0.06                # Extra uptime per bonus stamina bar
KDASH_STAM_CDR_COEFF = 0.08            # Extra uptime per stamina recovery
KDASH_UPTIME_CAP = 0.58                # Practical Dash-Jump uptime ceiling
KDASH_CLIP_REL_FACTOR = 0.72           # Bonus ammo realized before manual reload (Blasted melee refills preserve)
TOXIC_BLEED_REAPPLY_MULT = 1.35        # Sustained firing refresh multiplier on 4s Toxic Bullets bleed
INHIB_REAPPLY_MULT = 1.40              # Sustained firing refresh multiplier on 5s Inhibitor debuff
SLOW_BULLET_REAPPLY_MULT = 1.45        # Sustained firing refresh multiplier on 3.5s Slowing/Weighted slow

# Unstoppable + Chain Gang timing, T3 overlap & pre-T3 Mid-Boss secure
UNSTOP_CG_YANK_SAVE_GAIN = 0.14        # Pre-yank CC/interrupt immunity boosting Chain Gang yank completion
UNSTOP_CG_T3_OVERLAP_DISCOUNT = 0.45   # Honest post-yank Unstoppable overlap discount once CG T3 is unlocked
UNSTOP_MIDBOSS_UTIL = 0.22             # Mid-Boss / Rejuv secure utility when CG T3 is not yet unlocked

# Suppressor backline reach & Counterspell parry-reset follow-up
SUPP_BASE_BACKLINE_REACH = 0.45        # Baseline Billy backline gun-carry reach (matches legacy 0.45)
SUPP_GAP_REACH_SLOPE = 0.22            # Backline reach gain per unit gap-close / Ram reach / range
SUPP_BACKLINE_REACH_MIN = 0.28         # Lower bound when heavily kited / low reach
SUPP_BACKLINE_REACH_MAX = 0.80         # Upper bound with full dive/range kit
CS_PARRY_RESET_MELEE_OPP = 0.18        # Melee-brawl follow-up parry opportunity after spell-parry reset
CS_PARRY_RESET_DMG_SAVED = 140.0       # Reference parried melee swing prevented on reset

# --- Phase 3I: Unified 5s/12s Fight Clock & Shared 12s Stamina Pool Constants ---
# Verified .vdata active cast delays (seconds) and base cooldowns for combat actives
ACTIVE_ITEM_CAST_LOCKS: tuple[tuple[str, float, float], ...] = (
    ("Phantom Strike", 0.35, 35.0),
    ("Refresher", 0.60, 300.0),
    ("Scourge", 0.25, 35.0),
    ("Healing Nova", 0.25, 60.0),
    ("Capacitor", 0.20, 40.0),
    ("Vortex Web", 0.20, 42.0),
    ("Echo Shard", 0.20, 30.0),
    ("Guardian Ward", 0.20, 60.0),
    ("Divine Barrier", 0.20, 55.0),
    ("Alchemical Fire", 0.20, 30.0),
    ("Magic Carpet", 0.20, 32.0),
    ("Silence Wave", 0.10, 42.0),
    ("Slowing Hex", 0.10, 29.0),
    ("Spirit Sap", 0.10, 22.0),
    ("Focus Lens", 0.10, 40.0),
    ("Rusted Barrel", 0.10, 16.0),
    ("Disarming Hex", 0.10, 16.0),
    ("Decay", 0.10, 30.0),
    ("Knockdown", 0.10, 35.0),
    ("Restorative Locket", 0.10, 20.0),
    ("Cursed Relic", 0.10, 55.0),
)
STAM_START_BANK_FRAC = 0.85            # Share of max stamina banked entering a fight
STAM_RESERVE_BARS = 1.0                # Reactive stamina reserve kept for dodge/retreat
DASH_JUMP_COST_BARS = 2.0              # Verified live 2-bar Dash-Jump cost (Kinetic Dash & Arcane Surge)
DASH_JUMP_OPP_WIN1 = 0.48              # Realistic non-robotic Dash-Jump engagement opportunity (first 7s)
DASH_JUMP_OPP_WIN2 = 0.34              # Realistic second-window Dash-Jump opportunity (7..12s)
DASH_JUMP_REACTIVE_DRAIN_FRAC = 0.50   # Share of Dash-Jump spend draining reactive dodge reserve (forward chase kept)


def _ds_keep(values: list[float]) -> float:
    acc = 1.0
    for v in values:
        if v > 0.0:
            acc *= 0.10 if v >= 0.90 else (1.0 - v)
    return acc


def _k1(v: float) -> float:
    return 1.0 if v <= 0.0 else (0.10 if v >= 0.90 else 1.0 - v)


def _smooth_t(ap_f: float, thr: float, hw: float = 1.5) -> float:
    v = (ap_f - (thr - hw)) / (2.0 * hw)
    return 0.0 if v <= 0.0 else (1.0 if v >= 1.0 else v)


def _shared_bar_ehp_piecewise(
    b_pos: float,
    s_pos: float,
    b_share: float,
    s_share: float,
    b_ex: float,
    s_ex: float,
    b_shred_eff: float,
    s_shred_eff: float,
    has_b_th: bool,
    has_s_th: bool,
    b_th: float,
    s_th: float,
    b_low_keep: float,
    s_low_keep: float,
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
    LobbyRegime("spirit_heavy", 0.30, 0.32, -0.021, +0.015, 1.12, 1.05),
    LobbyRegime("balanced",     0.45, 0.46,  0.000,  0.000, 1.00, 1.00),
    LobbyRegime("gun_heavy",    0.25, 0.59, +0.022, -0.016, 0.87, 1.06),
]

SKEWED_TRIGGER_LOBBIES: dict[str, LobbyRegime] = {
    "spirit_skew": LobbyRegime("spirit_skew", 1.0, 0.29, -0.030, +0.025, 1.16, 1.08),
    "gun_skew":    LobbyRegime("gun_skew",    1.0, 0.63, +0.028, -0.018, 0.80, 1.08),
}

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


def _pack_lobby(reg: LobbyRegime) -> tuple[str, float, float, float, float, float, float, float, float, float]:
    b_sh = reg.bullet_dmg_share
    s_sh = 1.0 - b_sh
    return (
        reg.name, reg.weight, b_sh, s_sh,
        reg.enemy_bullet_resist_adj, reg.enemy_spirit_resist_adj,
        reg.enemy_sp_mult, reg.focus_dps_mult,
        1.0 if b_sh >= 0.45 else b_sh / 0.45,
        1.0 if s_sh >= 0.45 else s_sh / 0.45,
    )


_PHANTOM_LOBBY_PACKED = tuple(_pack_lobby(r) for r in PHANTOM_LOBBY_ENSEMBLE)
_SINGLE_LOBBY_PACKED: dict[str, tuple[tuple[str, float, float, float, float, float, float, float, float, float], ...]] = {
    r.name: (_pack_lobby(r),) for r in (*PHANTOM_LOBBY_ENSEMBLE, *SKEWED_TRIGGER_LOBBIES.values())
}


def _pack_enc(enc: EncounterRegime, enc_w: float) -> tuple[Any, ...]:
    is_duel = enc.is_duel
    is_skirm = enc.name == "skirmish_3v3"
    cleave_t = enc.aoe_cleave_targets
    ram_cleave_mult = 1.0 + RAM_STACK_CLEAVE_FRAC * (cleave_t - 1.0)
    return (
        enc_w,
        is_duel,
        0.40 if is_duel else (0.30 if is_skirm else 0.22),
        0.25 if is_duel else (0.48 if is_skirm else 0.65),
        enc.ult_pull_targets,
        enc.ult_cast_prob,
        enc.above_65_uptime,
        min(0.55, enc.above_65_uptime * 1.45),
        enc.hunter_aura_coverage,
        enc.juggernaut_uptime,
        enc.primary_target_threat_share,
        enc.primary_target_threat_share * 0.85,
        0.065 if is_duel else 0.032,
        min(1.6, cleave_t) * 0.55,
        0.0 if is_duel else (0.28 if is_skirm else 0.48),
        0.0 if is_duel else (0.22 if is_skirm else 0.40),
        0.0 if is_duel else (0.50 if is_skirm else 0.85),
        max(0.0, cleave_t - 1.0) * 0.40,
        enc.antiheal_exposure,
        0.04 if is_duel else (0.11 if is_skirm else 0.18),
        1.0 + 0.65 * (cleave_t - 1.0),
        1.0 + 0.65 * (enc.aoe_targets_9m - 1.0),
        1.0 + 0.55 * (cleave_t - 1.0),
        ram_cleave_mult,
        0.24 * ram_cleave_mult,
        enc.aoe_shred_mult,
        1.0 if is_duel else (0.78 if is_skirm else 0.65),
        enc.allied_followup_mult,
        enc.kill_events_12s,
        min(0.35, 0.30 * enc.kill_events_12s),
        enc.focus_ehp_share,
        1.0 - enc.focus_ehp_share,
        enc.focus_dps_mult,
        enc.ult_value_mult,
    )


_ARCHETYPE_ENC_PACKED: dict[str, tuple[tuple[Any, ...], ...]] = {
    arch: tuple(_pack_enc(ENCOUNTER_REGIMES[en], ew) for en, ew in mix.items())
    for arch, mix in ARCHETYPE_ENCOUNTER_MIX.items()
}


class BillyCombatModel(HeroCombatModel):
    hero_id = 72
    hero_name = "Billy"
    archetypes = [
        "bashdown_tempo",
    ]

    def __init__(self, hero_json: dict[str, Any], kit_items: list[dict[str, Any]]) -> None:
        ss = hero_json["starting_stats"]
        lvl = hero_json["standard_level_up_upgrades"]

        self.level_curve = parse_level_curve(hero_json)
        self._boon_cache: dict[float, tuple[float, int, float]] = {}
        self.base_hp = float(ss["max_health"]["value"])
        self.hp_per_boon = float(lvl["MODIFIER_VALUE_BASE_HEALTH_FROM_LEVEL"])
        self.base_move_speed = float(ss["max_move_speed"]["value"])
        self.base_stamina = float((ss.get("stamina") or {}).get("value", 3.0))
        self.base_stamina_regen = float((ss.get("stamina_regen_per_second") or {}).get("value", 0.222222))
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

        by_ab = {str(i.get("name")): i for i in kit_items if i.get("type") == "ability"}
        blasted = by_ab["Blasted"]
        cg = by_ab["Chain Gang"]
        ram = by_ab["Rising Ram"]
        bash = by_ab["Bashdown"]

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
        self.blasted_ext_light = _ab_prop(blasted, "DurationPerLightMelee", 2.8)[0]
        self.blasted_ext_heavy = _ab_prop(blasted, "DurationPerHeavyMelee", 4.5)[0]
        self.blasted_hp_dur = _ab_prop(blasted, "HealthBoostDuration", 11.0)[0]
        self.blasted_wrecked_dur = _ab_prop(blasted, "BulletDamageAmpDuration", 7.0)[0]
        self.blasted_max_dur = _ab_prop(blasted, "MaxDuration", 35.0)[0]

        self.bash_cd_base = _ab_prop(bash, "AbilityCooldown", 35.0)[0]
        self.bash_cd_t1 = _ab_upg(bash, 1, "AbilityCooldown", False, -10.0)
        self.bash_charges_base = _ab_prop(bash, "AbilityCharges", 1.0)[0]
        self.bash_charges_t2 = _ab_upg(bash, 2, "AbilityCharges", False, 1.0)
        self.bash_slam_r_base = _ab_prop(bash, "AbilityCastRange", 4.0)[0]
        self.bash_wave_r_base = _ab_prop(bash, "WaveEndRadius", 8.0)[0]
        self.bash_range_t2 = _ab_upg(bash, 2, "AbilityCastRange", False, 2.0)
        self.bash_between_base = _ab_prop(bash, "AbilityCooldownBetweenCharge", 8.0)[0]
        self.bash_between_t3 = _ab_upg(bash, 3, "AbilityCooldownBetweenCharge", False, -3.0)
        self.bash_anim_lock = _ab_prop(bash, "AbilityChannelTime", 0.3)[0] + _ab_prop(bash, "AbilityPostCastDuration", 0.3)[0]
        self.bash_dmg_base, self.bash_dmg_sp = _ab_prop(bash, "Damage", 35.0)
        self.bash_light_mult = _ab_prop(bash, "MeleeDamage", 0.0)[1] or 0.90
        self.bash_heavy_mult = _ab_upg(bash, 3, "HeavyMeleeDamage", True, 0.50)

        self.ram_cd_base = _ab_prop(ram, "AbilityCooldown", 32.0)[0]
        self.ram_cd_t3 = _ab_upg(ram, 3, "AbilityCooldown", False, -13.0)
        self.ram_hit_cd_mult = 1.0 - (_ab_prop(ram, "ReduceCooldownOnHitPct", 50.0)[0] / 100.0)
        self.ram_anim_lock = _ab_prop(ram, "AbilityCastDelay", 0.35)[0] + _ab_prop(ram, "AbilityDuration", 0.30)[0] + 0.20
        self.ram_dmg_base, self.ram_dmg_sp = _ab_prop(ram, "Damage", 40.0)
        self.ram_wd_t1 = _ab_upg(ram, 1, "WeaponDamageBurst", False, 25.0) / 100.0
        self.ram_wd_dur_t1 = _ab_upg(ram, 1, "WeaponDamageBurstDuration", False, 5.0)
        self.ram_dur_base = _ab_prop(ram, "AbilityDuration", 0.30)[0]
        self.ram_dur_t2 = _ab_upg(ram, 2, "AbilityDuration", False, 0.4)
        self.ram_charge_speed_mps = _ab_prop(ram, "ChargeSpeed", 1200.0)[0] * SOURCE2_HU_TO_M
        self.ram_air_debuff_dur = _ab_prop(ram, "AirControlDebuffDuration", 1.5)[0]
        self.ram_hp_t3 = _ab_upg(ram, 3, "MaxHealthBuffPct", False, 15.0) / 100.0
        self.ram_hp_dur_t3 = _ab_upg(ram, 3, "MaxHealthBuffDuration", False, 20.0)
        self._ram_base_reach_m = self.ram_dur_base * self.ram_charge_speed_mps
        self._ram_t2_reach_m = (self.ram_dur_base + self.ram_dur_t2) * self.ram_charge_speed_mps
        self._ram_t2_gap_frac = 1.0 - _EXP(-self._ram_t2_reach_m / RAM_GAP_REACH_SCALE_M)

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

        self._blasted_ms_ref = self.blasted_ms_t1 * 0.85
        self._ms_denom = max(1.0, (self.base_move_speed + self._blasted_ms_ref) / self.base_move_speed)
        self._evasion_ms_coeff = 0.018 / self._ms_denom
        self._stickiness_ms_coeff = 0.044 / self._ms_denom
        self._heavy_boon_ratio = self.base_heavy_melee / max(1.0, self.base_light_melee)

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
        need_details: bool = True,
    ) -> BuildMetrics:
        enc_packed = _ARCHETYPE_ENC_PACKED.get(archetype)
        if enc_packed is None:
            raise ValueError(f"Unknown Billy archetype: {archetype}")

        _ds = _ds_keep
        _exp = _EXP
        _st = _smooth_t

        cp_budget = cp.budget
        cp_enemy_hp = cp.enemy_hp
        cp_enemy_b_shred = cp.enemy_bullet_shred
        cp_enemy_s_shred = cp.enemy_spirit_shred
        cp_enemy_ah_mult = cp.enemy_antiheal_mult
        cp_focus_dps = cp.focus_fire_dps
        cp_enemy_b_res = cp.enemy_bullet_resist
        cp_enemy_s_res = cp.enemy_spirit_resist
        cp_enemy_sp = cp.enemy_sp
        eff_enemy_hps = cp.enemy_target_hps if hps_override is None else hps_override

        eff_souls = float(cp_budget) if total_souls is None else float(total_souls)
        cached_ba = self._boon_cache.get(eff_souls)
        if cached_ba is None:
            b_val, ap_int = boons_and_ap_at_souls(self.level_curve, eff_souls)
            lc = self.level_curve
            if not lc:
                ap_flt = float(ap_int)
            elif eff_souls <= lc[0][0]:
                ap_flt = float(lc[0][2])
            else:
                ap_flt = float(lc[-1][2])
                for i in range(len(lc) - 1):
                    g0, _, a0 = lc[i]
                    g1, _, a1 = lc[i + 1]
                    if g0 <= eff_souls < g1:
                        ap_flt = a0 + ((eff_souls - g0) / max(1, g1 - g0)) * (a1 - a0)
                        break
            cached_ba = (b_val, ap_int, ap_flt)
            self._boon_cache[eff_souls] = cached_ba
        boons, ap, ap_f = cached_ba
        ult_phase_w = 0.12 if cp_budget <= 4800 else (0.35 if cp_budget <= 14400 else (0.72 if cp_budget <= 25600 else 1.00))

        if ability_levels is not None:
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
                ram_t1, blasted_t1, blasted_t2, blasted_t3 = ap >= 1, ap >= 2, ap >= 4, ap >= 9
                cg_t1, cg_t2, cg_t3_f = ap >= 10, ap >= 12, _st(ap_f, 17.5)
                bash_t1, bash_t2, bash_t3_f = ap >= 18, ap >= 20, _st(ap_f, 25.0)
                ram_t2, ram_t3_f = ap >= 27, _st(ap_f, 31.0)
            elif eff_order == "blasted_first":
                ram_t1, blasted_t1, blasted_t2, blasted_t3 = ap >= 1, ap >= 2, ap >= 4, ap >= 9
                cg_t1, bash_t1, bash_t2, bash_t3_f = ap >= 10, ap >= 11, ap >= 13, _st(ap_f, 18.0)
                cg_t2, ram_t2, ram_t3_f, cg_t3_f = ap >= 20, ap >= 22, _st(ap_f, 25.0), _st(ap_f, 29.0)
            else:
                ram_t1, blasted_t1, bash_t1, bash_t2 = ap >= 1, ap >= 2, ap >= 3, ap >= 5
                bash_t3_f, cg_t1, blasted_t2, blasted_t3 = _st(ap_f, 10.0), ap >= 11, ap >= 13, ap >= 18
                cg_t2, ram_t2, ram_t3_f, cg_t3_f = ap >= 20, ap >= 19, _st(ap_f, 21.5, 2.0), _st(ap_f, 28.5)
        bash_t3 = bash_t3_f >= 0.5
        snatch_scale = 0.70 + 0.30 * bash_t3_f

        _l = stats["status_resist_sources"]
        sr_base_keep = _ds(_l) if _l else 1.0
        status_resist_base = 1.0 - sr_base_keep
        _l = stats["bullet_lifesteal_sources"]
        base_bullet_ls = (1.0 - _ds(_l)) if _l else 0.0
        _l = stats["spirit_lifesteal_sources"]
        spirit_lifesteal = (1.0 - _ds(_l)) if _l else 0.0

        low_hp_fr = stats["low_hp_fr"]
        low_hp_ms = stats["low_hp_ms"]
        low_hp_sr = stats["low_hp_status_res"]
        has_low_hp = low_hp_fr > 0.0 or low_hp_ms > 0.0 or low_hp_sr > 0.0
        low_hp_up_5 = 0.10 if has_low_hp else 0.0
        low_hp_up_12 = 0.25 if has_low_hp else 0.0

        lifestrike_flat_heal = stats["lifestrike_flat_heal"]
        melee_lifesteal_flat = stats["melee_lifesteal_flat"]
        flat_active_heal = stats["flat_active_heal"]
        purge_active_heal = stats["purge_active_heal"]
        # P3E S0..S6 unpacked channels (all 0.0 / empty when unused or disabled)
        sp_pct = stats["spirit_power_pct"]
        bullet_speed_pct = stats["bullet_speed_pct"]
        attack_range_pct = stats["attack_range_pct"]
        slide_scale_pct = stats["slide_scale_pct"]
        zoom_pct = stats["zoom_pct"]
        parry_cd_red = stats["parry_cd_red"]
        footstep_stealth_pct = stats["footstep_stealth_pct"]
        hs_booster_dmg = stats["hs_booster_dmg"]
        hs_booster_cd = stats["hs_booster_cd"]
        hh_base_dmg = stats["hh_base_dmg"]
        hh_boon_dmg = stats["hh_boon_dmg"]
        hh_cd = stats["hh_cd"]
        hh_heal_pct = stats["hh_heal_pct"]
        hh_heal_boon = stats["hh_heal_boon"]
        hh_ms = stats["hh_ms"]
        hh_ms_dur = stats["hh_ms_dur"]
        intensifying_wd_max = stats["intensifying_wd_max"]
        intensifying_ramp_s = stats["intensifying_ramp_s"]
        burst_fire_fr = stats["burst_fire_fr"]
        burst_fire_ms = stats["burst_fire_ms"]
        burst_fire_dur = stats["burst_fire_dur"]
        burst_fire_cd = stats["burst_fire_cd"]
        ss_fr_ps = stats["spellslinger_fr_ps"]
        ss_rel_ps = stats["spellslinger_rel_ps"]
        ss_max_st = stats["spellslinger_max_st"]
        ov_buildup = stats["overflow_buildup"]
        ov_fr = stats["overflow_fr"]
        ov_sp = stats["overflow_sp"]
        ov_sls = stats["overflow_sls"]
        ov_dur = stats["overflow_dur"]
        rr_cd = stats["recharging_rush_cd"]
        rr_thresh = stats["recharging_rush_thresh"]
        rr_win = stats["recharging_rush_win"]
        mshot_flat = stats["mystic_shot_flat"]
        mshot_sp = stats["mystic_shot_sp"]
        mshot_cd = stats["mystic_shot_cd"]
        ex_shot_pct = stats["express_shot_pct"]
        ex_shot_boon = stats["express_shot_boon"]
        ex_shot_cd = stats["express_shot_cd"]
        ex_shot_ammo = stats["express_shot_ammo"]
        clt_dmg = stats["chain_lt_dmg"]
        clt_sp = stats["chain_lt_sp"]
        clt_chance = stats["chain_lt_chance"]
        clt_icd = stats["chain_lt_icd"]
        clt_jumps = stats["chain_lt_jumps"]
        lucky_chance = stats["lucky_shot_chance"]
        lucky_bonus = stats["lucky_shot_bonus"]
        apierce_chance = stats["armor_pierce_chance"]
        ric_pct = stats["ricochet_pct"]
        ric_targets = stats["ricochet_targets"]
        sshot_cd = stats["split_shot_cd"]
        sshot_dur = stats["split_shot_dur"]
        sshot_wd_ps = stats["split_shot_wd_ps"]
        sshot_max_st = stats["split_shot_max_st"]
        long_range_wd = stats["long_range_wd"]
        reverb_pct = stats["reverb_pct"]
        reverb_cd = stats["reverb_cd"]
        reverb_imbue_ls = stats["reverb_imbue_ls"]
        sb_thresh = stats["spirit_burn_thresh"]
        sb_burst = stats["spirit_burn_burst"]
        sb_dps = stats["spirit_burn_dps"]
        sb_sp = stats["spirit_burn_sp"]
        sb_dur = stats["spirit_burn_dur"]
        sb_ah = stats["spirit_burn_ah"]
        lscroll_dmg = stats["lscroll_dmg"]
        lscroll_sp = stats["lscroll_sp"]
        as_sp = stats["arcane_surge_sp"]
        as_range = stats["arcane_surge_range"]
        as_dur = stats["arcane_surge_dur"]
        inf_sp = stats["infuser_act_sp"]
        inf_sls = stats["infuser_act_sls"]
        inf_dur = stats["infuser_act_dur"]
        inf_cd = stats["infuser_act_cd"]
        echo_cd = stats["echo_shard_cd"]
        ref_cd = stats["refresher_cd"]
        _l = stats["enemy_disarm_sources"]
        disarm_raw = (1.0 - _ds(_l)) if _l else 0.0
        _l = stats["enemy_silence_aoe_sources"]
        silence_aoe_raw = (1.0 - _ds(_l)) if _l else 0.0
        _l = stats["enemy_st_frs_sources"]
        st_frs_raw = (1.0 - _ds(_l)) if _l else 0.0
        _l = stats["enemy_cleave_frs_sources"]
        cleave_frs_raw = (1.0 - _ds(_l)) if _l else 0.0
        sil_buildup = stats["silencer_buildup"]
        sil_dur = stats["silencer_dur"]
        sil_td_red = stats["silencer_td_red"]
        aa_ground_raw = stats["anti_air_grounding"]
        aa_kd_raw = stats["anti_air_delayed_stun"]
        ult_stun_dur = stats["ult_stun_dur"]
        mregen_ph = stats["mystic_regen_per_hero"]
        mregen_sp = stats["mystic_regen_sp"]
        rad_heal = stats["radiant_cast_heal"]
        rad_boon = stats["radiant_cast_boon"]
        rad_cd = stats["radiant_cast_cd"]
        rad_ms = stats["radiant_ms"]
        rad_ms_dur = stats["radiant_ms_dur"]
        locket_hps = stats["locket_heal_ps"]
        locket_bps = stats["locket_boon_ps"]
        locket_max = stats["locket_max_st"]
        locket_cd = stats["locket_cd"]
        locket_stam_cap = stats["locket_max_stam"]
        nova_base = stats["nova_heal_base"]
        nova_sp = stats["nova_heal_sp"]
        nova_cd = stats["nova_cd"]
        rescue_pct = stats["rescue_heal_pct"]
        rescue_cd = stats["rescue_cd"]
        rescue_chan_s = stats["rescue_channel_s"]
        cs_heal = stats["cs_heal"]
        cs_ms = stats["cs_ms"]
        cs_sp = stats["cs_sp"]
        cs_dur = stats["cs_dur"]
        cs_cd = stats["cs_cd"]
        reb_dmg_b = stats["rebuttal_dmg_bonus"]
        reb_dur = stats["rebuttal_dur"]
        reb_heal_pct = stats["rebuttal_heal_pct"]
        amb_wd = stats["ambush_wd"]
        amb_sp = stats["ambush_sp"]
        amb_dur = stats["ambush_dur"]
        amb_cd = stats["ambush_cd"]
        _l = stats["enemy_silence_st_sources"]
        silence_st_raw = (1.0 - _ds(_l)) if _l else 0.0
        weak_hs_b = stats["weak_hs_b_shred"]
        cripp_hs_b = stats["cripp_hs_b_shred"]
        cripp_hs_s = stats["cripp_hs_s_shred"]
        cripp_hs_ah = stats["cripp_hs_ah"]
        sb_buildup = stats["slow_bullet_buildup"]
        sb_slow_pct = stats["slow_bullet_pct"]
        sb_dash_pct = stats["slow_bullet_dash"]
        sb_slow_dur = stats["slow_bullet_dur"]
        tox_buildup = stats["toxic_buildup"]
        tox_dot_pct = stats["toxic_dot_pct"]
        tox_dot_sp = stats["toxic_dot_sp"]
        tox_dot_dur = stats["toxic_dot_dur"]
        tox_ah = stats["toxic_ah"]
        inh_buildup = stats["inhib_buildup"]
        inh_dur = stats["inhib_dur"]
        inh_ah = stats["inhib_ah"]
        kdash_fr = stats["kdash_fr"]
        kdash_clip = stats["kdash_clip"]
        kdash_dur = stats["kdash_dur"]
        ha_self_bres = stats["heroic_aura_self_bres"]
        ballistic_nh_wd = stats["ballistic_wd_nonhero"]
        ballistic_nh_cap = stats["ballistic_nonhero_cap"]
        unstop_dur = stats["unstoppable_dur"]
        unstop_cd = stats["unstoppable_cd"]
        supp_frs_raw = stats["suppressor_frs_raw"]
        eshift_stasis_s = stats["eshift_stasis_s"]
        eshift_stall = stats["eshift_stall"]
        ally_save_util = stats["ally_save_util"]
        slowhex_move_sil = stats["slowing_hex_move_sil"]

        has_p3e_heal = (mregen_ph > 0.0 or rad_heal > 0.0 or locket_hps > 0.0 or nova_base > 0.0 or rescue_pct > 0.0)
        has_active_heal = (
            lifestrike_flat_heal > 0.0 or melee_lifesteal_flat > 0.0 or base_bullet_ls > 0.0
            or spirit_lifesteal > 0.0 or flat_active_heal > 0.0 or purge_active_heal > 0.0
            or "Dispel Magic" in item_names or has_p3e_heal
        )
        ht_uptime = 0.75 if has_active_heal else 0.15
        ht_fr = ht_uptime * stats["healing_tempo_fr"]
        ht_ms = ht_uptime * stats["healing_tempo_ms"]

        is_cg_arch = archetype == "chain_gang_initiator"
        is_bd_arch = archetype == "bashdown_tempo"
        bonus_stamina = stats["bonus_stamina"]
        stamina_cdr = stats["stamina_cdr"]
        item_cdr_boost = 1.0 + 0.50 * stats["item_cdr_pct"]
        item_cdr_cap125 = item_cdr_boost

        if locket_hps > 0.0:
            locket_avail = min(1.0, LOCKET_FIGHT_CADENCE_S / max(8.0, locket_cd / item_cdr_boost))
            locket_stam_est = locket_avail * min(locket_stam_cap, 1.5) * LOCKET_STAMINA_PER_5_STACKS
        else:
            locket_avail = 0.0
            locket_stam_est = 0.0

        # Unified 12s stamina pool (banked bars + regen + Locket refill; true 2-bar Dash-Jump cost)
        _max_stam = self.base_stamina + bonus_stamina
        _start_stam = STAM_START_BANK_FRAC * _max_stam
        _regen_rate = self.base_stamina_regen * (1.0 + stamina_cdr)
        _base_total_12 = STAM_START_BANK_FRAC * self.base_stamina + 12.0 * self.base_stamina_regen
        _total_stam_12 = _start_stam + 12.0 * _regen_rate + locket_stam_est
        _has_as = as_sp > 0.0 or as_range > 0.0 or as_dur > 0.0
        _has_kd = kdash_fr > 0.0
        if _has_as or _has_kd:
            _p1_raw = (_start_stam - STAM_RESERVE_BARS) / DASH_JUMP_COST_BARS
            _p1 = (0.0 if _p1_raw <= 0.0 else (1.0 if _p1_raw >= 1.0 else _p1_raw)) * DASH_JUMP_OPP_WIN1
            _rem_7s = min(_max_stam, _start_stam - DASH_JUMP_COST_BARS * _p1 + 7.0 * _regen_rate + locket_stam_est) - 1.5
            _p2_raw = (_rem_7s - STAM_RESERVE_BARS) / DASH_JUMP_COST_BARS
            _p2 = (0.0 if _p2_raw <= 0.0 else (1.0 if _p2_raw >= 1.0 else _p2_raw)) * DASH_JUMP_OPP_WIN2
            _dj_stam_spent_12 = DASH_JUMP_COST_BARS * (_p1 + _p2)
            _dj_up_7 = min(1.0, (_p1 * 7.0 + _p2 * 5.0) / 12.0)
            as_up = _dj_up_7 if _has_as else 0.0
            kdash_up = (_dj_up_7 * min(1.0, max(1.0, kdash_dur) / 7.0)) if _has_kd else 0.0
        else:
            _dj_stam_spent_12 = 0.0
            as_up = 0.0
            kdash_up = 0.0
        _stam_supply_delta = _total_stam_12 - _base_total_12
        _stam_reactive_delta = (_total_stam_12 - DASH_JUMP_REACTIVE_DRAIN_FRAC * _dj_stam_spent_12) - _base_total_12
        bonus_stamina += locket_stam_est

        global_dur_pct = stats["global_duration_pct"] + as_up * as_dur
        imbue_dur_pct = stats["imbue_duration_pct"]
        ram_dur_mult = 1.0 + global_dur_pct + (0.0 if is_cg_arch else imbue_dur_pct)
        ult_dur_mult = 1.0 + global_dur_pct + (imbue_dur_pct if is_cg_arch else 0.0)
        global_range_pct = stats["global_range_pct"] + as_up * as_range
        imbue_range_pct = stats["imbue_range_pct"]
        bash_imbue_range_pct = stats["bash_imbue_range_pct"]
        if is_cg_arch or ap >= 18:
            ult_range_pct = global_range_pct + imbue_range_pct
            bash_range_pct = global_range_pct + bash_imbue_range_pct
        else:
            ult_range_pct = global_range_pct
            bash_range_pct = global_range_pct + imbue_range_pct + bash_imbue_range_pct

        if blasted_unlocked and blasted_t1:
            _bl_ext_est = (self.blasted_ext_heavy if bash_t3 else self.blasted_ext_light) * (1.0 + global_dur_pct)
            _bl_hits_est = (1.0 + (1.0 if bash_t2 else 0.0) + (0.6 if stats["bonus_charges"] > 0.0 else 0.0)) if bash_unlocked else 0.0
            _bl_dur_est = min(self.blasted_max_dur, self.blasted_dur * (1.0 + global_dur_pct) + (_bl_hits_est * _bl_ext_est + 0.9 * self.blasted_ext_light * (1.0 + global_dur_pct)))
            _bl_up_est = min(1.0, _bl_dur_est / max(12.0, self.blasted_cd * 0.65))
            blasted_ms_delta = _bl_up_est * self.blasted_ms_t1 - self._blasted_ms_ref
        else:
            blasted_ms_delta = -self._blasted_ms_ref

        # S3 late-game Dispel vs Unstoppable/Indomitable counterplay split
        late_ctrl_phase = 0.0 if cp_budget <= 4800 else (0.35 if cp_budget <= 14400 else (0.75 if cp_budget <= 25600 else 1.00))
        ctrl_immunity_stick = 1.0 - CTRL_IMMUNITY_TAX_LATE * late_ctrl_phase
        ctrl_debuff_stick = 1.0 - (CTRL_DISPEL_TAX_LATE + CTRL_IMMUNITY_TAX_LATE) * late_ctrl_phase
        aa_ground_eff = aa_ground_raw * ctrl_immunity_stick * AIRBORNE_DRAFT_PREVALENCE
        aa_kd_eff = aa_kd_raw * ctrl_immunity_stick * AIRBORNE_DRAFT_PREVALENCE
        unstop_avail = min(1.0, 50.0 / max(20.0, unstop_cd / item_cdr_boost)) if unstop_cd > 0.0 else 0.0
        if inf_cd > 0.0:
            inf_avail = min(1.0, INFUSER_FIGHT_CADENCE_S / max(8.0, inf_cd / item_cdr_boost))
            inf_up_12 = inf_avail * min(1.0, inf_dur / 12.0)
            if inf_sls > 0.0:
                _isl = inf_up_12 * inf_sls
                _sl_k = 1.0 if spirit_lifesteal <= 0.0 else (0.10 if spirit_lifesteal >= 0.90 else 1.0 - spirit_lifesteal)
                spirit_lifesteal = 1.0 - _sl_k * (0.10 if _isl >= 0.90 else 1.0 - _isl)
        else:
            inf_up_12 = 0.0
        if amb_cd > 0.0:
            sw_avail = min(1.0, SHADOW_WEAVE_FIGHT_CADENCE_S / max(12.0, amb_cd / item_cdr_boost)) * SHADOW_WEAVE_AMBUSH_RELIABILITY
            sw_up_12 = sw_avail * min(1.0, amb_dur / 12.0)
            sw_up_5 = sw_avail * min(1.0, amb_dur / 5.0)
        else:
            sw_up_12 = sw_up_5 = 0.0

        _l = stats["enemy_slow_sources"]
        enemy_slow = (1.0 - _ds(_l)) if _l else 0.0
        _l = stats["enemy_dash_red_sources"]
        enemy_dash_red = (1.0 - _ds(_l)) if _l else 0.0
        if sb_buildup > 0.0:
            _sb_est_rps = self.base_rps * max(0.5, 1.0 + stats["fire_rate_pct"] + kdash_up * kdash_fr)
            _sb_shots = 100.0 / max(1.0, sb_buildup * self.base_bullet_dmg)
            _sb_t = 1.4 + _sb_shots / max(1.0, _sb_est_rps * GUN_HIT_RATE * 0.55)
            _sb_u = max(0.0, min(12.0 - _sb_t, sb_slow_dur * SLOW_BULLET_REAPPLY_MULT)) / 12.0
            if _sb_u > 0.0:
                _sbs = _sb_u * sb_slow_pct
                _sbd = _sb_u * sb_dash_pct
                enemy_slow = 1.0 - (1.0 - enemy_slow) * (0.10 if _sbs >= 0.90 else 1.0 - _sbs)
                enemy_dash_red = 1.0 - (1.0 - enemy_dash_red) * (0.10 if _sbd >= 0.90 else 1.0 - _sbd)
        melee_dist_pct = stats["melee_dist_pct"]
        ram_dur_eff = ((self.ram_dur_base + (self.ram_dur_t2 if ram_t2 else 0.0)) * ram_dur_mult) if ram_unlocked else 0.0
        ram_reach_m = ram_dur_eff * self.ram_charge_speed_mps
        ram_gap_frac = (1.0 - _exp(-ram_reach_m / RAM_GAP_REACH_SCALE_M)) if ram_unlocked else 0.0
        ram_gap_stick_delta = RAM_GAP_STICKINESS_WEIGHT * (ram_gap_frac - self._ram_t2_gap_frac)
        _ram_hr_geo = RAM_HIT_RATE_BASE + RAM_HIT_RATE_REACH_SPAN * (1.0 - _exp(-max(0.0, ram_reach_m - RAM_HIT_REACH_FLOOR_M) / RAM_HIT_REACH_SCALE_M))
        ram_hit_rate = (_ram_hr_geo * (1.0 - AIRBORNE_DRAFT_PREVALENCE * RAM_AA_FLYING_FRAC * RAM_AA_MISS_PEN)) if ram_unlocked else 0.0
        ram_aa_util = (AIRBORNE_DRAFT_PREVALENCE * RAM_AA_FLYING_FRAC * RAM_AA_BASE_HIT_RATE * (1.0 - _exp(-ram_reach_m / RAM_AA_REACH_SCALE_M)) * RAM_AA_UTIL_WEIGHT) if ram_unlocked else 0.0
        ram_disengage_reach_frac = (1.0 - _exp(-ram_reach_m / RAM_DISENGAGE_REACH_SCALE_M)) if ram_unlocked else 0.0

        stickiness_base_terms = (
            0.016 * _stam_supply_delta + 0.06 * stats["air_mobility_pct"]
            + 0.18 * enemy_slow + 0.12 * enemy_dash_red
            + 0.06 * (stats["gap_close_score"] + FOOTSTEP_FLANK_GAP_COEFF * footstep_stealth_pct)
            + MELEE_LUNGE_STICKINESS_COEFF * melee_dist_pct
            + SLIDE_STICKINESS_COEFF * slide_scale_pct
            + AA_GROUND_STICKINESS_GAIN * (aa_ground_eff + 0.40 * aa_kd_eff)
            + ram_gap_stick_delta
            - 0.12 * stats["mobility_penalty"]
        )

        invest_sp = stats["invest_spirit_power"]
        invest_vit_hp = stats["invest_vit_hp_pct"]
        invest_wd = stats["invest_weapon_dmg_pct"]
        base_sp_core = (
            boons * self.sp_per_boon + stats["spirit_power"] + invest_sp
            + snatch_scale * stats["spirit_snatch_sp"]
            + as_up * as_sp + inf_up_12 * inf_sp + sw_up_12 * amb_sp
        )
        if sp_pct != 0.0:
            base_sp_core *= (1.0 + sp_pct)
        base_hp_lvl = self.base_hp + boons * self.hp_per_boon
        _hpl = 1.0 - stats["max_hp_loss_pct"]
        base_max_hp = (
            base_hp_lvl * (1.0 + invest_vit_hp + stats["bonus_base_hp_pct"])
            + stats["bonus_health"] + stats["cultist_hp_per_boon"] * boons
        ) * (0.55 if _hpl < 0.55 else _hpl)

        bullet_base = self.base_bullet_dmg + boons * self.bullet_per_boon
        wd_base_core = stats["weapon_dmg_pct"] + invest_wd + stats["cultist_wd_per_boon"] * boons
        _cm = 1.0 + stats["clip_size_pct"]
        clip = self.base_clip * (0.5 if _cm < 0.5 else _cm) + stats["clip_size_flat"] + kdash_up * kdash_clip * KDASH_CLIP_REL_FACTOR
        inv_clip = 1.0 / (1.0 if clip < 1.0 else clip)
        _rd = 1.0 + stats["reload_speed_pct"]
        reload_t = self.base_reload / (0.5 if _rd < 0.5 else _rd)
        active_reload_fr = stats["active_reload_fr"]
        active_reload_ls = stats["active_reload_ls"]
        eff_reload_t = reload_t * (0.55 if active_reload_fr > 0.0 else 1.0)
        acc_crit = 0.68 * (1.0 + 0.22 * 0.65)
        if bullet_speed_pct > 0.0:
            acc_crit *= 1.0 + BULLET_SPEED_ACC_COEFF * (1.0 if bullet_speed_pct > 1.0 else bullet_speed_pct)
        if zoom_pct > 0.0:
            acc_crit *= 1.0 + ZOOM_ACC_COEFF * (0.5 if zoom_pct > 0.5 else zoom_pct)
        if attack_range_pct > 0.0:
            acc_crit *= 1.0 + ATTACK_RANGE_FALLOFF_COEFF * (0.5 if attack_range_pct > 0.5 else attack_range_pct)
        if lucky_chance > 0.0 and lucky_bonus > 0.0:
            # Bonus damage cannot crit per .vdata tooltip
            acc_crit += 0.68 * lucky_chance * lucky_bonus

        melee_mult_base = 1.0 + stats["melee_dmg_pct"] + stats["colossus_active_melee_pct"]
        heavy_mult = 1.0 + stats["heavy_melee_pct"]
        light_lvl_base = self.base_light_melee + boons * self.melee_per_boon
        heavy_lvl_base = (self.base_heavy_melee + boons * self.melee_per_boon * self._heavy_boon_ratio) * heavy_mult
        bash_lvl_base = (self.bash_heavy_mult * heavy_lvl_base) if bash_t3 else (self.bash_light_mult * light_lvl_base)

        _l = stats["perm_b_res_sources"]
        perm_b_keep = _ds(_l) if _l else 1.0
        if ha_self_bres > 0.0:
            _hab = ha_self_bres * HEROIC_AURA_ALLY_OVERLAP_KEEP
            perm_b_keep *= 0.10 if _hab >= 0.90 else (1.0 - _hab)
        _l = stats["perm_s_res_sources"]
        perm_s_keep = _ds(_l) if _l else 1.0
        _ssres = stats["spirit_snatch_sres"]
        if _ssres > 0.0:
            _v = snatch_scale * _ssres
            perm_s_keep *= 0.10 if _v >= 0.90 else (1.0 - _v)

        _l = stats["temp_b_res_sust"]
        b_pos_sust = 1.0 - perm_b_keep * (_ds(_l) if _l else 1.0)
        _l = stats["temp_s_res_sust"]
        s_pos_sust = 1.0 - perm_s_keep * (_ds(_l) if _l else 1.0)
        b_pos_sust_k = 1.0 if b_pos_sust <= 0.0 else (0.10 if b_pos_sust >= 0.90 else 1.0 - b_pos_sust)

        temp_b_f_keep = 1.0
        _l = stats["temp_b_res_focus"]
        if _l:
            for _x in _l:
                _vx = _x * item_cdr_boost
                if _vx > 0.85:
                    _vx = 0.85
                if _vx > 0.0:
                    temp_b_f_keep *= 1.0 - _vx
        temp_s_f_keep = 1.0
        _l = stats["temp_s_res_focus"]
        if _l:
            for _x in _l:
                _vx = _x * item_cdr_boost
                if _vx > 0.85:
                    _vx = 0.85
                if _vx > 0.0:
                    temp_s_f_keep *= 1.0 - _vx
        perm_tb_f_keep = perm_b_keep * temp_b_f_keep
        perm_ts_f_keep = perm_s_keep * temp_s_f_keep
        if not cg_t1:
            b_pos_focus = 1.0 - perm_tb_f_keep
            s_pos_focus = 1.0 - perm_ts_f_keep
            b_pos_focus_k = 1.0 if b_pos_focus <= 0.0 else (0.10 if b_pos_focus >= 0.90 else 1.0 - b_pos_focus)

        deflect_mult = 1.0 - stats["bullet_deflection_pct"]
        perm_combat_ms = stats["perm_combat_move_speed"]
        stamina_evasion = 0.0065 * _stam_reactive_delta
        _evr = self._evasion_ms_coeff * (perm_combat_ms + blasted_ms_delta) + stamina_evasion + SLIDE_EVASION_COEFF * slide_scale_pct
        if _evr > 0.85:
            _evr = 0.85
        evasion_mult = 1.0 - _evr
        evasion_s_term = 0.5 + 0.5 * evasion_mult
        hitbox_b_sust = (1.0 + stats["hitbox_bullet_vuln_sust"]) * evasion_mult
        hitbox_b_focus = (1.0 + stats["hitbox_bullet_vuln_focus"]) * evasion_mult
        _sb = stats["spellbreaker_proc_red"]
        sb_focus_red = 0.29 * _sb if _sb > 0.0 else 0.0
        sb_sust_red = 0.22 * _sb if _sb > 0.0 else 0.0
        _l = stats["melee_resist_sources"]
        melee_res = (1.0 - _ds(_l)) if _l else 0.0

        base_ult_r = self.ult_range_base + cg_t3_f * self.ult_range_t3
        eff_ult_r = base_ult_r * (1.0 + ult_range_pct)
        raw_radius_gain = (eff_ult_r / self.ult_range_base) ** 1.15 - 1.0
        item_range_gain = (1.0 + ult_range_pct) ** 1.15 - 1.0
        _crg = raw_radius_gain - item_range_gain
        cg_t3_range_gain = _crg if _crg > 0.0 else 0.0

        map_speed_bonus = 0.060 * (perm_combat_ms if perm_combat_ms > 0.0 else 0.0) + 0.045 * stats["bonus_sprint_speed"] + 0.03 * bonus_stamina
        lane_ooc_sustain = (0.03 * stats["ooc_regen"]) if cp_budget <= 14400 else 0.0
        econ_phase_w = 1.00 if cp_budget <= 15000 else (0.45 if cp_budget <= 26000 else 0.12)
        _orb_econ = (BULLET_SPEED_ORB_ECON * (1.0 if bullet_speed_pct > 1.0 else bullet_speed_pct)) if (bullet_speed_pct > 0.0 and cp_budget <= 14400) else 0.0
        econ_tempo = stats["econ_bonus"] * econ_phase_w + map_speed_bonus * (1.0 if cp_budget <= 26000 else 0.45) + lane_ooc_sustain + _orb_econ
        econ_n = 1.0 + 0.22 * econ_tempo
        _nact = stats["num_combat_actives"]
        active_tax = 0.985 ** (_nact - 1) if _nact > 1 else 1.0

        b_low_bonus = stats["b_res_low_bonus"]
        s_low_bonus = stats["s_res_low_bonus"]
        b_th = stats["b_res_low_thresh"] if b_low_bonus > 0.0 else 0.0
        s_th = stats["s_res_low_thresh"] if s_low_bonus > 0.0 else 0.0
        has_b_th = 0.0 < b_th < 1.0
        has_s_th = 0.0 < s_th < 1.0
        if not has_b_th and not has_s_th:
            th_mode = 0
        elif has_b_th and not has_s_th:
            th_mode = 1
        elif has_s_th and not has_b_th:
            th_mode = 2
        elif b_th == s_th:
            th_mode = 3
        elif b_th < s_th:
            th_mode = 4
        else:
            th_mode = 5
        om_b_th = 1.0 - b_th
        om_s_th = 1.0 - s_th
        s_m_b_th = s_th - b_th
        b_m_s_th = b_th - s_th
        b_low_keep = 0.10 if b_low_bonus >= 0.90 else (1.0 - b_low_bonus)
        s_low_keep = 0.10 if s_low_bonus >= 0.90 else (1.0 - s_low_bonus)

        _l = stats["global_cdr_sources"]
        cdr_base_keep = _ds(_l) if _l else 1.0
        best_cdr_seen = 1.0 - cdr_base_keep
        _l = stats["slow_resist_sources"]
        slow_res_base_keep = _ds(_l) if _l else 1.0
        _l = stats["enemy_fire_rate_slow_sources"]
        frs_base_keep = _ds(_l) if _l else 1.0
        _l = stats["bullet_shred_sources"]
        b_shred_base_keep = _ds(_l) if _l else 1.0
        _l = stats["team_single_b_shred_sources"]
        team_b_base_keep = _ds(_l) if _l else 1.0
        _l = stats["spirit_shred_sources"]
        s_shred_base_keep = _ds(_l) if _l else 1.0
        _l = stats["team_spirit_shred_sources"]
        team_s_base_keep = _ds(_l) if _l else 1.0

        _l = stats["antiheal_sources"]
        single_ah = (1.0 - _ds(_l)) if _l else 0.0
        _l = stats["aoe_antiheal_sources"]
        aoe_ah = (1.0 - _ds(_l)) if _l else 0.0
        has_any_ah = single_ah > 0.0 or aoe_ah > 0.0
        if has_any_ah:
            _sah_k = 1.0 if single_ah <= 0.0 else (0.10 if single_ah >= 0.90 else 1.0 - single_ah)
            aoe_ah_k = 1.0 if aoe_ah <= 0.0 else (0.10 if aoe_ah >= 0.90 else 1.0 - aoe_ah)
            _pah = 1.0 - _sah_k * aoe_ah_k
            eff_ah_primary_k = 1.0 if _pah <= 0.0 else (0.10 if _pah >= 0.90 else 1.0 - _pah)
        else:
            aoe_ah_k = eff_ah_primary_k = 1.0
            virtual_antiheal_dps = 0.0

        _v = stats["imbue_cdr_pct"]
        imbue_cdr_k = 1.0 if _v <= 0.0 else (0.10 if _v >= 0.90 else 1.0 - _v)
        _v = stats["ult_cdr_pct"]
        ult_cdr_k = 1.0 if _v <= 0.0 else (0.10 if _v >= 0.90 else 1.0 - _v)
        _v = stats["charged_ability_cdr"]
        charged_cdr_k = 1.0 if _v <= 0.0 else (0.10 if _v >= 0.90 else 1.0 - _v)

        life_thresh_cdr = stats["life_thresh_cdr"]
        indom_cdr_proc = stats["indom_cdr_proc"]
        wm_cd_per_hit = stats["witchmail_cd_per_hit"]
        has_wm = wm_cd_per_hit > 0.0
        bt_drain_dps = stats["blood_tribute_drain_dps"]
        has_bt = bt_drain_dps > 0.0
        bt_sr = stats["blood_tribute_status_res"] if has_bt else 0.0
        bt_ms = stats["blood_tribute_ms"] if has_bt else 0.0
        bt_fr = stats["blood_tribute_fr"] if has_bt else 0.0

        indom_cc_cleanse = stats["indom_cc_cleanse"]
        indom_barrier = stats["indom_barrier"]
        has_indom = indom_cc_cleanse > 0.0 or indom_barrier > 0.0
        indom_barrier_sp = stats["indom_barrier_sp"] if has_indom else 0.0

        has_fury_trance = "Fury Trance" in item_names
        has_crushing_fists = "Crushing Fists" in item_names
        berk_dmg_ps = stats["berserker_dmg_per_stack"]
        has_berserker = berk_dmg_ps > 0.0
        if has_berserker:
            berk_max_st = stats["berserker_max_stacks"]
            berk_wp_ps = stats["berserker_wp_per_stack"]
            berk_sat_num = berk_max_st * berk_dmg_ps
        rf_b_ref = stats["return_fire_b_ref"]
        has_rf = rf_b_ref > 0.0
        rf_s_ref = stats["return_fire_s_ref"] if has_rf else 0.0
        need_mit_rf_berk = has_berserker or has_rf

        merc_base = stats["mercurial_magic_base"]
        has_merc = merc_base > 0.0
        if has_merc:
            _mcd = stats["mercurial_charge_cd"]
            merc_clip_cap = clip * (1.0 if _mcd <= 12.0 else (12.0 / _mcd))
            merc_sp_c = stats["mercurial_magic_sp"]

        tp_flat = stats["torment_pulse_flat"]
        has_tp = tp_flat > 0.0
        if has_tp:
            tp_sp_c = stats["torment_pulse_sp"]
            tp_rate_half = (12.0 / stats["torment_pulse_cd"]) * 0.50

        er_ps = stats["esc_res_per_shot"]
        has_er = er_ps > 0.0
        if has_er:
            er_n_cap = stats["esc_res_max"] / (er_ps if er_ps > 1e-6 else 1e-6)

        siphon_hp_pct = stats["siphon_hp_pct"]
        has_siphon = siphon_hp_pct > 0.0
        if has_siphon:
            siphon_unit = siphon_hp_pct * cp_enemy_hp
            siphon_hp_focus = 0.85 * siphon_unit
        else:
            siphon_dmg_12s = siphon_dmg_5s = siphon_hp_focus = siphon_hp_sust = 0.0

        common_b_sh = stats["common_b_shred_sources"]
        common_tb_sh = stats["common_team_b_shred_sources"]
        common_s_sh = stats["common_s_shred_sources"]
        common_ts_sh = stats["common_team_s_shred_sources"]
        cf_shred_ps = stats["crushing_fists_shred_per_stack"]
        cf_cap = stats["crushing_fists_max_stacks"] if cf_shred_ps > 0.0 else 0.0
        ha_shred_base = stats["hunter_aura_shred"]
        ha_frs_base = stats["hunter_aura_frs"]
        ha_solo_mult = stats["hunter_aura_solo_mult"]
        jug_frs_base = stats["juggernaut_frs"]

        _sn_sh = stats["spirit_snatch_shred"]
        if _sn_sh > 0.0:
            _v = snatch_scale * _sn_sh
            snatch_s_k = 0.10 if _v >= 0.90 else (1.0 - _v)
        else:
            snatch_s_k = 1.0
        _sn_tsh = stats["spirit_snatch_team_shred"]
        if _sn_tsh > 0.0:
            _v = snatch_scale * _sn_tsh
            snatch_ts_k = 0.10 if _v >= 0.90 else (1.0 - _v)
        else:
            snatch_ts_k = 1.0

        if not common_s_sh:
            billy_s_const = 1.0 - s_shred_base_keep * snatch_s_k
            billy_s_const_k = 1.0 if billy_s_const <= 0.0 else (0.10 if billy_s_const >= 0.90 else 1.0 - billy_s_const)
        if not common_ts_sh:
            billy_ts_const = 1.0 - team_s_base_keep * snatch_ts_k
            billy_ts_const_k = 1.0 if billy_ts_const <= 0.0 else (0.10 if billy_ts_const >= 0.90 else 1.0 - billy_ts_const)

        bullet_resist_penalty = stats["bullet_resist_penalty"]
        bonus_move_speed = stats["bonus_move_speed"]
        if hh_ms > 0.0 and hh_cd > 0.0:
            _hh_cd_e = hh_cd / item_cdr_boost
            bonus_move_speed += min(1.0, hh_ms_dur / (_hh_cd_e + HS_WAIT_EST_S)) * hh_ms
        if burst_fire_ms > 0.0 and burst_fire_cd > 0.0:
            _bf_cd_e = burst_fire_cd / item_cdr_boost
            bonus_move_speed += min(1.0, burst_fire_dur / (_bf_cd_e + BURST_FIRE_RETRIGGER_DELAY_S)) * BURST_FIRE_POST_ENGAGE_MS_EFF * burst_fire_ms
        if rad_ms > 0.0 and rad_cd > 0.0:
            _rad_cd_e = rad_cd / item_cdr_boost
            bonus_move_speed += min(1.0, rad_ms_dur / (_rad_cd_e + 1.0)) * rad_ms
        if cs_ms > 0.0 and cs_cd > 0.0:
            _cs_a = min(1.0, CS_FIGHT_CADENCE_S / max(10.0, cs_cd / item_cdr_boost))
            bonus_move_speed += _cs_a * CS_UNCOND_PARRY_RATE * (cs_dur / 12.0) * cs_ms
        life_thresh_sp = stats["life_thresh_sp"]
        kevlar_sp = stats["kevlar_sp"]
        kevlar_barrier = stats["kevlar_barrier"]
        charged_ability_sp = stats["charged_ability_sp"]
        imbued_ram_sp = stats["imbued_ram_sp"]
        enemy_outgoing_dmg_red = stats["enemy_outgoing_dmg_red"]
        ballistic_wd_per_hero = stats["ballistic_wd_per_hero"]
        ah_pen_pre = (1.0 - cp_enemy_ah_mult) * (1.0 - 0.14 * stats["proc_deflection_pct"])
        fire_rate_pct = stats["fire_rate_pct"] + kdash_up * kdash_fr
        life_thresh_fr = stats["life_thresh_fr"]
        fire_rate_pct_5s_extra = stats["fire_rate_pct_5s_extra"]
        life_thresh_wd = stats["life_thresh_wd"]
        weapon_dmg_pct_5s_extra = stats["weapon_dmg_pct_5s_extra"]
        snatch_proc_flat = stats["spirit_snatch_proc_flat"]
        snatch_proc_sp = stats["spirit_snatch_proc_sp"]
        proc_spirit_flat_12s = stats["proc_spirit_flat_12s"]
        proc_spirit_sp_coeff_12s = stats["proc_spirit_sp_coeff_12s"]
        aoe_proc_spirit_flat_12s = stats["aoe_proc_spirit_flat_12s"]
        aoe_proc_spirit_sp_coeff_12s = stats["aoe_proc_spirit_sp_coeff_12s"]
        proc_enemy_hp_pct_12s = stats["proc_enemy_hp_pct_12s"]
        proc_enemy_hp_sp_coeff_12s = stats["proc_enemy_hp_sp_coeff_12s"]
        aoe_proc_enemy_hp_pct_12s = stats["aoe_proc_enemy_hp_pct_12s"]
        aoe_proc_enemy_hp_sp_coeff_12s = stats["aoe_proc_enemy_hp_sp_coeff_12s"]
        heroic_aura_team_mult = stats["heroic_aura_team_mult"]
        barrier_hp_sp_coeff = stats["barrier_hp_sp_coeff"]

        base_ult_cd = self.ult_cd_base + (self.ult_cd_t2 if cg_t2 else 0.0)
        base_ult_avail_const = min(1.0, 125.0 / (60.0 if base_ult_cd < 60.0 else base_ult_cd))
        ram_full_cd_base = self.ram_cd_base + self.ram_cd_t3 * ram_t3_f
        _ram_cd_exp_mult = ram_hit_rate * self.ram_hit_cd_mult + (1.0 - ram_hit_rate)
        base_ram_cd = ram_full_cd_base * _ram_cd_exp_mult
        base_charges = self.bash_charges_base + (self.bash_charges_t2 if bash_t2 else 0.0)
        total_bash_cap = base_charges + stats["bonus_charges"]
        # Blasted T2 restores 1 spent Bashdown charge (does not raise max cap)
        blasted_start_slam = self.blasted_slam_t2 if (blasted_unlocked and blasted_t2) else 0.0
        _bash_aa_hold_add = AIRBORNE_DRAFT_PREVALENCE * BASH_AA_FLYING_FRAC * BASH_AA_HOLD_FRAC * BASH_AA_HOLD_EXTRA_LOCK_S
        eff_bash_anim_lock = self.bash_anim_lock + _bash_aa_hold_add
        bash_phys_cap_12s = 12.0 / eff_bash_anim_lock
        bash_phys_cap_5s = 5.0 / eff_bash_anim_lock
        base_between_cd = (self.bash_between_base + (self.bash_between_t3 if bash_t3 else 0.0)) * (1.0 - stats["between_charge_cdr"])
        base_bash_cd = self.bash_cd_base + (self.bash_cd_t1 if bash_t1 else 0.0)
        silence_mult = 0.65 if has_fury_trance else 1.0
        blasted_dur_base = self.blasted_dur * (1.0 + global_dur_pct)
        blasted_ext_l_eff = self.blasted_ext_light * (1.0 + global_dur_pct)
        blasted_ext_h_eff = self.blasted_ext_heavy * (1.0 + global_dur_pct)
        bash_ext_dur = blasted_ext_h_eff if bash_t3 else blasted_ext_l_eff
        blasted_hp_dur_eff = self.blasted_hp_dur * (1.0 + global_dur_pct)
        blasted_hp_ret_12 = BLASTED_HP_RETENTION_12S * (blasted_hp_dur_eff / (blasted_hp_dur_eff + BLASTED_HP_DECAY_PAD_S))
        blasted_hp_ret_f = BLASTED_HP_FOCUS_HIT_FRAC
        eff_bash_slam_r = (self.bash_slam_r_base + (self.bash_range_t2 if bash_t2 else 0.0)) * (1.0 + bash_range_pct)
        eff_bash_wave_r = self.bash_wave_r_base * (1.0 + bash_range_pct)
        bash_slam_geo = BASH_SLAM_GEO_BASE + BASH_SLAM_GEO_RADIUS_SPAN * (1.0 - _exp(-max(0.0, eff_bash_slam_r - self.bash_slam_r_base) / BASH_SLAM_GEO_SCALE_M))
        bash_wave_geo = BASH_WAVE_GEO_BASE + BASH_WAVE_GEO_RADIUS_SPAN * (1.0 - _exp(-max(0.0, eff_bash_wave_r - self.bash_wave_r_base) / BASH_WAVE_GEO_SCALE_M))
        bash_aa_miss_keep = 1.0 - AIRBORNE_DRAFT_PREVALENCE * BASH_AA_FLYING_FRAC * BASH_AA_COMPLETE_MISS * (1.0 - min(1.0, aa_ground_eff * 3.0))
        bash_slam_r_cleave_scale = (eff_bash_slam_r / self.bash_slam_r_base) ** 0.85
        bash_wave_r_cleave_scale = (eff_bash_wave_r / self.bash_wave_r_base) ** 0.75
        _act_cast_lock_12 = 0.0
        _act_cast_lock_5 = 0.0
        for _anm, _alock, _acd in ACTIVE_ITEM_CAST_LOCKS:
            if _anm in item_names:
                _a_av = min(1.0, 25.0 / max(1.0, _acd / item_cdr_boost))
                _act_cast_lock_12 += _a_av * _alock
                _act_cast_lock_5 += 0.50 * _a_av * _alock
        blasted_amp = self.blasted_amp_base + (self.blasted_amp_t2 if blasted_t2 else 0.0)
        extra_reloads_const = stats["extra_reloads_avoided"] + SLIDE_AMMO_RELOAD_COEFF * slide_scale_pct
        cf_light_ammo_pct = stats["cf_light_ammo_pct"]
        cf_heavy_ammo_pct = stats["cf_heavy_ammo_pct"]
        _lunge_frac = melee_dist_pct / 0.60 if melee_dist_pct < 0.60 else 1.0
        cf_manual_heavy_base = (MANUAL_HEAVY_BASE + MANUAL_HEAVY_LUNGE_GAIN * _lunge_frac) * MANUAL_HEAVY_LAND_RATE
        _sd_m = 1.0 - stats["self_dmg_pen_pct"]
        fl_cd_mult = (1.0 + stats["focus_lens_amp"]) * (1.0 - 0.60 * stats["cheat_death_stall"]) * (0.50 if _sd_m < 0.50 else _sd_m)
        sp_theft_eff = stats["enemy_sp_theft"] + snatch_scale * stats["spirit_snatch_enemy_sp_theft"]

        hb_heal = stats["healbane_kill_heal"] + stats["healbane_kill_heal_boon"] * boons
        heal_amp_mult = stats["heal_amp_mult"]
        purge_heal = purge_active_heal * item_cdr_cap125 * heal_amp_mult
        _self_drain = stats["self_hp_drain_dps"]
        drain_3_5_base = purge_heal - _self_drain * 3.5
        drain_12_base = purge_heal - _self_drain * 12.0
        _combat_regen = stats["combat_regen"]
        _mls_only = lifestrike_flat_heal <= 0.0 and melee_lifesteal_flat > 0.0
        combat_regen_3_5_tot = _combat_regen * 3.5 + flat_active_heal + (0.8 * melee_lifesteal_flat if _mls_only else 0.0)
        combat_regen_12_tot = _combat_regen * 12.0 + flat_active_heal + stats["flat_heal_12s_extra"] + (1.4 * melee_lifesteal_flat if _mls_only else 0.0)

        if lifestrike_flat_heal > 0.0:
            ls_flat = lifestrike_flat_heal + stats["lifestrike_flat_boon"] * boons
            ls_pct = stats["lifestrike_pct_heal"] + stats["lifestrike_pct_boon"] * boons
        else:
            ls_flat = ls_pct = 0.0
        ls_rem_p_base = (2.4 if bash_t3 else 1.7) * item_cdr_boost
        base_bullet_ls_k = 1.0 if base_bullet_ls <= 0.0 else (0.10 if base_bullet_ls >= 0.90 else 1.0 - base_bullet_ls)

        bar_b_amt = stats["barrier_hp_bullet"] + stats["barrier_hp_bullet_boon"] * boons
        bar_s_amt = stats["barrier_hp_spirit"] + stats["barrier_hp_spirit_boon"] * boons
        bar_all_base = stats["barrier_hp_all"] + stats["barrier_hp_all_boon"] * boons
        cd_mult = 1.0 + stats["cheat_death_stall"] + eshift_stall
        cd_mult_s = 1.0 + 0.5 * stats["cheat_death_stall"] + 0.5 * eshift_stall
        static_util_offset = (
            ram_aa_util
            + stats["control_proc_util"] - stats["utility_penalty"]
            + AA_GROUND_UTIL_GAIN * aa_ground_eff
            + AA_KD_UTIL_GAIN * aa_kd_eff
            + slowhex_move_sil * SLOWHEX_MOVE_SIL_UTIL * ctrl_debuff_stick
        )

        phase_ov = 0.20 if cp_budget <= 4800 else (0.60 if cp_budget <= 14400 else 1.00)
        cc_phase = 0.50 if cp_budget <= 4800 else (0.78 if cp_budget <= 14400 else 1.00)
        is_early_budget = cp_budget <= 4800
        early_dps_floor = EARLY_DPS_FLOOR_4800 * (0.48 + 0.52 * (cp_budget / 4800.0)) if cp_budget < 4800 else EARLY_DPS_FLOOR_4800

        if is_bd_arch:
            dps_w, burst_w, ehp_w, util_w, econ_w = (0.36, 0.0, 0.64, 0.50, 0.55) if cp_budget <= 15000 else (0.44, 0.0, 0.56, 0.48, 0.45)
        elif is_cg_arch:
            dps_w, burst_w, ehp_w, util_w, econ_w = 0.28, 0.0, 0.72, 0.85, 0.40
        else:
            dps_w, burst_w, ehp_w, util_w, econ_w = 0.40, 0.16, 0.44, 0.35, 0.40
        econ_active_factor = (econ_n ** econ_w) * active_tax
        min_ehp_arch_mult = 3.85 if is_cg_arch else 3.5

        self_base_rps = self.base_rps
        self_bash_anim_lock = self.bash_anim_lock
        self_ram_anim_lock = self.ram_anim_lock
        self_ult_anim_lock = self.ult_anim_lock
        self_blasted_cd = self.blasted_cd
        self_ram_wd_t1 = self.ram_wd_t1
        self_ram_wd_dur_t1 = self.ram_wd_dur_t1
        self_ram_hp_t3 = self.ram_hp_t3
        self_ult_unstop_t3 = self.ult_unstop_t3
        self_bash_dmg_base = self.bash_dmg_base
        self_bash_dmg_sp = self.bash_dmg_sp
        self_ram_dmg_base = self.ram_dmg_base
        self_ram_dmg_sp = self.ram_dmg_sp
        self_ult_dmg_base = self.ult_dmg_base
        self_ult_dmg_sp = self.ult_dmg_sp
        self_ult_dur_eff = self.ult_dur * ult_dur_mult
        self_ult_dps_base = self.ult_dps_base
        self_ult_dps_sp = self.ult_dps_sp
        bl_lock = self.blasted_cast_lock if blasted_unlocked else 0.0
        ram_lock_5 = self_ram_anim_lock if ram_unlocked else 0.0
        hp_h_base = (self.blasted_hp_base + self.blasted_hp_t3_flat) if blasted_t3 else self.blasted_hp_base
        hp_h_sp = (self.blasted_hp_sp + self.blasted_hp_t3_sp) if blasted_t3 else self.blasted_hp_sp
        blasted_light_scale = self.blasted_light_scale
        _bl_l_tot = self.blasted_reload_light + cf_light_ammo_pct
        _bl_h_tot = self.blasted_reload_heavy + cf_heavy_ammo_pct
        ref_l_cap = (1.0 if _bl_l_tot > 1.0 else _bl_l_tot) * clip
        ref_h_cap = (1.0 if _bl_h_tot > 1.0 else _bl_h_tot) * clip
        cf_ref_l_cap = (1.0 if cf_light_ammo_pct > 1.0 else cf_light_ammo_pct) * clip
        cf_ref_h_cap = (1.0 if cf_heavy_ammo_pct > 1.0 else cf_heavy_ammo_pct) * clip
        has_cf_ammo = cf_light_ammo_pct > 0.0 or cf_heavy_ammo_pct > 0.0
        extra_free_12 = clip * (1.0 + extra_reloads_const)
        cg_t1_phase_mult = self.ult_res_t1 * (1.0 if ult_phase_w >= 0.35 else ult_phase_w / 0.35)
        stickiness_ms_coeff = self._stickiness_ms_coeff

        cdr_varies_enc = life_thresh_cdr > 0.0 or (has_indom and indom_cdr_proc > 0.0)
        has_p3e_cast_mod = (rr_cd > 0.0 or echo_cd > 0.0 or ref_cd > 0.0)
        cdr_varies = has_wm or cdr_varies_enc or has_p3e_cast_mod
        if not cdr_varies:
            global_cdr = 1.0 - cdr_base_keep
            g_cdr_k = 1.0 if global_cdr <= 0.0 else (0.10 if global_cdr >= 0.90 else 1.0 - global_cdr)
            ram_cdr = global_cdr if is_cg_arch else (1.0 - g_cdr_k * imbue_cdr_k)
            ult_cdr = 1.0 - g_cdr_k * ult_cdr_k * (imbue_cdr_k if is_cg_arch else 1.0)
            bash_cdr = 1.0 - g_cdr_k * charged_cdr_k
            if global_cdr > best_cdr_seen:
                best_cdr_seen = global_cdr
            if ram_cdr > best_cdr_seen:
                best_cdr_seen = ram_cdr
            if ult_cdr > best_cdr_seen:
                best_cdr_seen = ult_cdr
            ram_cdr_mult = 0.10 if (1.0 - ram_cdr) < 0.10 else (1.0 - ram_cdr)
            ult_cdr_mult = 0.10 if (1.0 - ult_cdr) < 0.10 else (1.0 - ult_cdr)
            bash_cdr_mult = 0.10 if (1.0 - bash_cdr) < 0.10 else (1.0 - bash_cdr)
            ram_cd = base_ram_cd * ram_cdr_mult
            if ram_unlocked:
                _rc_den = self_ram_anim_lock if ram_cd < self_ram_anim_lock else ram_cd
                ram_casts_12s = 1.0 + (0.0 if 12.0 <= ram_cd else (12.0 - ram_cd) / _rc_den)
            else:
                ram_casts_12s = 0.0
            _ram_hp_dur = self.ram_hp_dur_t3 * ram_dur_mult
            _ram_carry = RAM_PREFIGHT_CARRY_WEIGHT * min(1.0, _ram_hp_dur / RAM_SKIRMISH_CADENCE_S) * ram_hit_rate
            _ram_hp_up_f = _ram_carry + (1.0 - _ram_carry) * ram_hit_rate * max(0.0, (ER_FOCUS_WINDOW_S - RAM_ENGAGE_DELAY_S) / ER_FOCUS_WINDOW_S)
            _ram_hp_up_s = _ram_carry + (1.0 - _ram_carry) * ram_hit_rate * min(1.0, _ram_hp_dur / 12.0) * ((12.0 - RAM_ENGAGE_DELAY_S) / 12.0)
            max_hp_f_val = base_max_hp * (1.0 + ram_t3_f * self_ram_hp_t3 * _ram_hp_up_f)
            max_hp = base_max_hp * (1.0 + ram_t3_f * self_ram_hp_t3 * _ram_hp_up_s)
            _ram_full_cd_eff = ram_full_cd_base * ram_cdr_mult
            _ram_dis_av = min(1.0, RAM_DISENGAGE_CADENCE_S / (self_ram_anim_lock if _ram_full_cd_eff < self_ram_anim_lock else _ram_full_cd_eff)) if ram_unlocked else 0.0
            _ram_dis_eff = RAM_DISENGAGE_OPP_PROB * _ram_dis_av * ram_disengage_reach_frac
            ram_dis_ehp_mult = 1.0 + RAM_DISENGAGE_EHP_GAIN * _ram_dis_eff
            ram_dis_util_val = RAM_DISENGAGE_UTIL_GAIN * _ram_dis_eff
            ult_cd_eff = base_ult_cd * ult_cdr_mult
            if cg_unlocked:
                _ua = 125.0 / (1.0 if ult_cd_eff < 1.0 else ult_cd_eff)
                ult_avail = 1.0 if _ua > 1.0 else _ua
            else:
                ult_avail = 0.0
            if bash_unlocked:
                _gb = 1.0 - global_cdr
                between_cd = base_between_cd * (0.10 if _gb < 0.10 else _gb)
                recharge_cd = base_bash_cd * bash_cdr_mult
                _rc_e = eff_bash_anim_lock if recharge_cd < eff_bash_anim_lock else recharge_cd
                _bc_e = eff_bash_anim_lock if between_cd < eff_bash_anim_lock else between_cd
                _c1 = (total_bash_cap - 1.0 if total_bash_cap > 1.0 else 0.0) + BASH_BANK_POST_CAMP_IDLE_S / _rc_e
                if _c1 > total_bash_cap:
                    _c1 = total_bash_cap
                _c2 = (total_bash_cap - 2.0 if total_bash_cap > 2.0 else 0.0) + BASH_BANK_CHAIN_IDLE_S / _rc_e
                if _c2 > total_bash_cap:
                    _c2 = total_bash_cap
                start_charges = (
                    BASH_BANK_FRESH_PROB * total_bash_cap
                    + BASH_BANK_POST_CAMP_PROB * _c1
                    + BASH_BANK_CHAIN_PROB * _c2
                    + blasted_start_slam
                )
                _b12_a = start_charges + 12.0 / _rc_e
                _b12_b = 1.0 + (12.0 - eff_bash_anim_lock) / _bc_e
                _b12 = _b12_a if _b12_a < _b12_b else _b12_b
                bashdowns_12s_pre_cc = (bash_phys_cap_12s if _b12 > bash_phys_cap_12s else _b12) * silence_mult
                _b5_a = start_charges + 4.5 / _rc_e
                _b5_b = 1.0 + (5.0 - eff_bash_anim_lock) / _bc_e
                _b5 = _b5_a if _b5_a < _b5_b else _b5_b
                bashdowns_5s_pre_cc = (bash_phys_cap_5s if _b5 > bash_phys_cap_5s else _b5) * silence_mult
            if blasted_unlocked:
                _g55 = 1.0 - global_cdr
                _bd = self_blasted_cd * (0.10 if _g55 < 0.10 else _g55) * 0.65
                blasted_cd_denom = 1.0 if _bd < 1.0 else _bd
            if ram_t1 and ram_unlocked:
                _rwu = (self_ram_wd_dur_t1 * ram_dur_mult * ram_casts_12s * ram_hit_rate) / 12.0
                ram_wd_12s_add = self_ram_wd_t1 * (1.0 if _rwu > 1.0 else _rwu)
            else:
                ram_wd_12s_add = 0.0
            ult_cdr_util_const = (ult_phase_w * 0.75 * ((1.0 / ult_cdr_mult) - 1.0)) if cg_unlocked else 0.0
            attach_area_const = ult_phase_w * ult_avail

        sr_varies_enc = low_hp_sr > 0.0 or has_bt or has_indom or (cg_t3_f > 0.0 and self_ult_unstop_t3 > 0.0)
        stickiness_varies_enc = sr_varies_enc or low_hp_ms > 0.0 or has_bt
        if not sr_varies_enc:
            status_resist_sust = status_resist_focus = status_resist_base
            if status_resist_base > 0.0:
                _v = 0.55 * status_resist_base
                slow_resist_pct = 1.0 - slow_res_base_keep * (0.10 if _v >= 0.90 else 1.0 - _v)
            else:
                slow_resist_pct = 1.0 - slow_res_base_keep
            debuff_linger_sust = debuff_linger_focus = 1.0 - 0.50 * status_resist_base
            b_shred_in_sust = b_shred_in_focus = cp_enemy_b_shred * debuff_linger_sust + bullet_resist_penalty
            s_shred_in_sust = s_shred_in_focus = cp_enemy_s_shred * debuff_linger_sust
            cc_resist_util = 0.25 * status_resist_base
        if not stickiness_varies_enc:
            _sr_raw = stickiness_ms_coeff * (blasted_ms_delta + bonus_move_speed + ht_ms) + 0.12 * slow_resist_pct + stickiness_base_terms
            if _sr_raw >= 0.0:
                stickiness_mult = 1.00 + 0.26 * (1.0 - _exp(-_sr_raw / 0.25))
            else:
                _sm = 1.00 + 0.35 * _sr_raw
                stickiness_mult = 0.10 if _sm < 0.10 else _sm
            los_hold_util = 2.5 * (stickiness_mult - 1.0) if stickiness_mult > 1.0 else 0.0
            _mob_k = BASH_MOBILITY_BASE + BASH_MOBILITY_STICK_SLOPE * stickiness_mult
            _s_hr = bash_slam_geo * _mob_k * bash_aa_miss_keep
            bash_hit_rate = 1.0 if _s_hr > 1.0 else _s_hr
            _w_hr = bash_wave_geo * _mob_k * bash_aa_miss_keep
            if _w_hr < bash_hit_rate:
                _w_hr = bash_hit_rate
            bash_wave_hit_rate = 1.0 if _w_hr > 1.0 else _w_hr
            manual_light_pre = 0.95 * stickiness_mult
            manual_heavy_pre = cf_manual_heavy_base * (0.7 + 0.3 * stickiness_mult)
            _s12 = 0.86 * stickiness_mult
            shoot_mult_12_pre = 1.0 if _s12 > 1.0 else _s12
            _s5 = 0.90 * (0.55 + 0.45 * stickiness_mult)
            shoot_mult_5_pre = 1.0 if _s5 > 1.0 else _s5
            if has_siphon:
                _st12 = 3.0 * stickiness_mult
                siphon_dmg_12s = _st12 * siphon_unit
                siphon_dmg_5s = 0.35 * siphon_dmg_12s
                siphon_hp_sust = 0.50 * siphon_dmg_12s

        need_kevlar_up = cg_unlocked and (kevlar_sp != 0.0 or kevlar_barrier != 0.0)
        sp_varies_enc = (life_thresh_sp != 0.0) or (cg_unlocked and kevlar_sp != 0.0)
        if not sp_varies_enc:
            spirit_power = base_sp_core
            bash_sp = spirit_power + charged_ability_sp
            ram_sp = spirit_power + imbued_ram_sp
            hp_per_heavy = hp_h_base + hp_h_sp * spirit_power
            hp_per_light = hp_per_heavy * blasted_light_scale
            bash_spirit_unit = self_bash_dmg_base + self_bash_dmg_sp * bash_sp
            ram_dmg_unit = (self_ram_dmg_base + self_ram_dmg_sp * ram_sp) if ram_unlocked else 0.0
            ult_full_unit = (self_ult_dmg_base + self_ult_dmg_sp * spirit_power) + self_ult_dur_eff * (self_ult_dps_base + self_ult_dps_sp * spirit_power)
            proc_single_const = (
                proc_spirit_flat_12s + proc_spirit_sp_coeff_12s * spirit_power
                + snatch_scale * (snatch_proc_flat + snatch_proc_sp * spirit_power)
                + (proc_enemy_hp_pct_12s + proc_enemy_hp_sp_coeff_12s * spirit_power) * cp_enemy_hp
            )
            aoe_cleave_proc_unit = aoe_proc_spirit_flat_12s + aoe_proc_spirit_sp_coeff_12s * spirit_power
            aoe9_hp_proc_unit = (aoe_proc_enemy_hp_pct_12s + aoe_proc_enemy_hp_sp_coeff_12s * spirit_power) * cp_enemy_hp
            tp_unit = (tp_rate_half * (tp_flat + tp_sp_c * spirit_power)) if has_tp else 0.0
            bar_all_sp_term = (bar_all_base + barrier_hp_sp_coeff * spirit_power) * item_cdr_cap125
            if has_merc:
                merc_pct = merc_base + merc_sp_c * spirit_power

        if lobby_override is None:
            is_default_lobbies = True
            lp0, lp1, lp2 = _PHANTOM_LOBBY_PACKED
            _eb0, _es0 = cp_enemy_b_res + lp0[4], cp_enemy_s_res + lp0[5]
            _eb1, _es1 = cp_enemy_b_res + lp1[4], cp_enemy_s_res + lp1[5]
            _eb2, _es2 = cp_enemy_b_res + lp2[4], cp_enemy_s_res + lp2[5]
            if bar_b_amt > 0.0 or bar_s_amt > 0.0:
                _bt0 = (bar_b_amt * lp0[8] if bar_b_amt > 0.0 else 0.0) + (bar_s_amt * lp0[9] if bar_s_amt > 0.0 else 0.0)
                _bt1 = (bar_b_amt * lp1[8] if bar_b_amt > 0.0 else 0.0) + (bar_s_amt * lp1[9] if bar_s_amt > 0.0 else 0.0)
                _bt2 = (bar_b_amt * lp2[8] if bar_b_amt > 0.0 else 0.0) + (bar_s_amt * lp2[9] if bar_s_amt > 0.0 else 0.0)
            else:
                _bt0 = _bt1 = _bt2 = 0.0
            lobby_pre = (
                (lp0[1], lp0[2], lp0[3], 0.0 if _eb0 < 0.0 else _eb0, 0.0 if _es0 < 0.0 else _es0, 80.0 + cp_enemy_sp * lp0[6], lp0[7], _bt0),
                (lp1[1], lp1[2], lp1[3], 0.0 if _eb1 < 0.0 else _eb1, 0.0 if _es1 < 0.0 else _es1, 80.0 + cp_enemy_sp * lp1[6], lp1[7], _bt1),
                (lp2[1], lp2[2], lp2[3], 0.0 if _eb2 < 0.0 else _eb2, 0.0 if _es2 < 0.0 else _es2, 80.0 + cp_enemy_sp * lp2[6], lp2[7], _bt2),
            )
        else:
            is_default_lobbies = False
            lobbies_packed = _SINGLE_LOBBY_PACKED.get(lobby_override, ())
            if lobbies_packed:
                lp0 = lobbies_packed[0]
                _eb0, _es0 = cp_enemy_b_res + lp0[4], cp_enemy_s_res + lp0[5]
                _bt0 = (bar_b_amt * lp0[8] if bar_b_amt > 0.0 else 0.0) + (bar_s_amt * lp0[9] if bar_s_amt > 0.0 else 0.0)
                lobby_pre = (
                    (1.0, lp0[2], lp0[3], 0.0 if _eb0 < 0.0 else _eb0, 0.0 if _es0 < 0.0 else _es0, 80.0 + cp_enemy_sp * lp0[6], lp0[7], _bt0),
                )
            else:
                lobby_pre = ()

        l_sc = [0.0] * len(lobby_pre)
        l_fh = [0.0] * len(lobby_pre)
        exp_dps = exp_burst = exp_fehp = exp_sehp = exp_util = exp_team_shred = exp_b_shred = exp_stickiness = 0.0

        for enc_t in enc_packed:
            (
                enc_w, is_duel, bt_up_12_val, ind_trig_base,
                ult_pull_targets, ult_cast_prob, above_65_uptime, up65_5_base,
                ha_cov, jug_up, primary_threat_share, inhib_mult, melee_res_coeff,
                ballistic_cleave_coeff, ally_debuff_base, ally_ah_base_0, ally_shred_w,
                aoe_ah_cleave_coeff, antiheal_exposure, cc_base_0,
                eff_cleave_dps_mult, eff_aoe9_mult, cleave_hp_mult,
                ram_cleave_mult, bash_cc_cleave, aoe_shred_mult, focus_ret,
                allied_followup_mult, kill_events_12s, kill_events_3_5s,
                f_sh, s_sh_enc, enc_focus_dps_mult, ult_value_mult,
            ) = enc_t

            bt_up_12 = bt_up_12_val if has_bt else 0.0
            bt_up_focus = 0.20 if has_bt else 0.0
            ind_trig = (ind_trig_base * item_cdr_cap125) if has_indom else 0.0

            _ut = ult_pull_targets * (1.0 + 0.22 * raw_radius_gain)
            _ut_cap = 1.0 if is_duel else 6.0
            ult_t = _ut_cap if _ut > _ut_cap else _ut

            _cg_stick_help = 1.0 if is_duel else (0.55 if eff_cleave_dps_mult < 1.38 else 0.15)
            if sr_varies_enc:
                cg_t3_unstop_f = 0.0
                cg_t3_unstop_s = 0.0
                if cg_t3_f > 0.0 and self_ult_unstop_t3 > 0.0:
                    _cg_ua_sr = base_ult_avail_const if cdr_varies else ult_avail
                    _cg_yp_sr = CG_BASE_YANK_COMPLETION * _exp(-CG_DUR_LOS_DECAY_PER_S * max(0.0, self_ult_dur_eff - self.ult_dur))
                    _un_dur = self_ult_unstop_t3 * ult_dur_mult * ult_t * _cg_yp_sr
                    _post_f = max(0.0, ER_FOCUS_WINDOW_S - self_ult_dur_eff)
                    _post_s = max(2.0, 12.0 - self_ult_dur_eff)
                    _base_u = cg_t3_f * ult_phase_w * _cg_ua_sr * ult_cast_prob
                    _un_ov = (1.0 - UNSTOP_CG_T3_OVERLAP_DISCOUNT * unstop_avail) if unstop_cd > 0.0 else 1.0
                    cg_t3_unstop_f = min(1.0, _base_u * min(_post_f, _un_dur) / ER_FOCUS_WINDOW_S) * _un_ov
                    cg_t3_unstop_s = min(1.0, _base_u * min(_post_s, _un_dur) / 12.0) * _un_ov
                sr_s_k = sr_f_k = sr_base_keep
                if cg_t3_unstop_s > 0.0:
                    sr_s_k *= 0.10 if cg_t3_unstop_s >= 0.90 else (1.0 - cg_t3_unstop_s)
                if cg_t3_unstop_f > 0.0:
                    sr_f_k *= 0.10 if cg_t3_unstop_f >= 0.90 else (1.0 - cg_t3_unstop_f)
                if low_hp_sr > 0.0:
                    _v = low_hp_up_12 * low_hp_sr
                    sr_s_k *= 0.10 if _v >= 0.90 else (1.0 - _v)
                    _v = low_hp_up_5 * low_hp_sr
                    sr_f_k *= 0.10 if _v >= 0.90 else (1.0 - _v)
                if bt_sr > 0.0:
                    _v = bt_up_12 * bt_sr
                    sr_s_k *= 0.10 if _v >= 0.90 else (1.0 - _v)
                    _v = 0.50 * bt_up_focus * bt_sr
                    sr_f_k *= 0.10 if _v >= 0.90 else (1.0 - _v)
                if indom_cc_cleanse > 0.0:
                    _v = ind_trig * indom_cc_cleanse
                    _ik = 0.10 if _v >= 0.90 else (1.0 - _v)
                    sr_s_k *= _ik
                    sr_f_k *= _ik
                status_resist_sust = 1.0 - sr_s_k
                status_resist_focus = 1.0 - sr_f_k
                if status_resist_sust > 0.0:
                    _v = 0.55 * status_resist_sust
                    slow_resist_pct = 1.0 - slow_res_base_keep * (0.10 if _v >= 0.90 else 1.0 - _v)
                else:
                    slow_resist_pct = 1.0 - slow_res_base_keep
                debuff_linger_sust = 1.0 - 0.50 * status_resist_sust
                debuff_linger_focus = 1.0 - 0.50 * status_resist_focus
                b_shred_in_sust = cp_enemy_b_shred * debuff_linger_sust + bullet_resist_penalty
                s_shred_in_sust = cp_enemy_s_shred * debuff_linger_sust
                b_shred_in_focus = cp_enemy_b_shred * debuff_linger_focus + bullet_resist_penalty
                s_shred_in_focus = cp_enemy_s_shred * debuff_linger_focus
                cc_resist_util = 0.25 * status_resist_sust

            if stickiness_varies_enc:
                _sr_raw = stickiness_ms_coeff * (blasted_ms_delta + bonus_move_speed + ht_ms + low_hp_up_12 * low_hp_ms + bt_up_12 * bt_ms) + 0.12 * slow_resist_pct + stickiness_base_terms
                if _sr_raw >= 0.0:
                    stickiness_mult = 1.00 + 0.26 * (1.0 - _exp(-_sr_raw / 0.25))
                else:
                    _sm = 1.00 + 0.35 * _sr_raw
                    stickiness_mult = 0.10 if _sm < 0.10 else _sm
                los_hold_util = 2.5 * (stickiness_mult - 1.0) if stickiness_mult > 1.0 else 0.0
                _mob_k = BASH_MOBILITY_BASE + BASH_MOBILITY_STICK_SLOPE * stickiness_mult
                _s_hr = bash_slam_geo * _mob_k * bash_aa_miss_keep
                bash_hit_rate = 1.0 if _s_hr > 1.0 else _s_hr
                _w_hr = bash_wave_geo * _mob_k * bash_aa_miss_keep
                if _w_hr < bash_hit_rate:
                    _w_hr = bash_hit_rate
                bash_wave_hit_rate = 1.0 if _w_hr > 1.0 else _w_hr
                manual_light_pre = 0.95 * stickiness_mult
                manual_heavy_pre = cf_manual_heavy_base * (0.7 + 0.3 * stickiness_mult)
                _s12 = 0.86 * stickiness_mult
                shoot_mult_12_pre = 1.0 if _s12 > 1.0 else _s12
                _s5 = 0.90 * (0.55 + 0.45 * stickiness_mult)
                shoot_mult_5_pre = 1.0 if _s5 > 1.0 else _s5
                if has_siphon:
                    _st12 = 3.0 * stickiness_mult
                    siphon_dmg_12s = _st12 * siphon_unit
                    siphon_dmg_5s = 0.35 * siphon_dmg_12s
                    siphon_hp_sust = 0.50 * siphon_dmg_12s

            exp_stickiness += enc_w * stickiness_mult

            up65_12 = above_65_uptime * (0.65 if has_bt else 1.0)
            up65_5 = up65_5_base * (0.70 if has_bt else 1.0)

            ha_mult = ha_solo_mult if is_duel else 1.0
            ha_shred_p = ha_shred_base * ha_mult * ha_cov
            ha_frs = ha_frs_base * ha_mult * ha_cov
            jug_frs = jug_frs_base * jug_up

            frs_k = frs_base_keep
            if ha_frs > 0.0:
                frs_k *= 0.10 if ha_frs >= 0.90 else (1.0 - ha_frs)
            if jug_frs > 0.0:
                frs_k *= 0.10 if jug_frs >= 0.90 else (1.0 - jug_frs)
            if st_frs_raw > 0.0:
                _sfr = st_frs_raw * primary_threat_share * CTRL_TARGET_MATCH_EFF * ctrl_debuff_stick
                frs_k *= 0.10 if _sfr >= 0.90 else (1.0 - _sfr)
            if cleave_frs_raw > 0.0 or supp_frs_raw > 0.0:
                _c_tot = cleave_frs_raw
                if supp_frs_raw > 0.0:
                    _sr_b = SUPP_BASE_BACKLINE_REACH + SUPP_GAP_REACH_SLOPE * (
                        stats["gap_close_score"] + 1.5 * (ram_gap_frac - self._ram_t2_gap_frac) + 0.06 * bonus_move_speed + 0.8 * global_range_pct
                    )
                    _sr_b = 0.0 if _sr_b < 0.0 else (1.0 if _sr_b > 1.0 else _sr_b)
                    _sv = supp_frs_raw * _sr_b
                    _c_tot = 1.0 - (1.0 - _c_tot) * (0.10 if _sv >= 0.90 else 1.0 - _sv)
                _cfr = _c_tot * min(1.0, primary_threat_share * eff_cleave_dps_mult) * ctrl_debuff_stick
                frs_k *= 0.10 if _cfr >= 0.90 else (1.0 - _cfr)
            eff_fr_slow = 1.0 - frs_k

            kevlar_up = (ult_cast_prob * base_ult_avail_const * ult_phase_w) if need_kevlar_up else 0.0
            if sp_varies_enc:
                spirit_power = base_sp_core + up65_12 * life_thresh_sp + kevlar_up * kevlar_sp
                bash_sp = spirit_power + charged_ability_sp
                ram_sp = spirit_power + imbued_ram_sp
                hp_per_heavy = hp_h_base + hp_h_sp * spirit_power
                hp_per_light = hp_per_heavy * blasted_light_scale
                bash_spirit_raw = (self_bash_dmg_base + self_bash_dmg_sp * bash_sp) * eff_cleave_dps_mult
                ram_dmg_raw = ((self_ram_dmg_base + self_ram_dmg_sp * ram_sp) * ram_cleave_mult) if ram_unlocked else 0.0
                ult_full_unit = (self_ult_dmg_base + self_ult_dmg_sp * spirit_power) + self_ult_dur_eff * (self_ult_dps_base + self_ult_dps_sp * spirit_power)
                proc_spirit_sum_raw = (
                    proc_spirit_flat_12s + proc_spirit_sp_coeff_12s * spirit_power
                    + snatch_scale * (snatch_proc_flat + snatch_proc_sp * spirit_power)
                    + (aoe_proc_spirit_flat_12s + aoe_proc_spirit_sp_coeff_12s * spirit_power) * eff_cleave_dps_mult
                    + (proc_enemy_hp_pct_12s + proc_enemy_hp_sp_coeff_12s * spirit_power) * cp_enemy_hp
                    + (aoe_proc_enemy_hp_pct_12s + aoe_proc_enemy_hp_sp_coeff_12s * spirit_power) * cp_enemy_hp * eff_aoe9_mult
                    + ((tp_rate_half * eff_aoe9_mult * (tp_flat + tp_sp_c * spirit_power)) if has_tp else 0.0)
                )
                bar_all_sp_term = (bar_all_base + barrier_hp_sp_coeff * spirit_power) * item_cdr_cap125
                if has_merc:
                    merc_pct = merc_base + merc_sp_c * spirit_power
            else:
                bash_spirit_raw = bash_spirit_unit * eff_cleave_dps_mult
                ram_dmg_raw = ram_dmg_unit * ram_cleave_mult
                proc_spirit_sum_raw = proc_single_const + aoe_cleave_proc_unit * eff_cleave_dps_mult + (aoe9_hp_proc_unit + tp_unit) * eff_aoe9_mult

            if cg_t1:
                b_pos_focus = 1.0 - perm_tb_f_keep
                s_pos_focus = 1.0 - perm_ts_f_keep
                b_pos_focus_k = 1.0 if b_pos_focus <= 0.0 else (0.10 if b_pos_focus >= 0.90 else 1.0 - b_pos_focus)

            inhib_dmg_red = inhib_mult * enemy_outgoing_dmg_red
            melee_res_bonus = 1.0 + melee_res_coeff * melee_res
            ballistic_wd = ballistic_wd_per_hero * ballistic_cleave_coeff + (ballistic_nh_wd * min(ballistic_nh_cap, BALLISTIC_NONHERO_AVG_STACKS) if ballistic_nh_wd > 0.0 else 0.0)

            ally_debuff_ov = ally_debuff_base * phase_ov
            if has_any_ah:
                ally_ah_base = ally_ah_base_0 * phase_ov
                if hps_override is not None:
                    ally_ah_base *= 0.65
                _a_k = 1.0 if ally_ah_base <= 0.0 else (0.10 if ally_ah_base >= 0.90 else 1.0 - ally_ah_base)
                marg_ah_primary = (1.0 - _a_k * eff_ah_primary_k) - ally_ah_base
                ally_ah_70 = ally_ah_base * 0.70
                _a7_k = 1.0 if ally_ah_70 <= 0.0 else (0.10 if ally_ah_70 >= 0.90 else 1.0 - ally_ah_70)
                marg_ah_aoe = (1.0 - _a7_k * aoe_ah_k) - ally_ah_70
                virtual_antiheal_dps = eff_enemy_hps * (marg_ah_primary * 0.55 + marg_ah_aoe * aoe_ah_cleave_coeff)

            ally_b_shred = cp_enemy_b_shred * ally_shred_w
            ally_s_shred = cp_enemy_s_shred * ally_shred_w
            ally_b_k = 1.0 if ally_b_shred <= 0.0 else (0.10 if ally_b_shred >= 0.90 else 1.0 - ally_b_shred)
            ally_s_k = 1.0 if ally_s_shred <= 0.0 else (0.10 if ally_s_shred >= 0.90 else 1.0 - ally_s_shred)

            raw_ah_pen_base = ah_pen_pre * antiheal_exposure
            _eas = 1.0 - raw_ah_pen_base * debuff_linger_sust
            eff_antiheal_sust = 0.0 if _eas < 0.0 else (1.0 if _eas > 1.0 else _eas)
            _eaf = 1.0 - raw_ah_pen_base * debuff_linger_focus
            eff_antiheal_focus = 0.0 if _eaf < 0.0 else (1.0 if _eaf > 1.0 else _eaf)

            cc_base = cc_base_0 * cc_phase
            eff_cc_lock = cc_base * (1.0 - status_resist_sust)
            eff_cc_lock_focus = cc_base * (1.0 - status_resist_focus)
            cc_act_mult = 1.0 - eff_cc_lock
            cc_vuln_sust = 1.0 + 0.45 * eff_cc_lock
            cc_vuln_focus = 1.0 + 0.45 * eff_cc_lock_focus

            eff_ult_dps_mult = 1.0 + 0.65 * (ult_t - 1.0)
            ult_full_raw = ult_full_unit * eff_ult_dps_mult

            manual_light_12s = manual_light_pre * cc_act_mult
            manual_heavy_12s = manual_heavy_pre * cc_act_mult
            shoot_mult_12 = shoot_mult_12_pre * cc_act_mult
            shoot_mult_5 = shoot_mult_5_pre * cc_act_mult

            non_ov = 1.0 - ally_debuff_ov
            c_b_k = 1.0
            if common_b_sh:
                for _x in common_b_sh:
                    _v = _x * non_ov
                    if _v > 0.0:
                        c_b_k *= 0.10 if _v >= 0.90 else (1.0 - _v)
            c_tb_k = 1.0
            if common_tb_sh:
                for _x in common_tb_sh:
                    _v = _x * non_ov
                    if _v > 0.0:
                        c_tb_k *= 0.10 if _v >= 0.90 else (1.0 - _v)

            if common_s_sh:
                c_s_k = 1.0
                for _x in common_s_sh:
                    _v = _x * non_ov
                    if _v > 0.0:
                        c_s_k *= 0.10 if _v >= 0.90 else (1.0 - _v)
                billy_s = 1.0 - s_shred_base_keep * c_s_k * snatch_s_k
                _bs_k = 1.0 if billy_s <= 0.0 else (0.10 if billy_s >= 0.90 else 1.0 - billy_s)
            else:
                billy_s = billy_s_const
                _bs_k = billy_s_const_k
            if common_ts_sh:
                c_ts_k = 1.0
                for _x in common_ts_sh:
                    _v = _x * non_ov
                    if _v > 0.0:
                        c_ts_k *= 0.10 if _v >= 0.90 else (1.0 - _v)
                billy_ts = 1.0 - team_s_base_keep * c_ts_k * snatch_ts_k
                _bts_k = 1.0 if billy_ts <= 0.0 else (0.10 if billy_ts >= 0.90 else 1.0 - billy_ts)
            else:
                billy_ts = billy_ts_const
                _bts_k = billy_ts_const_k

            total_s_shred = (1.0 - ally_s_k * _bs_k) if ally_s_shred > 0.0 else billy_s
            team_s_shred = ((1.0 - ally_s_k * _bts_k) - ally_s_shred) if ally_s_shred > 0.0 else billy_ts
            ha_shred_p_k = (0.10 if ha_shred_p >= 0.90 else 1.0 - ha_shred_p) if ha_shred_p > 0.0 else 1.0
            if ha_shred_base > 0.0:
                _ht = ha_shred_base * aoe_shred_mult
                ha_team_k = 0.10 if _ht >= 0.90 else (1.0 - _ht)
            else:
                ha_team_k = 1.0
            b_base_c_k = b_shred_base_keep * c_b_k * ha_shred_p_k
            tb_base_c_k = team_b_base_keep * c_tb_k * ha_team_k

            base_fr_12 = fire_rate_pct + up65_12 * life_thresh_fr + ht_fr + low_hp_up_12 * low_hp_fr + bt_up_12 * bt_fr
            base_fr_5 = fire_rate_pct + up65_5 * life_thresh_fr + ht_fr + fire_rate_pct_5s_extra + low_hp_up_5 * low_hp_fr + bt_up_focus * bt_fr
            _fr12m = 1.0 + base_fr_12
            base_rps_12 = self_base_rps * (0.5 if _fr12m < 0.5 else _fr12m)
            wd_5s_base = wd_base_core + up65_5 * life_thresh_wd + ballistic_wd + weapon_dmg_pct_5s_extra + ((self_ram_wd_t1 * ram_hit_rate) if (ram_t1 and ram_unlocked) else 0.0)
            wd_12s_base = wd_base_core + up65_12 * life_thresh_wd + ballistic_wd

            allied_base_dps = cp_focus_dps * 0.52 * allied_followup_mult
            heroic_team_dps = allied_base_dps * heroic_aura_team_mult

            if inh_buildup > 0.0:
                _inh_shots = 100.0 / max(1.0, inh_buildup * self.base_bullet_dmg)
                _inh_delay = ram_lock_5 + bl_lock + (self_bash_anim_lock if bash_unlocked else 0.0)
                _inh_t = _inh_delay + _inh_shots / max(1.0, base_rps_12 * GUN_HIT_RATE * max(0.25, shoot_mult_12 * 0.65))
                _inh_u12 = max(0.0, min(12.0 - _inh_t, inh_dur * INHIB_REAPPLY_MULT)) / 12.0
                _inh_u5 = max(0.0, 5.0 - _inh_t) / 5.0
                _inh_s = inhib_dmg_red * _inh_u12
                _inh_f = inhib_dmg_red * _inh_u5
            else:
                _inh_u12 = 0.0
                _inh_s = inhib_dmg_red
                _inh_f = 0.70 * inhib_dmg_red
            b_ex_sust = (1.0 - eff_fr_slow) * (1.0 - _inh_s) * hitbox_b_sust * deflect_mult * cc_vuln_sust
            b_ex_f = (1.0 - eff_fr_slow) * (1.0 - _inh_f) * hitbox_b_focus * deflect_mult * cc_vuln_focus
            s_ex_sust_pre = (1.0 - _inh_s) * (1.0 - sb_sust_red) * evasion_s_term * cc_vuln_sust
            s_ex_f_pre = (1.0 - _inh_f) * (1.0 - sb_focus_red) * evasion_s_term * cc_vuln_focus

            base_raw_heal_3_5s = combat_regen_3_5_tot + kill_events_3_5s * hb_heal
            base_raw_heal_12s = combat_regen_12_tot + kill_events_12s * hb_heal
            heal_mult_3_5 = cc_act_mult * heal_amp_mult * eff_antiheal_focus
            heal_mult_12 = cc_act_mult * heal_amp_mult * eff_antiheal_sust
            drain_3_5 = drain_3_5_base - bt_up_focus * bt_drain_dps * 3.5
            drain_12 = drain_12_base - bt_up_12 * bt_drain_dps * 12.0
            eff_barrier_base = (
                bar_all_sp_term
                + kevlar_up * kevlar_barrier
                + (ind_trig * (indom_barrier + indom_barrier_sp * spirit_power) if has_indom else 0.0)
            )
            eff_radius_util = item_range_gain + (0.55 * ult_cast_prob) * cg_t3_range_gain

            if cdr_varies:
                cdr_enc_base_k = cdr_base_keep
                if life_thresh_cdr > 0.0:
                    _v = up65_12 * life_thresh_cdr
                    if _v > 0.0:
                        cdr_enc_base_k *= 0.10 if _v >= 0.90 else (1.0 - _v)
                if has_indom and indom_cdr_proc > 0.0:
                    _v = ind_trig * indom_cdr_proc
                    if _v > 0.0:
                        cdr_enc_base_k *= 0.10 if _v >= 0.90 else (1.0 - _v)

            ehp_f_exp = ehp_w * f_sh
            ehp_s_exp = ehp_w * s_sh_enc
            enc_focus_dps_30 = cp_focus_dps * enc_focus_dps_mult * 0.30
            enc_min_ehp_base = cp_focus_dps * enc_focus_dps_mult * min_ehp_arch_mult
            if need_mit_rf_berk:
                _mb_m = 1.0 - (b_pos_sust - b_shred_in_sust)
                mit_b_term = (0.14 if _mb_m < 0.14 else _mb_m) * (1.0 - eff_fr_slow) * deflect_mult
                _ms_m = 1.0 - (s_pos_sust - s_shred_in_sust)
                mit_s_term = 0.14 if _ms_m < 0.14 else _ms_m

            bash_melee_cleave_base = bash_lvl_base * eff_cleave_dps_mult
            heavy_cleave_base = heavy_lvl_base * eff_cleave_dps_mult

            for reg_idx, lpre in enumerate(lobby_pre):
                reg_w_norm, b_share, s_share, enemy_b_res, enemy_s_res, enemy_sp_denom, reg_focus_dps_mult, bar_typed = lpre
                cell_w = enc_w * reg_w_norm

                if reg_idx == 0 or has_wm:
                    if cdr_varies:
                        wm_cdr = (wm_cd_per_hit * 0.065 * s_share) if has_wm else 0.0
                        global_cdr = 1.0 - (cdr_enc_base_k * (0.10 if wm_cdr >= 0.90 else 1.0 - wm_cdr) if wm_cdr > 0.0 else cdr_enc_base_k)
                        g_cdr_k = 1.0 if global_cdr <= 0.0 else (0.10 if global_cdr >= 0.90 else 1.0 - global_cdr)
                        ram_cdr = global_cdr if is_cg_arch else (1.0 - g_cdr_k * imbue_cdr_k)
                        ult_cdr = 1.0 - g_cdr_k * ult_cdr_k * (imbue_cdr_k if is_cg_arch else 1.0)
                        bash_cdr = 1.0 - g_cdr_k * charged_cdr_k
                        if global_cdr > best_cdr_seen:
                            best_cdr_seen = global_cdr
                        if ram_cdr > best_cdr_seen:
                            best_cdr_seen = ram_cdr
                        if ult_cdr > best_cdr_seen:
                            best_cdr_seen = ult_cdr
                        ram_cdr_mult = 0.10 if (1.0 - ram_cdr) < 0.10 else (1.0 - ram_cdr)
                        ult_cdr_mult = 0.10 if (1.0 - ult_cdr) < 0.10 else (1.0 - ult_cdr)
                        bash_cdr_mult = 0.10 if (1.0 - bash_cdr) < 0.10 else (1.0 - bash_cdr)
                        ram_cd = base_ram_cd * ram_cdr_mult
                        if ref_cd > 0.0:
                            _ref_a = REFRESHER_FIGHT_CADENCE_S / max(60.0, ref_cd / item_cdr_boost)
                            ref_avail = 1.0 if _ref_a > 1.0 else _ref_a
                        else:
                            ref_avail = 0.0
                        if echo_cd > 0.0:
                            _es_cd = (echo_cd + (ram_cd if ram_unlocked else base_bash_cd * bash_cdr_mult)) / item_cdr_boost
                            _es_a = ECHO_SHARD_FIGHT_CADENCE_S / max(15.0, _es_cd)
                            echo_avail = 1.0 if _es_a > 1.0 else _es_a
                        else:
                            echo_avail = 0.0
                        if ram_unlocked:
                            _rc_den = self_ram_anim_lock if ram_cd < self_ram_anim_lock else ram_cd
                            _rc = 1.0 + (0.0 if 12.0 <= ram_cd else (12.0 - ram_cd) / _rc_den)
                            ram_casts_12s = _rc + echo_avail + ref_avail
                        else:
                            ram_casts_12s = 0.0
                        _ram_hp_dur = self.ram_hp_dur_t3 * ram_dur_mult
                        _ram_carry = RAM_PREFIGHT_CARRY_WEIGHT * min(1.0, _ram_hp_dur / RAM_SKIRMISH_CADENCE_S) * ram_hit_rate
                        _ram_hp_up_f = _ram_carry + (1.0 - _ram_carry) * ram_hit_rate * max(0.0, (ER_FOCUS_WINDOW_S - RAM_ENGAGE_DELAY_S) / ER_FOCUS_WINDOW_S)
                        _ram_hp_up_s = _ram_carry + (1.0 - _ram_carry) * ram_hit_rate * min(1.0, _ram_hp_dur / 12.0) * ((12.0 - RAM_ENGAGE_DELAY_S) / 12.0)
                        max_hp_f_val = base_max_hp * (1.0 + ram_t3_f * self_ram_hp_t3 * _ram_hp_up_f)
                        max_hp = base_max_hp * (1.0 + ram_t3_f * self_ram_hp_t3 * _ram_hp_up_s)
                        _ram_full_cd_eff = ram_full_cd_base * ram_cdr_mult
                        _ram_dis_av = min(1.0, RAM_DISENGAGE_CADENCE_S / (self_ram_anim_lock if _ram_full_cd_eff < self_ram_anim_lock else _ram_full_cd_eff)) if ram_unlocked else 0.0
                        _ram_dis_eff = RAM_DISENGAGE_OPP_PROB * _ram_dis_av * ram_disengage_reach_frac
                        ram_dis_ehp_mult = 1.0 + RAM_DISENGAGE_EHP_GAIN * _ram_dis_eff
                        ram_dis_util_val = RAM_DISENGAGE_UTIL_GAIN * _ram_dis_eff
                        ult_cd_eff = base_ult_cd * ult_cdr_mult
                        if cg_unlocked:
                            _ua = 125.0 / (1.0 if ult_cd_eff < 1.0 else ult_cd_eff)
                            ult_avail = 1.0 if _ua > 1.0 else _ua
                            if ref_avail > 0.0:
                                ult_avail = min(1.0, ult_avail + ref_avail * REFRESHER_ULT_READINESS_GAIN * (1.0 - ult_avail))
                        else:
                            ult_avail = 0.0
                        if bash_unlocked:
                            _gb = 1.0 - global_cdr
                            between_cd = base_between_cd * (0.10 if _gb < 0.10 else _gb)
                            recharge_cd = base_bash_cd * bash_cdr_mult
                            _rc_e = eff_bash_anim_lock if recharge_cd < eff_bash_anim_lock else recharge_cd
                            _bc_e = eff_bash_anim_lock if between_cd < eff_bash_anim_lock else between_cd
                            _c1 = (total_bash_cap - 1.0 if total_bash_cap > 1.0 else 0.0) + BASH_BANK_POST_CAMP_IDLE_S / _rc_e
                            if _c1 > total_bash_cap:
                                _c1 = total_bash_cap
                            _c2 = (total_bash_cap - 2.0 if total_bash_cap > 2.0 else 0.0) + BASH_BANK_CHAIN_IDLE_S / _rc_e
                            if _c2 > total_bash_cap:
                                _c2 = total_bash_cap
                            start_charges = (
                                BASH_BANK_FRESH_PROB * total_bash_cap
                                + BASH_BANK_POST_CAMP_PROB * _c1
                                + BASH_BANK_CHAIN_PROB * _c2
                                + blasted_start_slam
                            )
                            _rr_add_12 = 0.0
                            _rr_add_5 = 0.0
                            if rr_cd > 0.0:
                                _rr_est_dmg = self_base_rps * max(0.5, 1.0 + base_fr_5) * bullet_base * (1.0 + wd_base_core) * GUN_HIT_RATE * min(2.2, rr_win) * 0.85
                                _rr_trig = 1.0 if _rr_est_dmg >= rr_thresh else (_rr_est_dmg / max(1.0, rr_thresh))
                                _rr_av = min(1.0, RR_FIGHT_CADENCE_S / max(10.0, rr_cd / item_cdr_boost))
                                _rr_add_12 = _rr_av * _rr_trig * RR_UNCAP_USE_FRAC
                                _rr_add_5 = 0.0
                            _ref_bash_add = ref_avail * total_bash_cap * 0.65
                            _echo_bash_add = echo_avail if not ram_unlocked else 0.0
                            _b12_a = start_charges + 12.0 / _rc_e + _rr_add_12 + _ref_bash_add + _echo_bash_add
                            _b12_b = 1.0 + (12.0 - eff_bash_anim_lock) / _bc_e
                            _b12 = _b12_a if _b12_a < _b12_b else _b12_b
                            bashdowns_12s = (bash_phys_cap_12s if _b12 > bash_phys_cap_12s else _b12) * silence_mult * cc_act_mult
                            _b5_a = start_charges + 4.5 / _rc_e + _rr_add_5 + 0.5 * _echo_bash_add
                            _b5_b = 1.0 + (5.0 - eff_bash_anim_lock) / _bc_e
                            _b5 = _b5_a if _b5_a < _b5_b else _b5_b
                            bashdowns_5s = (bash_phys_cap_5s if _b5 > bash_phys_cap_5s else _b5) * silence_mult * cc_act_mult
                            eff_bash_12s = bashdowns_12s * bash_hit_rate
                            eff_bash_5s = bashdowns_5s * bash_hit_rate
                            eff_bash_wave_12s = bashdowns_12s * bash_wave_hit_rate
                            eff_bash_wave_5s = bashdowns_5s * bash_wave_hit_rate
                        else:
                            bashdowns_12s = bashdowns_5s = eff_bash_12s = eff_bash_5s = eff_bash_wave_12s = eff_bash_wave_5s = 0.0
                        if blasted_unlocked:
                            _g55 = 1.0 - global_cdr
                            _bd = self_blasted_cd * (0.10 if _g55 < 0.10 else _g55) * 0.65
                            _bd_den = 1.0 if _bd < 1.0 else _bd
                            _bl_ext_tot = eff_bash_12s * bash_ext_dur + manual_light_12s * blasted_ext_l_eff + manual_heavy_12s * blasted_ext_h_eff
                            _bl_tot_d = blasted_dur_base + _bl_ext_tot
                            if _bl_tot_d > self.blasted_max_dur:
                                _bl_tot_d = self.blasted_max_dur
                            _bu = _bl_tot_d / _bd_den
                            blasted_uptime = 1.0 if _bu > 1.0 else _bu
                            _n_m12 = eff_bash_12s + manual_light_12s + manual_heavy_12s
                            _wreck_up = 1.0 - _exp(-_n_m12 * (self.blasted_wrecked_dur / 12.0))
                            gun_amp_mult = 1.0 + blasted_uptime * _wreck_up * blasted_amp
                        else:
                            blasted_uptime = 0.0
                            gun_amp_mult = 1.0
                        if ram_t1 and ram_unlocked:
                            _rwu = (self_ram_wd_dur_t1 * ram_dur_mult * ram_casts_12s * ram_hit_rate) / 12.0
                            ram_wd_add = self_ram_wd_t1 * (1.0 if _rwu > 1.0 else _rwu)
                        else:
                            ram_wd_add = 0.0
                        attach_area_gain = ult_phase_w * ult_avail * ult_value_mult * eff_radius_util
                        ult_cdr_util = (ult_phase_w * ult_value_mult * 0.75 * ((1.0 / ult_cdr_mult) - 1.0)) if cg_unlocked else 0.0
                    else:
                        if bash_unlocked:
                            bashdowns_12s = bashdowns_12s_pre_cc * cc_act_mult
                            bashdowns_5s = bashdowns_5s_pre_cc * cc_act_mult
                            eff_bash_12s = bashdowns_12s * bash_hit_rate
                            eff_bash_5s = bashdowns_5s * bash_hit_rate
                            eff_bash_wave_12s = bashdowns_12s * bash_wave_hit_rate
                            eff_bash_wave_5s = bashdowns_5s * bash_wave_hit_rate
                        else:
                            bashdowns_12s = bashdowns_5s = eff_bash_12s = eff_bash_5s = eff_bash_wave_12s = eff_bash_wave_5s = 0.0
                        if blasted_unlocked:
                            _bl_ext_tot = eff_bash_12s * bash_ext_dur + manual_light_12s * blasted_ext_l_eff + manual_heavy_12s * blasted_ext_h_eff
                            _bl_tot_d = blasted_dur_base + _bl_ext_tot
                            if _bl_tot_d > self.blasted_max_dur:
                                _bl_tot_d = self.blasted_max_dur
                            _bu = _bl_tot_d / blasted_cd_denom
                            blasted_uptime = 1.0 if _bu > 1.0 else _bu
                            _n_m12 = eff_bash_12s + manual_light_12s + manual_heavy_12s
                            _wreck_up = 1.0 - _exp(-_n_m12 * (self.blasted_wrecked_dur / 12.0))
                            gun_amp_mult = 1.0 + blasted_uptime * _wreck_up * blasted_amp
                        else:
                            blasted_uptime = 0.0
                            gun_amp_mult = 1.0
                        ram_wd_add = ram_wd_12s_add
                        attach_area_gain = attach_area_const * ult_value_mult * eff_radius_util
                        ult_cdr_util = ult_cdr_util_const * ult_value_mult

                    eff_ult_cast_prob = ult_cast_prob * ult_avail
                    _extra_anim_12 = eshift_stasis_s
                    _extra_anim_5 = 0.35 * eshift_stasis_s
                    if rescue_pct > 0.0:
                        _res_av = min(1.0, RESCUE_FIGHT_CADENCE_S / max(15.0, rescue_cd / item_cdr_boost))
                        _extra_anim_12 += _res_av * rescue_chan_s * RESCUE_CHANNEL_LOCK_FRAC
                        _extra_anim_5 += 0.40 * _res_av * rescue_chan_s * RESCUE_CHANNEL_LOCK_FRAC
                    else:
                        _res_av = 0.0
                    if cs_cd > 0.0:
                        _cs_av = min(1.0, CS_FIGHT_CADENCE_S / max(10.0, cs_cd / item_cdr_boost))
                        _extra_anim_12 += _cs_av * CS_PARRY_WHIFF_LOCK_S
                        _extra_anim_5 += 0.50 * _cs_av * CS_PARRY_WHIFF_LOCK_S
                    else:
                        _cs_av = 0.0
                    _cg_yp_raw = CG_BASE_YANK_COMPLETION * _exp(-CG_DUR_LOS_DECAY_PER_S * max(0.0, self_ult_dur_eff - self.ult_dur)) + CG_STICKINESS_LOS_SAVE * _cg_stick_help * max(-0.15, stickiness_mult - 1.0) + ((UNSTOP_CG_YANK_SAVE_GAIN * unstop_avail * min(1.0, unstop_dur / max(1.0, self_ult_dur_eff))) if (unstop_cd > 0.0 and cg_unlocked) else 0.0)
                    cg_yank_prob = 0.0 if _cg_yp_raw < 0.0 else (1.0 if _cg_yp_raw > 1.0 else _cg_yp_raw)
                    eff_ult_pulled = ult_t * cg_yank_prob
                    cg_bash_clump_add = (eff_ult_cast_prob * ult_phase_w * max(0.0, eff_ult_pulled - 1.0) * CG_BASH_COMBO_SHARE) if cg_unlocked else 0.0

                    _b_slam_cleave_dps = 1.0 + (eff_cleave_dps_mult - 1.0) * bash_slam_r_cleave_scale + cg_bash_clump_add
                    _b_wave_cleave_dps = 1.0 + (eff_cleave_dps_mult - 1.0) * bash_wave_r_cleave_scale + cg_bash_clump_add
                    _b_slam_cleave_hp = 1.0 + (cleave_hp_mult - 1.0) * bash_slam_r_cleave_scale + cg_bash_clump_add

                    # Unified 5s/12s physical fight clock (every cast, melee, channel & active lock draws from the shared clock)
                    anim_12s = (
                        bashdowns_12s * eff_bash_anim_lock
                        + ram_casts_12s * self_ram_anim_lock
                        + bl_lock
                        + eff_ult_cast_prob * ult_phase_w * self_ult_anim_lock
                        + manual_light_12s * 0.55
                        + manual_heavy_12s * 0.95
                        + _extra_anim_12
                        + _act_cast_lock_12
                    )
                    anim_5s = (
                        bashdowns_5s * eff_bash_anim_lock
                        + ram_lock_5
                        + bl_lock
                        + 0.50 * eff_ult_cast_prob * ult_phase_w * self_ult_anim_lock
                        + 0.6 * 0.55
                        + _extra_anim_5
                        + _act_cast_lock_5
                    )
                    _rem12_c = 12.0 - anim_12s
                    shoot_window_12s = (0.0 if _rem12_c <= 0.0 else _rem12_c) * shoot_mult_12
                    _rem5_c = 5.0 - anim_5s
                    shoot_window_5s = (0.0 if _rem5_c <= 0.0 else _rem5_c) * shoot_mult_5

                    if bash_t3:
                        blasted_hp_3_5s = blasted_uptime * blasted_hp_ret_f * (hp_per_heavy * (eff_bash_5s * _b_slam_cleave_hp) + hp_per_light * 0.6)
                        blasted_hp_12s = blasted_uptime * blasted_hp_ret_12 * (hp_per_heavy * (eff_bash_12s * _b_slam_cleave_hp + manual_heavy_12s * cleave_hp_mult) + hp_per_light * manual_light_12s)
                    else:
                        blasted_hp_3_5s = blasted_uptime * blasted_hp_ret_f * (hp_per_light * (eff_bash_5s * _b_slam_cleave_hp + 0.8) + hp_per_heavy * 0.20)
                        blasted_hp_12s = blasted_uptime * blasted_hp_ret_12 * (hp_per_light * (eff_bash_12s * _b_slam_cleave_hp + manual_light_12s) + hp_per_heavy * manual_heavy_12s)

                    if cf_shred_ps > 0.0:
                        st_gen_5 = ((2.0 if bash_t3 else 1.0) * eff_bash_5s + 0.6) * focus_ret
                        st_gen_12 = ((2.0 if bash_t3 else 1.0) * eff_bash_12s + 2.0 * manual_heavy_12s + manual_light_12s) * focus_ret
                        cf_shred_5 = cf_shred_ps * ((0.5 * st_gen_5) if st_gen_5 <= cf_cap else cf_cap * (1.0 - 0.5 * cf_cap / st_gen_5))
                        cf_shred_12 = cf_shred_ps * ((0.5 * st_gen_12) if st_gen_12 <= cf_cap else cf_cap * (1.0 - 0.5 * cf_cap / st_gen_12))
                        billy_b_12 = 1.0 - (b_base_c_k * (0.10 if cf_shred_12 >= 0.90 else 1.0 - cf_shred_12) if cf_shred_12 > 0.0 else b_base_c_k)
                        billy_b_5 = 1.0 - (b_base_c_k * (0.10 if cf_shred_5 >= 0.90 else 1.0 - cf_shred_5) if cf_shred_5 > 0.0 else b_base_c_k)
                        _cf35 = cf_shred_12 * CF_TEAM_SHRED_FACTOR
                        billy_tb = 1.0 - (tb_base_c_k * (0.10 if _cf35 >= 0.90 else 1.0 - _cf35) if _cf35 > 0.0 else tb_base_c_k)
                    else:
                        billy_b_12 = billy_b_5 = 1.0 - b_base_c_k
                        billy_tb = 1.0 - tb_base_c_k

                    if ally_b_shred > 0.0:
                        _bb12_k = 1.0 if billy_b_12 <= 0.0 else (0.10 if billy_b_12 >= 0.90 else 1.0 - billy_b_12)
                        total_b_shred = 1.0 - ally_b_k * _bb12_k
                        if billy_b_5 == billy_b_12:
                            total_b_shred_5 = total_b_shred
                        else:
                            _bb5_k = 1.0 if billy_b_5 <= 0.0 else (0.10 if billy_b_5 >= 0.90 else 1.0 - billy_b_5)
                            total_b_shred_5 = 1.0 - ally_b_k * _bb5_k
                        _btb_k = 1.0 if billy_tb <= 0.0 else (0.10 if billy_tb >= 0.90 else 1.0 - billy_tb)
                        team_b_shred = (1.0 - ally_b_k * _btb_k) - ally_b_shred
                    else:
                        total_b_shred = billy_b_12
                        total_b_shred_5 = billy_b_5
                        team_b_shred = billy_tb
                    has_team_shred = team_b_shred != 0.0 or team_s_shred != 0.0

                    if bash_t3:
                        tot_l_12 = manual_light_12s
                        tot_h_12 = manual_heavy_12s + eff_bash_12s
                        tot_l_5 = 0.6
                        tot_h_5 = eff_bash_5s
                    else:
                        tot_l_12 = manual_light_12s + eff_bash_12s
                        tot_h_12 = manual_heavy_12s
                        tot_l_5 = 0.6 + eff_bash_5s
                        tot_h_5 = 0.0
                    if blasted_unlocked:
                        n_l_12 = tot_l_12
                        n_h_12 = tot_h_12
                        n_l_5 = tot_l_5
                        n_h_5 = tot_h_5
                        _nbl = 0.0
                    else:
                        n_l_12 = n_h_12 = n_l_5 = n_h_5 = 0.0
                        _nbl = 1.0
                    if has_cf_ammo and _nbl > 0.0:
                        cf_l_12 = _nbl * tot_l_12
                        cf_h_12 = _nbl * tot_h_12
                        cf_l_5 = _nbl * tot_l_5
                        cf_h_5 = _nbl * tot_h_5
                    else:
                        cf_l_12 = cf_h_12 = cf_l_5 = cf_h_5 = 0.0
                    n_tot_12 = n_l_12 + n_h_12 + cf_l_12 + cf_h_12
                    n_tot_5 = n_l_5 + n_h_5 + cf_l_5 + cf_h_5

                    _p3e_fr_12 = 0.0
                    _p3e_fr_5 = 0.0
                    _eff_rel_enc = eff_reload_t
                    _casts_12_tot = bashdowns_12s + ram_casts_12s + (1.0 if blasted_unlocked else 0.0) + eff_ult_cast_prob * ult_phase_w + 0.5 * stats["num_combat_actives"]
                    _casts_5_tot = bashdowns_5s + (1.0 if ram_unlocked else 0.0) + (1.0 if blasted_unlocked else 0.0) + 0.5 * eff_ult_cast_prob * ult_phase_w
                    if burst_fire_fr > 0.0:
                        _bf_cd_e = burst_fire_cd / item_cdr_boost
                        _bf_t0 = min(2.0, ram_lock_5 + bl_lock + BURST_FIRE_FIRST_HIT_PAD_S)
                        _bf_a1 = min(burst_fire_dur, max(0.0, 12.0 - _bf_t0))
                        _bf_a2 = min(burst_fire_dur, max(0.0, 12.0 - _bf_t0 - _bf_cd_e - BURST_FIRE_RETRIGGER_DELAY_S))
                        _bf_ov12 = shoot_window_12s / 12.0
                        _bf_ov5 = shoot_window_5s / 5.0
                        _p3e_fr_12 += ((_bf_a1 + _bf_a2) / 12.0) * _bf_ov12 * burst_fire_fr
                        _p3e_fr_5 += (min(burst_fire_dur, max(0.0, 5.0 - _bf_t0)) / 5.0) * _bf_ov5 * burst_fire_fr
                    if ss_fr_ps > 0.0:
                        _ss_st12 = (SPELLSLINGER_RAMP_FRAC * _casts_12_tot) if _casts_12_tot <= ss_max_st else ss_max_st * (1.0 - (1.0 - SPELLSLINGER_RAMP_FRAC) * ss_max_st / _casts_12_tot)
                        _ss_st5 = (0.30 * _casts_5_tot) if _casts_5_tot <= ss_max_st else ss_max_st * (1.0 - 0.70 * ss_max_st / _casts_5_tot)
                        _p3e_fr_12 += _ss_st12 * ss_fr_ps
                        _p3e_fr_5 += _ss_st5 * ss_fr_ps
                        _ss_rm = 1.0 - _ss_st12 * ss_rel_ps
                        _eff_rel_enc = eff_reload_t * (0.50 if _ss_rm < 0.50 else _ss_rm)
                    if ov_buildup > 0.0:
                        _ov_shots = 100.0 / max(1.0, ov_buildup * self.base_bullet_dmg)
                        _ov_delay = ram_lock_5 + bl_lock + (self_bash_anim_lock if bash_unlocked else 0.0)
                        _ov_t = _ov_delay + _ov_shots / max(1.0, base_rps_12 * OVERFLOW_HERO_HIT_RATE * (shoot_window_12s / 12.0))
                        ov_up_12 = max(0.0, min(ov_dur, 12.0 - _ov_t)) / 12.0
                        ov_up_5 = max(0.0, 5.0 - _ov_t) / 5.0
                        _p3e_fr_12 += ov_up_12 * ov_fr
                        _p3e_fr_5 += ov_up_5 * ov_fr
                    else:
                        ov_up_12 = 0.0
                    if _p3e_fr_12 != 0.0:
                        _fr12m_e = 1.0 + base_fr_12 + _p3e_fr_12
                        _base_rps_12_e = self_base_rps * (0.5 if _fr12m_e < 0.5 else _fr12m_e)
                    else:
                        _base_rps_12_e = base_rps_12

                    t_b12 = shoot_window_12s
                    c_free_b12 = extra_free_12
                    _inv_nt12 = 1.0 / (n_tot_12 + 0.5) if n_tot_12 > 0.0 else 0.0
                    _denom_b12 = clip + _base_rps_12_e * _eff_rel_enc
                    _sw12_clip = shoot_window_12s * clip
                    _bs_sw12 = _base_rps_12_e * shoot_window_12s
                    for _ in (0, 1):
                        if n_tot_12 > 0.0:
                            gap_b = _base_rps_12_e * t_b12 * _inv_nt12
                            c_free_b12 = (
                                extra_free_12
                                + n_l_12 * (ref_l_cap if ref_l_cap < gap_b else gap_b)
                                + n_h_12 * (ref_h_cap if ref_h_cap < gap_b else gap_b)
                                + cf_l_12 * (cf_ref_l_cap if cf_ref_l_cap < gap_b else gap_b)
                                + cf_h_12 * (cf_ref_h_cap if cf_ref_h_cap < gap_b else gap_b)
                            )
                        t_b12 = shoot_window_12s if _bs_sw12 <= c_free_b12 else (_sw12_clip + c_free_b12 * _eff_rel_enc) / _denom_b12

                    if active_reload_fr > 0.0:
                        _mr = (_base_rps_12_e * t_b12 - c_free_b12) * inv_clip
                        _ar = 0.04 + 0.38 * (_mr if _mr > 0.0 else 0.0)
                        ar_uptime = 1.0 if _ar > 1.0 else _ar
                        _f12 = 1.0 + base_fr_12 + _p3e_fr_12 + ar_uptime * active_reload_fr
                        rps_12 = self_base_rps * (0.5 if _f12 < 0.5 else _f12)
                        _f5 = 1.0 + base_fr_5 + _p3e_fr_5 + 0.5 * ar_uptime * active_reload_fr
                        rps_5 = self_base_rps * (0.5 if _f5 < 0.5 else _f5)
                        t_f12 = shoot_window_12s
                        c_free_12 = extra_free_12
                        _denom_f12 = clip + rps_12 * _eff_rel_enc
                        _r12_sw12 = rps_12 * shoot_window_12s
                        for _ in (0, 1):
                            if n_tot_12 > 0.0:
                                gap_12 = rps_12 * t_f12 * _inv_nt12
                                c_free_12 = (
                                    extra_free_12
                                    + n_l_12 * (ref_l_cap if ref_l_cap < gap_12 else gap_12)
                                    + n_h_12 * (ref_h_cap if ref_h_cap < gap_12 else gap_12)
                                    + cf_l_12 * (cf_ref_l_cap if cf_ref_l_cap < gap_12 else gap_12)
                                    + cf_h_12 * (cf_ref_h_cap if cf_ref_h_cap < gap_12 else gap_12)
                                )
                            t_f12 = shoot_window_12s if _r12_sw12 <= c_free_12 else (_sw12_clip + c_free_12 * _eff_rel_enc) / _denom_f12
                        _ar_ls = ar_uptime * active_reload_ls
                        eff_bullet_ls = 1.0 - base_bullet_ls_k * (1.0 if _ar_ls <= 0.0 else (0.10 if _ar_ls >= 0.90 else 1.0 - _ar_ls))
                    else:
                        ar_uptime = 0.0
                        rps_12 = _base_rps_12_e
                        _f5 = 1.0 + base_fr_5 + _p3e_fr_5
                        rps_5 = self_base_rps * (0.5 if _f5 < 0.5 else _f5)
                        t_f12 = t_b12
                        eff_bullet_ls = base_bullet_ls
                    firing_12s = 0.0 if t_f12 <= 0.0 else t_f12

                    t_f5 = shoot_window_5s
                    c_free_5 = clip
                    _inv_nt5 = 1.0 / (n_tot_5 + 0.75) if n_tot_5 > 0.0 else 0.0
                    _denom_f5 = clip + rps_5 * _eff_rel_enc
                    _sw5_clip = shoot_window_5s * clip
                    _r5_sw5 = rps_5 * shoot_window_5s
                    for _ in (0, 1):
                        if n_tot_5 > 0.0:
                            gap_5 = rps_5 * t_f5 * _inv_nt5
                            c_free_5 = (
                                clip
                                + n_l_5 * (ref_l_cap if ref_l_cap < gap_5 else gap_5)
                                + n_h_5 * (ref_h_cap if ref_h_cap < gap_5 else gap_5)
                                + cf_l_5 * (cf_ref_l_cap if cf_ref_l_cap < gap_5 else gap_5)
                                + cf_h_5 * (cf_ref_h_cap if cf_ref_h_cap < gap_5 else gap_5)
                            )
                        t_f5 = shoot_window_5s if _r5_sw5 <= c_free_5 else (_sw5_clip + c_free_5 * _eff_rel_enc) / _denom_f5
                    firing_5s = 0.0 if t_f5 <= 0.0 else t_f5

                    # P3E S1/S6 WD additions (Intensifying Magazine, Long Range/Sharpshooter, Split Shot, Shadow Weave)
                    _p3e_wd_12 = BILLY_LONG_RANGE_UPTIME * long_range_wd + sw_up_12 * amb_wd
                    _p3e_wd_5 = BILLY_LONG_RANGE_UPTIME * long_range_wd + sw_up_5 * amb_wd
                    if intensifying_wd_max > 0.0:
                        _n_seg12 = 1.0 + INTENSIFYING_INTERRUPT_WEIGHT * (bashdowns_12s + ram_casts_12s + manual_light_12s + manual_heavy_12s)
                        _t_seg12 = firing_12s / _n_seg12
                        _i_f12 = (0.5 * _t_seg12 / intensifying_ramp_s) if _t_seg12 <= intensifying_ramp_s else (1.0 - 0.5 * intensifying_ramp_s / _t_seg12)
                        _p3e_wd_12 += _i_f12 * intensifying_wd_max
                        _n_seg5 = 1.0 + INTENSIFYING_INTERRUPT_WEIGHT * (bashdowns_5s + (1.0 if ram_unlocked else 0.0))
                        _t_seg5 = firing_5s / _n_seg5
                        _i_f5 = (0.5 * _t_seg5 / intensifying_ramp_s) if _t_seg5 <= intensifying_ramp_s else (1.0 - 0.5 * intensifying_ramp_s / _t_seg5)
                        _p3e_wd_5 += _i_f5 * intensifying_wd_max
                    if sshot_cd > 0.0 and not is_duel:
                        _ss_av = min(1.0, SPLIT_SHOT_FIGHT_CADENCE_S / max(10.0, sshot_cd / item_cdr_boost))
                        _ss_st_avg = min(sshot_max_st, SPLIT_SHOT_AVG_STACKS_MULTI * (eff_cleave_dps_mult - 1.0) / 0.35)
                        _p3e_wd_12 += _ss_av * _ss_st_avg * sshot_wd_ps
                        _p3e_wd_5 += 0.50 * _ss_av * _ss_st_avg * sshot_wd_ps
                        _ss_cleave = _ss_av * (sshot_dur / 12.0) * (eff_cleave_dps_mult - 1.0) * SPLIT_SHOT_CLEAVE_EFF
                    else:
                        _ss_cleave = 0.0

                    wd_12s_no_berk = wd_12s_base + ram_wd_add + _p3e_wd_12
                    _wd_5s_eff = wd_5s_base + _p3e_wd_5
                    _ric_mult = 1.0
                    if ric_pct > 0.0 and not is_duel:
                        _ric_t = min(ric_targets, (eff_cleave_dps_mult - 1.0) * RICOCHET_CLEAVE_SCALE)
                        _ric_mult = 1.0 + _ric_t * ric_pct * RICOCHET_SECONDARY_VALUE
                    _gun_cleave_mult = _ric_mult + _ss_cleave
                    _eff_gun_hr = GUN_HIT_RATE
                    gun_pre_12 = rps_12 * firing_12s * bullet_base * gun_amp_mult * acc_crit * _gun_cleave_mult
                    gun_pre_5 = rps_5 * firing_5s * bullet_base * gun_amp_mult * acc_crit * _gun_cleave_mult

                    # P3E S1 + P3H discrete weapon procs (Headshot Booster, Headhunter, Weakening/Crippling HS)
                    p3e_wproc_12 = 0.0
                    p3e_wproc_5 = 0.0
                    p3e_hh_heal_12 = 0.0
                    p3e_hh_heal_35 = 0.0
                    _w1_hs_up12 = 0.0
                    _w1_hs_up5 = 0.0
                    if hs_booster_dmg > 0.0 or hh_base_dmg > 0.0 or weak_hs_b > 0.0 or cripp_hs_b > 0.0:
                        _hs_rps12 = rps_12 * _eff_gun_hr * BILLY_SPREAD_HS_PROB
                        _hs_rps5 = rps_5 * _eff_gun_hr * BILLY_SPREAD_HS_PROB
                        _duty12 = firing_12s / 12.0
                        _t_hs_w = (1.0 / max(0.15, _hs_rps12)) / (0.20 if _duty12 < 0.20 else _duty12)
                        _p_first_12 = (1.0 - _exp(-_hs_rps12 * firing_12s)) * HS_PROC_RELIABILITY
                        _p_first_5 = (1.0 - _exp(-_hs_rps5 * firing_5s)) * HS_PROC_RELIABILITY
                        if weak_hs_b > 0.0 or cripp_hs_b > 0.0:
                            _w1_hs_up12 = _p_first_12 * max(0.0, 12.0 - min(10.0, _t_hs_w)) / 12.0
                            _w1_hs_up5 = _p_first_5 * 0.55
                        if hs_booster_dmg > 0.0:
                            _hb_cd_e = hs_booster_cd / item_cdr_boost
                            _hb_p12 = _p_first_12 + (max(0.0, 12.0 - _t_hs_w) / (_hb_cd_e + _t_hs_w)) * _p_first_12
                            p3e_wproc_12 += _hb_p12 * hs_booster_dmg
                            p3e_wproc_5 += _p_first_5 * hs_booster_dmg
                        if hh_base_dmg > 0.0:
                            _hh_cd_e = hh_cd / item_cdr_boost
                            _hh_p12 = _p_first_12 + (max(0.0, 12.0 - _t_hs_w) / (_hh_cd_e + _t_hs_w)) * _p_first_12
                            _hh_d = hh_base_dmg + hh_boon_dmg * boons
                            p3e_wproc_12 += _hh_p12 * _hh_d
                            p3e_wproc_5 += _p_first_5 * _hh_d
                            _hh_hf = hh_heal_pct + hh_heal_boon * boons
                            p3e_hh_heal_12 = _hh_p12 * _hh_hf * max_hp
                            p3e_hh_heal_35 = 0.55 * _p_first_5 * _hh_hf * max_hp
                    if ex_shot_pct > 0.0:
                        _ex_cd_e = ex_shot_cd / item_cdr_boost
                        _ex_p12 = 1.0 + max(0.0, 12.0 - _ex_cd_e - MYSTIC_SHOT_FIRST_DELAY_S) / (_ex_cd_e + MYSTIC_SHOT_RETRIGGER_PAD_S)
                        _ex_unit = bullet_base * (1.0 + ex_shot_pct + ex_shot_boon * boons) * acc_crit
                        p3e_wproc_12 += _ex_p12 * _ex_unit * (1.0 + wd_12s_no_berk)
                        p3e_wproc_5 += 0.90 * _ex_unit * (1.0 + _wd_5s_eff)

                    # P3E S1/S2 spirit procs (Mystic Shot, Tesla/Capacitor chain lightning, Spiritual Overflow SP, Lightning Scroll, Mystic Reverb)
                    _sp_eff_enc = spirit_power + ov_up_12 * ov_sp
                    if has_merc:
                        _mb = rps_12 * firing_12s
                        merc_spirit_raw = (merc_clip_cap if _mb > merc_clip_cap else _mb) * 0.68 * bullet_base * merc_pct
                        proc_spirit_all_raw = proc_spirit_sum_raw + merc_spirit_raw
                    else:
                        proc_spirit_all_raw = proc_spirit_sum_raw
                    _p3e_sproc_12 = 0.0
                    _p3e_sproc_5 = 0.0
                    if mshot_flat > 0.0:
                        _ms_cd_e = mshot_cd / item_cdr_boost
                        _ms_p12 = 1.0 + max(0.0, 12.0 - _ms_cd_e - MYSTIC_SHOT_FIRST_DELAY_S) / (_ms_cd_e + MYSTIC_SHOT_RETRIGGER_PAD_S)
                        _ms_u = mshot_flat + mshot_sp * _sp_eff_enc
                        _p3e_sproc_12 += _ms_p12 * _ms_u
                        _p3e_sproc_5 += 0.85 * _ms_u
                    if clt_chance > 0.0:
                        _lam12 = rps_12 * GUN_HIT_RATE * clt_chance
                        _pr12 = (_lam12 / (1.0 + _lam12 * clt_icd)) * firing_12s
                        _lam5 = rps_5 * GUN_HIT_RATE * clt_chance
                        _pr5 = (_lam5 / (1.0 + _lam5 * clt_icd)) * firing_5s
                        _j_eff = 1.0 + (0.0 if is_duel else min(clt_jumps - 1.0, (eff_cleave_dps_mult - 1.0) * CHAIN_LT_JUMP_SCALE))
                        _clt_u = (clt_dmg + clt_sp * _sp_eff_enc) * _j_eff
                        _p3e_sproc_12 += _pr12 * _clt_u
                        _p3e_sproc_5 += _pr5 * _clt_u
                    _w1_ah_add_k = 1.0
                    if tox_buildup > 0.0:
                        _tx_shots = 100.0 / max(1.0, tox_buildup * self.base_bullet_dmg)
                        _tx_delay = ram_lock_5 + bl_lock + (self_bash_anim_lock if bash_unlocked else 0.0)
                        _tx_t = _tx_delay + _tx_shots / max(1.0, rps_12 * _eff_gun_hr * max(0.20, firing_12s / 12.0))
                        _tx_s12 = max(0.0, min(12.0 - _tx_t, tox_dot_dur * TOXIC_BLEED_REAPPLY_MULT))
                        _tx_s5 = max(0.0, min(5.0 - _tx_t, tox_dot_dur))
                        _tx_rate = (tox_dot_pct + tox_dot_sp * _sp_eff_enc) * cp_enemy_hp
                        _p3e_sproc_12 += _tx_s12 * _tx_rate
                        _p3e_sproc_5 += _tx_s5 * _tx_rate
                        _tx_ahu = (_tx_s12 / 12.0) * tox_ah
                        if _tx_ahu > 0.0:
                            _w1_ah_add_k *= 0.10 if _tx_ahu >= 0.90 else (1.0 - _tx_ahu)
                    if inh_ah > 0.0 and _inh_u12 > 0.0:
                        _ia = _inh_u12 * inh_ah
                        _w1_ah_add_k *= 0.10 if _ia >= 0.90 else (1.0 - _ia)
                    if cripp_hs_ah > 0.0 and _w1_hs_up12 > 0.0:
                        _ca = _w1_hs_up12 * cripp_hs_ah
                        _w1_ah_add_k *= 0.10 if _ca >= 0.90 else (1.0 - _ca)
                    if _w1_ah_add_k < 1.0:
                        _a_base = ally_ah_base_0 * phase_ov * (0.65 if hps_override is not None else 1.0)
                        _a_k0 = 1.0 if _a_base <= 0.0 else (0.10 if _a_base >= 0.90 else 1.0 - _a_base)
                        _prev_tot = 1.0 - _a_k0 * eff_ah_primary_k
                        _new_tot = 1.0 - _a_k0 * eff_ah_primary_k * _w1_ah_add_k
                        _w1_ah_dps = eff_enemy_hps * (_new_tot - _prev_tot) * 0.55
                    else:
                        _w1_ah_dps = 0.0
                    if lscroll_dmg > 0.0:
                        _ls_u = eff_ult_cast_prob * ult_phase_w * ult_t * (lscroll_dmg + lscroll_sp * _sp_eff_enc) * LSCROLL_DELAY_LAND_RATE
                        _p3e_sproc_12 += _ls_u
                        _p3e_sproc_5 += 0.40 * _ls_u

                    _bash_sp_unit_e = self_bash_dmg_base + self_bash_dmg_sp * bash_sp
                    _bash_s12 = eff_bash_wave_12s * (_bash_sp_unit_e * _b_wave_cleave_dps)
                    _bash_s5 = eff_bash_wave_5s * (_bash_sp_unit_e * _b_wave_cleave_dps)
                    _ram_s12 = ram_casts_12s * ram_hit_rate * ram_dmg_raw
                    _ram_s5 = ram_hit_rate * ram_dmg_raw
                    _ult_yank_u = (self_ult_dmg_base + self_ult_dmg_sp * spirit_power) * cg_yank_prob
                    _ult_teth_u = self_ult_dur_eff * (0.5 + 0.5 * cg_yank_prob) * (self_ult_dps_base + self_ult_dps_sp * spirit_power)
                    _ult_full_eff = (_ult_yank_u + _ult_teth_u) * eff_ult_dps_mult
                    _ult_s12 = (eff_ult_cast_prob * ult_phase_w * (0.85 + (0.55 * ref_avail if ref_cd > 0.0 else 0.0))) * _ult_full_eff
                    reverb_imbued_raw_12 = 0.0
                    if reverb_pct > 0.0:
                        _imb_s = _ult_s12 if (_ult_s12 >= _bash_s12 and _ult_s12 >= _ram_s12) else (_bash_s12 if _bash_s12 >= _ram_s12 else _ram_s12)
                        reverb_imbued_raw_12 = _imb_s
                        _rev_echo = _imb_s * reverb_pct * REVERB_DELAY_LAND_RATE * eff_cleave_dps_mult
                        _p3e_sproc_12 += _rev_echo
                        _p3e_sproc_5 += 0.35 * _rev_echo

                    _bash_melee_c = bash_lvl_base * _b_slam_cleave_dps
                    melee_b_12_base = eff_bash_12s * _bash_melee_c + manual_light_12s * light_lvl_base + manual_heavy_12s * heavy_cleave_base
                    melee_b_5_base = eff_bash_5s * _bash_melee_c + 0.6 * light_lvl_base
                    melee_s_12_raw = _bash_s12 + _ram_s12 + _ult_s12 + proc_spirit_all_raw + _p3e_sproc_12
                    melee_s_5_raw = _bash_s5 + _ram_s5 + 0.4 * proc_spirit_all_raw + _p3e_sproc_5
                    st_spirit_5_raw = eff_bash_wave_5s * _bash_sp_unit_e + (((self_ram_dmg_base + self_ram_dmg_sp * ram_sp) * ram_hit_rate) if ram_unlocked else 0.0) + 0.4 * proc_spirit_all_raw + _p3e_sproc_5

                    # P3E S3 Disarm & Silence mitigation multipliers (encounter-resolved)
                    _b_disarm_k_s = _b_disarm_k_f = 1.0
                    if disarm_raw > 0.0:
                        _dm_s = min(1.0, disarm_raw * ctrl_debuff_stick * primary_threat_share * CTRL_TARGET_MATCH_EFF * DISARM_MIT_EFF)
                        _dm_f = min(1.0, _dm_s * DISARM_FOCUS_MULT)
                        _b_disarm_k_s = 1.0 - _dm_s
                        _b_disarm_k_f = 1.0 - _dm_f
                    _s_sil_k_s = _s_sil_k_f = 1.0
                    if silence_aoe_raw > 0.0 or silence_st_raw > 0.0 or sil_buildup > 0.0:
                        _sm_tot = 0.0
                        if silence_st_raw > 0.0:
                            _sm_tot += silence_st_raw * ctrl_debuff_stick * primary_threat_share * CTRL_TARGET_MATCH_EFF * SILENCE_MIT_EFF
                        if silence_aoe_raw > 0.0:
                            _sm_tot += silence_aoe_raw * ctrl_debuff_stick * min(1.0, primary_threat_share * eff_cleave_dps_mult) * CTRL_TARGET_MATCH_EFF * SILENCE_MIT_EFF
                        if sil_buildup > 0.0:
                            _sil_shots = 100.0 / max(1.0, sil_buildup * self.base_bullet_dmg)
                            _sil_delay = ram_lock_5 + bl_lock + (self_bash_anim_lock if bash_unlocked else 0.0)
                            _sil_t = _sil_delay + _sil_shots / max(1.0, rps_12 * GUN_HIT_RATE * (firing_12s / 12.0))
                            _sil_u12 = max(0.0, min(sil_dur, 12.0 - _sil_t)) / 12.0
                            _sil_td12 = max(0.0, min(6.0, 12.0 - _sil_t)) / 12.0
                            _sm_tot += (_sil_u12 * SILENCE_MIT_EFF + _sil_td12 * sil_td_red) * ctrl_debuff_stick * primary_threat_share * CTRL_TARGET_MATCH_EFF
                        _sm_s = 1.0 if _sm_tot > 1.0 else _sm_tot
                        _sm_f = min(1.0, _sm_s * SILENCE_FOCUS_MULT)
                        _s_sil_k_s = 1.0 - _sm_s
                        _s_sil_k_f = 1.0 - _sm_f

                    # P3E S4 encounter healing & utility (Mystic/Radiant Regen, Healing Nova, Rescue Beam, Headhunter heal)
                    p3e_heal_12_enc = p3e_hh_heal_12
                    p3e_heal_35_enc = p3e_hh_heal_35
                    p3e_util_enc = 0.0
                    if mregen_ph > 0.0:
                        _mr_dps = (mregen_ph + mregen_sp * _sp_eff_enc) * eff_cleave_dps_mult * MYSTIC_REGEN_UPTIME
                        p3e_heal_12_enc += _mr_dps * 12.0
                        p3e_heal_35_enc += _mr_dps * 3.5
                    if rad_heal > 0.0:
                        _rad_cd_e = rad_cd / item_cdr_boost
                        _rad_p12 = min(_casts_12_tot, 12.0 / _rad_cd_e)
                        _rad_p35 = min(1.0, _casts_5_tot * 0.70)
                        _rad_u = rad_heal + rad_boon * boons
                        p3e_heal_12_enc += _rad_p12 * _rad_u
                        p3e_heal_35_enc += _rad_p35 * _rad_u
                    if nova_base > 0.0:
                        _nov_av = min(1.0, NOVA_FIGHT_CADENCE_S / max(15.0, nova_cd / item_cdr_boost))
                        _nov_h = _nov_av * (nova_base + nova_sp * _sp_eff_enc)
                        p3e_heal_12_enc += _nov_h
                        p3e_heal_35_enc += 0.75 * _nov_h
                        if not is_duel:
                            p3e_util_enc += _nov_av * NOVA_ALLY_UTIL * (eff_cleave_dps_mult - 1.0)
                    if rescue_pct > 0.0:
                        _res_h = _res_av * rescue_pct * max_hp
                        p3e_heal_12_enc += _res_h
                        p3e_heal_35_enc += 0.60 * _res_h
                        if not is_duel:
                            p3e_util_enc += _res_av * RESCUE_ALLY_SAVE_UTIL * (eff_cleave_dps_mult - 1.0)
                    if ult_stun_dur > 0.0:
                        p3e_util_enc += eff_ult_cast_prob * ult_phase_w * ult_t * (ult_stun_dur / 0.75) * LSCROLL_STUN_UTIL * ctrl_immunity_stick
                    if ally_save_util > 0.0 and not is_duel:
                        p3e_util_enc += ally_save_util * min(1.0, max(0.0, eff_cleave_dps_mult - 1.0))
                    if ref_cd > 0.0 and cp_budget >= 25600 and not is_duel:
                        p3e_util_enc += ref_avail * REFRESHER_MIDBOSS_UTIL

                    if cg_t1:
                        _cg_f_win = min(1.0, self_ult_dur_eff / ER_FOCUS_WINDOW_S)
                        _cg_s_win = min(1.0, self_ult_dur_eff / 12.0)
                        _cg_t1_f = eff_ult_cast_prob * cg_t1_phase_mult * _cg_f_win
                        _cg_t1_s = eff_ult_cast_prob * cg_t1_phase_mult * _cg_s_win
                        if _cg_t1_f > 0.0:
                            _cg_kf = 0.10 if _cg_t1_f >= 0.90 else (1.0 - _cg_t1_f)
                            b_pos_focus = 1.0 - perm_tb_f_keep * _cg_kf
                            s_pos_focus = 1.0 - perm_ts_f_keep * _cg_kf
                        else:
                            b_pos_focus = 1.0 - perm_tb_f_keep
                            s_pos_focus = 1.0 - perm_ts_f_keep
                        b_pos_focus_k = 1.0 if b_pos_focus <= 0.0 else (0.10 if b_pos_focus >= 0.90 else 1.0 - b_pos_focus)
                        if _cg_t1_s > 0.0:
                            _cg_ks = 0.10 if _cg_t1_s >= 0.90 else (1.0 - _cg_t1_s)
                            _b_pos_s_cur = 1.0 - (1.0 if b_pos_sust <= 0.0 else (0.10 if b_pos_sust >= 0.90 else 1.0 - b_pos_sust)) * _cg_ks
                            _s_pos_s_cur = 1.0 - (1.0 if s_pos_sust <= 0.0 else (0.10 if s_pos_sust >= 0.90 else 1.0 - s_pos_sust)) * _cg_ks
                            _b_pos_sk_cur = 1.0 if _b_pos_s_cur <= 0.0 else (0.10 if _b_pos_s_cur >= 0.90 else 1.0 - _b_pos_s_cur)
                        else:
                            _b_pos_s_cur = b_pos_sust
                            _s_pos_s_cur = s_pos_sust
                            _b_pos_sk_cur = b_pos_sust_k
                    else:
                        _b_pos_s_cur = b_pos_sust
                        _s_pos_s_cur = s_pos_sust
                        _b_pos_sk_cur = b_pos_sust_k

                    if has_er:
                        _er_delay = (
                            ram_lock_5
                            + bl_lock
                            + (eff_bash_anim_lock if bash_unlocked else 0.0)
                            + eff_ult_cast_prob * ult_phase_w * self_ult_anim_lock
                        )
                        _t_post_f = ER_FOCUS_WINDOW_S - _er_delay
                        if _t_post_f > 0.0:
                            _tf_er = _t_post_f * shoot_mult_5
                            if _tf_er > firing_5s:
                                _tf_er = firing_5s
                            shots_f = rps_5 * _tf_er * ER_HERO_HIT_RATE_FOCUS
                            _er_f_act = er_ps * (0.5 * shots_f if shots_f <= er_n_cap else er_n_cap * (1.0 - 0.5 * er_n_cap / shots_f))
                            er_focus = _er_f_act * (_t_post_f / ER_FOCUS_WINDOW_S)
                        else:
                            er_focus = 0.0
                        _t_post_s = ER_SUST_WINDOW_S - _er_delay
                        if _t_post_s > 0.0:
                            _ts_er = firing_12s if firing_12s < _t_post_s else _t_post_s
                            shots_s = rps_12 * _ts_er * ER_HERO_HIT_RATE_SUST
                            _er_s_act = er_ps * (0.5 * shots_s if shots_s <= er_n_cap else er_n_cap * (1.0 - 0.5 * er_n_cap / shots_s))
                            er_sust = _er_s_act * (_t_post_s / ER_SUST_WINDOW_S)
                        else:
                            er_sust = 0.0
                        b_pos_sust_eff = (1.0 - _b_pos_sk_cur * (0.10 if er_sust >= 0.90 else 1.0 - er_sust)) if er_sust > 0.0 else _b_pos_s_cur
                        b_pos_focus_eff = (1.0 - b_pos_focus_k * (0.10 if er_focus >= 0.90 else 1.0 - er_focus)) if er_focus > 0.0 else b_pos_focus
                    else:
                        b_pos_sust_eff = _b_pos_s_cur
                        b_pos_focus_eff = b_pos_focus

                    _bex_s_raw = b_ex_sust * _b_disarm_k_s
                    _bex_s = 0.25 if _bex_s_raw < 0.25 else _bex_s_raw
                    _mb0_s = 1.0 - (b_pos_sust_eff - b_shred_in_sust)
                    _ms0_s = 1.0 - (_s_pos_s_cur - s_shred_in_sust)
                    _s_mb0_bar = 0.14 if _mb0_s < 0.14 else _mb0_s
                    _s_ms0_bar = 0.14 if _ms0_s < 0.14 else _ms0_s
                    _s_mb0 = 0.12 if _mb0_s < 0.12 else _mb0_s
                    _s_ms0 = 0.12 if _ms0_s < 0.12 else _ms0_s
                    if has_b_th:
                        _bpk = 1.0 if b_pos_sust_eff <= 0.0 else (0.10 if b_pos_sust_eff >= 0.90 else 1.0 - b_pos_sust_eff)
                        _mb1 = 1.0 - ((1.0 - _bpk * b_low_keep) - b_shred_in_sust)
                        _s_mb1 = 0.12 if _mb1 < 0.12 else _mb1
                    if has_s_th:
                        _spk = 1.0 if _s_pos_s_cur <= 0.0 else (0.10 if _s_pos_s_cur >= 0.90 else 1.0 - _s_pos_s_cur)
                        _ms1 = 1.0 - ((1.0 - _spk * s_low_keep) - s_shred_in_sust)
                        _s_ms1 = 0.12 if _ms1 < 0.12 else _ms1

                    _bex_f_raw = b_ex_f * _b_disarm_k_f
                    _bex_f = 0.25 if _bex_f_raw < 0.25 else _bex_f_raw
                    _mb0_f = 1.0 - (b_pos_focus_eff - b_shred_in_focus)
                    _ms0_f = 1.0 - (s_pos_focus - s_shred_in_focus)
                    _f_mb0_bar = 0.14 if _mb0_f < 0.14 else _mb0_f
                    _f_ms0_bar = 0.14 if _ms0_f < 0.14 else _ms0_f
                    _f_mb0 = 0.12 if _mb0_f < 0.12 else _mb0_f
                    _f_ms0 = 0.12 if _ms0_f < 0.12 else _ms0_f
                    if has_b_th:
                        _bpk = 1.0 if b_pos_focus_eff <= 0.0 else (0.10 if b_pos_focus_eff >= 0.90 else 1.0 - b_pos_focus_eff)
                        _mb1 = 1.0 - ((1.0 - _bpk * b_low_keep) - b_shred_in_focus)
                        _f_mb1 = 0.12 if _mb1 < 0.12 else _mb1
                    if has_s_th:
                        _spk = 1.0 if s_pos_focus <= 0.0 else (0.10 if s_pos_focus >= 0.90 else 1.0 - s_pos_focus)
                        _ms1 = 1.0 - ((1.0 - _spk * s_low_keep) - s_shred_in_focus)
                        _f_ms1 = 0.12 if _ms1 < 0.12 else _ms1

                    if lifestrike_flat_heal > 0.0:
                        ls_p_burst = 1.0 if eff_bash_5s > 1.0 else eff_bash_5s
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
                        raw_heal_fixed_3_5 = base_raw_heal_3_5s + ls_flat_3_5
                        raw_heal_fixed_12 = base_raw_heal_12s + ls_flat_12
                    else:
                        ls_b5_base = ls_b12_base = 0.0
                        raw_heal_fixed_3_5 = base_raw_heal_3_5s
                        raw_heal_fixed_12 = base_raw_heal_12s

                    if not has_berserker:
                        gun_wd_12 = gun_pre_12 * (1.0 + wd_12s_no_berk) + p3e_wproc_12
                        gun_wd_5 = gun_pre_5 * (1.0 + _wd_5s_eff) + p3e_wproc_5
                        melee_mult_12_c = melee_mult_base + 0.50 * wd_12s_no_berk
                        melee_mult_5_c = melee_mult_base + 0.50 * _wd_5s_eff
                        melee_b_12_m = melee_b_12_base * melee_mult_12_c
                        melee_b_5_m = melee_b_5_base * melee_mult_5_c
                        ls_b12_m = ls_b12_base * melee_mult_12_c
                        ls_b5_m = ls_b5_base * melee_mult_5_c

                    hp_base_f = max_hp_f_val + blasted_hp_3_5s + siphon_hp_focus
                    hp_base_s = max_hp + blasted_hp_12s + siphon_hp_sust
                    _ram_util_enc = RAM_KNOCKUP_UTIL_PER_HIT * ram_casts_12s * ram_hit_rate * ram_cleave_mult * (self.ram_air_debuff_dur / 1.5) + ram_dis_util_val
                    _cg_util_enc = 0.0
                    if cg_unlocked:
                        _cg_util_enc += ult_phase_w * eff_ult_cast_prob * ult_value_mult * (
                            CG_TETHER_LOCK_UTIL * ult_t * (self_ult_dur_eff / self.ult_dur) * (0.5 + 0.5 * cg_yank_prob)
                            + CG_CLUMP_ALLY_AOE_UTIL * eff_ult_pulled * (1.0 + 1.8 * allied_followup_mult)
                        )
                        if cg_t3_f > 0.0 and cp_budget >= 25600 and not is_duel:
                            _cg_util_enc += CG_T3_MIDBOSS_UTIL * cg_t3_f * ult_phase_w * ult_avail
                    if unstop_cd > 0.0 and cp_budget >= 25600 and not is_duel:
                        _cg_util_enc += UNSTOP_MIDBOSS_UTIL * (1.0 - cg_t3_f) * unstop_avail
                    _bash_cc_u = 0.24 * _b_wave_cleave_dps * eff_bash_wave_12s
                    _eu = 1.30 * attach_area_gain + ult_cdr_util + los_hold_util + _bash_cc_u + cc_resist_util + static_util_offset + p3e_util_enc + _ram_util_enc + _cg_util_enc
                    engage_utility = _eu if _eu > 0.0 else 0.0
                    util_n = 1.0 + 0.45 * (engage_utility ** 0.78)
                    util_econ_active = (util_n ** util_w) * econ_active_factor

                # --- Lobby-specific resistance, Berserker/Return Fire, EHP & scoring ---
                _eff_b_sh = total_b_shred
                _eff_b_sh5 = total_b_shred_5
                _eff_tb_sh = team_b_shred
                _eff_s_sh = total_s_shred
                _eff_ts_sh = team_s_shred
                if _w1_hs_up12 > 0.0 and (weak_hs_b > 0.0 or cripp_hs_b > 0.0):
                    _hb12_k = 1.0
                    _hb5_k = 1.0
                    _htb_k = 1.0
                    if weak_hs_b > 0.0:
                        _v12 = _w1_hs_up12 * weak_hs_b
                        _v5 = _w1_hs_up5 * weak_hs_b
                        _vt = _v12 * HS_SHRED_TEAM_FACTOR
                        _hb12_k *= 0.10 if _v12 >= 0.90 else (1.0 - _v12)
                        _hb5_k *= 0.10 if _v5 >= 0.90 else (1.0 - _v5)
                        _htb_k *= 0.10 if _vt >= 0.90 else (1.0 - _vt)
                    if cripp_hs_b > 0.0:
                        _v12 = _w1_hs_up12 * cripp_hs_b
                        _v5 = _w1_hs_up5 * cripp_hs_b
                        _vt = _v12 * HS_SHRED_TEAM_FACTOR
                        _hb12_k *= 0.10 if _v12 >= 0.90 else (1.0 - _v12)
                        _hb5_k *= 0.10 if _v5 >= 0.90 else (1.0 - _v5)
                        _htb_k *= 0.10 if _vt >= 0.90 else (1.0 - _vt)
                    _eff_b_sh = 1.0 - (1.0 - _eff_b_sh) * _hb12_k
                    _eff_b_sh5 = 1.0 - (1.0 - _eff_b_sh5) * _hb5_k
                    _eff_tb_sh = 1.0 - (1.0 - _eff_tb_sh) * _htb_k
                    if cripp_hs_s > 0.0:
                        _vs = _w1_hs_up12 * cripp_hs_s
                        _vts = _vs * HS_SHRED_TEAM_FACTOR
                        _eff_s_sh = 1.0 - (1.0 - _eff_s_sh) * (0.10 if _vs >= 0.90 else (1.0 - _vs))
                        _eff_ts_sh = 1.0 - (1.0 - _eff_ts_sh) * (0.10 if _vts >= 0.90 else (1.0 - _vts))
                b_res_mult = 1.0 - (enemy_b_res - _eff_b_sh)
                b_res_mult_5 = 1.0 - (enemy_b_res - _eff_b_sh5)
                s_res_mult = 1.0 - (enemy_s_res - _eff_s_sh)
                if apierce_chance > 0.0:
                    _ap_gun_12 = ((1.0 - apierce_chance) * b_res_mult + apierce_chance * (1.0 if b_res_mult < 1.0 else b_res_mult)) * (1.0 + apierce_chance * ARMOR_PIERCE_DEFLECT_BONUS)
                    _ap_gun_5 = ((1.0 - apierce_chance) * b_res_mult_5 + apierce_chance * (1.0 if b_res_mult_5 < 1.0 else b_res_mult_5)) * (1.0 + apierce_chance * ARMOR_PIERCE_DEFLECT_BONUS)
                else:
                    _ap_gun_12 = b_res_mult
                    _ap_gun_5 = b_res_mult_5

                if has_berserker:
                    _mm = b_share * mit_b_term + s_share * mit_s_term
                    mit_mult = 0.22 if _mm < 0.22 else _mm
                    hp_dps_in = enc_focus_dps_30 * reg_focus_dps_mult * mit_mult
                    t_sat = berk_sat_num / (1.0 if hp_dps_in < 1.0 else hp_dps_in)
                    avg_5 = (0.5 * hp_dps_in * 5.0 / berk_dmg_ps) if 5.0 <= t_sat else berk_max_st * (1.0 - 0.5 * t_sat / 5.0)
                    avg_12 = (0.5 * hp_dps_in * 12.0 / berk_dmg_ps) if 12.0 <= t_sat else berk_max_st * (1.0 - 0.5 * t_sat / 12.0)
                    wd_12s_tot = wd_12s_no_berk + 0.85 * avg_12 * berk_wp_ps
                    wd_5s_tot = _wd_5s_eff + avg_5 * berk_wp_ps
                    gun_dmg_12s = (gun_pre_12 * (1.0 + wd_12s_tot) + p3e_wproc_12) * _ap_gun_12
                    gun_dmg_5s = (gun_pre_5 * (1.0 + wd_5s_tot) + p3e_wproc_5) * _ap_gun_5
                    melee_mult_12 = melee_mult_base + 0.50 * wd_12s_tot
                    melee_mult_5 = melee_mult_base + 0.50 * wd_5s_tot
                    melee_b_12_dmg = melee_b_12_base * melee_mult_12 * b_res_mult
                    melee_b_5_dmg = melee_b_5_base * melee_mult_5 * b_res_mult_5
                    ls_b12_dmg = ls_b12_base * melee_mult_12 * b_res_mult
                    ls_b5_dmg = ls_b5_base * melee_mult_5 * b_res_mult_5
                else:
                    gun_dmg_12s = gun_wd_12 * _ap_gun_12
                    gun_dmg_5s = gun_wd_5 * _ap_gun_5
                    melee_b_12_dmg = melee_b_12_m * b_res_mult
                    melee_b_5_dmg = melee_b_5_m * b_res_mult_5
                    ls_b12_dmg = ls_b12_m * b_res_mult
                    ls_b5_dmg = ls_b5_m * b_res_mult_5

                if has_rf:
                    _mm = b_share * mit_b_term + s_share * mit_s_term
                    inc_post_12 = enc_focus_dps_30 * reg_focus_dps_mult * (0.22 if _mm < 0.22 else _mm) * 12.0
                    rf_dmg_12s = 0.03 * inc_post_12 * (b_share * rf_b_ref * b_res_mult + s_share * rf_s_ref * s_res_mult)
                else:
                    rf_dmg_12s = 0.0

                _sb_dmg_12 = 0.0
                _sb_dmg_5 = 0.0
                _sb_ah_dps = 0.0
                if sb_thresh > 0.0:
                    _st_s5_post = st_spirit_5_raw * s_res_mult
                    _sb_ratio = _st_s5_post / sb_thresh
                    if _sb_ratio > SPIRIT_BURN_RAMP_START_FRAC:
                        _sb_p = (_sb_ratio - SPIRIT_BURN_RAMP_START_FRAC) / (1.0 - SPIRIT_BURN_RAMP_START_FRAC)
                        if _sb_p > 1.0:
                            _sb_p = 1.0
                        _sb_u = _sb_p * (sb_burst + (sb_dps + sb_sp * _sp_eff_enc) * sb_dur) * s_res_mult
                        _sb_dmg_12 = _sb_u
                        _sb_dmg_5 = 0.35 * _sb_u
                        _sb_ah_dps = eff_enemy_hps * _sb_p * (sb_dur / 12.0) * sb_ah * 0.45
                _reb_dmg_mult = 1.0
                _reb_heal_12 = 0.0
                _reb_ref_12 = 0.0
                _reb_ehp_tax = 1.0
                if reb_dmg_b > 0.0:
                    _pcd_m = PARRY_BASE_CD_S / max(2.0, PARRY_BASE_CD_S - parry_cd_red)
                    _reb_s = min(1.0, REBUTTAL_UNCOND_PARRY_RATE * _pcd_m * (0.65 + 0.70 * b_share))
                    _reb_dmg_mult = 1.0 + _reb_s * (reb_dur / 12.0) * reb_dmg_b
                    _reb_heal_12 = _reb_s * REBUTTAL_PARRY_HEAL_REF_DMG * reb_heal_pct
                    _reb_ref_12 = _reb_s * REBUTTAL_PARRY_HEAL_REF_DMG * b_res_mult
                    _reb_ehp_tax = 1.0 - REBUTTAL_PARRY_BAIT_TAX

                melee_ab_12s = melee_b_12_dmg + melee_s_12_raw * s_res_mult + siphon_dmg_12s + rf_dmg_12s + _sb_dmg_12 + _reb_ref_12
                melee_ab_5s = melee_b_5_dmg + melee_s_5_raw * s_res_mult + siphon_dmg_5s + _sb_dmg_5

                if has_team_shred or _eff_tb_sh != 0.0 or _eff_ts_sh != 0.0:
                    _bd = 1.0 - (enemy_b_res - ally_b_shred)
                    _sd = 1.0 - (enemy_s_res - ally_s_shred)
                    team_shred_dps = (
                        allied_base_dps * b_share * (_eff_tb_sh / (0.55 if _bd < 0.55 else _bd))
                        + allied_base_dps * s_share * (_eff_ts_sh / (0.50 if _sd < 0.50 else _sd))
                        + heroic_team_dps
                    )
                else:
                    team_shred_dps = heroic_team_dps

                aux_dps = virtual_antiheal_dps + team_shred_dps + _sb_ah_dps + _w1_ah_dps
                skirmish_dps = ((gun_dmg_12s + melee_ab_12s) * fl_cd_mult * _reb_dmg_mult) / 12.0 + aux_dps
                burst_5s = (gun_dmg_5s + melee_ab_5s) * fl_cd_mult * _reb_dmg_mult + aux_dps * 5.0

                if cs_cd > 0.0:
                    _cs_succ = _cs_av * CS_UNCOND_PARRY_RATE * (0.55 + 0.90 * s_share)
                    _cs_sk_f = 1.0 - _cs_succ * CS_SPELL_MIT_FOCUS
                    _cs_sk_s = 1.0 - _cs_succ * CS_SPELL_MIT_SUST
                    _cs_reset_saved = _cs_succ * CS_PARRY_RESET_MELEE_OPP * (0.40 + 1.20 * b_share) * CS_PARRY_RESET_DMG_SAVED
                    _cs_heal_l = _cs_succ * cs_heal + _cs_reset_saved
                else:
                    _cs_sk_f = _cs_sk_s = 1.0
                    _cs_heal_l = 0.0

                if sp_theft_eff != 0.0:
                    _esp = primary_threat_share * (sp_theft_eff / enemy_sp_denom)
                    _sp_keep = 1.0 - (0.90 if _esp > 0.90 else _esp)
                    s_ex_sust = _sp_keep * s_ex_sust_pre * _s_sil_k_s * _cs_sk_s
                    s_ex_f = _sp_keep * s_ex_f_pre * _s_sil_k_f * _cs_sk_f
                else:
                    s_ex_sust = s_ex_sust_pre * _s_sil_k_s * _cs_sk_s
                    s_ex_f = s_ex_f_pre * _s_sil_k_f * _cs_sk_f

                _sex_s = 0.25 if s_ex_sust < 0.25 else s_ex_sust
                _rb_s = b_share * _s_mb0_bar * _bex_s + s_share * _s_ms0_bar * _sex_s
                bar_mult_sust = 1.0 / (0.12 if _rb_s < 0.12 else _rb_s)
                _rb0 = b_share * _s_mb0 * _bex_s
                _rs0 = s_share * _s_ms0 * _sex_s
                _r00 = _rb0 + _rs0
                if _r00 < 0.10:
                    _r00 = 0.10
                if th_mode == 0:
                    ehp_mult_sust = 1.0 / _r00
                elif th_mode == 1:
                    _r10 = b_share * _s_mb1 * _bex_s + _rs0
                    ehp_mult_sust = om_b_th / _r00 + b_th / (0.10 if _r10 < 0.10 else _r10)
                elif th_mode == 2:
                    _r01 = _rb0 + s_share * _s_ms1 * _sex_s
                    ehp_mult_sust = om_s_th / _r00 + s_th / (0.10 if _r01 < 0.10 else _r01)
                else:
                    _rb1 = b_share * _s_mb1 * _bex_s
                    _rs1 = s_share * _s_ms1 * _sex_s
                    _r11 = _rb1 + _rs1
                    if _r11 < 0.10:
                        _r11 = 0.10
                    if th_mode == 3:
                        ehp_mult_sust = om_b_th / _r00 + b_th / _r11
                    elif th_mode == 4:
                        _r01 = _rb0 + _rs1
                        ehp_mult_sust = om_s_th / _r00 + s_m_b_th / (0.10 if _r01 < 0.10 else _r01) + b_th / _r11
                    else:
                        _r10 = _rb1 + _rs0
                        ehp_mult_sust = om_b_th / _r00 + b_m_s_th / (0.10 if _r10 < 0.10 else _r10) + s_th / _r11

                _sex_f = 0.25 if s_ex_f < 0.25 else s_ex_f
                _rb_f = b_share * _f_mb0_bar * _bex_f + s_share * _f_ms0_bar * _sex_f
                bar_mult_focus = 1.0 / (0.12 if _rb_f < 0.12 else _rb_f)
                _rb0 = b_share * _f_mb0 * _bex_f
                _rs0 = s_share * _f_ms0 * _sex_f
                _r00 = _rb0 + _rs0
                if _r00 < 0.10:
                    _r00 = 0.10
                if th_mode == 0:
                    ehp_mult_focus = 1.0 / _r00
                elif th_mode == 1:
                    _r10 = b_share * _f_mb1 * _bex_f + _rs0
                    ehp_mult_focus = om_b_th / _r00 + b_th / (0.10 if _r10 < 0.10 else _r10)
                elif th_mode == 2:
                    _r01 = _rb0 + s_share * _f_ms1 * _sex_f
                    ehp_mult_focus = om_s_th / _r00 + s_th / (0.10 if _r01 < 0.10 else _r01)
                else:
                    _rb1 = b_share * _f_mb1 * _bex_f
                    _rs1 = s_share * _f_ms1 * _sex_f
                    _r11 = _rb1 + _rs1
                    if _r11 < 0.10:
                        _r11 = 0.10
                    if th_mode == 3:
                        ehp_mult_focus = om_b_th / _r00 + b_th / _r11
                    elif th_mode == 4:
                        _r01 = _rb0 + _rs1
                        ehp_mult_focus = om_s_th / _r00 + s_m_b_th / (0.10 if _r01 < 0.10 else _r01) + b_th / _r11
                    else:
                        _r10 = _rb1 + _rs0
                        ehp_mult_focus = om_b_th / _r00 + b_m_s_th / (0.10 if _r10 < 0.10 else _r10) + s_th / _r11

                _locket_h12 = 0.0
                _locket_h35 = 0.0
                if locket_hps > 0.0:
                    _lk_enc_c = LOCKET_DUEL_ENEMY_CASTS if is_duel else (LOCKET_SKIRM_ENEMY_CASTS if eff_cleave_dps_mult < 1.38 else LOCKET_TF_ENEMY_CASTS)
                    _lk_st = LOCKET_PREFIGHT_BANK_STACKS + _lk_enc_c * (0.65 + 1.10 * s_share)
                    if _lk_st > locket_max:
                        _lk_st = locket_max
                    _locket_h12 = locket_avail * _lk_st * (locket_hps + locket_bps * boons)
                    _locket_h35 = 0.70 * _locket_h12
                _rev_ls_12 = (reverb_imbued_raw_12 * s_res_mult * reverb_imbue_ls) if reverb_imbue_ls > 0.0 else 0.0
                _eff_sls = spirit_lifesteal
                if ov_up_12 > 0.0 and ov_sls > 0.0:
                    _ov_sl = ov_up_12 * ov_sls
                    _eff_sls = 1.0 - (1.0 if _eff_sls <= 0.0 else (0.10 if _eff_sls >= 0.90 else 1.0 - _eff_sls)) * (0.10 if _ov_sl >= 0.90 else 1.0 - _ov_sl)

                raw_heal_12s = raw_heal_fixed_12 + p3e_heal_12_enc + _locket_h12 + _cs_heal_l + _reb_heal_12 + _rev_ls_12 + ls_b12_dmg + eff_bullet_ls * gun_dmg_12s + _eff_sls * (melee_ab_12s * 0.55)
                raw_heal_3_5s = raw_heal_fixed_3_5 + p3e_heal_35_enc + _locket_h35 + 0.55 * _cs_heal_l + 0.50 * _reb_heal_12 + 0.35 * _rev_ls_12 + ls_b5_dmg + 0.28 * (eff_bullet_ls * gun_dmg_5s + _eff_sls * (melee_ab_5s * 0.50))
                eff_barrier = eff_barrier_base + bar_typed

                hp_pool_f = hp_base_f + (raw_heal_3_5s * heal_mult_3_5 + drain_3_5)
                if hp_pool_f < 400.0:
                    hp_pool_f = 400.0
                hp_pool_s = hp_base_s + (raw_heal_12s * heal_mult_12 + drain_12)
                if hp_pool_s < 400.0:
                    hp_pool_s = 400.0
                ehp_focus = (hp_pool_f * ehp_mult_focus + eff_barrier * bar_mult_focus) * melee_res_bonus * cd_mult * _reb_ehp_tax * ram_dis_ehp_mult
                ehp_sustained = (hp_pool_s * ehp_mult_sust + eff_barrier * bar_mult_sust) * melee_res_bonus * cd_mult_s * _reb_ehp_tax * ram_dis_ehp_mult

                comfort_ehp = enc_min_ehp_base * reg_focus_dps_mult * 2.15
                eff_fehp_for_score = ehp_focus if ehp_focus <= comfort_ehp else comfort_ehp * ((ehp_focus / comfort_ehp) ** 0.62)
                lane_dps_factor = ((40.0 if skirmish_dps < 40.0 else skirmish_dps) / early_dps_floor) ** EARLY_DPS_FLOOR_EXP if (is_early_budget and skirmish_dps < early_dps_floor) else 1.0

                dps_n = skirmish_dps / 250.0
                if dps_n < 0.15:
                    dps_n = 0.15
                ehp_f_n = eff_fehp_for_score / 4500.0
                if ehp_f_n < 0.15:
                    ehp_f_n = 0.15
                ehp_s_n = ehp_sustained / 5500.0
                if ehp_s_n < 0.15:
                    ehp_s_n = 0.15

                sc = (dps_n ** dps_w) * (ehp_f_n ** ehp_f_exp) * (ehp_s_n ** ehp_s_exp) * util_econ_active * lane_dps_factor
                if burst_w > 0.0:
                    burst_n = burst_5s / 1350.0
                    if burst_n < 0.15:
                        burst_n = 0.15
                    sc *= burst_n ** burst_w

                l_sc[reg_idx] += enc_w * sc
                l_fh[reg_idx] += enc_w * ehp_focus

                exp_dps += cell_w * skirmish_dps
                exp_burst += cell_w * burst_5s
                exp_fehp += cell_w * ehp_focus
                exp_sehp += cell_w * ehp_sustained
                exp_util += cell_w * engage_utility
                exp_team_shred += cell_w * team_shred_dps
                exp_b_shred += cell_w * billy_b_12

        if is_default_lobbies:
            s0, s1, s2 = l_sc[0], l_sc[1], l_sc[2]
            exp_score = 0.30 * s0 + 0.45 * s1 + 0.25 * s2
            worst_score = s0 if s0 < s1 else s1
            if s2 < worst_score:
                worst_score = s2
            final_obj = 0.75 * exp_score + 0.25 * worst_score
            fehp_spirit, fehp_bal, fehp_gun = l_fh[0], l_fh[1], l_fh[2]
            score_spirit, score_gun = s0, s2
        else:
            final_obj = l_sc[0]
            fehp_spirit = l_fh[0] if lobby_override == "spirit_heavy" else exp_fehp
            fehp_bal = l_fh[0] if lobby_override == "balanced" else exp_fehp
            fehp_gun = l_fh[0] if lobby_override == "gun_heavy" else exp_fehp
            score_spirit = l_sc[0] if lobby_override == "spirit_heavy" else final_obj
            score_gun = l_sc[0] if lobby_override == "gun_heavy" else final_obj

        return BuildMetrics(
            skirmish_dps=exp_dps,
            burst_5s_dmg=exp_burst,
            effective_hp_focus=exp_fehp,
            effective_hp_sustained=exp_sehp,
            engage_utility_score=exp_util,
            econ_tempo_score=econ_tempo,
            investment_bonus_value=invest_wd + invest_vit_hp + invest_sp / 100.0,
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
                "fehp_spirit": round(fehp_spirit, 0),
                "fehp_bal": round(fehp_bal, 0),
                "fehp_gun": round(fehp_gun, 0),
                "score_spirit": round(score_spirit, 3),
                "score_gun": round(score_gun, 3),
            } if need_details else {},
        )
