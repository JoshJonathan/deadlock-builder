# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 3 core archetypes and 2 draft branches, producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.436 (Spi=0.44/Gun=0.43) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=111 (TeamShred=1) | 5s=662 | FEHP=1657 [S:1658/B:1657/G:1655] | SEHP=1630 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.447 (Spi=0.44/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=108 (TeamShred=1) | 5s=657 | FEHP=1891 [S:1843/B:1890/G:1948] | SEHP=1848 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.167 (Spi=1.17/Gun=1.16) | Cost=14,400 (+300 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=261 (TeamShred=5) | 5s=1481 | FEHP=4503 [S:4512/B:4506/G:4487] | SEHP=4092 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.223 (Spi=1.22/Gun=1.23) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=296 (TeamShred=6) | 5s=1702 | FEHP=4723 [S:4677/B:4727/G:4771] | SEHP=4281 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.844 (Spi=1.89/Gun=1.81) | Cost=25,600 (+700 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=407 (TeamShred=12) | 5s=2140 | FEHP=7002 [S:7253/B:6997/G:6711] | SEHP=6503 | UltR=12.7m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.791 (Spi=1.83/Gun=1.76) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=406 (TeamShred=11) | 5s=2044 | FEHP=7185 [S:7374/B:7183/G:6962] | SEHP=6564 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.670 (Spi=2.67/Gun=2.67) | Cost=38,400 (+850 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=454 (TeamShred=18) | 5s=2338 | FEHP=11094 [S:11089/B:11100/G:11089] | SEHP=10208 | UltR=23.2m | ShredB=21%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.721 (Spi=2.72/Gun=2.73) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=434 (TeamShred=13) | 5s=2162 | FEHP=13964 [S:13691/B:13973/G:14275] | SEHP=12235 | UltR=17.0m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0860):** early_4.8k=0.1433 (Fl=133g) | mid_14.4k=0.0841 (Fl=829g) | late_25.6k=0.0743 (Fl=1386g) | end_38.4k=0.0682 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0862):** early_4.8k=0.1403 (Fl=267g) | mid_14.4k=0.0854 (Fl=667g) | late_25.6k=0.0771 (Fl=686g) | end_38.4k=0.0648 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Blasted T3 (18 AP) -> Rising Ram T2 (20 AP) -> Rising Ram T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9549, J_42m=0.9566 (+8.4% J_32m / +8.7% J_42m vs Phantom_Cluster0_Bashdown; +12.3% J_32m / +12.7% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8806, J_42m=0.8797 | trips=17 (4, 6, 3, 4) | farm_loss=1518g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8503, J_42m=0.8488 | trips=16 (4, 4, 4, 4) | farm_loss=1531g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9419 (raw=0.9559, pres=-0.0140) | trips=19 (5, 5, 4, 5) | farm_loss=1796g | sell_loss=1200g (sells=2, rebuys=0) | cult_div=0g | 4.8k=(7600.0, 14336.0, 18994.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1796g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2420g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3891g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4700g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5645g, sl= 5, +1600g): Battle Vest`
  - `V07 @ 10m ( 7600g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 11m ( 8700g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 13m (10846g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14336g, sl= 8, +3200g): Rapid Recharge`
  - `V11 @ 18m (16671g, sl= 8, +2800g): Hunter's Aura (SELL:Monster Rounds)`
  - `V12 @ 20m (18994g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V13 @ 23m (22821g, sl= 9, +3200g): Bullet Resilience`
  - `V14 @ 25m (25345g, sl=10, +3200g): Spirit Resilience`
  - `V15 @ 28m (29289g, sl=11, +3200g): Superior Cooldown`
  - `V16 @ 31m (33181g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 36m (39812g, sl=12, +6400g): Spellbreaker`
  - `V18 @ 40m (44900g, sl=11, +4800g): Colossus (UPG:Extra Health, SELL:Battle Vest)`
  - `V19 @ 41m (46184g, sl=12, +1600g): Melee Charge`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.442 (Spi=0.45/Gun=0.43) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=92 (TeamShred=0) | 5s=595 | FEHP=1865 [S:1863/B:1865/G:1867] | SEHP=1769 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Close Quarters (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG1 @17AP]):** Score=1.204 (Spi=1.23/Gun=1.19) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=1600/5600/6400 | DPS=235 (TeamShred=4) | 5s=1431 | FEHP=4832 [S:4955/B:4831/G:4687] | SEHP=4253 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Close Quarters (T1), Monster Rounds (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3)
    Stage 2 Visits: Battle Vest (@8m/5.6k, +1600g) -> Enchanter's Emblem (@10m/7.6k, +1600g) -> Spirit Strike (@11m/8.7k, +800g) -> Spirit Snatch (@13m/10.8k, +2400g, upg:Spirit Strike) -> Rapid Recharge (@16m/14.3k, +3200g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl3/R2/CG1 @24AP]):** Score=1.958 (Spi=1.95/Gun=1.97) | Cost=24,800 (+400 loss) | Sl=10 (Act=0) | W/V/S=6400/12000/6400 | DPS=330 (TeamShred=13) | 5s=1863 | FEHP=9667 [S:9581/B:9673/G:9760] | SEHP=9035 | UltR=12.0m | ShredB=9%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Hunter's Aura (@18m/16.7k, +2800g, sell:Monster Rounds) -> Point Blank (@20m/19.0k, +2400g, upg:Close Quarters) -> Bullet Resilience (@23m/22.8k, +3200g) -> Spirit Resilience (@25m/25.3k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=1.962 (Spi=1.96/Gun=1.98) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=1) | W/V/S=4800/11200/8000 | DPS=334 (TeamShred=13) | 5s=1878 | FEHP=9656 [S:9572/B:9662/G:9746] | SEHP=8699 | UltR=12.0m | ShredB=9%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.567 (Spi=2.50/Gun=2.69) | Cost=32,800 (+400 loss) | Sl=11 (Act=0) | W/V/S=6400/16800/9600 | DPS=382 (TeamShred=19) | 5s=2060 | FEHP=13430 [S:12552/B:13412/G:14515] | SEHP=12557 | UltR=12.0m | ShredB=9%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4)
    Stage 2 Visits: Superior Cooldown (@28m/29.3k, +3200g) -> Juggernaut (@31m/33.2k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=2.898 (Spi=2.87/Gun=2.96) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/22400/8000 | DPS=393 (TeamShred=21) | 5s=2131 | FEHP=17480 [S:17143/B:17489/G:17868] | SEHP=16027 | UltR=12.0m | ShredB=15%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.620 (Spi=3.62/Gun=3.64) | Cost=44,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/9600 | DPS=454 (TeamShred=22) | 5s=2440 | FEHP=21518 [S:21489/B:21528/G:21536] | SEHP=18426 | UltR=17.0m | ShredB=9%
    Items: Enchanter's Emblem (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@36m/39.8k, +6400g) -> Colossus (@40m/44.9k, +4800g, upg:Extra Health, sell:Battle Vest) -> Melee Charge (@41m/46.2k, +1600g)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Blasted T1 (2 AP) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T2 (12 AP) -> Chain Gang T2 (14 AP) -> Chain Gang T3 (19 AP) -> Blasted T3 (24 AP) -> Rising Ram T1 (25 AP) -> Rising Ram T2 (27 AP) -> Rising Ram T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9209 (raw=0.9380, pres=-0.0170) | trips=20 (3, 6, 4, 7) | farm_loss=2163g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(6566.0, 17745.0, None)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Health`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Charge`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  8m ( 5628g, sl= 4, +3200g): Bullet Resilience`
  - `V05 @  9m ( 6566g, sl= 5, + 800g): Sprint Boots`
  - `V06 @ 10m ( 7606g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 13m (10899g, sl= 6, +3200g): Spirit Resilience`
  - `V08 @ 14m (12015g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 16m (14268g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 19m (17745g, sl= 8, +3200g): Greater Expansion`
  - `V11 @ 22m (21474g, sl= 8, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V12 @ 24m (24011g, sl= 9, +1600g): Enchanter's Emblem`
  - `V13 @ 25m (25174g, sl=10, +1600g): Debuff Reducer`
  - `V14 @ 27m (27732g, sl=10, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V15 @ 28m (28952g, sl=11, +1600g): Compress Cooldown`
  - `V16 @ 30m (31534g, sl=11, +1600g): Superior Cooldown (UPG:Compress Cooldown)`
  - `V17 @ 33m (35430g, sl=10, +5200g): Colossus (UPG:Extra Health, SELL:Monster Rounds)`
  - `V18 @ 35m (38057g, sl=11, +1600g): Battle Vest`
  - `V19 @ 39m (43019g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V20 @ 40m (44230g, sl=12, +1600g): Melee Charge`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R0/CG1 @6AP]):** Score=0.389 (Spi=0.40/Gun=0.38) | Cost=2,400 | Sl=3 (Act=0) | W/V/S=800/800/800 | DPS=81 (TeamShred=0) | 5s=512 | FEHP=1772 [S:1774/B:1772/G:1770] | SEHP=1639 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Monster Rounds (T1)
    Stage 2 Visits: Extra Health (@2m/1.2k, +800g) -> Extra Charge (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R0/CG2 @17AP]):** Score=1.537 (Spi=1.56/Gun=1.52) | Cost=13,600 | Sl=7 (Act=0) | W/V/S=800/8800/4000 | DPS=183 (TeamShred=6) | 5s=1035 | FEHP=6677 [S:6774/B:6677/G:6561] | SEHP=5282 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Monster Rounds (T1), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
    Stage 2 Visits: Bullet Resilience (@8m/5.6k, +3200g) -> Sprint Boots (@9m/6.6k, +800g) -> Enduring Speed (@10m/7.6k, +800g, upg:Sprint Boots) -> Spirit Resilience (@13m/10.9k, +3200g) -> Spirit Strike (@14m/12.0k, +800g) -> Spirit Snatch (@16m/14.3k, +2400g, upg:Spirit Strike)
- **`late_25.6k` Traj #1 (Skills[B3/Bl3/R0/CG3 @24AP]):** Score=2.850 (Spi=2.86/Gun=2.87) | Cost=24,800 | Sl=10 (Act=0) | W/V/S=800/16800/7200 | DPS=247 (TeamShred=8) | 5s=1307 | FEHP=11518 [S:11481/B:11523/G:11554] | SEHP=9749 | UltR=22.1m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Monster Rounds (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
    Stage 2 Visits: Greater Expansion (@19m/17.7k, +3200g) -> Juggernaut (@22m/21.5k, +4800g, upg:Enduring Speed) -> Enchanter's Emblem (@24m/24.0k, +1600g) -> Debuff Reducer (@25m/25.2k, +1600g)
- **`late_25.6k` Stage-1 Alt:** Score=2.722 (Spi=2.84/Gun=2.64) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=0/14400/11200 | DPS=302 (TeamShred=8) | 5s=1664 | FEHP=9526 [S:10011/B:9507/G:8980] | SEHP=7729 | UltR=22.1m | ShredB=0%
    Items: Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Fortitude (T3), Spirit Resilience (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R2/CG3 @29AP]):** Score=4.614 (Spi=4.57/Gun=4.74) | Cost=36,800 (+400 loss) | Sl=11 (Act=1) | W/V/S=0/24000/12800 | DPS=348 (TeamShred=12) | 5s=1864 | FEHP=16460 [S:15963/B:16463/G:17051] | SEHP=13370 | UltR=22.1m | ShredB=0%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Rapid Recharge (@27m/27.7k, +2400g, upg:Extra Charge) -> Compress Cooldown (@28m/29.0k, +1600g) -> Superior Cooldown (@30m/31.5k, +1600g, upg:Compress Cooldown) -> Colossus (@33m/35.4k, +5200g, upg:Extra Health, sell:Monster Rounds) -> Battle Vest (@35m/38.1k, +1600g)
- **`end_38.4k` Stage-1 Alt:** Score=4.701 (Spi=4.74/Gun=4.69) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=1600/24000/11200 | DPS=410 (TeamShred=12) | 5s=2091 | FEHP=15920 [S:15809/B:15930/G:16036] | SEHP=13196 | UltR=22.1m | ShredB=0%
    Items: Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4), Witchmail (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.032 (Spi=6.08/Gun=6.03) | Cost=43,200 (+400 loss) | Sl=12 (Act=1) | W/V/S=1600/28800/12800 | DPS=406 (TeamShred=14) | 5s=2092 | FEHP=23445 [S:23660/B:23447/G:23183] | SEHP=18592 | UltR=22.1m | ShredB=0%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@39m/43.0k, +4800g, upg:Debuff Reducer) -> Melee Charge (@40m/44.2k, +1600g)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Blasted T3 (18 AP) -> Rising Ram T2 (20 AP) -> Rising Ram T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9603 (raw=0.9754, pres=-0.0151) | trips=18 (4, 5, 4, 5) | farm_loss=1725g | sell_loss=1600g (sells=3, rebuys=0) | cult_div=0g | 4.8k=(7710.0, 13398.0, 15718.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1785g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2423g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3903g, sl= 4, + 800g): Spirit Strike`
  - `V05 @  8m ( 5678g, sl= 4, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V06 @ 10m ( 7710g, sl= 5, +1600g): Bullet Resist Shredder`
  - `V07 @ 11m ( 8816g, sl= 6, +1600g): Battle Vest`
  - `V08 @ 12m ( 9920g, sl= 7, + 800g): Melee Lifesteal`
  - `V09 @ 15m (13398g, sl= 8, +3200g): Lifestrike + Close Quarters (UPG:Melee Lifesteal)`
  - `V10 @ 17m (15718g, sl= 8, +2800g): Hunter's Aura (SELL:Extra Health)`
  - `V11 @ 19m (18059g, sl= 8, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V12 @ 22m (21858g, sl= 9, +4000g): Melee Charge + Point Blank (UPG:Close Quarters)`
  - `V13 @ 23m (23070g, sl= 9, +1200g): Enchanter's Emblem (SELL:Monster Rounds)`
  - `V14 @ 26m (26967g, sl=10, +3200g): Spirit Resilience`
  - `V15 @ 28m (29569g, sl=11, +3200g): Weighted Shots`
  - `V16 @ 32m (34843g, sl=11, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V17 @ 34m (37498g, sl=12, +3200g): Bullet Resilience`
  - `V18 @ 39m (43937g, sl=12, +5600g): Colossus (SELL:Battle Vest)`
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R1/CG1 @6AP]):** Score=0.370 (Spi=0.38/Gun=0.36) | Cost=3,200 | Sl=4 (Act=0) | W/V/S=800/800/1600 | DPS=87 (TeamShred=0) | 5s=581 | FEHP=1679 [S:1683/B:1679/G:1673] | SEHP=1632 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Spirit Strike (T1), Extra Health (T1), Monster Rounds (T1)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Spirit Strike (@6m/3.9k, +800g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG1 @17AP]):** Score=1.052 (Spi=1.05/Gun=1.05) | Cost=12,800 | Sl=8 (Act=0) | W/V/S=1600/5600/5600 | DPS=220 (TeamShred=3) | 5s=1323 | FEHP=4623 [S:4591/B:4628/G:4653] | SEHP=4501 | UltR=12.0m | ShredB=8%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Spirit Snatch (T3), Lifestrike (T3)
    Stage 2 Visits: Spirit Snatch (@8m/5.7k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@10m/7.7k, +1600g) -> Battle Vest (@11m/8.8k, +1600g) -> Melee Lifesteal (@12m/9.9k, +800g) -> Lifestrike + Close Quarters (@15m/13.4k, +3200g, upg:Melee Lifesteal)
- **`late_25.6k` Traj #1 (Skills[B3/Bl3/R2/CG1 @24AP]):** Score=1.699 (Spi=1.69/Gun=1.72) | Cost=22,400 (+800 loss) | Sl=9 (Act=0) | W/V/S=8000/6400/8000 | DPS=384 (TeamShred=9) | 5s=2178 | FEHP=6748 [S:6571/B:6754/G:6950] | SEHP=7049 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Hunter's Aura (@17m/15.7k, +2800g, sell:Extra Health) -> Rapid Recharge (@19m/18.1k, +2400g, upg:Extra Charge) -> Melee Charge + Point Blank (@22m/21.9k, +4000g, upg:Close Quarters) -> Enchanter's Emblem (@23m/23.1k, +1200g, sell:Monster Rounds)
- **`late_25.6k` Stage-1 Alt:** Score=1.781 (Spi=1.79/Gun=1.77) | Cost=24,800 (+800 loss) | Sl=10 (Act=0) | W/V/S=8800/8000/8000 | DPS=389 (TeamShred=10) | 5s=2183 | FEHP=7782 [S:7856/B:7786/G:7686] | SEHP=7680 | UltR=12.0m | ShredB=24%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.558 (Spi=2.52/Gun=2.62) | Cost=36,800 (+800 loss) | Sl=12 (Act=0) | W/V/S=16000/12800/8000 | DPS=519 (TeamShred=16) | 5s=2711 | FEHP=12217 [S:11633/B:12218/G:12917] | SEHP=12784 | UltR=12.0m | ShredB=34%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Crushing Fists (T4)
    Stage 2 Visits: Spirit Resilience (@26m/27.0k, +3200g) -> Weighted Shots (@28m/29.6k, +3200g) -> Crushing Fists (@32m/34.8k, +4800g, upg:Melee Charge) -> Bullet Resilience (@34m/37.5k, +3200g)
- **`end_38.4k` Stage-1 Alt:** Score=2.524 (Spi=2.48/Gun=2.60) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=0) | W/V/S=19200/11200/6400 | DPS=552 (TeamShred=17) | 5s=2845 | FEHP=10860 [S:10225/B:10855/G:11633] | SEHP=11246 | UltR=12.0m | ShredB=33%
    Items: Battle Vest (T2), Stalker (T2), Swift Striker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Crushing Fists (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=2.911 (Spi=2.90/Gun=2.94) | Cost=41,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=16000/17600/8000 | DPS=549 (TeamShred=20) | 5s=2833 | FEHP=15061 [S:14705/B:15073/G:15468] | SEHP=14824 | UltR=17.0m | ShredB=34%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Colossus (T4), Crushing Fists (T4)
    Stage 2 Visits: Colossus (@39m/43.9k, +5600g, sell:Battle Vest)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9444 (vs Blind in spirit_skew: +4.1% J_32m / +4.6% J_42m) | trips=18 (5, 5, 3, 5) | farm_loss=1677g | sell_loss=400g (sells=1, rebuys=0) | 4.8k=(8790.0, 16711.0, 19095.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3918g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4786g, sl= 5, +1600g): Stalker`
  - `V06 @  8m ( 5747g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 11m ( 8790g, sl= 6, +3200g): Spirit Resilience`
  - `V08 @ 12m ( 9894g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 14m (12091g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14389g, sl= 8, +1600g): Enchanter's Emblem`
  - `V11 @ 18m (16711g, sl= 9, +3200g): Rapid Recharge`
  - `V12 @ 20m (19095g, sl= 9, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V13 @ 25m (25642g, sl= 9, +6000g): Witchmail (SELL:Monster Rounds)`
  - `V14 @ 28m (29577g, sl=10, +3200g): Bullet Resilience`
  - `V15 @ 32m (34785g, sl=11, +6400g): Spellbreaker`
  - `V16 @ 37m (41408g, sl=11, +5600g): Colossus (UPG:Extra Health)`
  - `V17 @ 38m (42544g, sl=12, +1600g): Melee Charge`
  - `V18 @ 42m (48069g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +4.0% end vs Blind in `spirit_skew`):** Score=0.460 (Spi=0.46/Gun=0.46) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/1600/0 | DPS=113 (TeamShred=1) | 5s=663 | FEHP=1822 [S:1824/B:1822/G:1820] | SEHP=1726 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Sprint Boots (T1), Extended Magazine (T1), Monster Rounds (T1), Stalker (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Stalker (@7m/4.8k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +4.9% end vs Blind in `spirit_skew`):** Score=1.307 (Spi=1.31/Gun=1.31) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=3200/7200/3200 | DPS=210 (TeamShred=6) | 5s=1238 | FEHP=6219 [S:6219/B:6219/G:6219] | SEHP=5300 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enduring Speed (@8m/5.7k, +800g, upg:Sprint Boots) -> Spirit Resilience (@11m/8.8k, +3200g) -> Spirit Strike (@12m/9.9k, +800g) -> Spirit Snatch (@14m/12.1k, +2400g, upg:Spirit Strike) -> Enchanter's Emblem (@16m/14.4k, +1600g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +2.3% end vs Blind in `spirit_skew`):** Score=2.001 (Spi=2.00/Gun=2.00) | Cost=24,800 (+400 loss) | Sl=9 (Act=0) | W/V/S=4800/13600/6400 | DPS=341 (TeamShred=10) | 5s=1891 | FEHP=9090 [S:9090/B:9090/G:9090] | SEHP=8567 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Witchmail (T4)
    Stage 2 Visits: Rapid Recharge (@18m/16.7k, +3200g) -> Escalating Resilience (@20m/19.1k, +2400g, upg:Extended Magazine) -> Witchmail (@25m/25.6k, +6000g, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +13.1% end vs Blind in `spirit_skew`):** Score=2.779 (Spi=2.78/Gun=2.78) | Cost=34,400 (+400 loss) | Sl=11 (Act=0) | W/V/S=4800/23200/6400 | DPS=359 (TeamShred=14) | 5s=1959 | FEHP=16128 [S:16128/B:16128/G:16128] | SEHP=15128 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Spellbreaker (T4), Witchmail (T4)
    Stage 2 Visits: Bullet Resilience (@28m/29.6k, +3200g) -> Spellbreaker (@32m/34.8k, +6400g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +6.6% end vs Blind in `spirit_skew`):** Score=3.866 (Spi=3.87/Gun=3.87) | Cost=46,400 (+400 loss) | Sl=12 (Act=1) | W/V/S=11200/28800/6400 | DPS=505 (TeamShred=21) | 5s=2660 | FEHP=21260 [S:21260/B:21260/G:21260] | SEHP=18892 | UltR=17.0m | ShredB=23%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Spellbreaker (T4), Witchmail (T4), Crushing Fists (T4)
    Stage 2 Visits: Colossus (@37m/41.4k, +5600g, upg:Extra Health) -> Melee Charge (@38m/42.5k, +1600g) -> Crushing Fists (@42m/48.1k, +4800g, upg:Melee Charge)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9430 (vs Blind in gun_skew: +5.8% J_32m / +5.7% J_42m) | trips=18 (5, 5, 3, 5) | farm_loss=1688g | sell_loss=1600g (sells=3, rebuys=0) | 4.8k=(8786.0, 14420.0, 17931.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3918g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4786g, sl= 5, +1600g): Battle Vest`
  - `V06 @  8m ( 5747g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 11m ( 8786g, sl= 6, +3200g): Bullet Resilience`
  - `V08 @ 12m ( 9890g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 14m (12120g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14420g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V11 @ 19m (17931g, sl= 9, +4000g): Escalating Resilience + Stalker (UPG:Extended Magazine)`
  - `V12 @ 23m (23042g, sl= 9, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V13 @ 25m (25605g, sl=10, +3200g): Hunter's Aura`
  - `V14 @ 28m (29556g, sl=11, +3200g): Rapid Recharge`
  - `V15 @ 30m (32129g, sl=11, +2800g): Superior Cooldown (SELL:Monster Rounds)`
  - `V16 @ 32m (34682g, sl=11, +2800g): Spirit Resilience (SELL:Extra Health)`
  - `V17 @ 36m (40005g, sl=11, +5600g): Colossus (SELL:Battle Vest)`
  - `V18 @ 39m (43704g, sl=12, +3200g): Weighted Shots`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +4.4% end vs Blind in `gun_skew`):** Score=0.461 (Spi=0.46/Gun=0.47) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=94 (TeamShred=0) | 5s=582 | FEHP=2050 [S:1998/B:2049/G:2112] | SEHP=1941 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Extended Magazine (T1), Monster Rounds (T1), Battle Vest (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Battle Vest (@7m/4.8k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +12.7% end vs Blind in `gun_skew`):** Score=1.314 (Spi=1.31/Gun=1.31) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=1600/7200/4800 | DPS=207 (TeamShred=4) | 5s=1280 | FEHP=6374 [S:6374/B:6374/G:6374] | SEHP=5485 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Enduring Speed (@8m/5.7k, +800g, upg:Sprint Boots) -> Bullet Resilience (@11m/8.8k, +3200g) -> Spirit Strike (@12m/9.9k, +800g) -> Spirit Snatch (@14m/12.1k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@16m/14.4k, +1600g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +7.2% end vs Blind in `gun_skew`):** Score=2.115 (Spi=2.12/Gun=2.12) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=8800/12000/4800 | DPS=330 (TeamShred=21) | 5s=1821 | FEHP=11368 [S:11368/B:11368/G:11368] | SEHP=10777 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Stage 2 Visits: Escalating Resilience + Stalker (@19m/17.9k, +4000g, upg:Extended Magazine) -> Juggernaut (@23m/23.0k, +4800g, upg:Enduring Speed) -> Hunter's Aura (@25m/25.6k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +4.4% end vs Blind in `gun_skew`):** Score=2.894 (Spi=2.89/Gun=2.89) | Cost=33,600 (+800 loss) | Sl=11 (Act=0) | W/V/S=8000/14400/11200 | DPS=420 (TeamShred=29) | 5s=2249 | FEHP=14629 [S:14629/B:14629/G:14629] | SEHP=14972 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Stage 2 Visits: Rapid Recharge (@28m/29.6k, +3200g) -> Superior Cooldown (@30m/32.1k, +2800g, sell:Monster Rounds) -> Spirit Resilience (@32m/34.7k, +2800g, sell:Extra Health)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], -0.5% end vs Blind in `gun_skew`):** Score=3.624 (Spi=3.62/Gun=3.62) | Cost=41,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/19200/11200 | DPS=494 (TeamShred=35) | 5s=2639 | FEHP=18441 [S:18441/B:18441/G:18441] | SEHP=17817 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@36m/40.0k, +5600g, sell:Battle Vest) -> Weighted Shots (@39m/43.7k, +3200g)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -3.4% | Gun:+1.0% | -0.6% | -4.8% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -1.3% | binary | +0.6% | -4.1% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Enchanter's Emblem | -3.5% | Sus:-2.0% | +1.5% | -7.6% | OK | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Metal Skin | T3 vit | Rapid Recharge | -7.6% | Gun:-3.3% | -23.3% | +23.7% | +8.0k V, -4.8k S | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Warp Stone | T3 vit | Rapid Recharge | -5.2% | Gun:-3.6% | -17.3% | +12.9% | +8.0k V, -4.8k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Dispel Magic | T3 vit | Rapid Recharge | -3.7% | binary | -16.8% | +13.4% | +8.0k V, -4.8k S | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Rapid Recharge | -5.3% | Sus:-3.7% | -3.1% | +1.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Rapid Recharge | -4.2% | binary | -17.0% | +9.6% | +8.0k V, -4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Greater Expansion | T3 spi | Rapid Recharge | -4.9% | binary | -10.4% | +3.4% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Toxic Bullets | T3 wea | Rapid Recharge | -6.8% | Sus:-6.0% | -1.3% | -2.2% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Rapid Recharge | -6.2% | binary | -9.8% | +2.5% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Rapid Recharge | -7.0% | binary | -16.9% | +4.0% | +8.0k V, -4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Rapid Recharge | -8.0% | binary | -11.1% | +1.1% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Rapid Recharge | -9.1% | Spi:-8.7% | -17.0% | +4.3% | +8.0k V, -4.8k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Slowing Hex | T2 spi | Rapid Recharge | -9.0% | binary | -12.6% | -1.5% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Warp Stone | T3 vit | Spirit Resilience | -7.7% | Gun:-0.2% | +0.8% | -13.5% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Spellbreaker | T4 vit | Bullet Resilience + Spirit Resilience | -6.9% | Spi:-1.6% | +2.5% | -13.8% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Return Fire | T2 vit | Spirit Resilience | -9.7% | Gun:-2.9% | +0.8% | -17.8% | -11.2k V | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Witchmail | T4 vit | Hunter's Aura + Bullet Resilience | -14.1% | Spi:-3.0% | -8.2% | -20.3% | -4.8k W | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Dispel Magic | T3 vit | Spirit Resilience | -3.4% | binary | +2.1% | -9.0% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Metal Skin | T3 vit | Spirit Resilience | -12.6% | Gun:-3.5% | -6.2% | -9.1% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Toxic Bullets | T3 wea | Hunter's Aura | -4.9% | Sus:-4.5% | +0.1% | -9.2% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Counterspell | T3 vit | Bullet Resilience | -9.8% | Spi:-4.5% | +1.1% | -18.0% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Greater Expansion | T3 spi | Spirit Resilience | -4.8% | binary | +2.9% | -15.3% | -11.2k V, +8.0k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Hunter's Aura | -6.0% | Sus:-5.0% | -5.5% | -7.0% | -4.8k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Scourge | T4 spi | Hunter's Aura + Bullet Resilience | -14.9% | Spi:-6.2% | -2.9% | -21.7% | -4.8k W, -11.2k V, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Majestic Leap | T3 vit | Spirit Resilience | -6.3% | binary | +0.9% | -13.7% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Debuff Reducer | T2 vit | Spirit Resilience | -6.6% | binary | +2.5% | -15.3% | -11.2k V | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Plated Armor | T4 vit | Bullet Resilience + Spirit Resilience | -11.1% | Gun:-6.7% | +0.0% | -17.9% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Bullet Resilience + Spirit Resilience | -7.5% | binary | +5.3% | -24.3% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Focus Lens | T4 spi | Hunter's Aura + Bullet Resilience | -15.6% | Spi:-7.6% | +1.3% | -27.1% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Healbane | T2 vit | Point Blank | -9.0% | Sus:-8.0% | -17.5% | -1.9% | -4.8k W | 400 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Superior Duration | T3 spi | Bullet Resilience | -8.1% | binary | +3.3% | -17.4% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Spirit Resilience | -8.1% | binary | +1.0% | -17.4% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Slowing Hex | T2 spi | Rapid Recharge | -8.4% | binary | -9.0% | -2.1% | OK | 1600 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Knockdown | T3 spi | Spirit Resilience | -9.3% | binary | +1.8% | -18.5% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Hunter's Aura + Bullet Resilience | -18.7% | Spi:-10.0% | -6.0% | -26.4% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Bullet Resilience + Spirit Resilience | -10.8% | binary | +1.8% | -22.3% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Crippling Headshot | T4 wea | Hunter's Aura + Spirit Resilience | -11.6% | Sus:-11.1% | +6.6% | -24.6% | +8.0k W, -11.2k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Inhibitor | T4 vit | Hunter's Aura + Spirit Resilience | -13.4% | Gun:-11.1% | -12.4% | -15.2% | -4.8k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Divine Barrier | T4 vit | Bullet Resilience + Spirit Resilience | -11.4% | binary | +2.4% | -24.9% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Bullet Resilience + Spirit Resilience | -13.3% | binary | +11.4% | -31.4% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Transcendent Cooldown | T4 spi | Bullet Resilience + Spirit Resilience | -13.4% | binary | +8.8% | -34.1% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Ethereal Shift | T4 spi | Bullet Resilience + Spirit Resilience | -16.8% | binary | +1.6% | -29.2% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Bullet Resilience + Spirit Resilience | -19.8% | binary | +3.2% | -35.6% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Bullet Resilience + Spirit Resilience | -21.7% | binary | -2.3% | -35.6% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 33,200g spent, 5,200g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Spellbreaker | T4 vit | Juggernaut (+Enduring Speed) | +2.1% | Spi:+9.7% | +1.4% | +9.0% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Superior Cooldown | +2.5% | Spi:+5.7% | +1.6% | +14.7% | +22.4k V, -8.0k S | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Scourge | T4 spi | Juggernaut (+Enduring Speed) | -1.1% | Spi:+3.0% | +13.1% | -6.7% | -16.0k V, +16.0k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Unstoppable | T4 vit | Juggernaut (+Enduring Speed) | +1.7% | binary | +3.9% | -2.6% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Focus Lens | T4 spi | Juggernaut (+Enduring Speed) | -2.1% | Spi:+1.4% | +19.0% | -13.9% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Greater Expansion | T3 spi | Superior Cooldown | +0.2% | binary | -3.8% | +1.6% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Plated Armor | T4 vit | Superior Cooldown | -5.1% | Gun:-0.2% | -6.6% | +15.2% | +22.4k V, -8.0k S | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Decay | T3 spi | Superior Cooldown | -1.9% | Sus:-0.8% | +4.5% | -1.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Dispel Magic | T3 vit | Juggernaut (+Melee Charge) | -1.3% | binary | +7.7% | -8.0% | +8.0k W, -16.0k V | 800 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Transcendent Cooldown | T4 spi | upg:Superior Cooldown | -2.2% | binary | +2.2% | +1.5% | +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Inhibitor | T4 vit | Superior Cooldown | -2.2% | Gun:-2.5% | -2.3% | +12.5% | +22.4k V, -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Debuff Reducer | T2 vit | Superior Cooldown | -2.8% | binary | -4.7% | +3.3% | -8.0k S | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Toxic Bullets | T3 wea | Superior Cooldown | -3.4% | Sus:-2.9% | +3.5% | -3.5% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Crippling Headshot | T4 wea | Juggernaut (+Enduring Speed) | -3.5% | Sus:-2.9% | +16.5% | -14.5% | +11.2k W, -16.0k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Juggernaut (+Enduring Speed) | -3.3% | binary | +1.5% | -7.1% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Indomitable | T4 vit | Juggernaut (+Enduring Speed) | -3.4% | binary | +0.4% | -3.8% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Silencer | T4 wea | Juggernaut (+Enduring Speed) | -7.6% | Spi:-3.6% | +3.5% | -12.5% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Superior Duration | T3 spi | Superior Cooldown | -3.8% | binary | -2.9% | +1.2% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Superior Cooldown | -5.4% | Gun:-4.0% | -6.4% | +2.1% | -8.0k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Majestic Leap | T3 vit | Juggernaut (+Melee Charge) | -4.1% | binary | +7.1% | -12.5% | +8.0k W, -16.0k V | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Return Fire | T2 vit | Spirit Resilience | -10.7% | Gun:-4.2% | +0.8% | -19.6% | -16.0k V | 1600 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Superior Cooldown | -5.2% | Sus:-4.2% | -2.9% | -2.7% | -8.0k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Counterspell | T3 vit | Juggernaut (+Melee Charge) | -7.0% | Spi:-4.3% | +6.6% | -15.8% | +8.0k W, -16.0k V | 800 | -4.84% (12.1%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Superior Cooldown | -5.4% | binary | -4.9% | -1.7% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Juggernaut (+Melee Charge) | -5.5% | binary | +7.3% | -15.6% | +8.0k W, -16.0k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Phantom Strike | T4 vit | Juggernaut (+Enduring Speed) | -5.5% | binary | +9.4% | -14.4% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Slowing Hex | T2 spi | Superior Cooldown | -6.3% | binary | -5.0% | -3.2% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Ethereal Shift | T4 spi | Juggernaut (+Enduring Speed) | -6.9% | binary | +1.0% | -8.1% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Metal Skin | T3 vit | Superior Cooldown | -10.6% | Gun:-7.4% | -12.0% | +7.1% | -8.0k S | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Refresher | T4 spi | Juggernaut (+Enduring Speed) | -9.9% | binary | +2.6% | -16.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut (+Enduring Speed) | -12.0% | binary | -2.8% | -16.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Superior Cooldown + Battle Vest + upg:Debuff Reducer | -4.5% | Spi:+2.0% | -9.1% | +8.7% | -11.2k S | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Healbane | T2 vit | Battle Vest | -1.4% | Sus:-0.7% | +3.4% | -5.4% | OK | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Witchmail | T4 vit | Colossus + Battle Vest (+Extra Health) | -6.4% | Spi:-1.2% | -1.6% | -12.8% | OK | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Plated Armor | T4 vit | Enchanter's Emblem + Colossus (+Extra Health) | -10.9% | Gun:-1.5% | -7.1% | -10.4% | OK | 800 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Dispel Magic | T3 vit | Superior Cooldown | -3.8% | binary | -6.8% | +7.7% | -11.2k S | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Return Fire | T2 vit | Spirit Resilience | -11.7% | Gun:-4.1% | +0.9% | -15.5% | OK | 1600 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Superior Cooldown | -4.7% | Sus:-4.4% | +5.9% | -1.9% | -11.2k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Superior Cooldown | -5.3% | Sus:-4.6% | +4.9% | +0.1% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Colossus (+Weapon Shielding) | -8.4% | Gun:-4.6% | -6.0% | -8.7% | OK | 400 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Unstoppable | T4 vit | Colossus + upg:Debuff Reducer (+Extra Health) | -4.7% | binary | -4.1% | -10.4% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Slowing Hex | T2 spi | Battle Vest | -5.0% | binary | -1.1% | -6.5% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Superior Duration | T3 spi | Superior Cooldown | -5.2% | binary | -2.3% | +1.1% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Colossus (+Melee Charge) | -11.5% | Gun:-5.6% | -0.7% | -10.2% | -22.4k V | 400 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Superior Cooldown | -6.4% | binary | -7.5% | +3.1% | -11.2k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Superior Cooldown | -6.5% | binary | -7.5% | -0.4% | -11.2k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Scourge | T4 spi | Colossus + Battle Vest (+Extra Health) | -8.8% | Spi:-6.7% | +7.5% | -15.3% | -22.4k V, +16.0k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Knockdown | T3 spi | Superior Cooldown | -6.8% | binary | -5.5% | -0.0% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Superior Cooldown | -7.3% | Spi:-7.3% | -6.5% | -0.7% | -11.2k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Transcendent Cooldown | T4 spi | Rapid Recharge + Battle Vest + upg:Superior Cooldown (+Extra Charge) | -7.6% | binary | -8.3% | -6.9% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Indomitable | T4 vit | Colossus + Battle Vest (+Extra Health) | -8.3% | binary | -6.7% | -10.9% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Colossus + Battle Vest (+Extra Health) | -8.3% | binary | -5.7% | -14.7% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Inhibitor | T4 vit | Enchanter's Emblem + Colossus (+Extra Health) | -12.3% | Gun:-8.7% | -2.7% | -16.4% | OK | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Colossus + Battle Vest (+Extra Health) | -10.1% | Sus:-9.8% | +21.4% | -21.8% | +4.8k W, -22.4k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Colossus + Battle Vest (+Extra Health) | -12.2% | Spi:-10.4% | +5.8% | -19.9% | +4.8k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Focus Lens | T4 spi | Colossus + Battle Vest (+Extra Health) | -13.0% | Spi:-12.3% | +9.7% | -22.3% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Phantom Strike | T4 vit | Colossus + Battle Vest (+Extra Health) | -12.5% | binary | +3.8% | -20.9% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Colossus + Battle Vest (+Extra Health) | -13.2% | binary | -6.8% | -16.1% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Colossus + Battle Vest (+Extra Health) | -17.6% | binary | -5.4% | -23.3% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Colossus + Battle Vest (+Extra Health) | -18.9% | binary | -10.4% | -23.3% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |