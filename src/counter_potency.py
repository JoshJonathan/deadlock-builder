"""Train pick-rate-weighted per-hero counter-potency table (Patch 5044 / v10 Phase 3J).

All enemy-hero appearance probabilities come strictly from the Train split
(< 2026-12-10T00:00:00Z, n_train = 13,908 Phantom+ Billy matches; zero Vault rows).

Interfaces:
  - Phase 3J (core BillyCombatModel): get_lobby_expected_potency(item_name),
    get_lobby_mean_per_hero_potency(item_name), get_hero_potency(item_name, hero_id)
  - Phase 3K (automated Optional/Flex discovery): get_flex_tail_profile(item_name)
  - v11 (per-match 6-enemy draft evaluation): score_draft_potency(item_name, enemy_hero_ids)
"""
from __future__ import annotations

from typing import Any, Sequence

TRAIN_CUTOFF_UTC: str = "2026-12-10T00:00:00Z"
TRAIN_N_MATCHES: int = 13908

HERO_NAMES: dict[int, str] = {
    1: "Infernus", 2: "Seven", 3: "Vindicta", 4: "Lady Geist",
    6: "Abrams", 7: "Wraith", 8: "McGinnis", 10: "Paradox",
    11: "Dynamo", 12: "Kelvin", 13: "Haze", 14: "Holliday",
    15: "Bebop", 16: "Calico", 17: "Grey Talon", 18: "Mo & Krill",
    19: "Shiv", 20: "Ivy", 25: "Warden", 27: "Yamato",
    31: "Lash", 35: "Viscous", 50: "Pocket", 52: "Mirage",
    58: "Vyper", 60: "Sinclair", 63: "Mina", 64: "Drifter",
    65: "Venator", 66: "Victor", 67: "Paige", 69: "The Doorman",
    76: "Graves", 77: "Apollo", 78: "Deadman Danny", 79: "Rem",
    80: "Silver", 81: "Celeste", 84: "Rat King", 85: "Solomon",
    86: "Violet", 87: "Nurse Harrow", 88: "Baba",
}

# Verified enemy-team match counts in Train (< 2026-12-10T00:00:00Z, n_train=13,908).
# Sum of probabilities = 6.000000 (6 enemies per match).
TRAIN_ENEMY_HERO_COUNTS: dict[int, int] = {
    19: 4471, 13: 4343, 31: 4186, 15: 4091, 6: 3896, 25: 3256,
    64: 3051, 65: 2933, 10: 2767, 2: 2678, 63: 2404, 67: 2209,
    3: 2185, 1: 2097, 11: 2023, 16: 2006, 20: 1954, 27: 1945,
    14: 1935, 80: 1906, 7: 1840, 50: 1737, 77: 1614, 81: 1564,
    4: 1537, 76: 1527, 17: 1450, 58: 1318, 18: 1312, 66: 1186,
    12: 1145, 87: 1122, 35: 1103, 8: 1088, 86: 1065, 69: 1048,
    79: 912, 60: 851, 78: 816, 84: 814, 52: 765, 85: 689, 88: 609,
}

TRAIN_ENEMY_PICK_RATES: dict[int, float] = {
    hid: cnt / TRAIN_N_MATCHES for hid, cnt in TRAIN_ENEMY_HERO_COUNTS.items()
}

# How each counter active extracts value from a 6-hero enemy draft:
#   st_priority : Single-target active cast on the top priority target (0.70*top1 + 0.30*top2)
#   aoe_multi   : AoE control/anti-heal affecting multiple enemies (0.50*top1 + 0.35*top2 + 0.15*top3)
#   def_any     : Defensive cleanse/immunity/dodge valued against enemy threat pool (0.65*top1 + 0.35*top2)
ITEM_TARGETING_MODE: dict[str, str] = {
    "Slowing Hex": "st_priority",
    "Phantom Strike": "st_priority",
    "Knockdown": "st_priority",
    "Dispel Magic": "def_any",
    "Divine Barrier": "def_any",
    "Unstoppable": "def_any",
    "Ethereal Shift": "def_any",
    "Cursed Relic": "st_priority",
    "Silence Wave": "aoe_multi",
    "Silencer": "st_priority",
    "Disarming Hex": "st_priority",
    "Rusted Barrel": "st_priority",
    "Healbane": "aoe_multi",
    "Decay": "st_priority",
}

# .vdata-grounded per-hero counter potency in [0.0, 1.0].
# Omitted hero IDs default to 0.05 (baseline non-zero floor) where appropriate;
# all 43 Train heroes are explicitly represented via _fill_table below.
_RAW_POTENCY: dict[str, dict[int, float]] = {
    # Slowing Hex: silences MOVEMENT-tagged abilities/items + gravity drag + slow.
    # Cannot be LoS-disjointed once cast (only i-framed/cleansed).
    # Does NOT yank already-channeled flyers out of the sky (moderate on Vindicta/Talon/Ivy/Danny);
    # peak vs offensive/sustain MOVEMENT kits (Apollo, Mina, Calico, Pocket, Lash, Shiv, Abrams,
    # Yamato, Infernus, Wraith, Mirage, Holliday, Kelvin, Vyper, Dynamo, Silver) and
    # strong vs floaty/slide-kiting kits (Celeste, Violet).
    "Slowing Hex": {
        77: 0.95,  # Apollo (3 movement abilities: Disengaging Sigil, Flawless Advance, Itani Lo Sahn)
        63: 0.90,  # Mina (Sanguine Retreat movement/escape)
        16: 0.90,  # Calico (Leaping Slash, Ava, Return to Shadows all MOVEMENT)
        31: 0.90,  # Lash (Grapple MOVEMENT + jump gravity drag)
        50: 0.85,  # Pocket (Flying Cloak / Satchel-cloak escape loop)
        19: 0.85,  # Shiv (Slice and Dice + Killing Blow MOVEMENT)
        6:  0.80,  # Abrams (Shoulder Charge + Seismic Impact MOVEMENT)
        27: 0.80,  # Yamato (Flying Slash MOVEMENT)
        1:  0.80,  # Infernus (Flame Dash MOVEMENT)
        7:  0.75,  # Wraith (Project Mind teleport MOVEMENT)
        52: 0.75,  # Mirage (Dust Devil MOVEMENT + Traveler)
        14: 0.75,  # Holliday (Bounce Pad MOVEMENT)
        12: 0.75,  # Kelvin (Ice Path MOVEMENT)
        58: 0.75,  # Vyper (Slither MOVEMENT)
        11: 0.70,  # Dynamo (Quantum Entanglement MOVEMENT)
        80: 0.70,  # Silver (Boot Kick MOVEMENT)
        81: 0.65,  # Celeste (floaty air-control/kiting hurt by gravity drag + slow)
        86: 0.60,  # Violet (Flow State slide-kiting hurt by slow + dash reduction)
        78: 0.55,  # Deadman Danny (blocks initiating Chimera Mk1 flight, no mid-flight yank)
        3:  0.50,  # Vindicta (blocks initiating Flight, does not pull down active Flight)
        17: 0.50,  # Grey Talon (blocks initiating Rain of Arrows, no mid-air pull)
        20: 0.50,  # Ivy (blocks Air Drop start, not active flight)
        79: 0.55,  # Rem (Tag Along MOVEMENT)
        35: 0.50,  # Viscous (Puddle Punch / Goo Ball mobility)
        64: 0.45,  # Drifter (Stalker's Mark / chase mobility)
        13: 0.45,  # Haze (Smoke Bomb MS kite, no movement tag)
        18: 0.40,  # Mo & Krill (Burrow speed)
        69: 0.40,  # The Doorman (Doorway repositioning)
        60: 0.40,  # Sinclair (Spectral Assistant swap)
        10: 0.35,  # Paradox (Carbine MS)
        25: 0.30,  # Warden (Willpower MS)
        2:  0.25,  # Seven (high base MS)
        88: 0.35,  # Baba (Granny Long Legs jump/MS)
        66: 0.25,  # Victor
        65: 0.20,  # Venator
        67: 0.20,  # Paige
        76: 0.20,  # Graves
        87: 0.20,  # Nurse Harrow
        84: 0.25,  # Rat King
        85: 0.20,  # Solomon
        15: 0.15,  # Bebop
        4:  0.15,  # Lady Geist
        8:  0.15,  # McGinnis
    },
    # Phantom Strike: instant blink + hard anti-air ground pull + 3s Disarm + slow.
    # Peak vs airborne/floaty heroes AND gun-reliant carries.
    "Phantom Strike": {
        3:  0.98,  # Vindicta (hard pull-down + gun Disarm)
        17: 0.95,  # Grey Talon (hard pull-down + Charged Shot/gun)
        78: 0.92,  # Deadman Danny (hard pull-down vs Chimera Mk1 + gun)
        20: 0.85,  # Ivy (hard pull-down vs Air Drop + gun)
        81: 0.82,  # Celeste (hard ground/gap-close vs floaty kiting + gun)
        31: 0.80,  # Lash (airborne Grapple/Slam ground + gap-close)
        12: 0.78,  # Kelvin (Ice Path aerial ground)
        13: 0.85,  # Haze (Disarm shuts down Fixation/gun + gap-close)
        7:  0.80,  # Wraith (Full Auto Disarm + chase past Project Mind)
        1:  0.75,  # Infernus (Disarm stalls Afterburn + gap-close)
        58: 0.78,  # Vyper (Disarm + gap-close vs Slither)
        64: 0.72,  # Drifter (Disarm)
        25: 0.70,  # Warden (Disarm + gap-close)
        65: 0.72,  # Venator (Disarm vs shotgun/Ira Domini)
        80: 0.72,  # Silver (Disarm vs Slam Fire/Lycan)
        52: 0.70,  # Mirage (Disarm + gap-close)
        8:  0.65,  # McGinnis (Disarm + close gap)
        10: 0.65,  # Paradox (gap-close + Disarm Carbine)
        14: 0.65,  # Holliday (air bounce pull + Crackshot Disarm)
        86: 0.65,  # Violet (gap-close past Flow State slide kite)
        76: 0.60,  # Graves (Essence Theft weapon)
        19: 0.55,  # Shiv (gun + chase)
        2:  0.55,  # Seven (Power Surge gun + gap-close)
        77: 0.55,  # Apollo (gap-close, Riposte counterplay)
        63: 0.55,  # Mina (gap-close + Love Bites gun)
        50: 0.50,  # Pocket (gap-close, Satchel counterplay)
        16: 0.45,  # Calico
        27: 0.45,  # Yamato
        6:  0.40,  # Abrams
        15: 0.45,  # Bebop (close gap)
        4:  0.40,  # Lady Geist
        67: 0.40,  # Paige
        87: 0.45,  # Nurse Harrow (Disarm Healing Needles)
        69: 0.40,  # The Doorman
        60: 0.45,  # Sinclair
        84: 0.40,  # Rat King
        85: 0.40,  # Solomon
        88: 0.45,  # Baba
        11: 0.35,  # Dynamo
        18: 0.35,  # Mo & Krill
        66: 0.35,  # Victor
        35: 0.35,  # Viscous
        79: 0.40,  # Rem
    },
    # Knockdown: 2s delayed stun + hard anti-air pull-down (up to +1.5s bonus airborne stun)
    # + channel interrupt. Discounted vs heroes with easy i-frame dodges (Pocket/Dynamo/Viscous/Yamato).
    "Knockdown": {
        3:  0.95,  # Vindicta (airborne bonus stun + ground)
        17: 0.92,  # Grey Talon (airborne + long Owl/Charged Shot channels)
        78: 0.90,  # Deadman Danny (5s Chimera Mk1 flying channel)
        2:  0.92,  # Seven (7s Storm Cloud channel interrupt)
        15: 0.90,  # Bebop (11s Hyper Beam channel interrupt)
        20: 0.80,  # Ivy (Air Drop airborne pull; Stone Form can dodge delay)
        81: 0.78,  # Celeste (airborne floatiness + Shining Wonder channel)
        31: 0.78,  # Lash (airborne Grapple + 2.3s Death Slam channel)
        13: 0.78,  # Haze (Bullet Dance interrupt)
        87: 0.80,  # Nurse Harrow (7s Lurking Terrors channel)
        88: 0.78,  # Baba (6.5s Feed The Birds + 1s Brew channels)
        86: 0.72,  # Violet (2.6s Still Life channel + slide kite stop)
        18: 0.75,  # Mo & Krill (2.4s Combo + 5s Burrow channels)
        11: 0.70,  # Dynamo (2.75s Singularity + 5s Aurora channels; QE can dodge)
        79: 0.70,  # Rem (1.9s Naptime channel)
        12: 0.72,  # Kelvin (Ice Path aerial + Arctic Beam)
        25: 0.65,  # Warden (Last Stand windup / chase stop)
        14: 0.65,  # Holliday (Bounce Pad air + Lasso)
        77: 0.55,  # Apollo (Itani Lo Sahn channel; Riposte can dodge)
        67: 0.55,  # Paige (Rallying Charge channel)
        65: 0.55,  # Venator (Ira Domini)
        84: 0.55,  # Rat King (Rule, Ratannia! channel)
        1:  0.50,  # Infernus
        7:  0.50,  # Wraith (Telekinesis channel)
        19: 0.45,  # Shiv
        6:  0.50,  # Abrams (interrupt Shoulder Charge)
        64: 0.45,  # Drifter
        10: 0.45,  # Paradox
        80: 0.45,  # Silver
        66: 0.45,  # Victor
        8:  0.45,  # McGinnis
        58: 0.45,  # Vyper
        69: 0.45,  # The Doorman
        76: 0.45,  # Graves
        85: 0.45,  # Solomon
        4:  0.40,  # Lady Geist
        52: 0.40,  # Mirage
        60: 0.40,  # Sinclair
        63: 0.35,  # Mina (Sanguine Retreat i-frame)
        16: 0.35,  # Calico (Return to Shadows i-frame)
        27: 0.35,  # Yamato (Shadow Transformation immunity)
        35: 0.30,  # Viscous (Cube dodges 2s delay)
        50: 0.25,  # Pocket (Satchel dodges 2s delay)
    },
    # Dispel Magic: purges all NON-ULTIMATE negative effects (roots, silences, bombs, burns,
    # marks, traps, hexes; cannot use while Stunned/Slept; does NOT purge ultimate debuffs).
    "Dispel Magic": {
        15: 0.95,  # Bebop (Sticky Bomb purge)
        25: 0.92,  # Warden (Binding Word root/cage + Flask)
        2:  0.90,  # Seven (Static Charge delayed stun purge before pop)
        3:  0.88,  # Vindicta (Stake tether + Crow Familiar bleed)
        1:  0.85,  # Infernus (Afterburn + Napalm)
        65: 0.85,  # Venator (Hex-Lined Snap Trap root + Consecrating Grenade burn/antiheal)
        4:  0.82,  # Lady Geist (Malice amp stacks)
        67: 0.80,  # Paige (Captivating Read root)
        76: 0.80,  # Graves (Grasping Hands root + Essence Theft)
        80: 0.80,  # Silver (Entangling Bola movement-lock)
        88: 0.78,  # Baba (Baba's Brew silence/burn)
        85: 0.75,  # Solomon (Rook Battery root)
        52: 0.75,  # Mirage (Djinn's Mark / Fire Scarabs)
        60: 0.75,  # Sinclair (Rabbit Hex)
        87: 0.75,  # Nurse Harrow (Leech Therapy DoT/buff-eat)
        19: 0.70,  # Shiv (Serrated Knives bleed)
        81: 0.70,  # Celeste (Light Eater mark + Dazzling Trick silence)
        86: 0.70,  # Violet (Still Life sketch mark before stun pop + Flow State slow)
        84: 0.70,  # Rat King (Rat Swarm shred/DoT)
        17: 0.65,  # Grey Talon (Spirit Snare)
        12: 0.65,  # Kelvin (Arctic Beam / Frost Grenade slows)
        63: 0.60,  # Mina (Love Bites)
        58: 0.60,  # Vyper (Lethal Venom)
        64: 0.55,  # Drifter (Stalker's Mark)
        18: 0.55,  # Mo & Krill (Sand Blast disarm)
        13: 0.45,  # Haze (cannot cast during Sleep, clears Fixation/slows)
        50: 0.30,  # Pocket (Affliction is an ULTIMATE -> NOT purged by Dispel Magic)
        10: 0.35,  # Paradox (Time Wall silence)
        20: 0.45,  # Ivy (Kudzu/Thorns)
        31: 0.30,  # Lash (Flog slow)
        6:  0.25,  # Abrams
        11: 0.25,  # Dynamo
        27: 0.30,  # Yamato
        14: 0.35,  # Holliday
        7:  0.25,  # Wraith
        77: 0.35,  # Apollo (Sigil slow)
        66: 0.30,  # Victor
        35: 0.35,  # Viscous
        8:  0.30,  # McGinnis
        69: 0.30,  # The Doorman
        79: 0.35,  # Rem
        78: 0.35,  # Deadman Danny (Strix mark/shred)
        16: 0.25,  # Calico
    },
    # Divine Barrier: removes ALL NON-STUN debuffs (including non-stun ULTIMATES like
    # Pocket Affliction, Violet Abstract Landscape silence, Nurse Harrow terror, etc.) + barrier.
    "Divine Barrier": {
        50: 0.95,  # Pocket (cleanses non-stun ult Affliction!)
        15: 0.90,  # Bebop (Sticky Bomb)
        25: 0.90,  # Warden (Binding Word root + Flask)
        2:  0.85,  # Seven (Static Charge before stun)
        3:  0.85,  # Vindicta (Stake + Crow)
        1:  0.82,  # Infernus (Afterburn)
        86: 0.85,  # Violet (Abstract Landscape ult silence + Still Life before stun)
        87: 0.82,  # Nurse Harrow (Lurking Terrors ult + Leeches)
        65: 0.82,  # Venator (Snap Trap + Grenade)
        4:  0.80,  # Lady Geist (Malice)
        67: 0.78,  # Paige (Captivating Read root)
        76: 0.78,  # Graves (Grasping Hands root)
        80: 0.78,  # Silver (Entangling Bola)
        88: 0.78,  # Baba (Brew silence/burn + Feed The Birds pre-hex slow)
        85: 0.75,  # Solomon (Rook Battery root)
        52: 0.72,  # Mirage (Djinn's Mark)
        81: 0.72,  # Celeste (Light Eater + Prism silence)
        84: 0.70,  # Rat King (Rat Swarm shred/DoT)
        79: 0.70,  # Rem (Naptime pre-sleep slow/debuff)
        19: 0.65,  # Shiv (Knives bleed)
        17: 0.65,  # Grey Talon (Spirit Snare)
        12: 0.65,  # Kelvin (slows)
        58: 0.60,  # Vyper (Lethal Venom)
        63: 0.58,  # Mina
        64: 0.55,  # Drifter
        18: 0.55,  # Mo & Krill (Sand Blast disarm)
        60: 0.60,  # Sinclair
        78: 0.45,  # Deadman Danny
        10: 0.45,  # Paradox (Time Wall silence)
        20: 0.45,  # Ivy
        13: 0.40,  # Haze
        31: 0.35,  # Lash
        6:  0.30,  # Abrams
        11: 0.30,  # Dynamo
        27: 0.35,  # Yamato
        14: 0.35,  # Holliday
        7:  0.30,  # Wraith
        77: 0.40,  # Apollo
        66: 0.35,  # Victor
        35: 0.35,  # Viscous
        8:  0.30,  # McGinnis
        69: 0.35,  # The Doorman
        16: 0.30,  # Calico
    },
    # Unstoppable: preemptive 5.5s immunity to Stun, Silence, Sleep, Root, Disarm & ult CC chains.
    "Unstoppable": {
        11: 0.98,  # Dynamo (Singularity)
        18: 0.98,  # Mo & Krill (Combo + Sand Blast)
        31: 0.95,  # Lash (Death Slam)
        7:  0.92,  # Wraith (Telekinesis)
        14: 0.92,  # Holliday (Spirit Lasso)
        10: 0.90,  # Paradox (Paradoxical Swap + Time Wall)
        6:  0.88,  # Abrams (Shoulder Charge + Seismic Impact)
        79: 0.88,  # Rem (Naptime 4s sleep)
        69: 0.88,  # The Doorman (Hotel Guest + Luggage Cart)
        78: 0.85,  # Deadman Danny (Close The Deal grab-slam)
        77: 0.85,  # Apollo (Itani Lo Sahn action-lock)
        15: 0.85,  # Bebop (Hook + Uppercut)
        25: 0.82,  # Warden (Binding Word)
        13: 0.80,  # Haze (Sleep Dagger)
        86: 0.80,  # Violet (Still Life stun + Abstract Landscape silence)
        88: 0.80,  # Baba (Feed The Birds hex + Brew silence)
        67: 0.78,  # Paige (Captivating Read + Rallying Charge stun)
        2:  0.75,  # Seven (Static Charge)
        60: 0.75,  # Sinclair (Rabbit Hex)
        65: 0.75,  # Venator (Snap Trap + Gutshot stun)
        85: 0.75,  # Solomon (Rook Battery + Develop Queen stun)
        87: 0.75,  # Nurse Harrow (Lurking Terrors)
        58: 0.72,  # Vyper (Petrifying Bola)
        1:  0.72,  # Infernus (Concussive Combustion stun)
        20: 0.70,  # Ivy (Stone Form stun)
        3:  0.68,  # Vindicta (Stake)
        66: 0.68,  # Victor (Shocking Reanimation stun)
        35: 0.68,  # Viscous (Goo Ball stun)
        76: 0.68,  # Graves (Grasping Hands root)
        80: 0.65,  # Silver (Entangling Bola)
        17: 0.62,  # Grey Talon (Snare + Owl stun)
        81: 0.60,  # Celeste (Dazzling Trick silence)
        12: 0.55,  # Kelvin (Frozen Shelter / slows)
        50: 0.55,  # Pocket (Affliction suppression)
        52: 0.55,  # Mirage (Tornado lift)
        19: 0.35,  # Shiv
        64: 0.40,  # Drifter
        63: 0.40,  # Mina
        16: 0.35,  # Calico
        27: 0.35,  # Yamato
        4:  0.40,  # Lady Geist
        8:  0.40,  # McGinnis
        84: 0.40,  # Rat King
    },
    # Ethereal Shift: Counterspell-like reactive invulnerability dodge of telegraphed ults/bursts.
    "Ethereal Shift": {
        31: 0.95,  # Lash (dodges telegraphed Death Slam)
        15: 0.90,  # Bebop (dodges Sticky Bomb pop + Hyper Beam)
        7:  0.88,  # Wraith (dodges Telekinesis lift)
        2:  0.88,  # Seven (dodges Static Charge + Storm Cloud)
        10: 0.85,  # Paradox (dodges Swap/Carbine burst)
        25: 0.85,  # Warden (dodges Binding Word + Last Stand)
        77: 0.88,  # Apollo (dodges telegraphed Itani Lo Sahn)
        78: 0.85,  # Deadman Danny (dodges Close The Deal / dive bomb)
        13: 0.82,  # Haze (stalls Bullet Dance)
        50: 0.82,  # Pocket (dodges Affliction cast)
        11: 0.80,  # Dynamo (dodges Singularity engage)
        1:  0.80,  # Infernus (dodges Concussive Combustion)
        19: 0.80,  # Shiv (dodges Killing Blow execute)
        4:  0.80,  # Lady Geist (dodges Soul Exchange / Essence Bomb)
        86: 0.80,  # Violet (breaks Still Life channel / dodges burst)
        79: 0.80,  # Rem (dodges Naptime sleep pop)
        88: 0.78,  # Baba (dodges Feed The Birds hex pop)
        17: 0.78,  # Grey Talon (dodges Guided Owl / Charged Shot)
        3:  0.75,  # Vindicta (dodges Assassinate)
        65: 0.75,  # Venator (dodges Ira Domini execute)
        14: 0.75,  # Holliday (dodges Spirit Lasso)
        69: 0.75,  # The Doorman (dodges Hotel Guest)
        18: 0.72,  # Mo & Krill (dodges Combo if reacted)
        6:  0.70,  # Abrams (dodges Seismic Impact / Charge)
        63: 0.70,  # Mina (dodges Nox Nostra)
        66: 0.68,  # Victor (dodges Shocking Reanimation)
        67: 0.68,  # Paige (dodges Rallying Charge)
        58: 0.65,  # Vyper (dodges Petrifying Bola)
        87: 0.65,  # Nurse Harrow (stalls Lurking Terrors)
        27: 0.65,  # Yamato (stalls Shadow Transformation)
        81: 0.65,  # Celeste (dodges Shining Wonder / Radiant Daggers)
        16: 0.60,  # Calico
        85: 0.60,  # Solomon
        60: 0.60,  # Sinclair
        20: 0.55,  # Ivy
        12: 0.55,  # Kelvin
        35: 0.55,  # Viscous
        64: 0.55,  # Drifter
        80: 0.55,  # Silver
        76: 0.55,  # Graves
        52: 0.55,  # Mirage
        84: 0.50,  # Rat King
        8:  0.50,  # McGinnis
    },
    # Cursed Relic: single-target interrupt + Silence + Disarm + item-lock + buff purge.
    "Cursed Relic": {
        19: 0.92,  # Shiv (locks Bloodletting/Killing Blow/Slice)
        13: 0.95,  # Haze (interrupts Bullet Dance + Disarms Fixation)
        31: 0.92,  # Lash (interrupts Death Slam + locks Grapple)
        27: 0.92,  # Yamato (locks Shadow Transformation + abilities)
        50: 0.92,  # Pocket (locks Satchel/Cloak/Affliction)
        16: 0.90,  # Calico (locks Ava/Return to Shadows)
        63: 0.90,  # Mina (locks Sanguine Retreat + gun)
        77: 0.92,  # Apollo (locks Riposte/Advance/Ult)
        6:  0.88,  # Abrams (stops Charge/Siphon/Ult)
        11: 0.90,  # Dynamo (interrupts Singularity + locks QE)
        18: 0.88,  # Mo & Krill (interrupts Combo/Burrow)
        2:  0.88,  # Seven (interrupts Storm Cloud + Power Surge)
        1:  0.85,  # Infernus (stops Dash + gun)
        66: 0.85,  # Victor (locks Jumpstart/Aura)
        78: 0.88,  # Deadman Danny (interrupts Chimera Mk1 + locks grab)
        15: 0.85,  # Bebop (interrupts Hyper Beam + locks combo)
        25: 0.85,  # Warden (locks Last Stand + Disarm)
        4:  0.88,  # Lady Geist (locks Soul Exchange!)
        7:  0.85,  # Wraith (locks Project Mind + Disarm)
        35: 0.85,  # Viscous (locks Cube/Goo Ball)
        80: 0.82,  # Silver (locks Lycan/Disarm)
        64: 0.82,  # Drifter (Disarm + lock)
        65: 0.80,  # Venator (Disarm + lock)
        58: 0.82,  # Vyper (Disarm + lock)
        14: 0.80,  # Holliday (locks Lasso/Bounce)
        10: 0.80,  # Paradox (locks Swap/Carbine)
        3:  0.80,  # Vindicta (Disarm + lock)
        12: 0.80,  # Kelvin (locks Shelter/Ice Path)
        20: 0.80,  # Ivy (locks Stone Form/Air Drop)
        81: 0.80,  # Celeste (locks Prism/Ult + Disarm)
        86: 0.82,  # Violet (interrupts Still Life + locks Abstract)
        87: 0.82,  # Nurse Harrow (interrupts Lurking Terrors)
        79: 0.80,  # Rem (interrupts Naptime + locks Tag Along)
        88: 0.82,  # Baba (interrupts Feed The Birds/Brew)
        17: 0.78,  # Grey Talon
        67: 0.75,  # Paige
        76: 0.75,  # Graves
        69: 0.78,  # The Doorman
        60: 0.75,  # Sinclair
        84: 0.75,  # Rat King
        52: 0.78,  # Mirage
        85: 0.75,  # Solomon
        8:  0.70,  # McGinnis
    },
    # Silence Wave (AoE 3s silence) & Silencer (buildup 2.5s silence + -25% spirit dmg)
    "Silence Wave": {
        50: 0.95, 16: 0.92, 63: 0.92, 77: 0.92, 31: 0.90, 27: 0.90,
        19: 0.88, 11: 0.88, 4:  0.88, 35: 0.85, 6:  0.82, 18: 0.82,
        12: 0.82, 20: 0.80, 15: 0.80, 2:  0.80, 14: 0.80, 10: 0.78,
        86: 0.85, 81: 0.82, 88: 0.82, 79: 0.82, 78: 0.80, 67: 0.80,
        69: 0.80, 60: 0.80, 87: 0.80, 66: 0.78, 85: 0.78, 76: 0.75,
        1:  0.72, 17: 0.72, 7:  0.70, 52: 0.70, 84: 0.70, 25: 0.65,
        65: 0.65, 80: 0.65, 3:  0.60, 64: 0.55, 58: 0.55, 13: 0.55,
        8:  0.50,
    },
    "Silencer": {
        50: 0.82, 16: 0.80, 63: 0.82, 77: 0.82, 31: 0.85, 27: 0.85,
        19: 0.85, 11: 0.85, 4:  0.88, 35: 0.82, 6:  0.82, 18: 0.82,
        12: 0.82, 20: 0.78, 15: 0.85, 2:  0.88, 14: 0.78, 10: 0.75,
        86: 0.85, 81: 0.85, 88: 0.82, 79: 0.78, 78: 0.80, 67: 0.80,
        69: 0.78, 60: 0.78, 87: 0.80, 66: 0.82, 85: 0.78, 76: 0.75,
        1:  0.78, 17: 0.78, 7:  0.75, 52: 0.70, 84: 0.72, 25: 0.68,
        65: 0.65, 80: 0.65, 3:  0.62, 64: 0.55, 58: 0.55, 13: 0.55,
        8:  0.55,
    },
    # Disarming Hex (4.25s Disarm) & Rusted Barrel (35% FR slow)
    "Disarming Hex": {
        13: 0.98, 58: 0.92, 7:  0.90, 1:  0.88, 64: 0.88, 25: 0.85,
        3:  0.85, 8:  0.85, 65: 0.85, 80: 0.85, 52: 0.82, 20: 0.75,
        10: 0.75, 14: 0.75, 76: 0.72, 17: 0.70, 78: 0.70, 2:  0.65,
        87: 0.65, 63: 0.65, 19: 0.60, 81: 0.60, 77: 0.55, 84: 0.55,
        6:  0.50, 27: 0.45, 15: 0.45, 4:  0.45, 86: 0.45, 50: 0.40,
        16: 0.40, 31: 0.35, 11: 0.35, 12: 0.35, 18: 0.35, 35: 0.35,
        66: 0.35, 67: 0.35, 69: 0.35, 79: 0.30, 60: 0.35, 85: 0.35,
        88: 0.35,
    },
    "Rusted Barrel": {
        13: 0.95, 58: 0.90, 7:  0.88, 1:  0.85, 64: 0.85, 25: 0.82,
        3:  0.82, 8:  0.82, 65: 0.82, 80: 0.82, 52: 0.80, 20: 0.72,
        10: 0.70, 14: 0.70, 76: 0.70, 17: 0.65, 78: 0.65, 2:  0.65,
        87: 0.62, 63: 0.62, 19: 0.58, 81: 0.58, 77: 0.50, 84: 0.52,
        6:  0.48, 27: 0.42, 15: 0.42, 4:  0.42, 86: 0.42, 50: 0.38,
        16: 0.38, 31: 0.32, 11: 0.32, 12: 0.32, 18: 0.32, 35: 0.32,
        66: 0.32, 67: 0.32, 69: 0.32, 79: 0.28, 60: 0.32, 85: 0.32,
        88: 0.32,
    },
    # Healbane (AoE anti-heal) & Decay (ST anti-heal + current-HP % DoT)
    "Healbane": {
        6:  0.95, 4:  0.92, 66: 0.92, 18: 0.88, 19: 0.88, 87: 0.90,
        79: 0.88, 11: 0.85, 12: 0.85, 1:  0.82, 67: 0.80, 8:  0.78,
        27: 0.78, 16: 0.75, 63: 0.75, 81: 0.75, 35: 0.75, 25: 0.70,
        31: 0.70, 13: 0.65, 58: 0.65, 20: 0.65, 64: 0.65, 80: 0.65,
        2:  0.60, 7:  0.55, 15: 0.55, 50: 0.55, 77: 0.55, 84: 0.55,
        52: 0.55, 10: 0.50, 14: 0.50, 65: 0.50, 76: 0.50, 78: 0.50,
        86: 0.50, 88: 0.50, 3:  0.45, 17: 0.45, 69: 0.45, 60: 0.45,
        85: 0.45,
    },
    "Decay": {
        6:  0.98, 18: 0.95, 66: 0.95, 19: 0.92, 4:  0.92, 12: 0.88,
        11: 0.85, 87: 0.85, 79: 0.82, 25: 0.82, 1:  0.80, 15: 0.78,
        35: 0.78, 84: 0.78, 27: 0.75, 67: 0.75, 8:  0.75, 16: 0.72,
        63: 0.70, 81: 0.70, 31: 0.70, 80: 0.72, 64: 0.68, 78: 0.68,
        20: 0.65, 13: 0.62, 58: 0.60, 2:  0.60, 7:  0.55, 50: 0.55,
        77: 0.55, 52: 0.55, 10: 0.52, 14: 0.52, 65: 0.55, 76: 0.52,
        86: 0.50, 88: 0.52, 3:  0.42, 17: 0.42, 69: 0.48, 60: 0.45,
        85: 0.48,
    },
}

COUNTER_POTENCY_TABLE: dict[str, dict[int, float]] = {
    item_name: {hid: float(vals.get(hid, 0.0)) for hid in TRAIN_ENEMY_HERO_COUNTS}
    for item_name, vals in _RAW_POTENCY.items()
}


def get_hero_potency(item_name: str, hero_id: int) -> float:
    """Return [0, 1] counter potency of `item_name` against a specific enemy `hero_id`."""
    tbl = COUNTER_POTENCY_TABLE.get(item_name)
    if tbl is None:
        return 0.0
    return float(tbl.get(int(hero_id), 0.0))


def score_draft_potency(item_name: str, enemy_hero_ids: Sequence[int]) -> float:
    """Evaluate [0, 1] counter potency of `item_name` against an explicit 6-enemy draft (v11 hook)."""
    tbl = COUNTER_POTENCY_TABLE.get(item_name)
    if tbl is None or not enemy_hero_ids:
        return 0.0
    pots = sorted((float(tbl.get(int(h), 0.0)) for h in enemy_hero_ids), reverse=True)
    mode = ITEM_TARGETING_MODE.get(item_name, "st_priority")
    p1 = pots[0]
    p2 = pots[1] if len(pots) > 1 else p1
    p3 = pots[2] if len(pots) > 2 else p2
    if mode == "aoe_multi":
        return 0.50 * p1 + 0.35 * p2 + 0.15 * p3
    if mode == "def_any":
        return 0.65 * p1 + 0.35 * p2
    return 0.70 * p1 + 0.30 * p2


def get_lobby_mean_per_hero_potency(item_name: str) -> float:
    """Train pick-rate-weighted mean potency across a random enemy hero: (1/6) * sum_h P(h) * pot(h)."""
    tbl = COUNTER_POTENCY_TABLE.get(item_name)
    if tbl is None:
        return 0.0
    return sum(p * tbl.get(hid, 0.0) for hid, p in TRAIN_ENEMY_PICK_RATES.items()) / 6.0


# Precomputed exact Train-draft (n_train=13,908, < 2026-12-10T00:00:00Z) expectations & p90 tails.
# Populated/verified by verify_train_draft_stats(); fallback uses analytical order-statistic approximation.
TRAIN_DRAFT_STATS: dict[str, tuple[float, float]] = {
    "Slowing Hex": (0.8342, 0.9000),
    "Phantom Strike": (0.8197, 0.9260),
    "Knockdown": (0.8229, 0.9140),
    "Dispel Magic": (0.8408, 0.9325),
    "Divine Barrier": (0.8305, 0.9000),
    "Unstoppable": (0.8972, 0.9590),
    "Ethereal Shift": (0.8705, 0.9255),
    "Cursed Relic": (0.9139, 0.9410),
    "Silence Wave": (0.8716, 0.9100),
    "Silencer": (0.8488, 0.8710),
    "Disarming Hex": (0.8677, 0.9500),
    "Rusted Barrel": (0.8390, 0.9200),
    "Healbane": (0.8261, 0.8955),
    "Decay": (0.8814, 0.9500),
}


def _approx_draft_mean_and_p90(item_name: str) -> tuple[float, float]:
    """Fast deterministic order-statistic fallback from TRAIN_ENEMY_PICK_RATES."""
    tbl = COUNTER_POTENCY_TABLE.get(item_name)
    if tbl is None:
        return 0.0, 0.0
    items = sorted(((tbl[hid], p / 6.0) for hid, p in TRAIN_ENEMY_PICK_RATES.items()), key=lambda x: x[0])
    # Compute exact CDF F(x) for one hero draw, then order stats for 6 i.i.d. draws
    # E[X_(k)] = integral_0^1 (1 - P(X_(k) <= t)) dt over discrete support
    probs = [w for _, w in items]
    vals = [v for v, _ in items]
    n = len(vals)
    cdfs: list[float] = []
    acc = 0.0
    for w in probs:
        acc += w
        cdfs.append(min(1.0, acc))
    # P(top1 <= v_i) = F^6; P(top2 <= v_i) = F^6 + 6*F^5*(1-F); P(top3 <= v_i) = F^6 + 6*F^5*(1-F) + 15*F^4*(1-F)^2
    e1 = e2 = e3 = 0.0
    p90_top1 = vals[-1]
    prev_v = 0.0
    for i, v in enumerate(vals):
        f_prev = cdfs[i - 1] if i > 0 else 0.0
        dv = v - prev_v
        if dv > 0.0:
            q1 = f_prev ** 6
            q2 = q1 + 6.0 * (f_prev ** 5) * (1.0 - f_prev)
            q3 = q2 + 15.0 * (f_prev ** 4) * ((1.0 - f_prev) ** 2)
            e1 += dv * (1.0 - q1)
            e2 += dv * (1.0 - q2)
            e3 += dv * (1.0 - q3)
        prev_v = v
    for i, v in enumerate(vals):
        if (cdfs[i] ** 6) >= 0.90:
            p90_top1 = v
            break
    mode = ITEM_TARGETING_MODE.get(item_name, "st_priority")
    if mode == "aoe_multi":
        mean_v = 0.50 * e1 + 0.35 * e2 + 0.15 * e3
    elif mode == "def_any":
        mean_v = 0.65 * e1 + 0.35 * e2
    else:
        mean_v = 0.70 * e1 + 0.30 * e2
    return round(mean_v, 4), round(p90_top1, 4)


def get_lobby_expected_potency(item_name: str) -> float:
    """Train-weighted lobby-average draft potency for core BillyCombatModel evaluation."""
    if item_name in TRAIN_DRAFT_STATS:
        return TRAIN_DRAFT_STATS[item_name][0]
    return _approx_draft_mean_and_p90(item_name)[0]


def get_flex_tail_profile(item_name: str, top_k: int = 8) -> dict[str, Any]:
    """Return Phase 3K Optional/Flex discovery profile for `item_name`."""
    tbl = COUNTER_POTENCY_TABLE.get(item_name, {})
    mean_v, p90_v = TRAIN_DRAFT_STATS.get(item_name, _approx_draft_mean_and_p90(item_name))
    per_hero_mean = get_lobby_mean_per_hero_potency(item_name)
    ranked = sorted(
        ((hid, HERO_NAMES.get(hid, f"hero_{hid}"), pot, TRAIN_ENEMY_PICK_RATES.get(hid, 0.0))
         for hid, pot in tbl.items()),
        key=lambda x: (x[2], x[3]),
        reverse=True,
    )
    return {
        "item_name": item_name,
        "targeting_mode": ITEM_TARGETING_MODE.get(item_name, "st_priority"),
        "lobby_expected": round(mean_v, 4),
        "lobby_per_hero_mean": round(per_hero_mean, 4),
        "draft_p90": round(p90_v, 4),
        "tail_lift_ratio": round(p90_v / max(mean_v, 1e-6), 4),
        "trigger_heroes": ranked[:top_k],
    }
