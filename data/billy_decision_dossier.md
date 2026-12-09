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
- **Optimal Ability Order (Exact 256-State AP DAG):** Bashdown T1 (1 AP) -> Bashdown T2 (3 AP) -> Bashdown T3 (8 AP) -> Chain Gang T1 (9 AP) -> Blasted T1 (10 AP) -> Blasted T2 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R0/CG0 @6AP]):** Score=0.424 (Spi=0.42/Gun=0.43) | Cost=4,800 | Sl=3 (Act=1) | W/V/S=1600/1600/1600 | DPS=104 (TeamShred=1) | 5s=664 | FEHP=1703 [S:1673/B:1703/G:1738] | SEHP=1736 | UltR=12.0m | ShredB=6%
    Items: Cold Front (T2), Battle Vest (T2), Stalker (T2)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.295 (Spi=1.30/Gun=1.30) | Cost=14,400 | Sl=6 (Act=1) | W/V/S=1600/8000/4800 | DPS=218 (TeamShred=5) | 5s=1284 | FEHP=6614 [S:6634/B:6618/G:6584] | SEHP=5735 | UltR=12.0m | ShredB=6%
    Items: Cold Front (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.945 (Spi=1.93/Gun=1.97) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=8000/9600/8000 | DPS=338 (TeamShred=15) | 5s=1769 | FEHP=9250 [S:9135/B:9256/G:9378] | SEHP=8121 | UltR=15.6m | ShredB=15%
    Items: Cold Front (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=2.929 (Spi=2.89/Gun=3.01) | Cost=38,400 | Sl=12 (Act=2) | W/V/S=8000/16000/14400 | DPS=446 (TeamShred=21) | 5s=2255 | FEHP=15607 [S:15284/B:15615/G:15980] | SEHP=13520 | UltR=22.1m | ShredB=15%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.845 (Spi=3.82/Gun=3.92) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=2) | W/V/S=6400/28800/12800 | DPS=421 (TeamShred=22) | 5s=2145 | FEHP=27486 [S:27649/B:27494/G:27275] | SEHP=24355 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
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
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Bashdown T3 (9 AP) -> Blasted T1 (10 AP) -> Blasted T2 (12 AP) -> Chain Gang T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R1/CG0 @6AP]):** Score=0.446 (Spi=0.45/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/800/1600 | DPS=119 (TeamShred=1) | 5s=708 | FEHP=1615 [S:1596/B:1615/G:1637] | SEHP=1698 | UltR=12.0m | ShredB=14%
    Items: Melee Lifesteal (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Stalker (T2)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.150 (Spi=1.15/Gun=1.15) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/4800/4800 | DPS=281 (TeamShred=4) | 5s=1546 | FEHP=4396 [S:4364/B:4401/G:4427] | SEHP=4275 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.758 (Spi=1.75/Gun=1.77) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=12800/8000/4800 | DPS=381 (TeamShred=10) | 5s=1954 | FEHP=8276 [S:8190/B:8283/G:8368] | SEHP=8376 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.466 (Spi=2.42/Gun=2.56) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=12800/14400/11200 | DPS=482 (TeamShred=14) | 5s=2443 | FEHP=13196 [S:12668/B:13200/G:13822] | SEHP=13284 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.060 (Spi=3.01/Gun=3.15) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/11200 | DPS=477 (TeamShred=15) | 5s=2381 | FEHP=22816 [S:22199/B:22830/G:23531] | SEHP=23044 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Branch (Skills[B2/Bl0/R1/CG1 @6AP], +15.0% vs Blind in `spirit_skew`):** Score=0.477 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=800/2400/1600 | DPS=102 (TeamShred=-0) | 5s=625 | FEHP=2200 [S:2200/B:2200/G:2200] | SEHP=2089 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +5.5% vs Blind in `spirit_skew`):** Score=1.377 (Spi=1.38/Gun=1.38) | Cost=14,400 | Sl=9 (Act=1) | W/V/S=1600/8000/4800 | DPS=208 (TeamShred=6) | 5s=1217 | FEHP=6576 [S:6576/B:6576/G:6576] | SEHP=5678 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extra Stamina (T1), Extended Magazine (T1), Monster Rounds (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +4.8% vs Blind in `spirit_skew`):** Score=2.021 (Spi=2.02/Gun=2.02) | Cost=24,800 (+800 loss) | Sl=10 (Act=2) | W/V/S=4800/8800/11200 | DPS=358 (TeamShred=10) | 5s=1897 | FEHP=10241 [S:10241/B:10241/G:10241] | SEHP=9082 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +1.0% vs Blind in `spirit_skew`):** Score=2.903 (Spi=2.90/Gun=2.90) | Cost=36,000 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/16800/12800 | DPS=402 (TeamShred=14) | 5s=2029 | FEHP=16990 [S:16990/B:16990/G:16990] | SEHP=15115 | UltR=15.6m | ShredB=6%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Spellbreaker (T4)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +1.9% vs Blind in `spirit_skew`):** Score=3.882 (Spi=3.88/Gun=3.88) | Cost=48,000 (+2,800 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/12800 | DPS=465 (TeamShred=23) | 5s=2382 | FEHP=23613 [S:23613/B:23613/G:23613] | SEHP=21172 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Spirit Rend (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Branch (Skills[B2/Bl0/R1/CG1 @6AP], +12.5% vs Blind in `gun_skew`):** Score=0.481 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=104 (TeamShred=1) | 5s=619 | FEHP=2145 [S:2145/B:2145/G:2145] | SEHP=2035 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +4.3% vs Blind in `gun_skew`):** Score=1.349 (Spi=1.35/Gun=1.35) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=2400/7200/4800 | DPS=227 (TeamShred=6) | 5s=1320 | FEHP=6500 [S:6500/B:6500/G:6500] | SEHP=5633 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +5.6% vs Blind in `gun_skew`):** Score=2.092 (Spi=2.09/Gun=2.09) | Cost=24,800 (+400 loss) | Sl=10 (Act=1) | W/V/S=4800/13600/6400 | DPS=312 (TeamShred=21) | 5s=1691 | FEHP=12013 [S:12013/B:12013/G:12013] | SEHP=10614 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +4.0% vs Blind in `gun_skew`):** Score=3.165 (Spi=3.17/Gun=3.17) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=9600/16000/11200 | DPS=465 (TeamShred=29) | 5s=2358 | FEHP=18334 [S:18334/B:18334/G:18334] | SEHP=17617 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +2.8% vs Blind in `gun_skew`):** Score=4.049 (Spi=4.05/Gun=4.05) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=6400/27200/14400 | DPS=427 (TeamShred=30) | 5s=2167 | FEHP=28967 [S:28967/B:28967/G:28967] | SEHP=27522 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Plated Armor (T4), Spellbreaker (T4)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Spirit Resilience (+Enduring Speed) | -6.7% | Gun:+2.1% | +3.6% | -15.5% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Spirit Resilience (+Enchanter's Emblem) | -1.0% | binary | +3.3% | -5.9% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Warp Stone | T3 vit | Spirit Resilience | -10.1% | Gun:-1.4% | +1.3% | -14.4% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Spirit Resilience | -12.7% | Gun:-1.6% | -4.4% | -9.0% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Healbane | T2 vit | Spirit Resilience (+Enchanter's Emblem) | -3.3% | Sus:-1.7% | +4.4% | -9.8% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Spirit Resilience | -5.9% | binary | +1.7% | -10.2% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Counterspell | T3 vit | Bullet Resilience | -12.6% | Spi:-6.1% | +1.6% | -20.1% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Slowing Hex | T2 spi | Spirit Resilience (+Enchanter's Emblem) | -6.6% | binary | +4.3% | -12.9% | -8.0k V | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Spirit Resilience | -7.3% | binary | +1.6% | -14.5% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Spirit Resilience | -8.0% | binary | +2.8% | -18.9% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Greater Expansion | T3 spi | Spirit Resilience | -8.1% | binary | +5.6% | -18.9% | -8.0k V, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Spirit Resilience | -10.6% | Sus:-9.2% | +13.7% | -21.7% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Spirit Resilience | -10.1% | Sus:-9.4% | +16.6% | -24.0% | +4.8k W, -8.0k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Spirit Resilience | -11.4% | binary | +6.0% | -21.5% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Spirit Resilience | -12.9% | binary | +4.7% | -21.6% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Debuff Reducer | T2 vit | Weighted Shots + Enduring Speed (+Lifestrike) | +0.5% | binary | -8.1% | +9.6% | -8.0k W, +11.2k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Scourge | T4 spi | Greater Expansion + Hunter's Aura | -2.6% | Spi:+0.5% | +11.0% | +1.9% | -8.0k W, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Warp Stone | T3 vit | Greater Expansion + Weighted Shots (+Escalating Resilience) | -5.9% | Gun:-0.2% | -8.0% | +6.4% | +11.2k V, -8.0k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Spellbreaker | T4 vit | Greater Expansion + Weighted Shots | -3.0% | Spi:-0.3% | -13.6% | +23.8% | -8.0k W, +16.0k V, -8.0k S | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Return Fire | T2 vit | Greater Expansion + Enduring Speed (+Escalating Resilience) | -5.5% | Gun:-0.5% | +0.3% | +2.4% | +11.2k W, -8.0k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Greater Expansion + Enduring Speed (+Lifestrike) | -2.1% | Sus:-1.2% | +0.2% | +2.2% | +11.2k V, -8.0k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Plated Armor | T4 vit | Greater Expansion + Weighted Shots | -8.2% | Gun:-1.5% | -15.1% | +14.7% | -8.0k W, +16.0k V, -8.0k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Dispel Magic | T3 vit | Greater Expansion + Weighted Shots (+Escalating Resilience) | -1.7% | binary | -7.0% | +11.4% | +11.2k V, -8.0k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Greater Expansion + Enduring Speed (+Enchanter's Emblem) | -2.6% | Sus:-1.7% | +7.0% | +3.7% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Witchmail | T4 vit | Greater Expansion + Hunter's Aura | -6.8% | Spi:-1.8% | -8.1% | +3.0% | -8.0k W, +16.0k V, -8.0k S | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Toxic Bullets | T3 wea | Weighted Shots + Enduring Speed (+Debuff Reducer) | -2.6% | Sus:-2.1% | -0.3% | +0.7% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Stamina Mastery | T3 vit | Greater Expansion + Enduring Speed (+Enchanter's Emblem) | -2.2% | binary | -3.2% | +5.4% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Greater Expansion + Enduring Speed (+Enchanter's Emblem) | -2.7% | binary | -0.2% | +7.4% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Counterspell | T3 vit | Hunter's Aura + Enduring Speed (+Enchanter's Emblem) | -7.3% | Spi:-3.1% | -9.3% | -0.5% | -8.0k W, +11.2k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Metal Skin | T3 vit | Greater Expansion + Enduring Speed (+Bullet Resist Shredder) | -9.1% | Gun:-3.2% | -5.3% | +11.7% | +11.2k V, -8.0k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Greater Expansion + Enduring Speed (+Enchanter's Emblem) | -3.2% | binary | -3.9% | +10.0% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Slowing Hex | T2 spi | Greater Expansion + Enduring Speed (+Lifestrike) | -4.4% | binary | -1.2% | +1.4% | +11.2k V, -8.0k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Inhibitor | T4 vit | Greater Expansion + Weighted Shots | -6.5% | Gun:-5.0% | -11.5% | +9.5% | -8.0k W, +16.0k V, -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Unstoppable | T4 vit | Greater Expansion + Weighted Shots | -5.7% | binary | -11.9% | +8.4% | -8.0k W, +16.0k V, -8.0k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Knockdown | T3 spi | Greater Expansion + Enduring Speed (+Enchanter's Emblem) | -5.7% | binary | -1.9% | +3.8% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Focus Lens | T4 spi | Greater Expansion + Hunter's Aura | -9.7% | Spi:-8.4% | +6.9% | -10.9% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Indomitable | T4 vit | Greater Expansion + Weighted Shots | -8.4% | binary | -13.9% | +9.0% | -8.0k W, +16.0k V, -8.0k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Crippling Headshot | T4 wea | Greater Expansion + Weighted Shots | -9.0% | Sus:-8.5% | +0.8% | -5.4% | +11.2k W, -8.0k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Greater Expansion + Weighted Shots | -9.6% | binary | -6.6% | -4.5% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Greater Expansion + Weighted Shots | -10.0% | binary | -13.8% | +5.8% | -8.0k W, +16.0k V, -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Hunter's Aura + Weighted Shots | -13.5% | Spi:-10.4% | -13.7% | -8.3% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Greater Expansion + Weighted Shots | -11.2% | binary | -5.8% | -3.7% | -8.0k W, +16.0k V, -8.0k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Greater Expansion + Weighted Shots | -15.9% | binary | -10.2% | -7.9% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Greater Expansion + Weighted Shots | -15.9% | binary | -10.2% | -7.9% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Greater Expansion + Weighted Shots | -17.9% | binary | -14.9% | -7.9% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -3.7% | Spi:+2.3% | -0.2% | -4.6% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -4.0% | Spi:+1.3% | +4.2% | -13.8% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Plated Armor | T4 vit | Scourge | -6.3% | Gun:+1.0% | -19.1% | +3.3% | +22.4k V, -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Return Fire | T2 vit | Enchanter's Emblem | -4.5% | Gun:-1.2% | -0.4% | -4.5% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Enchanter's Emblem | -2.2% | Sus:-1.3% | +2.6% | -6.8% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -1.5% | binary | -0.1% | -2.6% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Inhibitor | T4 vit | Enchanter's Emblem + Scourge (+Debuff Reducer) | -5.9% | Gun:-1.7% | -15.5% | -4.0% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Warp Stone | T3 vit | Scourge + Cold Front (+Escalating Resilience) | -9.4% | Gun:-2.8% | -18.6% | -7.2% | +11.2k W, -11.2k S | 800 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Juggernaut + Cold Front (+Lifestrike) | -7.0% | Spi:-3.8% | -1.7% | -15.3% | OK | 1600 | -4.51% (12.2%) | Skill-check parry cleanse |
| Stamina Mastery | T3 vit | Juggernaut + Cold Front (+Escalating Resilience) | -4.4% | binary | +1.5% | -15.7% | +11.2k W, -16.0k V | 1600 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Dispel Magic | T3 vit | Juggernaut + Cold Front (+Escalating Resilience) | -4.4% | binary | +0.1% | -9.5% | +11.2k W, -16.0k V | 1600 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Juggernaut + Cold Front (+Lifestrike) | -5.4% | Sus:-4.5% | +7.2% | -16.7% | -16.0k V, +16.0k S | 1600 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Scourge + Cold Front (+Lifestrike) | -10.7% | Gun:-4.6% | -24.0% | +1.8% | +22.4k V, -11.2k S | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Toxic Bullets | T3 wea | Juggernaut + Cold Front (+Lifestrike) | -5.1% | Sus:-4.6% | +6.5% | -18.1% | +11.2k W, -16.0k V | 1600 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Juggernaut + Cold Front (+Lifestrike) | -4.8% | binary | +0.8% | -13.2% | -16.0k V, +16.0k S | 1600 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Majestic Leap | T3 vit | Juggernaut + Cold Front (+Escalating Resilience) | -5.6% | binary | +0.4% | -12.3% | +11.2k W, -16.0k V | 1600 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Unstoppable | T4 vit | Scourge | -5.7% | binary | -17.1% | -2.1% | +22.4k V, -11.2k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Focus Lens | T4 spi | Hunter's Aura + Juggernaut (+Enduring Speed) | -12.0% | Spi:-5.8% | +9.0% | -25.9% | -8.0k W, -16.0k V, +16.0k S | 1600 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Slowing Hex | T2 spi | Enchanter's Emblem | -5.9% | binary | +0.6% | -9.5% | -16.0k V, +16.0k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Indomitable | T4 vit | Scourge | -6.4% | binary | -18.2% | -0.8% | +22.4k V, -11.2k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Crippling Headshot | T4 wea | Scourge | -7.1% | Sus:-6.5% | -7.0% | -12.4% | +11.2k W, -11.2k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Knockdown | T3 spi | Juggernaut + Cold Front (+Lifestrike) | -8.1% | binary | -1.1% | -16.6% | -16.0k V, +16.0k S | 1600 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Weighted Shots + Juggernaut (+Enduring Speed) | -12.2% | Spi:-8.1% | -4.0% | -19.3% | +11.2k W, -16.0k V | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Transcendent Cooldown | T4 spi | Scourge | -8.3% | binary | -15.4% | -11.6% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Scourge | -8.4% | binary | -18.2% | -4.1% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Scourge | -9.6% | binary | -11.7% | -11.6% | +22.4k V, -11.2k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge | -14.3% | binary | -17.8% | -14.7% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -14.3% | binary | -17.8% | -14.7% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -16.3% | binary | -22.0% | -14.7% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -5.8% | Gun:+5.8% | -3.4% | -1.8% | -8.0k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Colossus + Compress Cooldown (+Cold Front) | -3.6% | Spi:+1.5% | +8.8% | -8.5% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Warp Stone | T3 vit | Spellbreaker + Extended Magazine (+Escalating Resilience) | -9.0% | Gun:+0.7% | +2.1% | -15.4% | -28.8k V | 800 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Return Fire | T2 vit | Spellbreaker (+Hunter's Aura) | -9.6% | Gun:-0.6% | +9.3% | -17.5% | -28.8k V | 800 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Scourge | T4 spi | Colossus + Extended Magazine | -2.5% | Spi:-0.8% | +24.2% | -10.8% | -28.8k V, +11.2k S | 800 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Compress Cooldown | -2.1% | Sus:-1.2% | +1.7% | +0.8% | -8.0k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Metal Skin | T3 vit | Spellbreaker + Extended Magazine (+Escalating Resilience) | -12.8% | Gun:-1.2% | -2.7% | -11.2% | -28.8k V | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Inhibitor | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -7.7% | Gun:-2.8% | +1.0% | -9.6% | -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Unstoppable | T4 vit | Spellbreaker | -2.9% | binary | +2.2% | -10.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Dispel Magic | T3 vit | Colossus + Extended Magazine (+Escalating Resilience) | -3.5% | binary | +0.1% | -8.6% | -28.8k V | 400 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Colossus + Extended Magazine (+Escalating Resilience) | -4.8% | Sus:-4.0% | +13.7% | -15.1% | -28.8k V, +11.2k S | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Colossus + Extended Magazine (+Escalating Resilience) | -4.9% | Sus:-4.6% | +17.4% | -16.6% | +4.8k W, -28.8k V | 400 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Slowing Hex | T2 spi | Compress Cooldown | -4.9% | binary | -1.1% | +0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Debuff Reducer | T2 vit | Spellbreaker (+Hunter's Aura) | -5.0% | binary | +10.4% | -14.3% | -28.8k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Superior Duration | T3 spi | Colossus + Extended Magazine (+Escalating Resilience) | -5.0% | binary | +5.6% | -12.0% | -28.8k V, +11.2k S | 400 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Indomitable | T4 vit | Spellbreaker + Battle Vest (+Debuff Reducer) | -5.3% | binary | +0.1% | -11.8% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Spellbreaker + upg:Compress Cooldown (+Debuff Reducer) | -5.3% | binary | +6.6% | -14.7% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Majestic Leap | T3 vit | Colossus + Extended Magazine (+Escalating Resilience) | -5.7% | binary | -0.7% | -11.9% | -28.8k V | 400 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Counterspell | T3 vit | Battle Vest + Compress Cooldown | -8.5% | Spi:-6.1% | -3.0% | -6.8% | -8.0k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Colossus + Extended Magazine (+Escalating Resilience) | -6.2% | binary | +1.7% | -15.0% | -28.8k V, +11.2k S | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Colossus + Extended Magazine (+Escalating Resilience) | -6.6% | binary | -0.4% | -15.3% | -28.8k V | 400 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Crippling Headshot | T4 wea | Spellbreaker + Battle Vest (+Debuff Reducer) | -7.3% | Sus:-6.9% | +24.9% | -22.4% | +4.8k W, -28.8k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Spellbreaker + Battle Vest (+Debuff Reducer) | -7.1% | binary | +0.4% | -15.7% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Spellbreaker + Battle Vest (+Debuff Reducer) | -10.5% | binary | +9.9% | -21.8% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Spellbreaker + Battle Vest (+Debuff Reducer) | -9.7% | Spi:-10.6% | +8.1% | -20.7% | +4.8k W, -28.8k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Focus Lens | T4 spi | Colossus + Extended Magazine | -11.6% | Spi:-11.7% | +9.5% | -20.8% | -28.8k V, +11.2k S | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Ethereal Shift | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -14.9% | binary | +1.0% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -14.9% | binary | +1.0% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -16.1% | binary | -4.3% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |