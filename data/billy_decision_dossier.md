# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.2 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.2 Physics Architecture (True 6v6 + CC-Lock + Shared-HP-Bar + Zero Vault Leakage)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and a low-weight `51.2k` 12-slot horizon.

## 2. Phantom+ Meta Benchmarks Scored on Identical v7.2 Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.407 (Spi=0.41/Gun=0.40) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=106 (TeamShred=1) | 5s=690 | FEHP=1546 [S:1547/B:1546/G:1544] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.425 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=101 (TeamShred=1) | 5s=669 | FEHP=1765 [S:1721/B:1765/G:1819] | SEHP=1850 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.162 (Spi=1.17/Gun=1.16) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=241 (TeamShred=5) | 5s=1340 | FEHP=4727 [S:4734/B:4730/G:4714] | SEHP=4368 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.184 (Spi=1.18/Gun=1.19) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=276 (TeamShred=6) | 5s=1526 | FEHP=4692 [S:4644/B:4695/G:4743] | SEHP=4246 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.726 (Spi=1.77/Gun=1.70) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=342 (TeamShred=10) | 5s=1843 | FEHP=7347 [S:7610/B:7341/G:7043] | SEHP=6858 | UltR=12.7m | ShredB=19%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.727 (Spi=1.76/Gun=1.70) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=356 (TeamShred=10) | 5s=1712 | FEHP=7408 [S:7602/B:7406/G:7180] | SEHP=6861 | UltR=12.0m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.474 (Spi=2.48/Gun=2.48) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=380 (TeamShred=14) | 5s=1987 | FEHP=11501 [S:11491/B:11507/G:11502] | SEHP=10692 | UltR=21.8m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.570 (Spi=2.57/Gun=2.58) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=375 (TeamShred=11) | 5s=1776 | FEHP=14161 [S:13878/B:14170/G:14486] | SEHP=12561 | UltR=15.5m | ShredB=13%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R1/CG1 @6AP]):** Score=0.474 (Spi=0.47/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=109 (TeamShred=1) | 5s=631 | FEHP=1915 [S:1912/B:1915/G:1918] | SEHP=1818 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.260 (Spi=1.28/Gun=1.25) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=2400/8800/3200 | DPS=197 (TeamShred=5) | 5s=1130 | FEHP=6412 [S:6521/B:6413/G:6281] | SEHP=5507 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.985 (Spi=1.98/Gun=2.00) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=5600/8800/11200 | DPS=369 (TeamShred=16) | 5s=1928 | FEHP=9976 [S:10112/B:9978/G:9810] | SEHP=8436 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Scourge (T4)
- **`late_25.6k` Traj #2:** Score=1.982 (Spi=1.97/Gun=2.01) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=5600/10400/9600 | DPS=354 (TeamShred=15) | 5s=1859 | FEHP=10368 [S:10391/B:10373/G:10331] | SEHP=8761 | UltR=12.0m | ShredB=15%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Scourge (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=2.969 (Spi=2.92/Gun=3.07) | Cost=37,600 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/16800/12800 | DPS=416 (TeamShred=21) | 5s=2106 | FEHP=16267 [S:15943/B:16275/G:16639] | SEHP=14796 | UltR=22.1m | ShredB=15%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`end_38.4k` Traj #2:** Score=2.968 (Spi=2.95/Gun=3.01) | Cost=38,400 | Sl=12 (Act=2) | W/V/S=8000/17600/12800 | DPS=434 (TeamShred=21) | 5s=2192 | FEHP=16159 [S:16316/B:16163/G:15964] | SEHP=14169 | UltR=22.1m | ShredB=15%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.862 (Spi=3.86/Gun=3.88) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=6400/30400/12800 | DPS=422 (TeamShred=22) | 5s=2154 | FEHP=26611 [S:27328/B:26599/G:25771] | SEHP=24359 | UltR=22.1m | ShredB=9%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Bashdown T1 (1 AP) -> Bashdown T2 (3 AP) -> Rising Ram T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R1/CG1 @6AP]):** Score=0.542 (Spi=0.55/Gun=0.54) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=800/2400/1600 | DPS=108 (TeamShred=0) | 5s=651 | FEHP=1968 [S:1981/B:1967/G:1952] | SEHP=1818 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enduring Speed (T2)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.628 (Spi=1.66/Gun=1.61) | Cost=14,400 | Sl=7 (Act=1) | W/V/S=800/8800/4800 | DPS=217 (TeamShred=6) | 5s=1250 | FEHP=6929 [S:7079/B:6927/G:6752] | SEHP=5496 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.873 (Spi=2.89/Gun=2.88) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=800/16800/8000 | DPS=271 (TeamShred=8) | 5s=1457 | FEHP=11260 [S:11302/B:11263/G:11205] | SEHP=9204 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.672 (Spi=4.73/Gun=4.65) | Cost=37,600 (+800 loss) | Sl=11 (Act=1) | W/V/S=800/28800/8000 | DPS=300 (TeamShred=12) | 5s=1493 | FEHP=20418 [S:20761/B:20416/G:20011] | SEHP=15721 | UltR=22.1m | ShredB=0%
    Items: Extended Magazine (T1), Compress Cooldown (T2), Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.448 (Spi=6.45/Gun=6.50) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/33600/9600 | DPS=398 (TeamShred=35) | 5s=2017 | FEHP=26566 [S:26449/B:26616/G:26617] | SEHP=22167 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 256-State AP DAG):** Bashdown T1 (1 AP) -> Bashdown T2 (3 AP) -> Bashdown T3 (8 AP) -> Chain Gang T1 (9 AP) -> Rising Ram T1 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R0/CG0 @6AP]):** Score=0.433 (Spi=0.43/Gun=0.43) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/800/1600 | DPS=114 (TeamShred=1) | 5s=655 | FEHP=1615 [S:1596/B:1615/G:1637] | SEHP=1698 | UltR=12.0m | ShredB=14%
    Items: Melee Lifesteal (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Stalker (T2)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.150 (Spi=1.15/Gun=1.15) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/4800/4800 | DPS=281 (TeamShred=4) | 5s=1546 | FEHP=4396 [S:4364/B:4401/G:4427] | SEHP=4275 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.758 (Spi=1.75/Gun=1.77) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=12800/8000/4800 | DPS=381 (TeamShred=10) | 5s=1954 | FEHP=8276 [S:8190/B:8283/G:8368] | SEHP=8376 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.466 (Spi=2.42/Gun=2.56) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=12800/14400/11200 | DPS=482 (TeamShred=14) | 5s=2443 | FEHP=13196 [S:12668/B:13200/G:13822] | SEHP=13284 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.060 (Spi=3.01/Gun=3.15) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/11200 | DPS=477 (TeamShred=15) | 5s=2381 | FEHP=22816 [S:22199/B:22830/G:23531] | SEHP=23044 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Spirit Resilience (+Enchanter's Emblem) | -0.8% | binary | +3.3% | -5.9% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Spirit Resilience (+Enchanter's Emblem) | -2.8% | Sus:-1.0% | +4.6% | -9.5% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Spirit Resilience (+Enchanter's Emblem) | -3.0% | Gun:+2.0% | +2.3% | -6.9% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Spirit Resilience (+Enchanter's Emblem) | -3.1% | binary | +8.5% | -12.1% | +4.8k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Spirit Resilience | -4.4% | binary | +1.6% | -10.0% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Greater Expansion | T3 spi | Spirit Resilience | -5.9% | binary | +9.9% | -17.9% | +4.8k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Majestic Leap | T3 vit | Spirit Resilience | -6.2% | binary | +0.8% | -14.2% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Spirit Resilience | -6.9% | Sus:-5.3% | +18.7% | -20.7% | +4.8k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Spirit Resilience | -8.5% | Gun:+0.2% | +0.7% | -13.3% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Spirit Resilience | -8.6% | binary | +1.1% | -18.3% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Spirit Resilience | -9.1% | binary | +10.4% | -20.1% | +4.8k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Spirit Resilience | -9.2% | Sus:-8.5% | +17.2% | -23.2% | +4.8k W | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Spirit Resilience | -9.5% | binary | +9.0% | -20.6% | +4.8k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Spirit Resilience | -10.5% | Spi:-15.3% | +1.7% | -18.1% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Metal Skin | T3 vit | Bullet Resilience | -11.0% | Gun:-12.7% | -5.9% | -3.0% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Debuff Reducer | T2 vit | Bullet Resist Shredder | -0.2% | binary | -4.2% | +1.9% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Bullet Resist Shredder | -2.1% | Sus:-1.2% | -2.4% | -3.1% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Bullet Resist Shredder + Hunter's Aura (+Battle Vest) | -3.6% | binary | -12.3% | -2.1% | BREAKS 4.8k W | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Return Fire | T2 vit | Bullet Resist Shredder | -3.6% | Gun:-3.5% | -5.0% | +0.3% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Bullet Resist Shredder + Hunter's Aura (+Battle Vest) | -4.1% | Sus:-3.7% | -2.3% | -6.0% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -4.3% | binary | -3.6% | -3.8% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Extended Magazine + Scourge (+Swift Striker) | -4.7% | binary | -14.4% | -4.6% | OK | 400 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Spellbreaker | T4 vit | Scourge | -5.0% | Spi:-2.9% | -21.0% | +10.4% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Decay | T3 spi | Extended Magazine + Scourge (+Enchanter's Emblem) | -5.4% | Sus:-6.8% | -12.2% | -6.3% | OK | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Stamina Mastery | T3 vit | Hunter's Aura | -5.6% | binary | -9.9% | -6.3% | BREAKS 4.8k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Bullet Resist Shredder + Hunter's Aura (+Battle Vest) | -5.6% | binary | -11.4% | -0.5% | BREAKS 4.8k W | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Unstoppable | T4 vit | Scourge | -5.9% | binary | -19.2% | -3.4% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Majestic Leap | T3 vit | Hunter's Aura | -6.3% | binary | -10.2% | -2.6% | BREAKS 4.8k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Hunter's Aura | -6.5% | Gun:-7.2% | -10.2% | +0.6% | BREAKS 4.8k W | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Witchmail | T4 vit | Scourge | -6.9% | Spi:-5.2% | -17.5% | -1.7% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Counterspell | T3 vit | Hunter's Aura | -7.6% | Spi:-5.6% | -9.4% | -6.5% | BREAKS 4.8k W | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Focus Lens | T4 spi | Scourge + Bullet Resist Shredder (+Enchanter's Emblem) | -8.2% | Spi:-6.8% | -9.9% | -8.9% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Inhibitor | T4 vit | Scourge | -8.5% | Gun:-6.2% | -19.3% | -2.0% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Knockdown | T3 spi | Extended Magazine + Scourge (+Enchanter's Emblem) | -8.8% | binary | -20.3% | -6.2% | OK | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Plated Armor | T4 vit | Scourge + Bullet Resist Shredder (+Enchanter's Emblem) | -9.7% | Gun:-5.9% | -29.6% | +12.0% | BREAKS 4.8k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Metal Skin | T3 vit | Bullet Resist Shredder + Hunter's Aura (+Enchanter's Emblem) | -9.7% | Gun:-11.2% | -18.5% | +14.1% | BREAKS 4.8k W | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Crippling Headshot | T4 wea | Scourge | -10.1% | Sus:-9.6% | -8.5% | -13.3% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Scourge | -10.2% | binary | -21.5% | -2.3% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Scourge | -10.2% | binary | -21.1% | -5.5% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Scourge + Bullet Resist Shredder (+Enchanter's Emblem) | -10.2% | binary | -19.8% | -8.1% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Phantom Strike | T4 vit | Scourge | -11.4% | binary | -13.7% | -13.7% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Scourge | -12.8% | Spi:-13.3% | -17.4% | -11.1% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Scourge + Bullet Resist Shredder (+Enchanter's Emblem) | -15.3% | binary | -22.9% | -11.3% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge + Bullet Resist Shredder (+Enchanter's Emblem) | -15.3% | binary | -22.9% | -11.3% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge + Bullet Resist Shredder (+Enchanter's Emblem) | -17.2% | binary | -26.9% | -11.3% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Debuff Reducer | -1.5% | Sus:-0.6% | +2.6% | -5.3% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.1% | Spi:+4.5% | -0.2% | -4.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Enchanter's Emblem + Juggernaut (+Enduring Speed) | -3.3% | Spi:+1.8% | +4.4% | -13.9% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Debuff Reducer | -3.7% | Gun:-2.4% | -0.5% | -2.7% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Greater Expansion | -3.8% | Sus:-3.3% | +7.1% | -4.5% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Debuff Reducer + Escalating Resilience (+Bullet Resist Shredder) | -3.8% | binary | -2.3% | -0.1% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Greater Expansion | -4.1% | binary | +0.9% | +0.8% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Decay | T3 spi | Greater Expansion | -4.2% | Sus:-3.2% | +7.9% | -2.9% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Inhibitor | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -4.6% | Gun:-9.2% | +2.2% | -12.2% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -4.7% | binary | +1.1% | -12.6% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Plated Armor | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -4.8% | Gun:-4.4% | -1.4% | -5.2% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Stamina Mastery | T3 vit | Debuff Reducer + Escalating Resilience (+Bullet Resist Shredder) | -5.4% | binary | -2.7% | -7.6% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Slowing Hex | T2 spi | Debuff Reducer | -5.9% | binary | -1.0% | -8.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Debuff Reducer + Escalating Resilience (+Bullet Resist Shredder) | -5.9% | binary | -2.9% | -4.0% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Debuff Reducer + Escalating Resilience (+Bullet Resist Shredder) | -6.3% | Gun:-5.9% | -2.9% | -2.0% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Indomitable | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -6.4% | binary | -0.4% | -12.7% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Counterspell | T3 vit | Debuff Reducer + Escalating Resilience (+Bullet Resist Shredder) | -6.4% | Spi:-5.7% | -1.9% | -7.8% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Greater Expansion | -7.0% | binary | -1.0% | -2.8% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Focus Lens | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -7.7% | Spi:-4.1% | +16.8% | -23.6% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Crippling Headshot | T4 wea | Debuff Reducer + Juggernaut (+Enduring Speed) | -7.9% | Sus:-7.3% | +12.5% | -23.7% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -8.0% | binary | -0.2% | -15.4% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -8.4% | binary | +3.0% | -21.9% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Metal Skin | T3 vit | Debuff Reducer + Escalating Resilience (+Bullet Resist Shredder) | -9.1% | Gun:-6.7% | -6.8% | +4.7% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Phantom Strike | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -9.5% | binary | +7.0% | -22.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Enchanter's Emblem + Juggernaut (+Enduring Speed) | -11.4% | Spi:-8.7% | +0.9% | -22.9% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -14.8% | binary | +0.1% | -25.6% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -14.8% | binary | +0.1% | -25.6% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -16.8% | binary | -5.2% | -25.6% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Healbane | T2 vit | Compress Cooldown | -2.1% | Sus:-1.2% | +1.7% | +0.8% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Scourge | T4 spi | Colossus + Extended Magazine | -2.5% | Spi:-0.7% | +24.2% | -10.8% | OK | 800 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Unstoppable | T4 vit | Spellbreaker | -2.9% | binary | +2.2% | -10.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Compress Cooldown | -3.6% | Gun:-2.5% | -2.5% | +3.7% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Witchmail | T4 vit | Colossus + Extended Magazine | -4.3% | Spi:+0.4% | -0.4% | -10.1% | OK | 800 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Slowing Hex | T2 spi | Compress Cooldown | -4.9% | binary | -1.1% | +0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Battle Vest + Compress Cooldown | -5.9% | binary | -3.5% | -0.1% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Plated Armor | T4 vit | Colossus + Extended Magazine | -5.9% | Gun:+0.4% | -8.5% | -2.2% | OK | 800 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Superior Duration | T3 spi | Battle Vest + Compress Cooldown | -6.0% | binary | +1.6% | -4.9% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Battle Vest + Compress Cooldown | -6.5% | Gun:-6.9% | -4.4% | +0.6% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Battle Vest + Compress Cooldown | -6.8% | binary | -4.1% | -6.3% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Debuff Reducer | T2 vit | Spellbreaker (+Stalker) | -7.0% | binary | +9.5% | -18.1% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Divine Barrier | T4 vit | Colossus + Extended Magazine | -7.4% | binary | -7.0% | -12.1% | OK | 800 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Indomitable | T4 vit | Colossus + Extended Magazine | -7.4% | binary | -7.2% | -8.5% | OK | 800 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Majestic Leap | T3 vit | Battle Vest + Compress Cooldown | -7.6% | binary | -4.3% | -3.3% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Colossus (+Stalker) | -7.6% | Sus:-7.5% | +19.0% | -19.6% | OK | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Battle Vest + Compress Cooldown | -7.7% | Sus:-7.3% | +8.0% | -10.4% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Transcendent Cooldown | T4 spi | Colossus + Extended Magazine + upg:Compress Cooldown (+Stalker) | -8.0% | binary | +8.6% | -18.0% | OK | 800 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Counterspell | T3 vit | Battle Vest + Compress Cooldown | -8.5% | Spi:-6.1% | -3.0% | -6.8% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Metal Skin | T3 vit | Battle Vest + Compress Cooldown | -8.6% | Gun:-7.0% | -8.6% | +9.0% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Crippling Headshot | T4 wea | Colossus + Extended Magazine | -8.9% | Sus:-8.4% | +19.1% | -19.8% | +4.8k W | 800 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Knockdown | T3 spi | Colossus (+Stalker) | -8.9% | binary | +6.9% | -19.6% | OK | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Inhibitor | T4 vit | Colossus + Extended Magazine | -9.2% | Gun:-8.7% | -4.1% | -12.1% | OK | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Phantom Strike | T4 vit | Colossus + Extended Magazine | -10.9% | binary | +2.6% | -19.1% | OK | 800 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Focus Lens | T4 spi | Colossus + Extended Magazine | -11.6% | Spi:-11.6% | +9.5% | -20.8% | OK | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Silencer | T4 wea | Colossus + Extended Magazine | -11.9% | Spi:-10.8% | +2.8% | -18.6% | +4.8k W | 800 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Colossus + Extended Magazine | -15.9% | binary | -6.3% | -21.8% | OK | 800 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Colossus + Extended Magazine | -15.9% | binary | -6.3% | -21.8% | OK | 800 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Colossus + Extended Magazine | -17.2% | binary | -11.2% | -21.8% | OK | 800 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |