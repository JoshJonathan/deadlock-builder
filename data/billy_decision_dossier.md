# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 3 core archetypes and 2 draft branches, producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.442 (Spi=0.44/Gun=0.44) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=116 (TeamShred=1) | 5s=729 | FEHP=1656 [S:1657/B:1656/G:1653] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.449 (Spi=0.45/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=106 (TeamShred=1) | 5s=646 | FEHP=1891 [S:1843/B:1891/G:1948] | SEHP=1850 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.165 (Spi=1.17/Gun=1.16) | Cost=14,400 (+300 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=261 (TeamShred=5) | 5s=1491 | FEHP=4512 [S:4519/B:4515/G:4498] | SEHP=4089 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.244 (Spi=1.24/Gun=1.25) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=301 (TeamShred=6) | 5s=1713 | FEHP=4733 [S:4686/B:4737/G:4783] | SEHP=4322 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.760 (Spi=1.81/Gun=1.73) | Cost=25,600 (+700 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=383 (TeamShred=10) | 5s=2121 | FEHP=7016 [S:7268/B:7011/G:6724] | SEHP=6428 | UltR=12.7m | ShredB=19%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.803 (Spi=1.85/Gun=1.78) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=409 (TeamShred=10) | 5s=2028 | FEHP=7199 [S:7389/B:7197/G:6975] | SEHP=6604 | UltR=12.0m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.562 (Spi=2.57/Gun=2.56) | Cost=38,400 (+850 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=429 (TeamShred=14) | 5s=2315 | FEHP=11092 [S:11086/B:11098/G:11087] | SEHP=10125 | UltR=23.2m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.749 (Spi=2.75/Gun=2.76) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=440 (TeamShred=11) | 5s=2151 | FEHP=13960 [S:13687/B:13969/G:14271] | SEHP=12277 | UltR=17.0m | ShredB=13%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0842):** early_4.8k=0.1423 (Fl=133g) | mid_14.4k=0.0833 (Fl=829g) | late_25.6k=0.0721 (Fl=1386g) | end_38.4k=0.0654 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0870):** early_4.8k=0.1416 (Fl=267g) | mid_14.4k=0.0868 (Fl=667g) | late_25.6k=0.0775 (Fl=686g) | end_38.4k=0.0653 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9598, J_42m=0.9617 (+15.4% J_32m / +16.3% J_42m vs Phantom_Cluster0_Bashdown; +14.4% J_32m / +15.4% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8319, J_42m=0.8272 | trips=17 (4, 6, 3, 4) | farm_loss=1481g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8393, J_42m=0.8331 | trips=16 (4, 4, 4, 4) | farm_loss=1518g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9399 (raw=0.9527, pres=-0.0128) | trips=18 (5, 5, 2, 6) | farm_loss=1709g | sell_loss=1600g (sells=3, rebuys=0) | cult_div=0g | 4.8k=(7600.0, 14334.0, 20322.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3860g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4686g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5631g, sl= 5, +1600g): Battle Vest`
  - `V07 @ 10m ( 7600g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 11m ( 8696g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 13m (10891g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14334g, sl= 8, +4000g): Stalker + Escalating Resilience (UPG:Extended Magazine)`
  - `V11 @ 21m (20322g, sl= 8, +6000g): Scourge (SELL:Monster Rounds)`
  - `V12 @ 24m (24122g, sl= 9, +3200g): Bullet Resilience`
  - `V13 @ 26m (26656g, sl=10, +3200g): Spirit Resilience`
  - `V14 @ 29m (30604g, sl=11, +3200g): Hunter's Aura`
  - `V15 @ 31m (33102g, sl=11, +2800g): Greater Expansion (SELL:Extra Health)`
  - `V16 @ 35m (38472g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 37m (40998g, sl=12, +3200g): Weighted Shots`
  - `V18 @ 41m (46423g, sl=12, +5600g): Spellbreaker (SELL:Stalker)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.431 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=-0) | 5s=576 | FEHP=1852 [S:1850/B:1852/G:1854] | SEHP=1761 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.290 (Spi=1.29/Gun=1.29) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=5600/5600/3200 | DPS=248 (TeamShred=5) | 5s=1416 | FEHP=5199 [S:5240/B:5202/G:5146] | SEHP=4788 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Monster Rounds (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Escalating Resilience (T3)
    Stage 2 Visits: Battle Vest (@8m/5.6k, +1600g) -> Enchanter's Emblem (@10m/7.6k, +1600g) -> Spirit Strike (@11m/8.7k, +800g) -> Spirit Snatch (@13m/10.9k, +2400g, upg:Spirit Strike) -> Stalker + Escalating Resilience (@16m/14.3k, +4000g, upg:Extended Magazine)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.899 (Spi=1.87/Gun=1.95) | Cost=23,200 (+400 loss) | Sl=9 (Act=1) | W/V/S=4800/8800/9600 | DPS=360 (TeamShred=8) | 5s=1961 | FEHP=9113 [S:8956/B:9119/G:9292] | SEHP=8057 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Scourge (T4)
    Stage 2 Visits: Scourge (@21m/20.3k, +6000g, sell:Monster Rounds) -> Bullet Resilience (@24m/24.1k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=1.972 (Spi=1.96/Gun=2.00) | Cost=24,000 (+800 loss) | Sl=10 (Act=1) | W/V/S=8000/9600/6400 | DPS=355 (TeamShred=16) | 5s=1901 | FEHP=9533 [S:9485/B:9538/G:9579] | SEHP=8924 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.939 (Spi=2.87/Gun=3.08) | Cost=36,800 (+800 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=440 (TeamShred=21) | 5s=2306 | FEHP=15882 [S:15205/B:15881/G:16694] | SEHP=15007 | UltR=15.6m | ShredB=15%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Spirit Resilience (@26m/26.7k, +3200g) -> Hunter's Aura (@29m/30.6k, +3200g) -> Greater Expansion (@31m/33.1k, +2800g, sell:Extra Health) -> Juggernaut (@35m/38.5k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=2.902 (Spi=2.85/Gun=3.02) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/6400 | DPS=392 (TeamShred=23) | 5s=2071 | FEHP=18051 [S:17395/B:18054/G:18833] | SEHP=16383 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.731 (Spi=3.71/Gun=3.79) | Cost=44,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=9600/22400/12800 | DPS=470 (TeamShred=22) | 5s=2445 | FEHP=22623 [S:22730/B:22630/G:22481] | SEHP=20840 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Weighted Shots (@37m/41.0k, +3200g) -> Spellbreaker (@41m/46.4k, +5600g, sell:Stalker)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (4 AP) -> Bashdown T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Chain Gang T2 (14 AP) -> Chain Gang T3 (19 AP) -> Rising Ram T1 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9324 (raw=0.9451, pres=-0.0127) | trips=17 (4, 5, 2, 6) | farm_loss=1665g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(7620.0, 17767.0, 30575.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  7m ( 4770g, sl= 4, +1600g): Enduring Speed`
  - `V05 @  8m ( 5679g, sl= 5, +1600g): Debuff Reducer`
  - `V06 @ 10m ( 7620g, sl= 6, +1600g): Enchanter's Emblem`
  - `V07 @ 13m (10926g, sl= 7, +3200g): Bullet Resilience`
  - `V08 @ 14m (12044g, sl= 8, + 800g): Spirit Strike`
  - `V09 @ 16m (14290g, sl= 8, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 19m (17767g, sl= 9, +3200g): Greater Expansion`
  - `V11 @ 23m (22745g, sl=10, +5600g): Spirit Resilience + Escalating Resilience (UPG:Extended Magazine)`
  - `V12 @ 27m (27959g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V13 @ 29m (30575g, sl=11, +1600g): Stalker`
  - `V14 @ 32m (34326g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V15 @ 36m (39866g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V16 @ 37m (41031g, sl=12, +1600g): Battle Vest`
  - `V17 @ 39m (43550g, sl=12, +2800g): Superior Cooldown (SELL:Monster Rounds)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R0/CG1 @6AP]):** Score=0.454 (Spi=0.47/Gun=0.43) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=94 (TeamShred=0) | 5s=527 | FEHP=1889 [S:1888/B:1889/G:1891] | SEHP=1747 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Enduring Speed (@7m/4.8k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R0/CG2 @17AP]):** Score=1.538 (Spi=1.53/Gun=1.56) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=1600/8800/3200 | DPS=195 (TeamShred=6) | 5s=1105 | FEHP=6330 [S:6221/B:6332/G:6456] | SEHP=4959 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Debuff Reducer (@8m/5.7k, +1600g) -> Enchanter's Emblem (@10m/7.6k, +1600g) -> Bullet Resilience (@13m/10.9k, +3200g) -> Spirit Strike (@14m/12.0k, +800g) -> Spirit Snatch (@16m/14.3k, +2400g, upg:Spirit Strike)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.603 (Spi=2.66/Gun=2.57) | Cost=22,400 | Sl=10 (Act=0) | W/V/S=4000/12000/6400 | DPS=272 (TeamShred=8) | 5s=1488 | FEHP=9525 [S:9806/B:9519/G:9200] | SEHP=8223 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Monster Rounds (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Greater Expansion (@19m/17.8k, +3200g) -> Spirit Resilience + Escalating Resilience (@23m/22.7k, +5600g, upg:Extended Magazine)
- **`late_25.6k` Stage-1 Alt:** Score=2.819 (Spi=2.82/Gun=2.82) | Cost=24,000 (+1,200 loss) | Sl=10 (Act=0) | W/V/S=4800/12800/6400 | DPS=327 (TeamShred=12) | 5s=1759 | FEHP=9921 [S:9996/B:9923/G:9828] | SEHP=8556 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.375 (Spi=4.33/Gun=4.50) | Cost=34,400 | Sl=11 (Act=1) | W/V/S=5600/22400/6400 | DPS=370 (TeamShred=16) | 5s=1896 | FEHP=16580 [S:16184/B:16585/G:17045] | SEHP=13749 | UltR=22.1m | ShredB=6%
    Items: Monster Rounds (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@27m/28.0k, +5600g, upg:Extra Health) -> Stalker (@29m/30.6k, +1600g) -> Juggernaut (@32m/34.3k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=4.720 (Spi=4.63/Gun=4.93) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=4800/24000/8000 | DPS=385 (TeamShred=16) | 5s=1966 | FEHP=17680 [S:16913/B:17676/G:18608] | SEHP=14649 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=5.923 (Spi=5.92/Gun=5.99) | Cost=43,200 (+400 loss) | Sl=12 (Act=1) | W/V/S=4800/28800/9600 | DPS=402 (TeamShred=19) | 5s=2095 | FEHP=24061 [S:24103/B:24068/G:23999] | SEHP=20141 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@36m/39.9k, +4800g, upg:Debuff Reducer) -> Battle Vest (@37m/41.0k, +1600g) -> Superior Cooldown (@39m/43.5k, +2800g, sell:Monster Rounds)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9519 (raw=0.9653, pres=-0.0134) | trips=16 (4, 5, 3, 4) | farm_loss=1455g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(9604.0, 12991.0, 15296.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Spirit Strike`
  - `V03 @  4m ( 2414g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  7m ( 4589g, sl= 4, +1600g): Stalker`
  - `V05 @  9m ( 6433g, sl= 4, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V06 @ 11m ( 8527g, sl= 5, +1600g): Battle Vest`
  - `V07 @ 12m ( 9604g, sl= 6, +1600g): Bullet Resist Shredder`
  - `V08 @ 14m (11904g, sl= 7, +1600g): Enduring Speed`
  - `V09 @ 15m (12991g, sl= 8, +1600g): Enchanter's Emblem`
  - `V10 @ 17m (15296g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V11 @ 20m (18857g, sl= 8, +2800g): Hunter's Aura (SELL:Monster Rounds)`
  - `V12 @ 22m (21339g, sl= 9, +3200g): Spirit Resilience`
  - `V13 @ 27m (27830g, sl=10, +6400g): Scourge`
  - `V14 @ 30m (31767g, sl=11, +3200g): Bullet Resilience`
  - `V15 @ 33m (35612g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V16 @ 38m (42303g, sl=12, +6400g): Inhibitor`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.427 (Spi=0.43/Gun=0.42) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=3200/0/800 | DPS=119 (TeamShred=1) | 5s=736 | FEHP=1445 [S:1447/B:1445/G:1443] | SEHP=1410 | UltR=12.0m | ShredB=6%
    Items: Spirit Strike (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Spirit Strike (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Stalker (@7m/4.6k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.118 (Spi=1.13/Gun=1.11) | Cost=12,800 | Sl=8 (Act=0) | W/V/S=3200/4800/4800 | DPS=247 (TeamShred=4) | 5s=1455 | FEHP=4540 [S:4614/B:4542/G:4448] | SEHP=4200 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3)
    Stage 2 Visits: Spirit Snatch (@9m/6.4k, +2400g, upg:Spirit Strike) -> Battle Vest (@11m/8.5k, +1600g) -> Bullet Resist Shredder (@12m/9.6k, +1600g) -> Enduring Speed (@14m/11.9k, +1600g) -> Enchanter's Emblem (@15m/13.0k, +1600g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.646 (Spi=1.67/Gun=1.63) | Cost=20,800 (+400 loss) | Sl=9 (Act=0) | W/V/S=8000/8000/4800 | DPS=355 (TeamShred=10) | 5s=1931 | FEHP=7915 [S:8150/B:7912/G:7638] | SEHP=7332 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Point Blank (@17m/15.3k, +2400g, upg:Close Quarters) -> Hunter's Aura (@20m/18.9k, +2800g, sell:Monster Rounds) -> Spirit Resilience (@22m/21.3k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=1.825 (Spi=1.81/Gun=1.85) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=11200/8000/4800 | DPS=414 (TeamShred=10) | 5s=2205 | FEHP=8259 [S:8021/B:8265/G:8533] | SEHP=7657 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Enduring Speed (T2), Opening Rounds (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.469 (Spi=2.42/Gun=2.57) | Cost=35,200 (+400 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/11200 | DPS=452 (TeamShred=14) | 5s=2403 | FEHP=15316 [S:14448/B:15309/G:16370] | SEHP=14424 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Scourge (@27m/27.8k, +6400g) -> Bullet Resilience (@30m/31.8k, +3200g) -> Juggernaut (@33m/35.6k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=2.591 (Spi=2.56/Gun=2.66) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/14400/11200 | DPS=517 (TeamShred=14) | 5s=2718 | FEHP=14124 [S:13605/B:14130/G:14734] | SEHP=13346 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Opening Rounds (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=2.898 (Spi=2.84/Gun=3.02) | Cost=41,600 (+400 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/11200 | DPS=486 (TeamShred=17) | 5s=2566 | FEHP=19174 [S:18058/B:19163/G:20534] | SEHP=19177 | UltR=17.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4)
    Stage 2 Visits: Inhibitor (@38m/42.3k, +6400g)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9665 (vs Blind in spirit_skew: +2.9% J_32m / +3.0% J_42m) | trips=20 (5, 5, 3, 7) | farm_loss=1968g | sell_loss=1600g (sells=3, rebuys=0) | 4.8k=(6613.0, 16772.0, 23071.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3868g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4705g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5658g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @  9m ( 6613g, sl= 6, + 800g): Melee Lifesteal`
  - `V08 @ 12m ( 9888g, sl= 7, +3200g): Spirit Resilience`
  - `V09 @ 13m (11000g, sl= 8, + 800g): Spirit Strike`
  - `V10 @ 15m (13327g, sl= 8, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V11 @ 17m (15656g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V12 @ 18m (16772g, sl= 9, +1600g): Stalker`
  - `V13 @ 23m (23071g, sl= 9, +6000g): Scourge (SELL:Monster Rounds)`
  - `V14 @ 26m (26939g, sl=10, +3200g): Bullet Resilience`
  - `V15 @ 28m (29542g, sl=11, +3200g): Weighted Shots`
  - `V16 @ 30m (32114g, sl=11, +2800g): Greater Expansion (SELL:Extra Health)`
  - `V17 @ 32m (34576g, sl=11, +2400g): Lifestrike (UPG:Melee Lifesteal)`
  - `V18 @ 36m (40077g, sl=11, +5600g): Spellbreaker (SELL:Stalker)`
  - `V19 @ 39m (43887g, sl=12, +3200g): Hunter's Aura`
  - `V20 @ 42m (48292g, sl=12, +4800g): Juggernaut (UPG:Enduring Speed)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +0.0% end vs Blind in `spirit_skew`):** Score=0.431 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=-0) | 5s=576 | FEHP=1852 [S:1850/B:1852/G:1854] | SEHP=1761 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], -0.2% end vs Blind in `spirit_skew`):** Score=1.291 (Spi=1.29/Gun=1.29) | Cost=12,800 | Sl=8 (Act=0) | W/V/S=1600/8000/3200 | DPS=192 (TeamShred=6) | 5s=1145 | FEHP=6372 [S:6372/B:6372/G:6372] | SEHP=5523 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Monster Rounds (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.7k, +1600g) -> Melee Lifesteal (@9m/6.6k, +800g) -> Spirit Resilience (@12m/9.9k, +3200g) -> Spirit Strike (@13m/11.0k, +800g) -> Spirit Snatch (@15m/13.3k, +2400g, upg:Spirit Strike)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +4.9% end vs Blind in `spirit_skew`):** Score=1.946 (Spi=1.95/Gun=1.95) | Cost=22,400 (+400 loss) | Sl=9 (Act=1) | W/V/S=4800/8000/9600 | DPS=357 (TeamShred=10) | 5s=1935 | FEHP=9438 [S:9438/B:9438/G:9438] | SEHP=8421 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Melee Lifesteal (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4)
    Stage 2 Visits: Escalating Resilience (@17m/15.7k, +2400g, upg:Extended Magazine) -> Stalker (@18m/16.8k, +1600g) -> Scourge (@23m/23.1k, +6000g, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], -2.2% end vs Blind in `spirit_skew`):** Score=2.764 (Spi=2.76/Gun=2.76) | Cost=33,600 (+800 loss) | Sl=11 (Act=1) | W/V/S=8000/12800/12800 | DPS=443 (TeamShred=14) | 5s=2316 | FEHP=13136 [S:13136/B:13136/G:13136] | SEHP=12480 | UltR=15.6m | ShredB=6%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Weighted Shots (T3), Scourge (T4)
    Stage 2 Visits: Bullet Resilience (@26m/26.9k, +3200g) -> Weighted Shots (@28m/29.5k, +3200g) -> Greater Expansion (@30m/32.1k, +2800g, sell:Extra Health) -> Lifestrike (@32m/34.6k, +2400g, upg:Melee Lifesteal)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +3.1% end vs Blind in `spirit_skew`):** Score=3.815 (Spi=3.81/Gun=3.81) | Cost=46,400 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=9600/24000/12800 | DPS=466 (TeamShred=21) | 5s=2434 | FEHP=23199 [S:23199/B:23199/G:23199] | SEHP=21204 | UltR=22.1m | ShredB=9%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@36m/40.1k, +5600g, sell:Stalker) -> Hunter's Aura (@39m/43.9k, +3200g) -> Juggernaut (@42m/48.3k, +4800g, upg:Enduring Speed)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9342 (vs Blind in gun_skew: +5.5% J_32m / +5.5% J_42m) | trips=18 (4, 5, 3, 6) | farm_loss=1804g | sell_loss=400g (sells=1, rebuys=0) | 4.8k=(6436.0, 10784.0, 15304.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3868g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  9m ( 6436g, sl= 5, +3200g): Bullet Resilience`
  - `V06 @ 10m ( 7488g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 13m (10784g, sl= 6, +3200g): Hunter's Aura`
  - `V08 @ 14m (11914g, sl= 7, +1600g): Bullet Resist Shredder`
  - `V09 @ 15m (13034g, sl= 8, + 800g): Spirit Strike`
  - `V10 @ 17m (15304g, sl= 8, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V11 @ 19m (17619g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V12 @ 23m (22645g, sl= 8, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V13 @ 26m (26509g, sl=10, +3200g): Stalker + Battle Vest`
  - `V14 @ 30m (31741g, sl=10, +6000g): Scourge (SELL:Monster Rounds)`
  - `V15 @ 33m (35563g, sl=11, +3200g): Spirit Resilience`
  - `V16 @ 37m (40888g, sl=11, +5600g): Colossus (UPG:Extra Health)`
  - `V17 @ 38m (42038g, sl=12, +1600g): Debuff Reducer`
  - `V18 @ 42m (47756g, sl=12, +4800g): Unstoppable (UPG:Debuff Reducer)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -15.4% end vs Blind in `gun_skew`):** Score=0.364 (Spi=0.38/Gun=0.35) | Cost=3,200 | Sl=4 (Act=0) | W/V/S=1600/1600/0 | DPS=93 (TeamShred=-0) | 5s=559 | FEHP=1771 [S:1773/B:1771/G:1769] | SEHP=1682 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Extended Magazine (T1), Monster Rounds (T1)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], -3.1% end vs Blind in `gun_skew`):** Score=1.247 (Spi=1.25/Gun=1.25) | Cost=12,800 | Sl=8 (Act=0) | W/V/S=4800/5600/2400 | DPS=209 (TeamShred=12) | 5s=1167 | FEHP=5701 [S:5701/B:5701/G:5701] | SEHP=4890 | UltR=12.0m | ShredB=16%
    Items: Spirit Strike (T1), Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Enduring Speed (T2), Bullet Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Bullet Resilience (@9m/6.4k, +3200g) -> Enduring Speed (@10m/7.5k, +800g, upg:Sprint Boots) -> Hunter's Aura (@13m/10.8k, +3200g) -> Bullet Resist Shredder (@14m/11.9k, +1600g) -> Spirit Strike (@15m/13.0k, +800g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +10.0% end vs Blind in `gun_skew`):** Score=2.177 (Spi=2.18/Gun=2.18) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=8800/12000/4800 | DPS=336 (TeamShred=21) | 5s=1834 | FEHP=11800 [S:11800/B:11800/G:11800] | SEHP=11103 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Stage 2 Visits: Spirit Snatch (@17m/15.3k, +2400g, upg:Spirit Strike) -> Escalating Resilience (@19m/17.6k, +2400g, upg:Extended Magazine) -> Juggernaut (@23m/22.6k, +4800g, upg:Enduring Speed) -> Stalker + Battle Vest (@26m/26.5k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], -3.9% end vs Blind in `gun_skew`):** Score=3.038 (Spi=3.04/Gun=3.04) | Cost=34,400 (+400 loss) | Sl=11 (Act=1) | W/V/S=8000/15200/11200 | DPS=459 (TeamShred=29) | 5s=2404 | FEHP=17253 [S:17253/B:17253/G:17253] | SEHP=16779 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Scourge (@30m/31.7k, +6000g, sell:Monster Rounds) -> Spirit Resilience (@33m/35.6k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +5.3% end vs Blind in `gun_skew`):** Score=4.018 (Spi=4.02/Gun=4.02) | Cost=46,400 (+400 loss) | Sl=12 (Act=3) | W/V/S=8000/27200/11200 | DPS=513 (TeamShred=35) | 5s=2693 | FEHP=25436 [S:25436/B:25436/G:25436] | SEHP=23424 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Unstoppable (T4)
    Stage 2 Visits: Colossus (@37m/40.9k, +5600g, upg:Extra Health) -> Debuff Reducer (@38m/42.0k, +1600g) -> Unstoppable (@42m/47.8k, +4800g, upg:Debuff Reducer)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -4.7% | Gun:+0.4% | -0.2% | -5.5% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Battle Vest | -2.3% | binary | -0.5% | -4.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Battle Vest | -4.5% | Sus:-3.1% | +0.1% | -7.7% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Spirit Snatch | -9.4% | Gun:-4.3% | -18.7% | -0.3% | +8.0k V | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Slowing Hex | T2 spi | Stalker | -5.1% | binary | -12.9% | -0.9% | -4.8k W, +4.8k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Spirit Snatch | -5.6% | binary | -17.8% | +2.4% | +8.0k V | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Metal Skin | T3 vit | Spirit Snatch | -13.4% | Gun:-5.8% | -25.4% | +7.3% | +8.0k V | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Spirit Snatch | -7.3% | binary | -18.6% | -1.9% | +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Spirit Snatch | -9.8% | Sus:-8.3% | -8.8% | -9.8% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Greater Expansion | T3 spi | Spirit Snatch | -8.4% | binary | -14.8% | -7.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Spirit Snatch | -10.2% | binary | -18.6% | -6.9% | +8.0k V | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Counterspell | T3 vit | Battle Vest + Stalker | -13.0% | Spi:-10.3% | -19.5% | -6.7% | -4.8k W | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Toxic Bullets | T3 wea | Spirit Snatch | -11.8% | Sus:-11.1% | -9.2% | -12.5% | +8.0k W | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Spirit Snatch | -11.1% | binary | -14.4% | -8.9% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Spirit Snatch | -12.1% | binary | -15.5% | -9.8% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,600g spent, 2,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Escalating Resilience + Bullet Resilience | -12.3% | Spi:-1.3% | -10.4% | -6.2% | -4.8k W, +11.2k V | 1600 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Escalating Resilience + Bullet Resilience | -13.0% | Spi:-2.0% | -4.5% | -14.0% | -4.8k W, +11.2k V | 1600 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Counterspell | T3 vit | Bullet Resilience | -7.9% | Spi:-3.6% | +1.2% | -17.2% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Debuff Reducer | T2 vit | Bullet Resilience (+Monster Rounds) | -4.5% | binary | +1.7% | -15.4% | -8.0k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Dispel Magic | T3 vit | Bullet Resilience | -4.7% | binary | +1.4% | -10.4% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Warp Stone | T3 vit | Scourge (+Bullet Resist Shredder) | -10.3% | Gun:-5.3% | -15.8% | -8.0% | +11.2k V, -8.0k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Greater Expansion | T3 spi | Bullet Resilience | -5.6% | binary | +2.6% | -18.7% | -8.0k V, +11.2k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Bullet Resilience (+Monster Rounds) | -6.6% | Sus:-5.9% | +3.3% | -19.4% | -8.0k V | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Majestic Leap | T3 vit | Bullet Resilience | -6.2% | binary | +0.5% | -13.4% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Scourge (+Debuff Reducer) | -7.1% | Sus:-6.2% | -9.9% | -10.2% | -8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Bullet Resilience | -6.8% | Sus:-6.5% | +11.0% | -22.0% | +8.0k W, -8.0k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Bullet Resilience | -6.5% | binary | +3.4% | -17.0% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Bullet Resilience | -6.6% | binary | +0.6% | -17.0% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Plated Armor | T4 vit | Scourge | -13.5% | Gun:-6.7% | -25.4% | -1.0% | +11.2k V, -8.0k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Scourge | -7.5% | binary | -21.7% | -5.2% | +11.2k V, -8.0k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Scourge | -11.0% | Gun:-8.9% | -21.7% | -4.3% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Metal Skin | T3 vit | Scourge (+Bullet Resist Shredder) | -15.2% | Gun:-9.0% | -21.5% | -3.5% | +11.2k V, -8.0k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Escalating Resilience | -9.2% | binary | -9.8% | -6.2% | -4.8k W, +11.2k S | 1600 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Focus Lens | T4 spi | Scourge | -8.5% | Spi:-9.7% | -5.1% | -14.0% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Return Fire | T2 vit | Spirit Snatch | -13.0% | Gun:-9.8% | -16.6% | -7.6% | -8.0k S | 1600 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Transcendent Cooldown | T4 spi | Scourge | -10.0% | binary | -14.3% | -14.0% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Knockdown | T3 spi | Bullet Resilience | -10.3% | binary | +1.8% | -20.3% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Scourge | -10.8% | Sus:-10.3% | -8.8% | -15.1% | +11.2k W, -8.0k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Escalating Resilience + Bullet Resilience | -18.6% | Spi:-10.8% | -0.5% | -25.0% | +8.0k W, -8.0k V | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Scourge | -11.9% | binary | -24.2% | -4.3% | +11.2k V, -8.0k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Scourge | -12.0% | binary | -23.8% | -7.2% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Ethereal Shift | T4 spi | Scourge | -13.7% | binary | -20.1% | -8.4% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Phantom Strike | T4 vit | Scourge | -13.8% | binary | -16.1% | -15.5% | +11.2k V, -8.0k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Refresher | T4 spi | Scourge | -16.8% | binary | -18.8% | -17.0% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -18.8% | binary | -23.2% | -17.0% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Escalating Resilience + Juggernaut (+Enduring Speed) | -5.8% | Spi:+3.1% | -6.2% | -2.7% | -8.0k W | 1600 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Escalating Resilience + Juggernaut (+Enduring Speed) | -7.1% | Spi:+1.1% | -2.0% | -12.9% | -8.0k W | 1600 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Debuff Reducer | T2 vit | Hunter's Aura (+Extra Health) | -1.1% | binary | -8.0% | +3.6% | -8.0k W | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Hunter's Aura (+Extra Health) | -3.2% | Sus:-2.2% | -5.9% | -2.8% | -8.0k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Toxic Bullets | T3 wea | Hunter's Aura | -2.8% | Sus:-2.3% | +1.2% | -7.7% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Hunter's Aura | -3.5% | Sus:-2.5% | +0.7% | -5.8% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Plated Armor | T4 vit | Spirit Resilience + Greater Expansion | -12.8% | Gun:-2.8% | -2.4% | -10.6% | -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Dispel Magic | T3 vit | Greater Expansion | -3.2% | binary | -1.4% | +5.8% | -11.2k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Warp Stone | T3 vit | Spirit Resilience | -9.1% | Gun:-3.2% | +0.2% | -12.7% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Return Fire | T2 vit | Spirit Resilience (+Extra Health) | -8.8% | Gun:-3.3% | +0.6% | -13.1% | -16.0k V | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Superior Duration | T3 spi | Hunter's Aura | -3.6% | binary | -5.8% | -2.8% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Unstoppable | T4 vit | Hunter's Aura + Greater Expansion | -3.9% | binary | -9.0% | +4.8% | -8.0k W, +22.4k V, -11.2k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Spirit Resilience + Greater Expansion | -9.6% | Gun:-4.0% | +1.5% | -11.4% | -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Counterspell | T3 vit | Juggernaut (+Debuff Reducer) | -7.8% | Spi:-4.7% | -0.5% | -13.2% | -16.0k V | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Focus Lens | T4 spi | Escalating Resilience + Juggernaut (+Enduring Speed) | -10.2% | Spi:-5.2% | +9.0% | -21.5% | -8.0k W, -16.0k V, +16.0k S | 1600 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Stamina Mastery | T3 vit | Hunter's Aura | -5.8% | binary | -9.1% | -6.4% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Crippling Headshot | T4 wea | Hunter's Aura + Greater Expansion | -6.3% | Sus:-5.8% | +6.0% | -9.4% | +11.2k W, -11.2k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Majestic Leap | T3 vit | Hunter's Aura | -5.8% | binary | -9.1% | -2.7% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Metal Skin | T3 vit | Spirit Resilience | -13.3% | Gun:-6.0% | -4.4% | -9.1% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Greater Expansion (+Extra Health) | -6.0% | binary | -0.9% | -0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Knockdown | T3 spi | Hunter's Aura | -6.6% | binary | -7.7% | -5.9% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Escalating Resilience + Juggernaut (+Enduring Speed) | -12.6% | Spi:-7.0% | -1.8% | -20.5% | +11.2k W, -16.0k V | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Transcendent Cooldown | T4 spi | Hunter's Aura + Greater Expansion | -7.1% | binary | -5.6% | -6.0% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Indomitable | T4 vit | Hunter's Aura + Greater Expansion | -7.3% | binary | -10.6% | +2.7% | -8.0k W, +22.4k V, -11.2k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Hunter's Aura + Greater Expansion | -8.5% | binary | -10.5% | -0.2% | -8.0k W, +22.4k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Hunter's Aura + Greater Expansion | -10.3% | binary | -3.5% | -8.4% | -8.0k W, +22.4k V, -11.2k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Hunter's Aura + Greater Expansion | -12.5% | binary | -10.8% | -3.0% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Hunter's Aura + Greater Expansion | -14.6% | binary | -8.8% | -11.2% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Hunter's Aura + Greater Expansion | -16.7% | binary | -13.7% | -11.2% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls; 34,400g spent, 4,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Witchmail | T4 vit | Monster Rounds + Juggernaut (+Enduring Speed) | -1.0% | Spi:+8.4% | +7.0% | -7.1% | OK | 400 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.1% | Spi:+6.4% | -0.2% | -2.7% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Scourge | T4 spi | Monster Rounds + Juggernaut (+Enduring Speed) | -1.9% | Spi:+4.8% | +28.3% | -7.3% | -22.4k V, +11.2k S | 400 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Plated Armor | T4 vit | Monster Rounds + Colossus (+Extra Health) | -5.9% | Gun:+0.9% | -5.4% | -0.9% | OK | 400 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Healbane | T2 vit | Stalker | -2.7% | Sus:-1.8% | -9.7% | -0.1% | -4.8k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Monster Rounds + Stalker + upg:Debuff Reducer | -2.3% | binary | -11.7% | +6.0% | -4.8k W | 400 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Stalker | -4.6% | Gun:-3.4% | -13.0% | +2.4% | -4.8k W | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Indomitable | T4 vit | Monster Rounds + Juggernaut (+Enduring Speed) | -3.5% | binary | +1.5% | -5.4% | OK | 400 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Monster Rounds + Juggernaut (+Enduring Speed) | -3.8% | binary | +8.0% | -14.4% | -22.4k V, +11.2k S | 400 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Silencer | T4 wea | Monster Rounds + Juggernaut (+Enduring Speed) | -10.2% | Spi:-4.6% | +6.4% | -15.4% | +11.2k W, -22.4k V | 400 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Warp Stone | T3 vit | Colossus (+Battle Vest) | -10.3% | Gun:-5.0% | -3.9% | -12.2% | -22.4k V | 400 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Focus Lens | T4 spi | Monster Rounds + Juggernaut (+Enduring Speed) | -9.2% | Spi:-5.0% | +20.5% | -17.1% | -22.4k V, +11.2k S | 400 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Slowing Hex | T2 spi | Stalker | -5.3% | binary | -11.9% | -0.8% | -4.8k W, +8.0k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Divine Barrier | T4 vit | Monster Rounds + Colossus (+Extra Health) | -5.4% | binary | -3.9% | -9.1% | OK | 400 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Dispel Magic | T3 vit | Colossus (+Compress Cooldown) | -5.9% | binary | -1.6% | -14.7% | -22.4k V, +8.0k S | 400 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Juggernaut (+Compress Cooldown) | -6.9% | binary | +6.0% | -16.0% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Counterspell | T3 vit | Juggernaut (+Compress Cooldown) | -11.0% | Spi:-6.9% | +1.7% | -19.7% | -22.4k V, +8.0k S | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Metal Skin | T3 vit | Colossus (+Battle Vest) | -14.2% | Gun:-7.0% | -8.4% | -7.6% | -22.4k V | 400 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Inhibitor | T4 vit | Monster Rounds + Colossus (+Extra Health) | -7.5% | Gun:-7.0% | -1.2% | -8.9% | OK | 400 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Monster Rounds + Juggernaut (+Enduring Speed) | -7.4% | Sus:-7.1% | +21.0% | -16.8% | +11.2k W, -22.4k V | 400 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Toxic Bullets | T3 wea | Juggernaut (+Battle Vest) | -8.3% | Sus:-8.0% | +11.4% | -14.6% | +8.0k W, -22.4k V | 800 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Colossus (+Compress Cooldown) | -8.9% | Sus:-8.3% | +9.2% | -21.0% | -22.4k V, +11.2k S | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Juggernaut (+Battle Vest) | -8.6% | binary | +0.5% | -10.3% | -22.4k V | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Juggernaut (+Battle Vest) | -8.6% | binary | +0.7% | -13.3% | -22.4k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Colossus (+Compress Cooldown) | -9.8% | binary | -0.5% | -20.9% | -22.4k V, +11.2k S | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Phantom Strike | T4 vit | Monster Rounds + Colossus (+Extra Health) | -10.0% | binary | +4.6% | -16.0% | OK | 400 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Monster Rounds + Colossus (+Extra Health) | -10.4% | binary | -3.7% | -11.0% | -22.4k V, +11.2k S | 400 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Monster Rounds + Juggernaut (+Enduring Speed) | -14.2% | binary | +3.3% | -18.5% | -22.4k V, +11.2k S | 400 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Monster Rounds + Juggernaut (+Enduring Speed) | -15.5% | binary | -2.2% | -18.5% | -22.4k V, +11.2k S | 400 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |