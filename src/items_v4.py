from __future__ import annotations

import json
import re

from counter_potency import get_lobby_expected_potency
from dataclasses import dataclass
from pathlib import Path
from typing import Any

TIER_COST = {1: 800, 2: 1600, 3: 3200, 4: 6400}

CD_DIV_GUARD_S = 0.5  # Pure divide-by-zero floor (below all live .vdata cooldowns)

# Phase 3J: Option-value, cooldown-collision & Slowing Hex potency constants
WARP_OPT_OFF_SHARE = 0.45        # Offensive blink share (Rising Ram handles primary entry)
WARP_OPT_FOCUS_BRES = 0.42       # Option-value focus Bullet Resist uptime
WARP_OPT_SUST_BRES = 0.26        # Option-value sustained Bullet Resist uptime
WARP_OPT_DODGE_UTIL = 0.08       # Reactive dodge/reposition utility
ESHIFT_AVG_STASIS_S = 2.2        # Average stasis hold on shared fight clock
ESHIFT_DODGE_STALL = 0.065       # Reactive Counterspell-like ult/burst dodge EHP value
ESHIFT_DODGE_UTIL = 0.14         # Telegraphed ult/burst denial utility
ESHIFT_EXIT_REAL_FRAC = 0.65     # Post-stasis exit buff realization (never overlaps stalled burst)
WARD_SELF_SHARE = 0.72           # Frontline Billy self-cast share (vs 28% ally save w/ 50% CDR)
WARD_ALLY_UTIL = 0.16            # Guardian Ward ally-save utility
DIVINE_ALLY_UTIL = 0.26          # Divine Barrier ally-save + non-stun cleanse utility
DIVINE_NONSTUN_SR = 0.22         # Divine Barrier cleanses all non-stun debuffs
COLOSSUS_DEF_KITE_FOCUS = 0.60   # Colossus focus resist kite factor (aligned with Scourge)
COLOSSUS_DEF_KITE_SUST = 0.55    # Colossus sustained resist kite factor
COLOSSUS_OFF_KITE_FRAC = 0.65    # Colossus melee/slow/dash-red realization on shared CD
FURY_TRANCE_FOCUS_SRES_K = 0.38  # Post-ability-dump cast delays Spirit Resist into sustained window
FURY_TRANCE_SUST_SRES_K = 0.55
LEAP_ROT_SHARE = 0.55            # Share of Majestic Leap casts spent on map rotation/farm
LEAP_ROT_PERIOD_S = 70.0
LEAP_DMG_LOCK_KEEP = 0.85        # 5s hero-damage interrupt lock (opener-only)
CARPET_ROT_SHARE = 0.50          # Share of Magic Carpet casts spent on map rotation
CARPET_ROT_PERIOD_S = 70.0
CARPET_ENGAGE_SHARE = 0.45       # Mutually exclusive engage vs escape on shared CD
CARPET_SUMMON_INT_KEEP = 0.75    # 1.3s interruptible summon channel keep
SWEAVE_ROT_SHARE = 0.35          # Shadow Weave roam-to-pick collision share
SWEAVE_ROT_PERIOD_S = 75.0
FLEETFOOT_CHASE_SHARE = 0.45     # Offensive chase share of Fleetfoot active (vs disengage)
SLOWHEX_MOVE_SIL_UTIL = 0.16     # Movement-ability silence utility at 100% draft potency & avail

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

# --- P3E Centralized Named Behavioral Constants ---
# S0: Innate key weights
INNATE_AIR_CONTROL_WEIGHT = 0.12
INNATE_GRAVITY_SCALE_WEIGHT = 0.10

# S1: Weapon on-hit & spirit-shredder parameters
SPIRIT_SHREDDER_SELF_UPTIME = 0.78
SPIRIT_SHREDDER_TEAM_UPTIME = 0.55
SPIRIT_SHREDDER_LS_UPTIME = 0.78

# S2: Spirit procs, imbues & resets
REVERB_SLOW_UPTIME = 0.35
LIGHTNING_SCROLL_SLOW_UPTIME = 0.45
INFUSER_FIGHT_CADENCE_S = 25.0

# S3: Unified control, disarm, silence, FR-slow & anti-air parameters
CTRL_FIGHT_CADENCE_S = 25.0
CTRL_ST_SHRED_FOCUS_FRAC = 0.45
DISARM_HEX_TEAM_SHRED_FACTOR = 0.55
RUSTED_BARREL_TEAM_SHRED_FACTOR = 0.50
RUSTED_BARREL_FRS_ST_FACTOR = 0.28
SUPPRESSOR_SPIRIT_UPTIME = 0.48
SUPPRESSOR_CLEAVE_FACTOR = 0.42
SILENCE_WAVE_AOE_UTIL = 0.24
VORTEX_WEB_SLOW_UPTIME = 0.32
VORTEX_WEB_CONTROL_UTIL = 0.30
CAPACITOR_ACT_SLOW_UPTIME = 0.22
CAPACITOR_ACT_CONTROL_UTIL = 0.16
PHANTOM_STRIKE_DISARM_DUR_S = 3.0
PHANTOM_STRIKE_ANTI_AIR_POWER = 1.00
KNOCKDOWN_DELAY_RELIABILITY = 0.55
KNOCKDOWN_ANTI_AIR_POWER = 0.65
KNOCKDOWN_CONTROL_UTIL = 0.18

# S4: Healing & sustain
HEALING_RITE_OOC_EFFICIENCY = 0.55
HEALING_RITE_SPRINT_UPTIME = 0.22

# S5: Reactive Barrier (shared Indomitable cadence; zero cleanse/CDR)
REACTIVE_BARRIER_CADENCE_S = 50.0
REACTIVE_BARRIER_UPTIME = 0.30

# S6: Stealth, flight & non-combat econ
SHADOW_WEAVE_AMBUSH_RELIABILITY = 0.38
SHADOW_WEAVE_GAP_CLOSE = 0.55
SHADOW_WEAVE_ECON_TEMPO = 0.12
MAGIC_CARPET_GAP_CLOSE = 0.40
MAGIC_CARPET_ECON_TEMPO = 0.16
MAGIC_CARPET_ESCAPE_STALL = 0.035
GOOSE_EGG_UNHATCHED_HOLD_FRAC = 0.65
GOOSE_EGG_ALIVE_ECON_BONUS = 0.18

# --- P3H Centralized Legacy Behavioral Constants (Auditable First-Principles Names) ---
LEGACY_FIGHT_WINDOW_S = 12.0
DEF_ACTIVE_CADENCE_S = 50.0
DEF_ACTIVE_MIN_CD_S = 20.0

# Legacy Econ & Tempo
CULTIST_BUFF_UPTIME = 0.52             # Below max duty 160/270=0.593 (deaths + camp travel)
TROPHY_AVG_STACKS = 4.5                # Expected mid-game stack level
TROPHY_ECON_BONUS = 0.14               # Passive GPM / assist-tempo credit
LIFESTRIKE_ECON_BONUS = 0.14           # Camp/lane tempo from melee sustain
FORTITUDE_ECON_BONUS = 0.10            # OOC sustain map-tempo credit
MAJESTIC_LEAP_ECON_BONUS = 0.14        # Rotation tempo credit
VEIL_WALKER_ECON_BONUS = 0.14          # Rotation tempo credit

# Legacy Weapon, Shred & Reloads
CLOSE_RANGE_UPTIME = 0.85              # Share of Billy gun shots within 15m close-range band
POINT_BLANK_SLOW_UPTIME = 0.75         # Close-range slow coverage during brawls
STALKER_TEAM_SHRED_FACTOR = 0.60       # Team share on single-target Stalker shred
STALKER_PROCS_PER_12S = 1.7            # Expected Stalker melee/close procs in 12s (6s CD)
STALKER_MS_UPTIME = 0.55               # Stalker bonus MS uptime
BRS_SELF_UPTIME = 0.85                 # Bullet Resist Shredder self uptime (8s dur on spirit hit)
BRS_TEAM_SHRED_UPTIME = 0.45           # Bullet Resist Shredder effective team share
CF_STUN_UTIL_WEIGHT = 0.10             # Crushing Fists 6-stack stun utility weight
CF_STUN_REF_DUR_S = 0.75               # Reference stun duration (0.75s)
HOLLOW_POINT_SELF_SHRED_UPTIME = 0.60  # Hollow Point self shred uptime
HOLLOW_POINT_TEAM_SHRED_UPTIME = 0.40  # Hollow Point team shred uptime
FLEETFOOT_ACTIVE_UPTIME = 0.18         # Fleetfoot active MS/slow-resist duty factor (legacy)
HEROIC_AURA_FR_UPTIME = 0.22           # Heroic Aura active fire-rate sustained uptime
HEROIC_AURA_FR_5S_EXTRA = 0.08         # Heroic Aura extra opener fire-rate uptime
HEROIC_AURA_MS_UPTIME = 0.20           # Heroic Aura active move-speed uptime
SURGE_BUFF_UPTIME = 0.60               # Surge of Power FR/MS uptime (8s / 14s CD)
SURGE_CAST_SPRINT_MS_EQUIV = 0.35      # Surge of Power cast-move speed-retention equivalent
QSR_RELOADS_AVOIDED = 0.85             # Quicksilver Reload auto-reloads avoided in 12s
QSR_FR_UPTIME = 0.65                   # Quicksilver Reload fire-rate uptime
MERC_RELOADS_AVOIDED = 0.85            # Mercurial Magnum auto-reloads avoided in 12s
MERC_FR_UPTIME = 0.55                  # Mercurial Magnum fire-rate uptime
RESTORATIVE_SHOT_5S_PROCS = 0.28       # Restorative Shot hero heal procs in focus window
RESTORATIVE_SHOT_12S_EXTRA_PROCS = 0.32  # Additional Restorative Shot procs in 12s
RESTORATIVE_SHOT_OOC_REGEN = 0.5       # Restorative Shot lane OOC sustain equiv
GLASS_CANNON_AVG_KILL_STACKS = 2.0     # Expected Glass Cannon kill stacks
OPENING_ROUNDS_SUST_UPTIME = 0.48      # Opening Rounds >50% HP sustained uptime
OPENING_ROUNDS_5S_EXTRA = 0.25         # Opening Rounds >50% HP extra 5s opener uptime

# Legacy Spirit Shred, Procs & Debuffs
MV_SELF_SHRED_UPTIME = 0.85            # Mystic Vulnerability self shred uptime
MV_TEAM_SHRED_UPTIME = 0.65            # Mystic Vulnerability team shred uptime
EE_STACK_SHRED_CAP = 0.24              # Escalating Exposure effective stack amp cap
EE_AVG_STACKS = 3.5                    # Escalating Exposure average stacks built in 12s
EE_BASE_SHRED_UPTIME = 0.85            # Escalating Exposure base shred uptime
EE_STACK_UPTIME = 0.70                 # Escalating Exposure personal stack amp uptime
EE_TEAM_SHRED_UPTIME = 0.70            # Escalating Exposure team shred uptime
SPIRIT_SAP_SELF_UPTIME = 0.65          # Spirit Sap self shred/SP-theft uptime
SPIRIT_SAP_TEAM_SHRED_UPTIME = 0.50    # Spirit Sap team shred uptime
SPIRIT_REND_AVG_STACKS = 1.6           # Spirit Rend average stacks in 12s
SPIRIT_REND_BASE_UPTIME = 0.75         # Spirit Rend base shred uptime
SPIRIT_REND_TEAM_SHRED_UPTIME = 0.55   # Spirit Rend team shred uptime
SPIRIT_REND_LS_UPTIME = 0.75           # Spirit Rend spirit lifesteal uptime
SPIRIT_STRIKE_PROCS_12S = 1.2          # Spirit Strike melee procs per 12s (8s CD)
SPIRIT_STRIKE_SELF_SHRED_UPTIME = 0.75 # Spirit Strike self spirit-shred uptime
SPIRIT_STRIKE_TEAM_SHRED_UPTIME = 0.50 # Spirit Strike team spirit-shred uptime
SPIRIT_SNATCH_BUFF_UPTIME = 0.85       # Spirit Snatch buff/shred/SP-theft uptime
SPIRIT_SNATCH_TEAM_SHRED_UPTIME = 0.70 # Spirit Snatch team spirit-shred uptime
SPIRIT_SNATCH_PROCS_12S = 1.7          # Spirit Snatch melee procs per 12s (6s CD)
LIFESTRIKE_SLOW_UPTIME = 0.78          # Lifestrike melee slow uptime
TORMENT_PULSE_MIN_CD_S = 0.5           # Guardrail minimum pulse interval
ARCTIC_BLAST_SLOW_UPTIME = 0.45        # Arctic Blast slow uptime
FOCUS_LENS_DEBUFF_UPTIME = 0.55        # Focus Lens shred/SP-theft uptime
FOCUS_LENS_TEAM_SHRED_FACTOR = 0.60    # Focus Lens team shred share
FOCUS_LENS_BURST_AMP_UPTIME = 0.30     # Focus Lens delayed-pop damage amp uptime
CURSED_RELIC_CADENCE_S = 45.0          # Cursed Relic fight cadence (55s CD)
DECAY_ANTIHEAL_UPTIME = 0.85           # Decay single-target anti-heal uptime
DECAY_EFF_DWELL_S = 4.2                # Decay effective current-HP DoT seconds in 12s
TANKBUSTER_CUR_HP_FRAC = 0.72          # Average target current-HP fraction on Tankbuster proc
MYSTIC_SLOW_UPTIME = 0.70              # Mystic Slow spirit-hit uptime
SLOWING_HEX_UPTIME = 0.35              # Slowing Hex active slow uptime
COLD_FRONT_SLOW_UPTIME = 0.40          # Cold Front active slow uptime
ALCH_FIRE_DWELL_S = 2.5                # Alchemical Fire effective target dwell in 10m pool
ALCH_FIRE_SHRED_CAP = 0.35             # Alchemical Fire self bullet-shred uptime cap
ALCH_FIRE_TEAM_SHRED_CAP = 0.40        # Alchemical Fire team bullet-shred uptime cap
ALCH_FIRE_TEAM_SHRED_MULT = 1.25       # Alchemical Fire AoE team-shred multiplier

# Legacy Defensives, Barriers, Mobility & Stalls
INDOM_BARRIER_UPTIME = 0.50            # Indomitable proc barrier reliability
INDOM_CC_CLEANSE_WEIGHT = 0.24         # Indomitable auto-cleanse status-resist equiv
INDOM_CDR_PROC_WEIGHT = 0.30           # Indomitable CDR-on-proc realization factor
WEAPON_SHIELD_FOCUS_UPTIME = 0.42      # Weapon Shielding focus trigger/coverage
WEAPON_SHIELD_SUST_UPTIME = 0.28       # Weapon Shielding sustained resist coverage
SPIRIT_SHIELD_FOCUS_UPTIME = 0.38      # Spirit Shielding focus trigger/coverage
SPIRIT_SHIELD_SUST_UPTIME = 0.25       # Spirit Shielding sustained resist coverage
GRIT_BARRIER_UPTIME = 0.45             # Grit active barrier uptime (60s CD)
GUARDIAN_WARD_BARRIER_UPTIME = 0.34    # Guardian Ward active barrier reliability
GUARDIAN_WARD_MS_UPTIME = 0.14         # Guardian Ward active MS uptime
DIVINE_BARRIER_UPTIME = 0.58           # Divine Barrier active barrier reliability
DIVINE_BARRIER_MS_UPTIME = 0.25        # Divine Barrier active MS uptime
DIVINE_BARRIER_STATUS_RES = 0.16       # Divine Barrier cleanse status-resist equiv
COLOSSUS_FOCUS_UPTIME = 0.40           # Colossus active focus resist uptime (kite-discounted)
COLOSSUS_SUST_UPTIME = 0.24            # Colossus active sustained resist uptime
COLOSSUS_HITBOX_VULN_SCALE = 0.50      # Hitbox bullet-vulnerability scale per ModelScaleGrowth
COLOSSUS_OFFENSE_UPTIME = 0.45         # Colossus active melee/slow/dash-red uptime
COLOSSUS_CONTROL_UTIL = 0.20           # Colossus AoE disruption utility
UNSTOPPABLE_SR_CAP = 0.55              # Unstoppable status-resist cap
UNSTOPPABLE_CONTROL_UTIL = 0.25        # Unstoppable preemptive CC-immunity utility
UNSTOPPABLE_REF_DUR_S = 5.5            # Unstoppable reference duration (5.5s)
DISPEL_MAGIC_HEAL_UPTIME = 0.55        # Dispel Magic purge heal reliability
DISPEL_MAGIC_MS_UPTIME = 0.16          # Dispel Magic post-purge MS uptime
DISPEL_MAGIC_STATUS_RES = 0.18         # Dispel Magic purge status-resist equiv
FORTITUDE_MS_UPTIME = 0.15             # Fortitude >75% HP combat MS uptime
PHANTOM_STRIKE_GAP_CLOSE = 1.0         # Phantom Strike gap-close score
PHANTOM_STRIKE_SLOW_UPTIME = 0.35      # Phantom Strike 3s slow uptime
MAJESTIC_LEAP_GAP_CLOSE = 0.80         # Majestic Leap gap-close score
MAJESTIC_LEAP_BARRIER_UPTIME = 0.50    # Majestic Leap active barrier reliability
WARP_STONE_FOCUS_UPTIME = 0.65         # Warp Stone 6s Bullet Resist focus uptime
WARP_STONE_SUST_UPTIME = 0.35          # Warp Stone 6s Bullet Resist sustained uptime
WARP_STONE_GAP_CLOSE = 0.65            # Warp Stone 11m blink gap-close score
VEIL_WALKER_MS_UPTIME = 0.25           # Veil Walker veil MS uptime
FURY_TRANCE_FR_UPTIME = 0.25           # Fury Trance active FR uptime
FURY_TRANCE_SRES_FOCUS_UPTIME = 0.32   # Fury Trance active focus Spirit Resist uptime
FURY_TRANCE_SRES_SUST_UPTIME = 0.22    # Fury Trance active sustained Spirit Resist uptime
FURY_TRANCE_MS_UPTIME = 0.25           # Fury Trance active MS uptime
FURY_TRANCE_SELF_SILENCE_PEN = 1.50    # Fury Trance self-silence utility penalty on ability brawler
ESHIFT_STALL_VAL = 0.055               # Ethereal Shift 4s invulnerability stall value
ESHIFT_SRES_FOCUS_UPTIME = 0.28        # Ethereal Shift post-exit focus Spirit Resist uptime
ESHIFT_SRES_SUST_UPTIME = 0.18         # Ethereal Shift post-exit sustained Spirit Resist uptime
ESHIFT_EXIT_BUFF_UPTIME = 0.22         # Ethereal Shift post-exit MS/SP uptime

# Phase 3H: Legacy .vdata parity constants
CURSED_RELIC_CONTROL_UTIL = 0.34       # Interrupt + item-lock + purge utility during Curse
ARCTIC_BLAST_FREEZE_UTIL = 0.36        # Reference 1.0s AoE freeze control utility
VEIL_WALKER_VEIL_PROCS_12S = 0.40      # Expected cosmic-veil passes per skirmish (15s CD)
VEIL_WALKER_OOC_REGEN_SHARE = 0.12     # OOC veil-heal sustain equivalent
METAL_SKIN_KITE_FOCUS = 0.28           # Bullet-immunity effective mitigation in 5s focus (target-switched/spirit)
METAL_SKIN_KITE_SUST = 0.336           # Bullet-immunity effective mitigation in 12s sustained (kited)
METAL_SKIN_GRAV_MOBILITY_W = 6.0       # Mobility penalty weight for Metal Skin +20% gravity
METAL_SKIN_DASH_MOBILITY_W = 9.0       # Mobility penalty weight for Metal Skin -20% ground dash
CHEAT_DEATH_CADENCE_S = 75.0           # Reference late fight cadence vs 105s Cheat Death CD
CHEAT_DEATH_BASE_STALL = 0.11          # Base stall value at 100% avail & 4.5s immunity
CHEAT_DEATH_REF_DUR_S = 4.5            # Reference DeathImmunityDuration (4.5s)
VAMP_BURST_FIGHT_CADENCE_S = 25.0      # Reference fight cadence vs 30s Vampiric Burst CD
VAMP_BURST_OVERFLOW_CLIP_MULT = 0.85   # Uncapped ammo-add reload-avoidance factor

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
    # Added in v10 Phase 3E: 156/156 full shop pool coverage (12 pure-innate + 39 passive/active)
    "Extra Spirit", "Improved Spirit", "Boundless Spirit", "Extra Health", "Extra Regen",
    "Bullet Lifesteal", "Spirit Lifesteal", "Extended Magazine", "High-Velocity Rounds",
    "Rapid Rounds", "Swift Striker", "Titanic Magazine",
    "Headshot Booster", "Headhunter", "Intensifying Magazine", "Burst Fire", "Spellslinger",
    "Spiritual Overflow", "Recharging Rush", "Mystic Shot", "Express Shot", "Tesla Bullets",
    "Capacitor", "Lucky Shot", "Armor Piercer", "Ricochet", "Split Shot", "Long Range",
    "Sharpshooter", "Spirit Shredder",
    "Mystic Reverb", "Spirit Burn", "Lightning Scroll", "Arcane Surge", "Echo Shard", "Infuser",
    "Disarming Hex", "Rusted Barrel", "Suppressor", "Silence Wave", "Vortex Web",
    "Healing Booster", "Mystic Regeneration", "Radiant Regeneration", "Restorative Locket",
    "Healing Nova", "Rescue Beam", "Healing Rite",
    "Shadow Weave", "Magic Carpet", "Golden Goose Egg",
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
        cd_s = max(CD_DIV_GUARD_S, cultist_item.prop("AbilityCooldown"))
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
        # --- P3E Unified Subsystem Stat Channels (S0..S6) ---
        # S0: Additional innate properties
        "spirit_power_pct": 0.0,
        "bullet_speed_pct": 0.0,
        "attack_range_pct": 0.0,
        "slide_scale_pct": 0.0,
        "zoom_pct": 0.0,
        "parry_cd_red": 0.0,
        "footstep_stealth_pct": 0.0,
        # S1: Weapon on-hit, ramp, crit, pierce & cleave
        "hs_booster_dmg": 0.0,
        "hs_booster_cd": 0.0,
        "hh_base_dmg": 0.0,
        "hh_boon_dmg": 0.0,
        "hh_cd": 0.0,
        "hh_heal_pct": 0.0,
        "hh_heal_boon": 0.0,
        "hh_ms": 0.0,
        "hh_ms_dur": 0.0,
        "intensifying_wd_max": 0.0,
        "intensifying_ramp_s": 0.0,
        "burst_fire_fr": 0.0,
        "burst_fire_ms": 0.0,
        "burst_fire_dur": 0.0,
        "burst_fire_cd": 0.0,
        "spellslinger_fr_ps": 0.0,
        "spellslinger_rel_ps": 0.0,
        "spellslinger_max_st": 0.0,
        "overflow_buildup": 0.0,
        "overflow_fr": 0.0,
        "overflow_sp": 0.0,
        "overflow_sls": 0.0,
        "overflow_dur": 0.0,
        "recharging_rush_cd": 0.0,
        "recharging_rush_thresh": 0.0,
        "recharging_rush_win": 0.0,
        "mystic_shot_flat": 0.0,
        "mystic_shot_sp": 0.0,
        "mystic_shot_cd": 0.0,
        "express_shot_pct": 0.0,
        "express_shot_boon": 0.0,
        "express_shot_cd": 0.0,
        "express_shot_ammo": 0.0,
        "chain_lt_dmg": 0.0,
        "chain_lt_sp": 0.0,
        "chain_lt_chance": 0.0,
        "chain_lt_icd": 0.0,
        "chain_lt_jumps": 0.0,
        "lucky_shot_chance": 0.0,
        "lucky_shot_bonus": 0.0,
        "armor_pierce_chance": 0.0,
        "ricochet_pct": 0.0,
        "ricochet_targets": 0.0,
        "split_shot_cd": 0.0,
        "split_shot_dur": 0.0,
        "split_shot_wd_ps": 0.0,
        "split_shot_max_st": 0.0,
        "long_range_wd": 0.0,
        # S2: Spirit procs, imbues & resets
        "reverb_pct": 0.0,
        "reverb_cd": 0.0,
        "reverb_imbue_ls": 0.0,
        "spirit_burn_thresh": 0.0,
        "spirit_burn_burst": 0.0,
        "spirit_burn_dps": 0.0,
        "spirit_burn_sp": 0.0,
        "spirit_burn_dur": 0.0,
        "spirit_burn_ah": 0.0,
        "lscroll_dmg": 0.0,
        "lscroll_sp": 0.0,
        "arcane_surge_sp": 0.0,
        "arcane_surge_range": 0.0,
        "arcane_surge_dur": 0.0,
        "infuser_act_sp": 0.0,
        "infuser_act_sls": 0.0,
        "infuser_act_dur": 0.0,
        "infuser_act_cd": 0.0,
        "echo_shard_cd": 0.0,
        "refresher_cd": 0.0,
        # S3: Disarm, silence, anti-air & control
        "enemy_disarm_sources": [],
        "enemy_silence_aoe_sources": [],
        "enemy_st_frs_sources": [],
        "enemy_cleave_frs_sources": [],
        "silencer_buildup": 0.0,
        "silencer_dur": 0.0,
        "silencer_td_red": 0.0,
        "anti_air_grounding": 0.0,
        "anti_air_delayed_stun": 0.0,
        "ult_stun_dur": 0.0,
        # S4: Healing, regen & sustain
        "mystic_regen_per_hero": 0.0,
        "mystic_regen_sp": 0.0,
        "radiant_cast_heal": 0.0,
        "radiant_cast_boon": 0.0,
        "radiant_cast_cd": 0.0,
        "radiant_ms": 0.0,
        "radiant_ms_dur": 0.0,
        "locket_heal_ps": 0.0,
        "locket_boon_ps": 0.0,
        "locket_max_st": 0.0,
        "locket_cd": 0.0,
        "locket_max_stam": 0.0,
        "nova_heal_base": 0.0,
        "nova_heal_sp": 0.0,
        "nova_cd": 0.0,
        "rescue_heal_pct": 0.0,
        "rescue_cd": 0.0,
        "rescue_channel_s": 0.0,
        # S5: Parries
        "cs_heal": 0.0,
        "cs_ms": 0.0,
        "cs_sp": 0.0,
        "cs_dur": 0.0,
        "cs_cd": 0.0,
        "rebuttal_dmg_bonus": 0.0,
        "rebuttal_dur": 0.0,
        "rebuttal_heal_pct": 0.0,
        # S6: Stealth / ambush
        "ambush_wd": 0.0,
        "ambush_sp": 0.0,
        "ambush_dur": 0.0,
        "ambush_cd": 0.0,
        # Phase 3H legacy parity & synergy channels
        "enemy_silence_st_sources": [],
        "weak_hs_b_shred": 0.0,
        "cripp_hs_b_shred": 0.0,
        "cripp_hs_s_shred": 0.0,
        "cripp_hs_ah": 0.0,
        "slow_bullet_buildup": 0.0,
        "slow_bullet_pct": 0.0,
        "slow_bullet_dash": 0.0,
        "slow_bullet_dur": 0.0,
        "toxic_buildup": 0.0,
        "toxic_dot_pct": 0.0,
        "toxic_dot_sp": 0.0,
        "toxic_dot_dur": 0.0,
        "toxic_ah": 0.0,
        "inhib_buildup": 0.0,
        "inhib_dur": 0.0,
        "inhib_ah": 0.0,
        "kdash_fr": 0.0,
        "kdash_clip": 0.0,
        "kdash_dur": 0.0,
        "heroic_aura_self_bres": 0.0,
        "ballistic_wd_nonhero": 0.0,
        "ballistic_nonhero_cap": 0.0,
        "unstoppable_dur": 0.0,
        "unstoppable_cd": 0.0,
        "suppressor_frs_raw": 0.0,
        # Phase 3J option-value, stasis-clock & Slowing Hex potency channels
        "eshift_stasis_s": 0.0, "eshift_stall": 0.0, "ally_save_util": 0.0,
        "slowing_hex_move_sil": 0.0,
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
        if it.innate("TechPowerPercent") != 0.0:
            stats["spirit_power_pct"] += it.innate("TechPowerPercent") / 100.0
        if it.innate("AbilityLifestealPercentHeroPassive") > 0:
            stats["spirit_lifesteal_sources"].append(it.innate("AbilityLifestealPercentHeroPassive") / 100.0)
        if it.innate("BonusBulletSpeedPercent") > 0:
            stats["bullet_speed_pct"] += it.innate("BonusBulletSpeedPercent") / 100.0
        if it.innate("BonusAttackRangePercent") > 0:
            stats["attack_range_pct"] += it.innate("BonusAttackRangePercent") / 100.0
        if it.innate("SlideScale") > 0:
            stats["slide_scale_pct"] += it.innate("SlideScale") / 100.0
        if it.innate("BonusZoomPercent") > 0:
            stats["zoom_pct"] += it.innate("BonusZoomPercent") / 100.0
        if it.innate("ParryCooldownReduction") > 0:
            stats["parry_cd_red"] += it.innate("ParryCooldownReduction")
        if it.innate("ReduceFootstepSound") != 0.0:
            stats["footstep_stealth_pct"] += abs(it.innate("ReduceFootstepSound")) / 100.0
        if it.innate("AirControlPercent") > 0:
            stats["air_mobility_pct"] += INNATE_AIR_CONTROL_WEIGHT * (it.innate("AirControlPercent") / 100.0)
        if it.innate("GravityScale") < 0:
            stats["air_mobility_pct"] += INNATE_GRAVITY_SCALE_WEIGHT * (abs(it.innate("GravityScale")) / 100.0)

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
            up = CULTIST_BUFF_UPTIME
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
            avg_st = TROPHY_AVG_STACKS
            stats["bonus_sprint_speed"] += avg_st * it.prop("StackingBonusSprintSpeed")
            stats["global_range_pct"] += avg_st * (it.prop("StackingTechRangeMultiplier") / 100.0)
            stats["econ_bonus"] += TROPHY_ECON_BONUS

        elif nm == "Close Quarters":
            stats["weapon_dmg_pct"] += CLOSE_RANGE_UPTIME * (it.prop("CloseRangeBonusWeaponPower") / 100.0)
        elif nm == "Point Blank":
            stats["weapon_dmg_pct"] += CLOSE_RANGE_UPTIME * (it.prop("CloseRangeBonusWeaponPower") / 100.0)
            stats["enemy_slow_sources"].append(POINT_BLANK_SLOW_UPTIME * (abs(it.prop("SlowPercent")) / 100.0))
        elif nm == "Berserker":
            stats["berserker_wp_per_stack"] = it.prop("WeaponPowerPerStack") / 100.0
            stats["berserker_dmg_per_stack"] = it.prop("DamageToStack")
            stats["berserker_max_stacks"] = it.prop("MaxStacks")
        elif nm == "Stalker":
            shred = abs(it.prop("BulletResistReduction")) / 100.0
            stats["bullet_shred_sources"].append(shred)
            stats["team_single_b_shred_sources"].append(shred * STALKER_TEAM_SHRED_FACTOR)
            stats["proc_spirit_flat_12s"] += STALKER_PROCS_PER_12S * it.prop("DPS") * it.prop("DebuffDuration")
            stats["bonus_move_speed"] += STALKER_MS_UPTIME * it.prop("BonusMoveSpeed")
        elif nm == "Bullet Resist Shredder":
            shred = abs(it.prop("BulletArmorReduction")) / 100.0
            stats["common_b_shred_sources"].append(BRS_SELF_UPTIME * shred)
            stats["common_team_b_shred_sources"].append(BRS_TEAM_SHRED_UPTIME * shred)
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
            stats["control_proc_util"] += CF_STUN_UTIL_WEIGHT * (it.prop("StunDuration") / CF_STUN_REF_DUR_S)
        elif nm == "Hollow Point":
            stats["life_thresh_wd"] += it.prop("BaseAttackDamagePercent") / 100.0
            shred = abs(it.prop("BulletArmorReduction")) / 100.0
            stats["bullet_shred_sources"].append(HOLLOW_POINT_SELF_SHRED_UPTIME * shred)
            stats["team_single_b_shred_sources"].append(HOLLOW_POINT_TEAM_SHRED_UPTIME * shred)
        elif nm == "Weakening Headshot":
            stats["weak_hs_b_shred"] = max(stats["weak_hs_b_shred"], abs(it.prop("BulletResistReduction")) / 100.0)
        elif nm == "Crippling Headshot":
            stats["cripp_hs_b_shred"] = max(stats["cripp_hs_b_shred"], abs(it.prop("BulletResistReduction")) / 100.0)
            stats["cripp_hs_s_shred"] = max(stats["cripp_hs_s_shred"], abs(it.prop("MagicResistReduction")) / 100.0)
            ah_raw = abs(it.prop("HealAmpRegenPenaltyPercent") or it.prop("HealAmpReceivePenaltyPercent")) / 100.0
            stats["cripp_hs_ah"] = max(stats["cripp_hs_ah"], ah_raw)
        elif nm == "Escalating Resilience":
            stats["esc_res_per_shot"] = it.prop("BulletResistPerStack") / 100.0
            stats["esc_res_max"] = it.prop("MaxArmorStacks") / 100.0
        elif nm in ("Weighted Shots", "Slowing Bullets"):
            stats["slow_bullet_buildup"] = max(stats["slow_bullet_buildup"], it.prop("BuildUpPerShot"))
            stats["slow_bullet_pct"] = max(stats["slow_bullet_pct"], abs(it.prop("SlowPercent")) / 100.0)
            stats["slow_bullet_dash"] = max(stats["slow_bullet_dash"], abs(it.prop("GroundDashReductionPercent")) / 100.0)
            stats["slow_bullet_dur"] = max(stats["slow_bullet_dur"], it.prop("SlowDuration"))
        elif nm == "Active Reload":
            stats["active_reload_fr"] = it.prop("BonusFireRate") / 100.0
            stats["active_reload_ls"] = it.prop("BulletLifestealPercent") / 100.0
            stats["active_reload_ms"] = it.prop("BonusMoveSpeed")
        elif nm == "Kinetic Dash":
            stats["kdash_fr"] = max(stats["kdash_fr"], it.prop("BonusFireRate") / 100.0)
            stats["kdash_clip"] = max(stats["kdash_clip"], it.prop("BonusClipSize"))
            stats["kdash_dur"] = max(stats["kdash_dur"], it.prop("AbilityDuration"))
        elif nm == "Fleetfoot":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(0.5, it.prop("AbilityDuration"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            up_eff = avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S) * FLEETFOOT_CHASE_SHARE
            stats["bonus_move_speed"] += up_eff * it.prop("ActiveBonusMoveSpeed")
            if it.non_innate("SlowResistancePercent") > 0:
                stats["slow_resist_sources"].append(up_eff * (it.non_innate("SlowResistancePercent") / 100.0))
        elif nm == "Heroic Aura":
            stats["fire_rate_pct"] += HEROIC_AURA_FR_UPTIME * (it.non_innate("BonusFireRate") / 100.0)
            stats["fire_rate_pct_5s_extra"] += HEROIC_AURA_FR_5S_EXTRA * (it.non_innate("BonusFireRate") / 100.0)
            stats["bonus_move_speed"] += HEROIC_AURA_MS_UPTIME * it.prop("ActiveBonusMoveSpeed")
            if it.non_innate("BulletResist") > 0:
                stats["heroic_aura_self_bres"] = max(stats["heroic_aura_self_bres"], it.non_innate("BulletResist") / 100.0)
        elif nm == "Frenzy":
            # LowHealthThreshold=50%: deferred to BillyCombatModel for realistic below-50%-HP opener vs sustained uptime
            stats["low_hp_fr"] += it.prop("FervorFireRate") / 100.0
            stats["low_hp_ms"] += it.prop("FervorMovespeed")
            stats["low_hp_status_res"] = max(stats["low_hp_status_res"], it.prop("FervorStatusResistancePercent") / 100.0)
        elif nm == "Ballistic Enchantment":
            stats["bash_imbue_range_pct"] += abs(it.prop("TechRangeMultiplier")) / 100.0
            stats["ballistic_wd_per_hero"] += it.prop("WeaponPowerPerStack") / 100.0
            stats["ballistic_wd_nonhero"] = max(stats["ballistic_wd_nonhero"], it.prop("WeaponPowerPerStackNonHero") / 100.0)
            stats["ballistic_nonhero_cap"] = max(stats["ballistic_nonhero_cap"], it.prop("NonHeroStackLimit"))
        elif nm == "Surge of Power":
            stats["imbued_ram_sp"] += it.prop("ImbuedTechPower")
            stats["fire_rate_pct"] += SURGE_BUFF_UPTIME * (it.prop("FireRateBonus") / 100.0)
            stats["bonus_move_speed"] += SURGE_BUFF_UPTIME * it.prop("BonusMoveSpeed") + SURGE_CAST_SPRINT_MS_EQUIV
        elif nm == "Quicksilver Reload":
            stats["extra_reloads_avoided"] += QSR_RELOADS_AVOIDED
            stats["fire_rate_pct"] += QSR_FR_UPTIME * (it.non_innate("BonusFireRate") / 100.0)
            stats["proc_spirit_flat_12s"] += it.prop("Damage")
            stats["proc_spirit_sp_coeff_12s"] += it.scale("Damage")
        elif nm == "Mercurial Magnum":
            # Imbued 14s charge-up / 15s CD: +Base Bullet Damage spirit proc lasts "until your next reload" (<=1 clip)
            stats["extra_reloads_avoided"] += MERC_RELOADS_AVOIDED
            stats["fire_rate_pct"] += MERC_FR_UPTIME * (it.non_innate("BonusFireRate") / 100.0)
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
            stats["flat_active_heal"] += RESTORATIVE_SHOT_5S_PROCS * it.prop("HealFromHero")
            stats["flat_heal_12s_extra"] += RESTORATIVE_SHOT_12S_EXTRA_PROCS * it.prop("HealFromHero")
            stats["ooc_regen"] += RESTORATIVE_SHOT_OOC_REGEN
        elif nm == "Glass Cannon":
            stats["fire_rate_pct"] += GLASS_CANNON_AVG_KILL_STACKS * (it.prop("FireRatePerKill") / 100.0)
        elif nm == "Blood Tribute":
            # Active 50 HP/s self-drain toggle: deferred to BillyCombatModel for encounter-bounded safe toggle uptime & drain
            stats["blood_tribute_fr"] += it.prop("BonusFireRate") / 100.0
            stats["blood_tribute_ms"] += it.prop("BonusMoveSpeed")
            stats["blood_tribute_status_res"] = max(stats["blood_tribute_status_res"], it.prop("StatusResistancePercent") / 100.0)
            stats["blood_tribute_drain_dps"] += abs(it.prop("HealthDrainedPerSecond"))

        # --- SPIRIT SHRED ITEMS (including enemy-common items for leak-free Train calibration) ---
        elif nm == "Mystic Vulnerability":
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["common_s_shred_sources"].append(MV_SELF_SHRED_UPTIME * shred)
            stats["common_team_s_shred_sources"].append(MV_TEAM_SHRED_UPTIME * shred)
        elif nm == "Escalating Exposure":
            # -8% base spirit shred (team) + ~4.5 stacks x 4.5% personal amp (~16% total personal shred equiv)
            base_sh = abs(it.prop("TechArmorDamageReduction")) / 100.0
            ee_max = (it.prop("MaxStacks") * (it.prop("MagicIncreasePerStack") / 100.0)) if it.prop("MaxStacks") > 0 else EE_STACK_SHRED_CAP
            stack_sh = min(ee_max, EE_AVG_STACKS * (it.prop("MagicIncreasePerStack") / 100.0))
            stats["spirit_shred_sources"].append(dim_stack([EE_BASE_SHRED_UPTIME * base_sh, EE_STACK_UPTIME * stack_sh]))
            stats["team_spirit_shred_sources"].append(EE_TEAM_SHRED_UPTIME * base_sh)
        elif nm == "Spirit Sap":
            shred = abs(it.prop("MagicResistReduction")) / 100.0
            stats["spirit_shred_sources"].append(SPIRIT_SAP_SELF_UPTIME * shred)
            stats["team_spirit_shred_sources"].append(SPIRIT_SAP_TEAM_SHRED_UPTIME * shred)
            stats["enemy_sp_theft"] += SPIRIT_SAP_SELF_UPTIME * abs(it.prop("TechPowerReduction"))
        elif nm == "Spirit Rend":
            base_sh = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stack_sh = SPIRIT_REND_AVG_STACKS * (abs(it.prop("MagicResistReduction")) / 100.0)
            stats["spirit_shred_sources"].append(dim_stack([SPIRIT_REND_BASE_UPTIME * base_sh, stack_sh]))
            stats["team_spirit_shred_sources"].append(SPIRIT_REND_TEAM_SHRED_UPTIME * base_sh)
            stats["spirit_lifesteal_sources"].append(SPIRIT_REND_LS_UPTIME * (it.prop("AbilityLifestealPercentHero") / 100.0))

        elif nm == "Spirit Strike":
            stats["proc_spirit_flat_12s"] += SPIRIT_STRIKE_PROCS_12S * it.prop("SpiritDamage")
            stats["proc_spirit_sp_coeff_12s"] += SPIRIT_STRIKE_PROCS_12S * it.scale("SpiritDamage")
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["spirit_shred_sources"].append(SPIRIT_STRIKE_SELF_SHRED_UPTIME * shred)
            stats["team_spirit_shred_sources"].append(SPIRIT_STRIKE_TEAM_SHRED_UPTIME * shred)
        elif nm == "Spirit Snatch":
            # Deferred to BillyCombatModel so -30% Light Melee penalty scales ALL stats before Bashdown T3!
            stats["spirit_snatch_sp"] += SPIRIT_SNATCH_BUFF_UPTIME * it.prop("TechPowerGain")
            stats["spirit_snatch_sres"] += SPIRIT_SNATCH_BUFF_UPTIME * (it.prop("TechArmorGain") / 100.0)
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["spirit_snatch_shred"] = max(stats["spirit_snatch_shred"], SPIRIT_SNATCH_BUFF_UPTIME * shred)
            stats["spirit_snatch_team_shred"] = max(stats["spirit_snatch_team_shred"], SPIRIT_SNATCH_TEAM_SHRED_UPTIME * shred)
            stats["spirit_snatch_enemy_sp_theft"] += SPIRIT_SNATCH_BUFF_UPTIME * abs(it.prop("TechPowerReduction"))
            stats["spirit_snatch_proc_flat"] += SPIRIT_SNATCH_PROCS_12S * it.prop("SpiritDamage")
            stats["spirit_snatch_proc_sp"] += SPIRIT_SNATCH_PROCS_12S * it.scale("SpiritDamage")
        elif nm == "Lifestrike":
            stats["lifestrike_flat_heal"] = it.prop("LifestealHeal")
            stats["lifestrike_flat_boon"] = it.scale("LifestealHeal")
            stats["lifestrike_pct_heal"] = it.prop("LifestealHealPercent") / 100.0
            stats["lifestrike_pct_boon"] = it.scale("LifestealHealPercent") / 100.0
            stats["enemy_slow_sources"].append(LIFESTRIKE_SLOW_UPTIME * (abs(it.prop("SlowPercent")) / 100.0))
            stats["econ_bonus"] += LIFESTRIKE_ECON_BONUS
        elif nm == "Melee Lifesteal":
            stats["melee_lifesteal_flat"] = it.prop("LifestrikeHeal")
        elif nm == "Torment Pulse":
            stats["torment_pulse_flat"] = it.prop("DamagePulseAmount")
            stats["torment_pulse_sp"] = it.scale("DamagePulseAmount")
            stats["torment_pulse_cd"] = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
        elif nm == "Mystic Burst":
            stats["proc_spirit_flat_12s"] += it.prop("Damage")
        elif nm == "Arctic Blast":
            stats["aoe_proc_spirit_flat_12s"] += it.prop("Damage")
            stats["aoe_proc_spirit_sp_coeff_12s"] += it.scale("Damage")
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            freeze_d = max(0.5, it.prop("FreezeDuration"))
            stats["enemy_slow_sources"].append(avail * ARCTIC_BLAST_SLOW_UPTIME * (abs(it.prop("SlowPercent")) / 100.0))
            stats["control_proc_util"] += avail * ARCTIC_BLAST_FREEZE_UTIL * freeze_d
        elif nm == "Focus Lens":
            s_sh = FOCUS_LENS_DEBUFF_UPTIME * (abs(it.prop("MagicResistReduction")) / 100.0)
            stats["spirit_shred_sources"].append(s_sh)
            stats["team_spirit_shred_sources"].append(FOCUS_LENS_TEAM_SHRED_FACTOR * s_sh)
            stats["enemy_sp_theft"] += FOCUS_LENS_DEBUFF_UPTIME * abs(it.prop("TechPowerReduction"))
            stats["focus_lens_amp"] += FOCUS_LENS_BURST_AMP_UPTIME * (it.prop("PercentDamage") / 100.0)
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            sil_d = it.prop("SilenceDuration") if it.prop("SilenceDuration") > 0 else 4.0
            stats["enemy_silence_st_sources"].append(avail * min(1.0, sil_d / LEGACY_FIGHT_WINDOW_S))
        elif nm == "Cursed Relic":
            # OutgoingDamagePenaltyPercent (-25%) is a SELF damage penalty during Curse per .vdata tooltip
            dur = it.prop("AbilityDuration")
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CURSED_RELIC_CADENCE_S / cd)
            stats["self_dmg_pen_pct"] += (avail * (dur / LEGACY_FIGHT_WINDOW_S)) * (abs(it.prop("OutgoingDamagePenaltyPercent")) / 100.0)
            c_avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            c_up = c_avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S)
            stats["enemy_disarm_sources"].append(c_up)
            stats["enemy_silence_st_sources"].append(c_up)
            stats["control_proc_util"] += c_avail * CURSED_RELIC_CONTROL_UTIL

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
            stats["ult_cdr_pct"] = max(stats["ult_cdr_pct"], it.prop("UltimateCooldownReduction") / 100.0)
            stats["kevlar_barrier"] = it.prop("CombatBarrier")
            stats["kevlar_sp"] = it.prop("TechPower")
        elif nm == "Siphon Bullets":
            stats["siphon_hp_pct"] = it.prop("HealthStealPctHero") / 100.0
        elif nm == "Vampiric Burst":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(1.0, it.prop("AbilityDuration"))
            avail = min(1.0, VAMP_BURST_FIGHT_CADENCE_S / cd)
            up12 = avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S)
            up5 = avail * min(1.0, dur / 5.0)
            stats["fire_rate_pct"] += up12 * (it.prop("ActiveBonusFireRate") / 100.0)
            stats["fire_rate_pct_5s_extra"] += max(0.0, up5 - up12) * (it.prop("ActiveBonusFireRate") / 100.0)
            stats["bullet_lifesteal_sources"].append(up12 * (it.prop("ActiveBonusLifesteal") / 100.0))
            stats["extra_reloads_avoided"] += avail * VAMP_BURST_OVERFLOW_CLIP_MULT * (it.prop("ActiveReloadPercent") / 100.0)
        elif nm == "Healing Tempo":
            stats["heal_amp_mult"] *= (1.0 + it.prop("HealAmpCastPercent") / 100.0)
            stats["healing_tempo_fr"] = it.non_innate("BonusFireRate") / 100.0
            stats["healing_tempo_ms"] = it.non_innate("BonusMoveSpeed")
        elif nm == "Return Fire":
            stats["return_fire_b_ref"] = it.prop("BulletDamageReflectedPct") / 100.0
            stats["return_fire_s_ref"] = it.prop("SpiritDamageReflectedPct") / 100.0
        elif nm == "Reactive Barrier":
            avail = min(1.0, REACTIVE_BARRIER_CADENCE_S / max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["indom_barrier"] += REACTIVE_BARRIER_UPTIME * avail * it.prop("VexBarrierCombatBarrier")
            stats["indom_barrier_sp"] += REACTIVE_BARRIER_UPTIME * avail * it.scale("VexBarrierCombatBarrier")
        elif nm == "Indomitable":
            # Passive auto-cleanse on hard-CC lock + 325(+2*SP) barrier + 20% CooldownReductionOnProc (55s CD)
            avail = min(1.0, DEF_ACTIVE_CADENCE_S / max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["indom_barrier"] += INDOM_BARRIER_UPTIME * avail * it.prop("VexBarrierCombatBarrier")
            stats["indom_barrier_sp"] += INDOM_BARRIER_UPTIME * avail * it.scale("VexBarrierCombatBarrier")
            stats["indom_cc_cleanse"] += INDOM_CC_CLEANSE_WEIGHT * avail
            stats["indom_cdr_proc"] += INDOM_CDR_PROC_WEIGHT * avail * (it.prop("CooldownReductionOnProc") / 100.0)
        elif nm == "Cheat Death":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(1.0, it.prop("DeathImmunityDuration"))
            avail = min(1.0, CHEAT_DEATH_CADENCE_S / cd)
            stats["cheat_death_stall"] = max(stats["cheat_death_stall"], avail * CHEAT_DEATH_BASE_STALL * (dur / CHEAT_DEATH_REF_DUR_S))
        elif nm == "Weapon Shielding":
            stats["barrier_hp_bullet"] += WEAPON_SHIELD_FOCUS_UPTIME * it.prop("CombatBarrier")
            stats["barrier_hp_bullet_boon"] += WEAPON_SHIELD_FOCUS_UPTIME * it.scale("CombatBarrier")
            b_r = it.prop("BulletResist") / 100.0
            stats["temp_b_res_focus"].append(WEAPON_SHIELD_FOCUS_UPTIME * b_r)
            stats["temp_b_res_sust"].append(WEAPON_SHIELD_SUST_UPTIME * b_r)
        elif nm == "Spirit Shielding":
            stats["barrier_hp_spirit"] += SPIRIT_SHIELD_FOCUS_UPTIME * it.prop("CombatBarrier")
            stats["barrier_hp_spirit_boon"] += SPIRIT_SHIELD_FOCUS_UPTIME * it.scale("CombatBarrier")
            s_r = it.prop("TechResist") / 100.0
            stats["temp_s_res_focus"].append(SPIRIT_SHIELD_FOCUS_UPTIME * s_r)
            stats["temp_s_res_sust"].append(SPIRIT_SHIELD_SUST_UPTIME * s_r)
        elif nm == "Grit":
            stats["barrier_hp_all"] += GRIT_BARRIER_UPTIME * it.prop("CombatBarrier")
        elif nm == "Guardian Ward":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(0.5, it.prop("BuffDuration"))
            av_self = min(1.0, DEF_ACTIVE_CADENCE_S / cd)
            ally_cdr = it.prop("CooldownReductionPctOnOthers") / 100.0
            av_ally = min(1.0, DEF_ACTIVE_CADENCE_S / max(CD_DIV_GUARD_S, cd * (1.0 - ally_cdr)))
            stats["barrier_hp_all"] += WARD_SELF_SHARE * av_self * 0.42 * it.prop("GuardianWardCombatBarrier")
            stats["bonus_move_speed"] += WARD_SELF_SHARE * av_self * min(1.0, dur / LEGACY_FIGHT_WINDOW_S) * 0.40 * it.prop("BonusMoveSpeed")
            stats["ally_save_util"] += (1.0 - WARD_SELF_SHARE) * av_ally * WARD_ALLY_UTIL
        elif nm == "Divine Barrier":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(0.5, it.prop("BuffDuration"))
            avail = min(1.0, DEF_ACTIVE_CADENCE_S / cd)
            ally_cdr = it.prop("CooldownReductionPctOnOthers") / 100.0
            av_ally = min(1.0, DEF_ACTIVE_CADENCE_S / max(CD_DIV_GUARD_S, cd * (1.0 - ally_cdr)))
            stats["barrier_hp_all"] += WARD_SELF_SHARE * avail * 0.65 * it.prop("CombatBarrier")
            stats["bonus_move_speed"] += WARD_SELF_SHARE * avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S) * 0.50 * it.prop("BonusMoveSpeed")
            stats["status_resist_sources"].append(WARD_SELF_SHARE * DIVINE_NONSTUN_SR * avail)
            stats["ally_save_util"] += (1.0 - WARD_SELF_SHARE) * av_ally * DIVINE_ALLY_UTIL
        elif nm == "Colossus":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(0.5, it.prop("AbilityDuration"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            br = it.prop("BuffBulletResist") / 100.0
            sr = it.prop("BuffTechResist") / 100.0
            f_up = avail * min(1.0, dur / 5.0) * COLOSSUS_DEF_KITE_FOCUS
            s_up = avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S) * COLOSSUS_DEF_KITE_SUST
            off_up = avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S) * COLOSSUS_OFF_KITE_FRAC
            stats["temp_b_res_focus"].append(f_up * br)
            stats["temp_s_res_focus"].append(f_up * sr)
            stats["temp_b_res_sust"].append(s_up * br)
            stats["temp_s_res_sust"].append(s_up * sr)
            scale_growth = max(0.0, it.prop("ModelScaleGrowth") - 1.0)
            stats["hitbox_bullet_vuln_focus"] += f_up * (COLOSSUS_HITBOX_VULN_SCALE * scale_growth)
            stats["hitbox_bullet_vuln_sust"] += s_up * (COLOSSUS_HITBOX_VULN_SCALE * scale_growth)
            stats["colossus_active_melee_pct"] = off_up * (it.prop("BonusMeleeDamagePercent") / 100.0)
            stats["enemy_slow_sources"].append(off_up * (abs(it.prop("SlowPercent")) / 100.0))
            stats["enemy_dash_red_sources"].append(off_up * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
            stats["control_proc_util"] += avail * COLOSSUS_CONTROL_UTIL
        elif nm == "Juggernaut":
            stats["juggernaut_frs"] = abs(it.prop("FireRateSlow")) / 100.0
        elif nm == "Plated Armor":
            stats["bullet_deflection_pct"] = max(stats["bullet_deflection_pct"], it.prop("DeflectionPercent") / 100.0)
            stats["proc_deflection_pct"] = max(stats["proc_deflection_pct"], it.prop("BulletProcDeflectionPercent") / 100.0)
        elif nm == "Spellbreaker":
            stats["spellbreaker_proc_red"] = it.prop("SpiritDamageReductionProc") / 100.0
        elif nm == "Inhibitor":
            stats["enemy_outgoing_dmg_red"] = max(stats["enemy_outgoing_dmg_red"], abs(it.prop("OutgoingDamagePenaltyPercent")) / 100.0)
            stats["inhib_buildup"] = max(stats["inhib_buildup"], it.prop("BuildUpPerShot"))
            stats["inhib_dur"] = max(stats["inhib_dur"], it.prop("DebuffDuration"))
            stats["inhib_ah"] = max(stats["inhib_ah"], abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0)
        elif nm == "Enduring Speed":
            if it.non_innate("SlowResistancePercent") > 0:
                stats["slow_resist_sources"].append(it.non_innate("SlowResistancePercent") / 100.0)
        elif nm == "Debuff Reducer":
            if it.non_innate("StatusResistancePercent") > 0:
                stats["status_resist_sources"].append(it.non_innate("StatusResistancePercent") / 100.0)
        elif nm == "Unstoppable":
            dur = it.prop("AbilityDuration")
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, DEF_ACTIVE_CADENCE_S / cd)
            stats["status_resist_sources"].append(min(1.0, avail * (dur / LEGACY_FIGHT_WINDOW_S)))
            stats["control_proc_util"] += UNSTOPPABLE_CONTROL_UTIL * (dur / UNSTOPPABLE_REF_DUR_S)
            stats["unstoppable_dur"] = max(stats["unstoppable_dur"], dur)
            stats["unstoppable_cd"] = max(stats["unstoppable_cd"], cd)
        elif nm == "Dispel Magic":
            avail = min(1.0, DEF_ACTIVE_CADENCE_S / max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["purge_active_heal"] += DISPEL_MAGIC_HEAL_UPTIME * avail * it.prop("HealOnActivate")
            stats["bonus_move_speed"] += DISPEL_MAGIC_MS_UPTIME * it.prop("ActiveBonusMoveSpeed")
            stats["status_resist_sources"].append(DISPEL_MAGIC_STATUS_RES * avail)
        elif nm == "Fortitude":
            stats["bonus_move_speed"] += FORTITUDE_MS_UPTIME * it.prop("BonusMoveSpeed")
            stats["econ_bonus"] += FORTITUDE_ECON_BONUS

        elif nm == "Healbane":
            stats["aoe_antiheal_sources"].append(abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0)
            stats["healbane_kill_heal"] += it.prop("HealOnKill")
            stats["healbane_kill_heal_boon"] += it.scale("HealOnKill")
        elif nm == "Decay":
            # Single-target 10s active ticking on CURRENT HP (~48% avg across kill, ~88% active in 12s -> 4.2x)
            stats["antiheal_sources"].append(DECAY_ANTIHEAL_UPTIME * (abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0))
            stats["proc_enemy_hp_pct_12s"] += DECAY_EFF_DWELL_S * (it.prop("DotHealthPercent") / 100.0)
        elif nm == "Toxic Bullets":
            stats["toxic_buildup"] = max(stats["toxic_buildup"], it.prop("BuildUpPerShot"))
            stats["toxic_dot_pct"] = max(stats["toxic_dot_pct"], it.prop("DotHealthPercent") / 100.0)
            stats["toxic_dot_sp"] = max(stats["toxic_dot_sp"], it.scale("DotHealthPercent") / 100.0)
            stats["toxic_dot_dur"] = max(stats["toxic_dot_dur"], it.prop("DotDuration"))
            stats["toxic_ah"] = max(stats["toxic_ah"], abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0)
        elif nm == "Scourge":
            dur = max(1.0, it.prop("AbilityDuration"))
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, SCOURGE_FIGHT_CADENCE_S / cd)
            f_up = avail * min(1.0, dur / 5.0) * SCOURGE_DEF_KITE_FOCUS
            s_up = avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S) * SCOURGE_DEF_KITE_SUST
            sr = it.prop("TechResist") / 100.0
            stats["temp_s_res_focus"].append(f_up * sr)
            stats["temp_s_res_sust"].append(s_up * sr)
            stats["status_resist_sources"].append(0.5 * (f_up + s_up) * (it.prop("StatusResistancePercent") / 100.0))
            aura_dwell_s = min(LEGACY_FIGHT_WINDOW_S, dur) * avail * SCOURGE_AURA_DWELL_FRAC
            stats["aoe_proc_enemy_hp_pct_12s"] += aura_dwell_s * (it.prop("MaxHealthPercentAsDPS") / 100.0)
            stats["aoe_proc_enemy_hp_sp_coeff_12s"] += aura_dwell_s * (it.scale("MaxHealthPercentAsDPS") / 100.0)
        elif nm == "Tankbuster":
            stats["proc_spirit_flat_12s"] += it.prop("Damage")
            stats["proc_enemy_hp_pct_12s"] += TANKBUSTER_CUR_HP_FRAC * (it.prop("CurrentHealthDamage") / 100.0)
        elif nm == "Mystic Slow":
            stats["enemy_slow_sources"].append(MYSTIC_SLOW_UPTIME * (abs(it.prop("MovementSpeedSlow")) / 100.0))
            stats["enemy_dash_red_sources"].append(MYSTIC_SLOW_UPTIME * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
        elif nm == "Slowing Hex":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(0.5, it.prop("AbilityDuration"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            up_sh = avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S)
            stats["enemy_slow_sources"].append(up_sh * (abs(it.prop("SlowPercent")) / 100.0))
            stats["enemy_dash_red_sources"].append(up_sh * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
            _sh_pot = get_lobby_expected_potency("Slowing Hex")
            stats["slowing_hex_move_sil"] = max(stats["slowing_hex_move_sil"], avail * _sh_pot)
        elif nm == "Cold Front":
            stats["enemy_slow_sources"].append(COLD_FRONT_SLOW_UPTIME * (abs(it.prop("MovementSpeedSlow")) / 100.0))
            stats["aoe_proc_spirit_flat_12s"] += it.prop("Damage")
            stats["aoe_proc_spirit_sp_coeff_12s"] += it.scale("Damage")
        elif nm == "Phantom Strike":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            stats["gap_close_score"] += avail * PHANTOM_STRIKE_GAP_CLOSE
            stats["enemy_slow_sources"].append(avail * PHANTOM_STRIKE_SLOW_UPTIME * (abs(it.prop("SlowPercent")) / 100.0))
            stats["proc_spirit_flat_12s"] += avail * it.prop("ImpactDamage")
            stats["proc_spirit_sp_coeff_12s"] += avail * it.scale("ImpactDamage")
            dur = it.prop("SlowDuration") if it.prop("SlowDuration") > 0 else PHANTOM_STRIKE_DISARM_DUR_S
            stats["enemy_disarm_sources"].append(avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S))
            stats["anti_air_grounding"] = max(stats["anti_air_grounding"], avail * PHANTOM_STRIKE_ANTI_AIR_POWER)
        elif nm == "Majestic Leap":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            p_coll = min(0.85, cd / LEAP_ROT_PERIOD_S)
            av_fight = (1.0 - LEAP_ROT_SHARE * p_coll) * LEAP_DMG_LOCK_KEEP
            stats["gap_close_score"] += av_fight * MAJESTIC_LEAP_GAP_CLOSE
            stats["barrier_hp_all"] += av_fight * MAJESTIC_LEAP_BARRIER_UPTIME * it.prop("CombatBarrier")
            stats["barrier_hp_all_boon"] += av_fight * MAJESTIC_LEAP_BARRIER_UPTIME * it.scale("CombatBarrier")
            stats["econ_bonus"] += LEAP_ROT_SHARE * 1.30 * MAJESTIC_LEAP_ECON_BONUS
        elif nm == "Warp Stone":
            br = it.prop("BulletResist") / 100.0
            stats["temp_b_res_focus"].append(WARP_OPT_FOCUS_BRES * br)
            stats["temp_b_res_sust"].append(WARP_OPT_SUST_BRES * br)
            stats["gap_close_score"] += WARP_OPT_OFF_SHARE * WARP_STONE_GAP_CLOSE
            stats["control_proc_util"] += WARP_OPT_DODGE_UTIL
        elif nm == "Veil Walker":
            stats["econ_bonus"] += VEIL_WALKER_ECON_BONUS
            stats["bonus_move_speed"] += VEIL_WALKER_MS_UPTIME * it.prop("BonusMoveSpeed")
            if it.prop("HealOnVeil") > 0:
                h_v = it.prop("HealOnVeil")
                stats["flat_heal_12s_extra"] += VEIL_WALKER_VEIL_PROCS_12S * h_v
                stats["ooc_regen"] += (h_v / max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))) * VEIL_WALKER_OOC_REGEN_SHARE
        elif nm == "Fury Trance":
            sr = it.prop("TechResist") / 100.0
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(0.5, it.prop("AbilityDuration"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            up12 = avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S)
            stats["fire_rate_pct"] += up12 * 0.50 * (it.prop("ActiveBonusFireRate") / 100.0)
            stats["temp_s_res_focus"].append(up12 * FURY_TRANCE_FOCUS_SRES_K * sr)
            stats["temp_s_res_sust"].append(up12 * FURY_TRANCE_SUST_SRES_K * sr)
            stats["bonus_move_speed"] += up12 * 0.45 * it.prop("ActiveBonusMoveSpeed")
            stats["utility_penalty"] += FURY_TRANCE_SELF_SILENCE_PEN
        elif nm == "Ethereal Shift":
            sr = it.prop("TechResist") / 100.0
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            buff_d = max(0.5, it.prop("BuffDuration"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            stats["eshift_stall"] = max(stats["eshift_stall"], avail * ESHIFT_DODGE_STALL)
            stats["eshift_stasis_s"] = max(stats["eshift_stasis_s"], avail * ESHIFT_AVG_STASIS_S)
            stats["control_proc_util"] += avail * ESHIFT_DODGE_UTIL
            exit_up = avail * min(1.0, buff_d / LEGACY_FIGHT_WINDOW_S) * ESHIFT_EXIT_REAL_FRAC
            stats["temp_s_res_sust"].append(exit_up * sr)
            stats["bonus_move_speed"] += exit_up * it.prop("BonusMoveSpeed")
            stats["spirit_power"] += exit_up * it.prop("BonusSpirit")
        elif nm == "Alchemical Fire":
            dwell = ALCH_FIRE_DWELL_S
            end_dps = min(it.prop("DPSMax"), it.prop("DPS") + it.prop("DPSIncrease") * dwell)
            avg_dps = 0.5 * (it.prop("DPS") + end_dps)
            end_sp = min(it.scale("DPSMax"), it.scale("DPS") + it.scale("DPSIncrease") * dwell)
            avg_sp = 0.5 * (it.scale("DPS") + end_sp)
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            af_av = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            stats["aoe_proc_spirit_flat_12s"] += af_av * dwell * avg_dps
            stats["aoe_proc_spirit_sp_coeff_12s"] += af_av * dwell * avg_sp
            sh = abs(it.prop("BulletArmorReduction")) / 100.0
            up_sh = min(1.0, af_av * (dwell / LEGACY_FIGHT_WINDOW_S))
            stats["bullet_shred_sources"].append(up_sh * sh)
            stats["team_single_b_shred_sources"].append(min(1.0, up_sh * ALCH_FIRE_TEAM_SHRED_MULT) * sh)
        elif nm == "Opening Rounds":
            # +25% Weapon Damage vs targets above 50% HP (~0.48 sustained, +0.25 extra in 5s opener)
            wd = it.prop("BaseAttackDamagePercentBonus") / 100.0
            stats["weapon_dmg_pct"] += OPENING_ROUNDS_SUST_UPTIME * wd
            stats["weapon_dmg_pct_5s_extra"] += OPENING_ROUNDS_5S_EXTRA * wd
        elif nm == "Metal Skin":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            dur = max(1.0, it.prop("AbilityDuration"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            stats["temp_b_res_focus"].append(avail * min(1.0, dur / 5.0) * METAL_SKIN_KITE_FOCUS)
            stats["temp_b_res_sust"].append(avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S) * METAL_SKIN_KITE_SUST)
            up12 = avail * min(1.0, dur / LEGACY_FIGHT_WINDOW_S)
            stats["bonus_move_speed"] += up12 * it.prop("ActiveMoveSpeedPenalty")
            grav = abs(it.prop("GravityScale")) / 100.0
            dash = abs(it.prop("GroundDashReductionPercent")) / 100.0
            stats["mobility_penalty"] += up12 * (METAL_SKIN_GRAV_MOBILITY_W * grav + METAL_SKIN_DASH_MOBILITY_W * dash)
        # --- P3E S1: Weapon On-Hit, Ramp, Crit, Pierce & Cleave ---
        elif nm == "Headshot Booster":
            stats["hs_booster_dmg"] = max(stats["hs_booster_dmg"], it.prop("HeadShotBonusDamage"))
            stats["hs_booster_cd"] = max(stats["hs_booster_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
        elif nm == "Headhunter":
            stats["hh_base_dmg"] = max(stats["hh_base_dmg"], it.prop("HeadShotBonusDamage"))
            stats["hh_boon_dmg"] = max(stats["hh_boon_dmg"], it.scale("HeadShotBonusDamage"))
            stats["hh_cd"] = max(stats["hh_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["hh_heal_pct"] = max(stats["hh_heal_pct"], it.prop("HealPercentPerHeadshot") / 100.0)
            stats["hh_heal_boon"] = max(stats["hh_heal_boon"], it.scale("HealPercentPerHeadshot") / 100.0)
            stats["hh_ms"] = max(stats["hh_ms"], it.prop("BonusMoveSpeed"))
            stats["hh_ms_dur"] = max(stats["hh_ms_dur"], it.prop("MovementSpeedBonusDuration"))
        elif nm == "Intensifying Magazine":
            stats["intensifying_wd_max"] = max(stats["intensifying_wd_max"], it.prop("BaseAttackDamagePercentAtMaxDuration") / 100.0)
            stats["intensifying_ramp_s"] = max(stats["intensifying_ramp_s"], max(0.5, it.prop("ShootDurationForMax")))
        elif nm == "Burst Fire":
            stats["burst_fire_fr"] = max(stats["burst_fire_fr"], it.prop("ActivatedFireRate") / 100.0)
            stats["burst_fire_ms"] = max(stats["burst_fire_ms"], it.prop("BonusMoveSpeed"))
            stats["burst_fire_dur"] = max(stats["burst_fire_dur"], it.prop("AbilityDuration"))
            stats["burst_fire_cd"] = max(stats["burst_fire_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
        elif nm == "Spellslinger":
            stats["spellslinger_fr_ps"] = max(stats["spellslinger_fr_ps"], it.prop("BonusFireRate") / 100.0)
            stats["spellslinger_rel_ps"] = max(stats["spellslinger_rel_ps"], abs(it.prop("ReloadSpeedMultipler")) / 100.0)
            stats["spellslinger_max_st"] = max(stats["spellslinger_max_st"], it.prop("MaxStacks"))
        elif nm == "Spiritual Overflow":
            stats["overflow_buildup"] = max(stats["overflow_buildup"], it.prop("BuildUpPerShot"))
            stats["overflow_fr"] = max(stats["overflow_fr"], it.prop("BonusFireRate") / 100.0)
            stats["overflow_sp"] = max(stats["overflow_sp"], it.prop("BonusSpirit"))
            stats["overflow_sls"] = max(stats["overflow_sls"], it.prop("BonusSpiritLifesteal") / 100.0)
            stats["overflow_dur"] = max(stats["overflow_dur"], it.prop("AbilityDuration"))
        elif nm == "Recharging Rush":
            stats["recharging_rush_cd"] = max(stats["recharging_rush_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["recharging_rush_thresh"] = max(stats["recharging_rush_thresh"], it.prop("DamageThreshold"))
            stats["recharging_rush_win"] = max(stats["recharging_rush_win"], max(1.0, it.prop("DamageWindow")))
        elif nm == "Mystic Shot":
            stats["mystic_shot_flat"] = max(stats["mystic_shot_flat"], it.prop("ProcBonusMagicDamage"))
            stats["mystic_shot_sp"] = max(stats["mystic_shot_sp"], it.scale("ProcBonusMagicDamage"))
            stats["mystic_shot_cd"] = max(stats["mystic_shot_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
        elif nm == "Express Shot":
            stats["express_shot_pct"] = max(stats["express_shot_pct"], it.prop("ProcBaseAttackDamagePercent") / 100.0)
            stats["express_shot_boon"] = max(stats["express_shot_boon"], it.scale("ProcBaseAttackDamagePercent") / 100.0)
            stats["express_shot_cd"] = max(stats["express_shot_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["express_shot_ammo"] = max(stats["express_shot_ammo"], max(1.0, it.prop("ProcAmmoConsumed")))
        elif nm == "Tesla Bullets":
            stats["chain_lt_dmg"] = max(stats["chain_lt_dmg"], it.prop("DamagePerChain"))
            stats["chain_lt_sp"] = max(stats["chain_lt_sp"], it.scale("DamagePerChain"))
            stats["chain_lt_chance"] = max(stats["chain_lt_chance"], it.prop("ProcChance") / 100.0)
            stats["chain_lt_icd"] = max(stats["chain_lt_icd"], max(0.05, it.prop("ProcCooldown")))
            stats["chain_lt_jumps"] = max(stats["chain_lt_jumps"], it.prop("ChainCount"))
        elif nm == "Capacitor":
            stats["chain_lt_dmg"] = max(stats["chain_lt_dmg"], it.prop("DamagePerChain"))
            stats["chain_lt_sp"] = max(stats["chain_lt_sp"], it.scale("DamagePerChain"))
            stats["chain_lt_chance"] = max(stats["chain_lt_chance"], it.prop("ProcChance") / 100.0)
            stats["chain_lt_icd"] = max(stats["chain_lt_icd"], max(0.05, it.prop("ProcCooldown")))
            stats["chain_lt_jumps"] = max(stats["chain_lt_jumps"], it.prop("ChainCount"))
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            stats["proc_spirit_flat_12s"] += avail * it.prop("Damage")
            # Decaying slow (60% -> 0% over 3s => 0.50 mean) + stamina/movement silence
            stats["enemy_slow_sources"].append(avail * CAPACITOR_ACT_SLOW_UPTIME * 0.50 * (abs(it.prop("MaxSlowPercent")) / 100.0))
            stats["enemy_dash_red_sources"].append(avail * CAPACITOR_ACT_SLOW_UPTIME)
            stats["control_proc_util"] += avail * CAPACITOR_ACT_CONTROL_UTIL
        elif nm == "Lucky Shot":
            stats["lucky_shot_chance"] = max(stats["lucky_shot_chance"], it.prop("ProcChance") / 100.0)
            stats["lucky_shot_bonus"] = max(stats["lucky_shot_bonus"], it.prop("CritDamagePercent") / 100.0)
        elif nm == "Armor Piercer":
            stats["armor_pierce_chance"] = max(stats["armor_pierce_chance"], it.prop("ProcChance") / 100.0)
        elif nm == "Ricochet":
            stats["ricochet_pct"] = max(stats["ricochet_pct"], it.prop("RicochetDamagePercent") / 100.0)
            stats["ricochet_targets"] = max(stats["ricochet_targets"], it.prop("RicochetTargets"))
        elif nm == "Split Shot":
            stats["split_shot_cd"] = max(stats["split_shot_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["split_shot_dur"] = max(stats["split_shot_dur"], it.prop("BonusShotsDuration"))
            stats["split_shot_wd_ps"] = max(stats["split_shot_wd_ps"], it.prop("WeaponDamagePerStack") / 100.0)
            stats["split_shot_max_st"] = max(stats["split_shot_max_st"], it.prop("MaxStacks"))
        elif nm in ("Long Range", "Sharpshooter"):
            stats["long_range_wd"] += it.prop("LongRangeBonusWeaponPower") / 100.0
        elif nm == "Spirit Shredder":
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["spirit_shred_sources"].append(SPIRIT_SHREDDER_SELF_UPTIME * shred)
            stats["team_spirit_shred_sources"].append(SPIRIT_SHREDDER_TEAM_UPTIME * shred)
            stats["spirit_lifesteal_sources"].append(SPIRIT_SHREDDER_LS_UPTIME * (it.prop("AbilityLifestealPercentHero") / 100.0))

        # --- P3E S2: Spirit Procs, Imbues & Resets ---
        elif nm == "Mystic Reverb":
            stats["reverb_pct"] = max(stats["reverb_pct"], it.prop("TechDamagePercent") / 100.0)
            stats["reverb_cd"] = max(stats["reverb_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["reverb_imbue_ls"] = max(stats["reverb_imbue_ls"], it.prop("ImbueAbilityLifesteal") / 100.0)
            stats["enemy_slow_sources"].append(REVERB_SLOW_UPTIME * (abs(it.prop("MovementSpeedSlow")) / 100.0))
        elif nm == "Spirit Burn":
            stats["spirit_burn_thresh"] = max(stats["spirit_burn_thresh"], it.prop("DamageThreshold"))
            stats["spirit_burn_burst"] = max(stats["spirit_burn_burst"], it.prop("ExplosionDamage"))
            stats["spirit_burn_dps"] = max(stats["spirit_burn_dps"], it.prop("DPS"))
            stats["spirit_burn_sp"] = max(stats["spirit_burn_sp"], it.scale("DPS"))
            stats["spirit_burn_dur"] = max(stats["spirit_burn_dur"], it.prop("DebuffDuration"))
            stats["spirit_burn_ah"] = max(stats["spirit_burn_ah"], abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0)
        elif nm == "Lightning Scroll":
            stats["lscroll_dmg"] = max(stats["lscroll_dmg"], it.prop("Damage"))
            stats["lscroll_sp"] = max(stats["lscroll_sp"], it.scale("Damage"))
            if it.innate("MovementSpeedSlow") > 0:
                stats["enemy_slow_sources"].append(LIGHTNING_SCROLL_SLOW_UPTIME * (abs(it.innate("MovementSpeedSlow")) / 100.0))
            st_d = it.prop("StunDuration") if it.prop("StunDuration") > 0 else 0.75
            stats["ult_stun_dur"] = max(stats["ult_stun_dur"], st_d)
        elif nm == "Arcane Surge":
            stats["arcane_surge_sp"] = max(stats["arcane_surge_sp"], it.prop("SpiritPower"))
            stats["arcane_surge_range"] = max(stats["arcane_surge_range"], it.prop("TechRangeMultiplierBuff") / 100.0)
            stats["arcane_surge_dur"] = max(stats["arcane_surge_dur"], it.prop("BonusAbilityDurationPercent") / 100.0)
        elif nm == "Infuser":
            stats["infuser_act_sp"] = max(stats["infuser_act_sp"], it.prop("BonusSpirit"))
            stats["infuser_act_sls"] = max(stats["infuser_act_sls"], it.non_innate("AbilityLifestealPercentHero") / 100.0)
            stats["infuser_act_dur"] = max(stats["infuser_act_dur"], it.prop("AbilityDuration"))
            stats["infuser_act_cd"] = max(stats["infuser_act_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
        elif nm == "Echo Shard":
            stats["echo_shard_cd"] = max(stats["echo_shard_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
        elif nm == "Refresher":
            stats["refresher_cd"] = max(stats["refresher_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))

        # --- P3E S3: Disarm, Silence, FR-Slow, Stun & Anti-Air Control ---
        elif nm == "Disarming Hex":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            dur = it.prop("AbilityDuration")
            stats["enemy_disarm_sources"].append(avail * min(1.0, dur / 12.0))
            sh = abs(it.prop("BulletArmorReduction")) / 100.0
            sh_up = avail * min(1.0, dur / 12.0) * CTRL_ST_SHRED_FOCUS_FRAC
            stats["bullet_shred_sources"].append(sh_up * sh)
            stats["team_single_b_shred_sources"].append(sh_up * DISARM_HEX_TEAM_SHRED_FACTOR * sh)
        elif nm == "Rusted Barrel":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            dur = it.prop("AbilityDuration")
            frs_up = avail * min(1.0, dur / 12.0) * RUSTED_BARREL_FRS_ST_FACTOR
            stats["enemy_st_frs_sources"].append(frs_up * (abs(it.prop("FireRateSlow")) / 100.0))
            sh = abs(it.prop("BulletArmorReduction")) / 100.0
            sh_up = avail * min(1.0, dur / 12.0) * CTRL_ST_SHRED_FOCUS_FRAC
            stats["bullet_shred_sources"].append(sh_up * sh)
            stats["team_single_b_shred_sources"].append(sh_up * RUSTED_BARREL_TEAM_SHRED_FACTOR * sh)
        elif nm == "Suppressor":
            stats["suppressor_frs_raw"] = max(stats["suppressor_frs_raw"], SUPPRESSOR_SPIRIT_UPTIME * SUPPRESSOR_CLEAVE_FACTOR * (abs(it.prop("FireRateSlow")) / 100.0))
        elif nm == "Silence Wave":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            dur = it.prop("AbilityDuration") if it.prop("AbilityDuration") > 0 else 3.0
            stats["aoe_proc_spirit_flat_12s"] += avail * it.prop("Damage")
            stats["aoe_proc_spirit_sp_coeff_12s"] += avail * it.scale("Damage")
            stats["enemy_silence_aoe_sources"].append(avail * min(1.0, dur / 12.0))
            stats["control_proc_util"] += avail * SILENCE_WAVE_AOE_UTIL
        elif nm == "Silencer":
            stats["silencer_buildup"] = max(stats["silencer_buildup"], it.prop("BuildUpPerShot"))
            st_d = it.prop("SilenceDuration") if it.prop("SilenceDuration") > 0 else 2.5
            stats["silencer_dur"] = max(stats["silencer_dur"], st_d)
            stats["silencer_td_red"] = max(stats["silencer_td_red"], abs(it.prop("TechDamageReduction")) / 100.0)
        elif nm == "Knockdown":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            stats["anti_air_delayed_stun"] = max(stats["anti_air_delayed_stun"], avail * KNOCKDOWN_ANTI_AIR_POWER)
            stats["control_proc_util"] += avail * KNOCKDOWN_DELAY_RELIABILITY * KNOCKDOWN_CONTROL_UTIL
        elif nm == "Vortex Web":
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            avail = min(1.0, CTRL_FIGHT_CADENCE_S / cd)
            stats["enemy_slow_sources"].append(avail * VORTEX_WEB_SLOW_UPTIME * (abs(it.prop("SlowPercent")) / 100.0))
            stats["enemy_dash_red_sources"].append(avail * VORTEX_WEB_SLOW_UPTIME * (abs(it.prop("GroundDashReductionPercent")) / 100.0))
            stats["control_proc_util"] += avail * VORTEX_WEB_CONTROL_UTIL

        # --- P3E S4: Active Healing, Regen & Sustain ---
        elif nm == "Healing Booster":
            stats["heal_amp_mult"] *= (1.0 + it.prop("HealAmpCastPercent") / 100.0)
        elif nm == "Mystic Regeneration":
            stats["mystic_regen_per_hero"] = max(stats["mystic_regen_per_hero"], it.prop("Regeneration"))
        elif nm == "Radiant Regeneration":
            stats["mystic_regen_per_hero"] = max(stats["mystic_regen_per_hero"], it.prop("Regeneration"))
            stats["mystic_regen_sp"] = max(stats["mystic_regen_sp"], it.scale("Regeneration"))
            stats["radiant_cast_heal"] = max(stats["radiant_cast_heal"], it.prop("HealingPerCast"))
            stats["radiant_cast_boon"] = max(stats["radiant_cast_boon"], it.scale("HealingPerCast"))
            stats["radiant_cast_cd"] = max(stats["radiant_cast_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["radiant_ms"] = max(stats["radiant_ms"], it.prop("BonusMoveSpeed"))
            stats["radiant_ms_dur"] = max(stats["radiant_ms_dur"], it.prop("AbilityDuration"))
        elif nm == "Restorative Locket":
            stats["locket_heal_ps"] = max(stats["locket_heal_ps"], it.prop("HealPerStack"))
            stats["locket_boon_ps"] = max(stats["locket_boon_ps"], it.scale("HealPerStack"))
            stats["locket_max_st"] = max(stats["locket_max_st"], it.prop("MaxStacks"))
            stats["locket_cd"] = max(stats["locket_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["locket_max_stam"] = max(stats["locket_max_stam"], it.prop("MaxStaminaRestore"))
        elif nm == "Healing Nova":
            stats["nova_heal_base"] = max(stats["nova_heal_base"], it.prop("TotalHealthRegen"))
            stats["nova_heal_sp"] = max(stats["nova_heal_sp"], it.scale("TotalHealthRegen"))
            stats["nova_cd"] = max(stats["nova_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
        elif nm == "Rescue Beam":
            stats["rescue_heal_pct"] = max(stats["rescue_heal_pct"], it.prop("HealPercentAmount") / 100.0)
            stats["rescue_cd"] = max(stats["rescue_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            stats["rescue_channel_s"] = max(stats["rescue_channel_s"], it.prop("AbilityChannelTime"))
        elif nm == "Healing Rite":
            # Dispelled on hero/objective damage: strictly zero in-combat heal; lane OOC regen + sprint only
            cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            stats["ooc_regen"] += HEALING_RITE_OOC_EFFICIENCY * (it.prop("TotalHealthRegen") / cd)
            stats["bonus_sprint_speed"] += HEALING_RITE_SPRINT_UPTIME * it.prop("BonusSprintSpeed")

        # --- P3E S5: Reactive Parries ---
        elif nm == "Counterspell":
            stats["cs_heal"] = max(stats["cs_heal"], it.prop("HealOnSuccess"))
            stats["cs_ms"] = max(stats["cs_ms"], it.prop("BonusMoveSpeed"))
            stats["cs_sp"] = max(stats["cs_sp"], it.non_innate("SpiritPower"))
            stats["cs_dur"] = max(stats["cs_dur"], it.prop("BuffDuration"))
            stats["cs_cd"] = max(stats["cs_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
        elif nm == "Rebuttal":
            stats["rebuttal_dmg_bonus"] = max(stats["rebuttal_dmg_bonus"], it.prop("BonusDamagePercent") / 100.0)
            stats["rebuttal_dur"] = max(stats["rebuttal_dur"], it.prop("BuffDuration"))
            stats["rebuttal_heal_pct"] = max(stats["rebuttal_heal_pct"], it.prop("ParrySuccessHealPercentage") / 100.0)

        # --- P3E S6: Stealth, Flight & Non-Combat Econ ---
        elif nm == "Shadow Weave":
            stats["ambush_wd"] = max(stats["ambush_wd"], it.prop("AmbushBonusWeaponDamage") / 100.0)
            stats["ambush_sp"] = max(stats["ambush_sp"], it.prop("AmbushBonusTechPower"))
            stats["ambush_dur"] = max(stats["ambush_dur"], it.prop("AmbushDuration"))
            stats["ambush_cd"] = max(stats["ambush_cd"], max(CD_DIV_GUARD_S, it.prop("AbilityCooldown")))
            _sw_cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            _sw_av = 1.0 - SWEAVE_ROT_SHARE * min(0.85, _sw_cd / SWEAVE_ROT_PERIOD_S)
            stats["gap_close_score"] += _sw_av * SHADOW_WEAVE_GAP_CLOSE
            stats["econ_bonus"] += 0.75 * SHADOW_WEAVE_ECON_TEMPO
        elif nm == "Magic Carpet":
            _mc_cd = max(CD_DIV_GUARD_S, it.prop("AbilityCooldown"))
            _mc_av = 1.0 - CARPET_ROT_SHARE * min(0.85, _mc_cd / CARPET_ROT_PERIOD_S)
            stats["gap_close_score"] += _mc_av * CARPET_ENGAGE_SHARE * MAGIC_CARPET_GAP_CLOSE
            stats["econ_bonus"] += 0.65 * MAGIC_CARPET_ECON_TEMPO
            stats["cheat_death_stall"] = max(
                stats["cheat_death_stall"],
                _mc_av * (1.0 - CARPET_ENGAGE_SHARE) * CARPET_SUMMON_INT_KEEP * MAGIC_CARPET_ESCAPE_STALL,
            )
        elif nm == "Golden Goose Egg":
            pen = abs(it.innate("OutgoingDamagePenaltyPercent")) / 100.0
            stats["self_dmg_pen_pct"] += GOOSE_EGG_UNHATCHED_HOLD_FRAC * pen
            stats["econ_bonus"] += GOOSE_EGG_ALIVE_ECON_BONUS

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
    "cheat_death_stall",
    # P3E max-merged stat channels
    "hs_booster_dmg", "hs_booster_cd", "hh_base_dmg", "hh_boon_dmg", "hh_cd",
    "hh_heal_pct", "hh_heal_boon", "hh_ms", "hh_ms_dur",
    "intensifying_wd_max", "intensifying_ramp_s",
    "burst_fire_fr", "burst_fire_ms", "burst_fire_dur", "burst_fire_cd",
    "spellslinger_fr_ps", "spellslinger_rel_ps", "spellslinger_max_st",
    "overflow_buildup", "overflow_fr", "overflow_sp", "overflow_sls", "overflow_dur",
    "recharging_rush_cd", "recharging_rush_thresh", "recharging_rush_win",
    "mystic_shot_flat", "mystic_shot_sp", "mystic_shot_cd",
    "express_shot_pct", "express_shot_boon", "express_shot_cd", "express_shot_ammo",
    "chain_lt_dmg", "chain_lt_sp", "chain_lt_chance", "chain_lt_icd", "chain_lt_jumps",
    "lucky_shot_chance", "lucky_shot_bonus", "armor_pierce_chance",
    "ricochet_pct", "ricochet_targets",
    "split_shot_cd", "split_shot_dur", "split_shot_wd_ps", "split_shot_max_st",
    "reverb_pct", "reverb_cd", "reverb_imbue_ls",
    "spirit_burn_thresh", "spirit_burn_burst", "spirit_burn_dps", "spirit_burn_sp",
    "spirit_burn_dur", "spirit_burn_ah",
    "lscroll_dmg", "lscroll_sp", "arcane_surge_sp", "arcane_surge_range", "arcane_surge_dur",
    "infuser_act_sp", "infuser_act_sls", "infuser_act_dur", "infuser_act_cd",
    "echo_shard_cd", "refresher_cd",
    "silencer_buildup", "silencer_dur", "silencer_td_red",
    "anti_air_grounding", "anti_air_delayed_stun", "ult_stun_dur",
    "mystic_regen_per_hero", "mystic_regen_sp",
    "radiant_cast_heal", "radiant_cast_boon", "radiant_cast_cd", "radiant_ms", "radiant_ms_dur",
    "locket_heal_ps", "locket_boon_ps", "locket_max_st", "locket_cd", "locket_max_stam",
    "nova_heal_base", "nova_heal_sp", "nova_cd",
    "rescue_heal_pct", "rescue_cd", "rescue_channel_s",
    "cs_heal", "cs_ms", "cs_sp", "cs_dur", "cs_cd",
    "rebuttal_dmg_bonus", "rebuttal_dur", "rebuttal_heal_pct",
    "ambush_wd", "ambush_sp", "ambush_dur", "ambush_cd",
    # Phase 3H max-merged stat channels
    "weak_hs_b_shred", "cripp_hs_b_shred", "cripp_hs_s_shred", "cripp_hs_ah",
    "slow_bullet_buildup", "slow_bullet_pct", "slow_bullet_dash", "slow_bullet_dur",
    "toxic_buildup", "toxic_dot_pct", "toxic_dot_sp", "toxic_dot_dur", "toxic_ah",
    "inhib_buildup", "inhib_dur", "inhib_ah",
    "kdash_fr", "kdash_clip", "kdash_dur",
    "heroic_aura_self_bres", "ballistic_wd_nonhero", "ballistic_nonhero_cap",
    "unstoppable_dur", "unstoppable_cd", "suppressor_frs_raw",
    # Phase 3J max-merged channels
    "eshift_stasis_s", "eshift_stall", "slowing_hex_move_sil",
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