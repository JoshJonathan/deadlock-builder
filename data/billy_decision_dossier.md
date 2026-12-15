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
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9572, J_42m=0.9569 (+18.8% J_32m / +19.6% J_42m vs Phantom_Cluster0_Bashdown; +13.2% J_32m / +14.1% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8055, J_42m=0.7998 | trips=17 (5, 4, 4, 4) | farm_loss=1523g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8459, J_42m=0.8389 | trips=16 (4, 4, 4, 4) | farm_loss=1529g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9123 (raw=0.9249, pres=-0.0127) | trips=18 (5, 5, 3, 5) | farm_loss=1620g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(7560.0, 14199.0, 25083.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3864g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4674g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5592g, sl= 5, +1600g): Battle Vest`
  - `V07 @ 10m ( 7560g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 11m ( 8649g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 13m (10794g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14199g, sl= 8, +3200g): Hunter's Aura`
  - `V11 @ 18m (16463g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V12 @ 21m (20023g, sl= 9, +3200g): Spirit Resilience`
  - `V13 @ 25m (25083g, sl= 9, +6000g): Scourge (SELL:Monster Rounds)`
  - `V14 @ 28m (28969g, sl=10, +3200g): Bullet Resilience`
  - `V15 @ 30m (31501g, sl=11, +3200g): Greater Expansion`
  - `V16 @ 34m (36693g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 38m (41944g, sl=11, +5600g): Colossus (UPG:Extra Health)`
  - `V18 @ 40m (44505g, sl=12, +1600g): Debuff Reducer`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.431 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=-0) | 5s=576 | FEHP=1852 [S:1850/B:1852/G:1854] | SEHP=1761 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.231 (Spi=1.24/Gun=1.23) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=4800/5600/3200 | DPS=233 (TeamShred=9) | 5s=1356 | FEHP=5230 [S:5248/B:5232/G:5202] | SEHP=4497 | UltR=12.0m | ShredB=9%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Hunter's Aura (T3)
    Stage 2 Visits: Battle Vest (@8m/5.6k, +1600g) -> Enchanter's Emblem (@10m/7.6k, +1600g) -> Spirit Strike (@11m/8.6k, +800g) -> Spirit Snatch (@13m/10.8k, +2400g, upg:Spirit Strike) -> Hunter's Aura (@16m/14.2k, +3200g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.966 (Spi=2.02/Gun=1.93) | Cost=24,800 (+400 loss) | Sl=9 (Act=1) | W/V/S=6400/8800/9600 | DPS=368 (TeamShred=13) | 5s=1984 | FEHP=9502 [S:10134/B:9471/G:8800] | SEHP=8737 | UltR=12.0m | ShredB=9%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4)
    Stage 2 Visits: Escalating Resilience (@18m/16.5k, +2400g, upg:Extended Magazine) -> Spirit Resilience (@21m/20.0k, +3200g) -> Scourge (@25m/25.1k, +6000g, sell:Monster Rounds)
- **`late_25.6k` Stage-1 Alt:** Score=1.972 (Spi=1.96/Gun=2.00) | Cost=24,000 (+800 loss) | Sl=10 (Act=1) | W/V/S=8000/9600/6400 | DPS=355 (TeamShred=16) | 5s=1901 | FEHP=9533 [S:9485/B:9538/G:9579] | SEHP=8924 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=2.915 (Spi=2.85/Gun=3.05) | Cost=36,000 (+400 loss) | Sl=11 (Act=1) | W/V/S=6400/16800/12800 | DPS=415 (TeamShred=19) | 5s=2162 | FEHP=16142 [S:15469/B:16142/G:16951] | SEHP=14641 | UltR=22.1m | ShredB=9%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Bullet Resilience (@28m/29.0k, +3200g) -> Greater Expansion (@30m/31.5k, +3200g) -> Juggernaut (@34m/36.7k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=2.902 (Spi=2.85/Gun=3.02) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/6400 | DPS=392 (TeamShred=23) | 5s=2071 | FEHP=18051 [S:17395/B:18054/G:18833] | SEHP=16383 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.607 (Spi=3.53/Gun=3.77) | Cost=43,200 (+400 loss) | Sl=12 (Act=2) | W/V/S=6400/24000/12800 | DPS=452 (TeamShred=22) | 5s=2371 | FEHP=22383 [S:21514/B:22385/G:23423] | SEHP=20031 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@38m/41.9k, +5600g, upg:Extra Health) -> Debuff Reducer (@40m/44.5k, +1600g)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9393 (raw=0.9556, pres=-0.0163) | trips=21 (5, 5, 5, 6) | farm_loss=2056g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(7677.0, 20131.0, 31584.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3924g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4793g, sl= 5, +1600g): Battle Vest`
  - `V06 @  8m ( 5742g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 10m ( 7677g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 11m ( 8765g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 13m (10952g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 15m (13234g, sl= 7, +2800g): Spirit Resilience (SELL:Monster Rounds)`
  - `V11 @ 18m (16634g, sl= 8, +3200g): Bullet Resilience`
  - `V12 @ 19m (17721g, sl= 9, + 800g): Mystic Expansion`
  - `V13 @ 21m (20131g, sl= 9, +2400g): Greater Expansion (UPG:Mystic Expansion)`
  - `V14 @ 23m (22629g, sl= 9, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V15 @ 24m (23812g, sl=10, +1600g): Debuff Reducer`
  - `V16 @ 28m (29035g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V17 @ 30m (31584g, sl=11, +1600g): Stalker`
  - `V18 @ 34m (36775g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V19 @ 37m (40742g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V20 @ 38m (41884g, sl=12, +1600g): Compress Cooldown`
  - `V21 @ 40m (44452g, sl=12, +1600g): Superior Cooldown (UPG:Compress Cooldown)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.501 (Spi=0.51/Gun=0.49) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=98 (TeamShred=0) | 5s=594 | FEHP=2092 [S:2039/B:2092/G:2156] | SEHP=1930 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Extended Magazine (T1), Monster Rounds (T1), Battle Vest (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Battle Vest (@7m/4.8k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.440 (Spi=1.54/Gun=1.37) | Cost=12,800 (+400 loss) | Sl=7 (Act=0) | W/V/S=800/8800/3200 | DPS=199 (TeamShred=6) | 5s=1177 | FEHP=6215 [S:6695/B:6187/G:5689] | SEHP=4889 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enduring Speed (@8m/5.7k, +800g, upg:Sprint Boots) -> Enchanter's Emblem (@10m/7.7k, +1600g) -> Spirit Strike (@11m/8.8k, +800g) -> Spirit Snatch (@13m/11.0k, +2400g, upg:Spirit Strike) -> Spirit Resilience (@15m/13.2k, +2800g, sell:Monster Rounds)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.733 (Spi=2.75/Gun=2.74) | Cost=23,200 (+400 loss) | Sl=10 (Act=0) | W/V/S=3200/13600/6400 | DPS=276 (TeamShred=8) | 5s=1517 | FEHP=10310 [S:10389/B:10312/G:10212] | SEHP=8871 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Bullet Resilience (@18m/16.6k, +3200g) -> Mystic Expansion (@19m/17.7k, +800g) -> Greater Expansion (@21m/20.1k, +2400g, upg:Mystic Expansion) -> Escalating Resilience (@23m/22.6k, +2400g, upg:Extended Magazine) -> Debuff Reducer (@24m/23.8k, +1600g)
- **`late_25.6k` Stage-1 Alt:** Score=2.819 (Spi=2.82/Gun=2.82) | Cost=24,000 (+1,200 loss) | Sl=10 (Act=0) | W/V/S=4800/12800/6400 | DPS=327 (TeamShred=12) | 5s=1759 | FEHP=9921 [S:9996/B:9923/G:9828] | SEHP=8556 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.517 (Spi=4.43/Gun=4.72) | Cost=35,200 (+400 loss) | Sl=11 (Act=1) | W/V/S=4800/24000/6400 | DPS=375 (TeamShred=16) | 5s=1931 | FEHP=17653 [S:16887/B:17648/G:18579] | SEHP=14612 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@28m/29.0k, +5600g, upg:Extra Health) -> Stalker (@30m/31.6k, +1600g) -> Juggernaut (@34m/36.8k, +4800g, upg:Enduring Speed)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=5.923 (Spi=5.92/Gun=5.99) | Cost=43,200 (+400 loss) | Sl=12 (Act=1) | W/V/S=4800/28800/9600 | DPS=402 (TeamShred=19) | 5s=2095 | FEHP=24061 [S:24103/B:24068/G:23999] | SEHP=20141 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@37m/40.7k, +4800g, upg:Debuff Reducer) -> Compress Cooldown (@38m/41.9k, +1600g) -> Superior Cooldown (@40m/44.5k, +1600g, upg:Compress Cooldown)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9195 (raw=0.9337, pres=-0.0141) | trips=19 (5, 5, 5, 4) | farm_loss=1747g | sell_loss=1600g (sells=3, rebuys=0) | cult_div=0g | 4.8k=(8831.0, 13218.0, 16549.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Close Quarters`
  - `V04 @  6m ( 3863g, sl= 4, + 800g): Monster Rounds`
  - `V05 @  7m ( 4716g, sl= 5, + 800g): Melee Lifesteal`
  - `V06 @  8m ( 5680g, sl= 6, +1600g): Stalker`
  - `V07 @ 10m ( 7737g, sl= 7, +1600g): Battle Vest`
  - `V08 @ 11m ( 8831g, sl= 8, +1600g): Enduring Speed`
  - `V09 @ 13m (11081g, sl= 8, +1200g): Bullet Resist Shredder (SELL:Monster Rounds)`
  - `V10 @ 15m (13218g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V11 @ 18m (16549g, sl= 9, +3200g): Spirit Snatch`
  - `V12 @ 20m (18838g, sl= 9, +2400g): Point Blank (UPG:Close Quarters)`
  - `V13 @ 21m (19986g, sl= 9, +1200g): Enchanter's Emblem (SELL:Extra Health)`
  - `V14 @ 23m (22449g, sl=10, +3200g): Hunter's Aura`
  - `V15 @ 25m (24939g, sl=10, +2400g): Lifestrike (UPG:Melee Lifesteal)`
  - `V16 @ 30m (31477g, sl=11, +6400g): Scourge`
  - `V17 @ 34m (36676g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V18 @ 36m (39292g, sl=12, +3200g): Spirit Resilience`
  - `V19 @ 41m (45951g, sl=12, +5600g): Inhibitor (SELL:Bullet Resist Shredder)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.432 (Spi=0.44/Gun=0.42) | Cost=4,000 | Sl=5 (Act=0) | W/V/S=2400/1600/0 | DPS=104 (TeamShred=-0) | 5s=610 | FEHP=1835 [S:1836/B:1834/G:1832] | SEHP=1832 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Monster Rounds (T1)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Monster Rounds (@6m/3.9k, +800g) -> Melee Lifesteal (@7m/4.7k, +800g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.014 (Spi=1.00/Gun=1.04) | Cost=12,000 (+400 loss) | Sl=8 (Act=0) | W/V/S=5600/4800/1600 | DPS=236 (TeamShred=2) | 5s=1289 | FEHP=4118 [S:3910/B:4114/G:4374] | SEHP=3989 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Escalating Resilience (T3)
    Stage 2 Visits: Stalker (@8m/5.7k, +1600g) -> Battle Vest (@10m/7.7k, +1600g) -> Enduring Speed (@11m/8.8k, +1600g) -> Bullet Resist Shredder (@13m/11.1k, +1200g, sell:Monster Rounds) -> Escalating Resilience (@15m/13.2k, +2400g, upg:Extended Magazine)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.777 (Spi=1.75/Gun=1.82) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=11200/8000/4800 | DPS=391 (TeamShred=10) | 5s=2128 | FEHP=7582 [S:7300/B:7586/G:7913] | SEHP=7750 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Spirit Snatch (@18m/16.5k, +3200g) -> Point Blank (@20m/18.8k, +2400g, upg:Close Quarters) -> Enchanter's Emblem (@21m/20.0k, +1200g, sell:Extra Health) -> Hunter's Aura (@23m/22.4k, +3200g) -> Lifestrike (@25m/24.9k, +2400g, upg:Melee Lifesteal)
- **`late_25.6k` Stage-1 Alt:** Score=1.825 (Spi=1.81/Gun=1.85) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=11200/8000/4800 | DPS=414 (TeamShred=10) | 5s=2205 | FEHP=8259 [S:8021/B:8265/G:8533] | SEHP=7657 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Enduring Speed (T2), Opening Rounds (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.403 (Spi=2.34/Gun=2.52) | Cost=35,200 (+800 loss) | Sl=11 (Act=1) | W/V/S=11200/12800/11200 | DPS=490 (TeamShred=14) | 5s=2600 | FEHP=11886 [S:11171/B:11878/G:12758] | SEHP=12015 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Scourge (@30m/31.5k, +6400g) -> Juggernaut (@34m/36.7k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=2.591 (Spi=2.56/Gun=2.66) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/14400/11200 | DPS=517 (TeamShred=14) | 5s=2718 | FEHP=14124 [S:13605/B:14130/G:14734] | SEHP=13346 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Opening Rounds (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=2.925 (Spi=2.90/Gun=2.98) | Cost=43,200 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/22400/9600 | DPS=493 (TeamShred=15) | 5s=2601 | FEHP=17505 [S:17335/B:17518/G:17684] | SEHP=19189 | UltR=17.0m | ShredB=18%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4)
    Stage 2 Visits: Spirit Resilience (@36m/39.3k, +3200g) -> Inhibitor (@41m/46.0k, +5600g, sell:Bullet Resist Shredder)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9391 (vs Blind in spirit_skew: +4.2% J_32m / +4.4% J_42m) | trips=18 (5, 5, 3, 5) | farm_loss=1637g | sell_loss=400g (sells=1, rebuys=0) | 4.8k=(9753.0, 16593.0, 24053.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3872g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4699g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5645g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @  9m ( 6600g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9753g, sl= 7, +3200g): Spirit Resilience`
  - `V09 @ 14m (12006g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14299g, sl= 7, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V11 @ 18m (16593g, sl= 8, +1600g): Stalker`
  - `V12 @ 19m (17689g, sl= 9, +1600g): Debuff Reducer`
  - `V13 @ 24m (24053g, sl= 9, +6000g): Scourge (SELL:Monster Rounds)`
  - `V14 @ 27m (27946g, sl=10, +3200g): Bullet Resilience`
  - `V15 @ 30m (31835g, sl=10, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V16 @ 33m (35636g, sl=11, +3200g): Greater Expansion`
  - `V17 @ 35m (38363g, sl=12, +3200g): Hunter's Aura`
  - `V18 @ 39m (43510g, sl=12, +5600g): Colossus (UPG:Extra Health)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +0.0% end vs Blind in `spirit_skew`):** Score=0.431 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=-0) | 5s=576 | FEHP=1852 [S:1850/B:1852/G:1854] | SEHP=1761 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +8.9% end vs Blind in `spirit_skew`):** Score=1.354 (Spi=1.35/Gun=1.35) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=4000/7200/3200 | DPS=200 (TeamShred=6) | 5s=1174 | FEHP=6576 [S:6576/B:6576/G:6576] | SEHP=5975 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Monster Rounds (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.6k, +1600g) -> Spirit Strike (@9m/6.6k, +800g) -> Spirit Resilience (@12m/9.8k, +3200g) -> Spirit Snatch (@14m/12.0k, +2400g, upg:Spirit Strike) -> Escalating Resilience (@16m/14.3k, +2400g, upg:Extended Magazine)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], -2.4% end vs Blind in `spirit_skew`):** Score=2.010 (Spi=2.01/Gun=2.01) | Cost=23,200 (+400 loss) | Sl=9 (Act=1) | W/V/S=4800/8800/9600 | DPS=358 (TeamShred=10) | 5s=1939 | FEHP=9941 [S:9941/B:9941/G:9941] | SEHP=8768 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4)
    Stage 2 Visits: Stalker (@18m/16.6k, +1600g) -> Debuff Reducer (@19m/17.7k, +1600g) -> Scourge (@24m/24.1k, +6000g, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +9.7% end vs Blind in `spirit_skew`):** Score=3.081 (Spi=3.08/Gun=3.08) | Cost=37,600 (+400 loss) | Sl=12 (Act=1) | W/V/S=8000/16800/12800 | DPS=430 (TeamShred=18) | 5s=2242 | FEHP=18163 [S:18163/B:18163/G:18163] | SEHP=16153 | UltR=15.6m | ShredB=15%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Spellbreaker (T4)
    Stage 2 Visits: Bullet Resilience (@27m/27.9k, +3200g) -> Spellbreaker (@30m/31.8k, +4800g, upg:Debuff Reducer) -> Greater Expansion (@33m/35.6k, +3200g) -> Hunter's Aura (@35m/38.4k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +6.1% end vs Blind in `spirit_skew`):** Score=3.695 (Spi=3.69/Gun=3.69) | Cost=43,200 (+400 loss) | Sl=12 (Act=2) | W/V/S=8000/22400/12800 | DPS=469 (TeamShred=22) | 5s=2441 | FEHP=23022 [S:23022/B:23022/G:23022] | SEHP=19587 | UltR=22.1m | ShredB=15%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Spellbreaker (T4)
    Stage 2 Visits: Colossus (@39m/43.5k, +5600g, upg:Extra Health)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9296 (vs Blind in gun_skew: +7.0% J_32m / +6.7% J_42m) | trips=18 (4, 5, 3, 6) | farm_loss=1774g | sell_loss=800g (sells=2, rebuys=0) | 4.8k=(9685.0, 11911.0, 22643.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  7m ( 4700g, sl= 4, +1600g): Enduring Speed`
  - `V05 @  8m ( 5654g, sl= 5, +1600g): Battle Vest`
  - `V06 @  9m ( 6606g, sl= 6, + 800g): Close Quarters`
  - `V07 @ 12m ( 9685g, sl= 7, +3200g): Bullet Resilience`
  - `V08 @ 14m (11911g, sl= 7, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V09 @ 15m (13021g, sl= 8, + 800g): Spirit Strike`
  - `V10 @ 17m (15312g, sl= 8, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V11 @ 20m (18859g, sl= 9, +3200g): Hunter's Aura`
  - `V12 @ 23m (22643g, sl=10, +2800g): Bullet Resist Shredder + Debuff Reducer (SELL:Monster Rounds)`
  - `V13 @ 26m (26488g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V14 @ 28m (29051g, sl=11, +3200g): Spirit Resilience`
  - `V15 @ 33m (35485g, sl=11, +6000g): Scourge (SELL:Extra Health)`
  - `V16 @ 34m (36738g, sl=12, +1600g): Swift Striker`
  - `V17 @ 36m (39389g, sl=12, +2400g): Point Blank (UPG:Close Quarters)`
  - `V18 @ 40m (44543g, sl=12, +4800g): Unstoppable (UPG:Debuff Reducer)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +0.0% end vs Blind in `gun_skew`):** Score=0.431 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=-0) | 5s=576 | FEHP=1852 [S:1850/B:1852/G:1854] | SEHP=1761 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Enduring Speed (@7m/4.7k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +4.1% end vs Blind in `gun_skew`):** Score=1.271 (Spi=1.27/Gun=1.27) | Cost=12,800 | Sl=8 (Act=0) | W/V/S=4800/7200/800 | DPS=189 (TeamShred=1) | 5s=1051 | FEHP=6017 [S:6017/B:6017/G:6017] | SEHP=5578 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Close Quarters (T1), Monster Rounds (T1), Battle Vest (T2), Enduring Speed (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Battle Vest (@8m/5.7k, +1600g) -> Close Quarters (@9m/6.6k, +800g) -> Bullet Resilience (@12m/9.7k, +3200g) -> Escalating Resilience (@14m/11.9k, +2400g, upg:Extended Magazine) -> Spirit Strike (@15m/13.0k, +800g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +1.9% end vs Blind in `gun_skew`):** Score=1.927 (Spi=1.93/Gun=1.93) | Cost=20,800 (+400 loss) | Sl=10 (Act=0) | W/V/S=7200/8800/4800 | DPS=321 (TeamShred=18) | 5s=1764 | FEHP=9866 [S:9866/B:9866/G:9866] | SEHP=9249 | UltR=12.0m | ShredB=15%
    Items: Extra Health (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Spirit Snatch (@17m/15.3k, +2400g, upg:Spirit Strike) -> Hunter's Aura (@20m/18.9k, +3200g) -> Bullet Resist Shredder + Debuff Reducer (@23m/22.6k, +2800g, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +2.3% end vs Blind in `gun_skew`):** Score=3.201 (Spi=3.20/Gun=3.20) | Cost=36,000 (+800 loss) | Sl=12 (Act=1) | W/V/S=8800/16000/11200 | DPS=484 (TeamShred=25) | 5s=2509 | FEHP=18237 [S:18237/B:18237/G:18237] | SEHP=17540 | UltR=12.0m | ShredB=15%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@26m/26.5k, +4800g, upg:Enduring Speed) -> Spirit Resilience (@28m/29.1k, +3200g) -> Scourge (@33m/35.5k, +6000g, sell:Extra Health) -> Swift Striker (@34m/36.7k, +1600g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], -1.5% end vs Blind in `gun_skew`):** Score=3.797 (Spi=3.80/Gun=3.80) | Cost=43,200 (+800 loss) | Sl=12 (Act=2) | W/V/S=11200/20800/11200 | DPS=552 (TeamShred=30) | 5s=2845 | FEHP=20667 [S:20667/B:20667/G:20667] | SEHP=19662 | UltR=17.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4), Unstoppable (T4)
    Stage 2 Visits: Point Blank (@36m/39.4k, +2400g, upg:Close Quarters) -> Unstoppable (@40m/44.5k, +4800g, upg:Debuff Reducer)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -4.3% | Gun:+0.6% | -0.3% | -5.6% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -2.1% | binary | +0.9% | -4.8% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Enchanter's Emblem | -4.3% | Sus:-2.8% | +1.5% | -8.2% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Decay | T3 spi | Hunter's Aura | -5.5% | Sus:-3.9% | -2.9% | -7.2% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Spirit Snatch | -9.1% | Gun:-4.0% | -18.7% | -0.7% | +8.0k V | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Dispel Magic | T3 vit | Hunter's Aura | -4.2% | binary | -17.2% | +4.2% | -4.8k W, +8.0k V | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Metal Skin | T3 vit | Spirit Snatch | -12.5% | Gun:-4.5% | -25.9% | +7.2% | +8.0k V | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Hunter's Aura | -4.7% | binary | -17.4% | +0.7% | -4.8k W, +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Greater Expansion | T3 spi | Hunter's Aura | -5.2% | binary | -10.3% | -5.0% | -4.8k W, +4.8k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Toxic Bullets | T3 wea | Hunter's Aura | -7.2% | Sus:-6.4% | -1.5% | -10.2% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Hunter's Aura | -6.5% | binary | -9.8% | -5.8% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Counterspell | T3 vit | Hunter's Aura | -9.5% | Spi:-6.9% | -17.3% | -4.2% | -4.8k W, +8.0k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Stamina Mastery | T3 vit | Hunter's Aura | -7.6% | binary | -17.3% | -4.4% | -4.8k W, +8.0k V | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Hunter's Aura | -8.3% | binary | -11.1% | -7.2% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Slowing Hex | T2 spi | Hunter's Aura | -9.4% | binary | -12.7% | -9.5% | -4.8k W, +4.8k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Warp Stone | T3 vit | Spirit Resilience | -5.0% | Gun:+1.0% | +1.0% | -6.3% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Spirit Resilience | -8.4% | Gun:-0.1% | -4.7% | +1.3% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Return Fire | T2 vit | Spirit Resilience (+Monster Rounds) | -6.6% | Gun:-1.2% | +0.7% | -12.4% | -8.0k V | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Plated Armor | T4 vit | Scourge | -8.7% | Gun:-2.3% | -25.2% | +8.3% | +11.2k V, -8.0k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Dispel Magic | T3 vit | Spirit Resilience | -2.7% | binary | +1.5% | -5.7% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Debuff Reducer | T2 vit | Spirit Resilience (+Monster Rounds) | -2.9% | binary | +1.7% | -11.1% | -8.0k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Greater Expansion | T3 spi | Spirit Resilience | -3.0% | binary | +2.7% | -14.3% | -8.0k V, +11.2k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Scourge (+Stalker) | -4.6% | Sus:-3.7% | -2.7% | -10.8% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Spellbreaker | T4 vit | Scourge | -6.2% | Spi:-3.7% | -23.3% | +9.1% | +11.2k V, -8.0k S | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Majestic Leap | T3 vit | Spirit Resilience | -4.3% | binary | +1.2% | -9.1% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Healbane | T2 vit | Spirit Resilience (+Monster Rounds) | -5.1% | Sus:-4.3% | +3.3% | -15.4% | -8.0k V | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Stamina Mastery | T3 vit | Spirit Resilience | -4.7% | binary | +1.2% | -12.9% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Unstoppable | T4 vit | Scourge | -5.0% | binary | -21.2% | -1.1% | +11.2k V, -8.0k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Superior Duration | T3 spi | Scourge (+Stalker) | -5.1% | binary | -9.1% | -7.0% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Spirit Resilience | -6.0% | Sus:-5.7% | +9.0% | -18.0% | +8.0k W, -8.0k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Witchmail | T4 vit | Scourge | -8.6% | Spi:-6.5% | -20.1% | -1.6% | +11.2k V, -8.0k S | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Inhibitor | T4 vit | Scourge | -8.6% | Gun:-7.1% | -21.5% | +0.1% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Knockdown | T3 spi | Scourge (+Stalker) | -7.6% | binary | -10.8% | -10.7% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Focus Lens | T4 spi | Scourge | -6.6% | Spi:-7.9% | -4.9% | -10.6% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Slowing Hex | T2 spi | Spirit Resilience (+Monster Rounds) | -8.1% | binary | +2.2% | -17.8% | -8.0k V, +11.2k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Transcendent Cooldown | T4 spi | Scourge | -8.3% | binary | -15.1% | -10.2% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Crippling Headshot | T4 wea | Scourge | -9.8% | Sus:-9.3% | -11.1% | -11.4% | +11.2k W, -8.0k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Scourge | -9.5% | binary | -23.2% | -3.2% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Indomitable | T4 vit | Scourge | -9.8% | binary | -23.9% | -0.2% | +11.2k V, -8.0k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Counterspell | T3 vit | Scourge (+Cold Front) | -9.1% | Spi:-10.4% | -15.5% | -8.4% | +11.2k V, -8.0k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Phantom Strike | T4 vit | Scourge | -11.0% | binary | -15.2% | -11.8% | +11.2k V, -8.0k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge | -11.8% | binary | -19.6% | -5.6% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Silencer | T4 wea | Scourge | -14.2% | Spi:-14.4% | -20.7% | -10.2% | +11.2k W, -8.0k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Refresher | T4 spi | Scourge | -14.5% | binary | -18.5% | -13.4% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -16.5% | binary | -22.8% | -13.4% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 36,400g spent, 2,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Juggernaut (+Enduring Speed) | +0.2% | Spi:+7.2% | +0.4% | +4.4% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut (+Enduring Speed) | -1.6% | Spi:+4.7% | +5.0% | -7.1% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Focus Lens | T4 spi | Juggernaut (+Enduring Speed) | -4.7% | Spi:-1.4% | +17.0% | -15.8% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Unstoppable | T4 vit | Juggernaut (+Enduring Speed) | -2.0% | binary | +2.0% | -5.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Counterspell | T3 vit | Bullet Resilience | -6.3% | Spi:-2.8% | +1.1% | -16.1% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Crippling Headshot | T4 wea | Juggernaut (+Enduring Speed) | -3.8% | Sus:-3.3% | +15.9% | -16.0% | +11.2k W, -16.0k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Decay | T3 spi | Greater Expansion | -4.4% | Sus:-3.4% | +7.8% | -3.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Plated Armor | T4 vit | Juggernaut (+Enduring Speed) | -3.7% | Gun:-3.6% | -1.0% | +1.0% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Toxic Bullets | T3 wea | Greater Expansion | -4.2% | Sus:-3.7% | +6.7% | -4.6% | +8.0k W, -11.2k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Bullet Resilience | -3.8% | binary | +0.9% | -9.4% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Bullet Resilience | -4.0% | binary | +4.0% | -13.9% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Debuff Reducer | T2 vit | Greater Expansion | -4.0% | binary | -1.6% | +1.7% | -11.2k S | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Indomitable | T4 vit | Juggernaut (+Enduring Speed) | -4.2% | binary | +0.2% | -6.0% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Silencer | T4 wea | Juggernaut (+Enduring Speed) | -8.0% | Spi:-4.3% | +3.2% | -14.8% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Warp Stone | T3 vit | Greater Expansion | -7.2% | Gun:-4.7% | -2.6% | +1.3% | -11.2k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Healbane | T2 vit | Greater Expansion | -5.7% | Sus:-4.8% | +0.8% | -3.9% | -11.2k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Transcendent Cooldown | T4 spi | Juggernaut (+Enduring Speed) | -4.9% | binary | +4.1% | -13.9% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Return Fire | T2 vit | Spirit Resilience | -10.6% | Gun:-5.1% | +0.6% | -17.1% | -16.0k V | 1600 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Divine Barrier | T4 vit | Juggernaut (+Enduring Speed) | -5.6% | binary | +0.8% | -8.6% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Majestic Leap | T3 vit | Bullet Resilience | -5.6% | binary | +0.2% | -12.4% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Bullet Resilience | -5.6% | binary | +0.3% | -15.7% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Inhibitor | T4 vit | Spirit Resilience + Greater Expansion | -12.0% | Gun:-6.6% | +1.3% | -11.8% | -11.2k S | 1600 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Phantom Strike | T4 vit | Juggernaut (+Enduring Speed) | -7.1% | binary | +8.9% | -16.1% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Knockdown | T3 spi | Greater Expansion | -7.2% | binary | -1.1% | -2.9% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Metal Skin | T3 vit | Greater Expansion | -11.6% | Gun:-7.3% | -7.5% | +6.7% | -11.2k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Greater Expansion | -8.2% | binary | -1.2% | -4.4% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Ethereal Shift | T4 spi | Juggernaut (+Enduring Speed) | -10.0% | binary | -1.1% | -11.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut (+Enduring Speed) | -12.3% | binary | +0.6% | -18.1% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut (+Enduring Speed) | -14.4% | binary | -4.7% | -18.1% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls; 35,600g spent, 2,800g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Witchmail | T4 vit | Juggernaut (+Enduring Speed) | +0.2% | Spi:+8.9% | +6.9% | -5.5% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.3% | Spi:+7.4% | -0.2% | -0.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Scourge | T4 spi | Juggernaut (+Enduring Speed) | -0.6% | Spi:+5.2% | +27.9% | -5.6% | -22.4k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Plated Armor | T4 vit | Colossus (+Extra Health) | -6.6% | Gun:+0.1% | -5.4% | -1.9% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Healbane | T2 vit | Stalker | -2.7% | Sus:-1.8% | -9.7% | -0.1% | -4.8k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.4% | binary | +2.2% | -9.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Indomitable | T4 vit | Juggernaut (+Enduring Speed) | -2.9% | binary | +1.5% | -4.5% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Juggernaut (+Enduring Speed) | -3.0% | binary | +7.8% | -13.4% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Return Fire | T2 vit | Stalker | -4.8% | Gun:-3.7% | -13.0% | +2.0% | -4.8k W | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Silencer | T4 wea | Juggernaut (+Enduring Speed) | -8.9% | Spi:-4.2% | +6.4% | -14.2% | +11.2k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Focus Lens | T4 spi | Juggernaut (+Enduring Speed) | -8.1% | Spi:-4.5% | +20.4% | -16.1% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Counterspell | T3 vit | Juggernaut (+Enduring Speed) | -8.2% | Spi:-4.7% | +1.0% | -14.5% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Dispel Magic | T3 vit | Juggernaut (+Enduring Speed) | -4.7% | binary | +0.9% | -7.6% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Divine Barrier | T4 vit | Juggernaut (+Enduring Speed) | -4.8% | binary | +1.4% | -8.3% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Slowing Hex | T2 spi | Stalker | -5.3% | binary | -11.9% | -0.8% | -4.8k W, +8.0k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Warp Stone | T3 vit | Colossus (+Weapon Shielding) | -9.3% | Gun:-5.8% | -5.1% | -10.2% | OK | 400 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Superior Duration | T3 spi | Juggernaut (+Compress Cooldown) | -6.0% | binary | +5.8% | -15.3% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Crippling Headshot | T4 wea | Juggernaut (+Enduring Speed) | -6.4% | Sus:-6.1% | +20.9% | -15.9% | +11.2k W, -22.4k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Toxic Bullets | T3 wea | Juggernaut (+Compress Cooldown) | -7.4% | Sus:-7.1% | +12.7% | -19.7% | +8.0k W, -22.4k V, +8.0k S | 800 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Majestic Leap | T3 vit | Juggernaut (+Enduring Speed) | -7.1% | binary | +0.0% | -11.3% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Inhibitor | T4 vit | Colossus (+Extra Health) | -7.7% | Gun:-7.2% | -1.2% | -8.8% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Stamina Mastery | T3 vit | Juggernaut (+Enduring Speed) | -7.2% | binary | +0.1% | -14.2% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Juggernaut (+Compress Cooldown) | -8.0% | Sus:-7.4% | +12.1% | -18.4% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Colossus (+Weapon Shielding) | -13.5% | Gun:-8.0% | -9.7% | -5.7% | OK | 400 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Knockdown | T3 spi | Juggernaut (+Compress Cooldown) | -8.8% | binary | +2.5% | -18.3% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Phantom Strike | T4 vit | Juggernaut (+Enduring Speed) | -9.1% | binary | +9.6% | -15.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Juggernaut (+Enduring Speed) | -9.9% | binary | +1.2% | -10.3% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut (+Enduring Speed) | -13.1% | binary | +3.3% | -17.6% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut (+Enduring Speed) | -14.4% | binary | -2.2% | -17.6% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |