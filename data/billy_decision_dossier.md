# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 1 unimodal core spine (`bashdown_tempo`) and 2 empirically calibrated draft pivots (`spirit_skew`, `gun_skew`), producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.424 (Spi=0.43/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=110 (TeamShred=1) | 5s=620 | FEHP=1632 [S:1633/B:1632/G:1631] | SEHP=1669 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.454 (Spi=0.45/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=110 (TeamShred=1) | 5s=619 | FEHP=1785 [S:1742/B:1787/G:1832] | SEHP=1871 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.186 (Spi=1.19/Gun=1.18) | Cost=14,400 (+300 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=261 (TeamShred=5) | 5s=1388 | FEHP=4311 [S:4321/B:4310/G:4298] | SEHP=4305 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.220 (Spi=1.22/Gun=1.22) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=290 (TeamShred=6) | 5s=1574 | FEHP=4343 [S:4305/B:4346/G:4382] | SEHP=4440 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.939 (Spi=1.99/Gun=1.91) | Cost=25,600 (+700 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=405 (TeamShred=12) | 5s=2017 | FEHP=6897 [S:7139/B:6875/G:6645] | SEHP=7052 | UltR=12.7m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.881 (Spi=1.93/Gun=1.86) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=401 (TeamShred=11) | 5s=1926 | FEHP=7063 [S:7246/B:7047/G:6871] | SEHP=7097 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.957 (Spi=2.97/Gun=2.95) | Cost=38,400 (+850 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=479 (TeamShred=17) | 5s=2356 | FEHP=10871 [S:10882/B:10871/G:10858] | SEHP=11148 | UltR=23.2m | ShredB=21%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.908 (Spi=2.91/Gun=2.92) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=437 (TeamShred=13) | 5s=2056 | FEHP=13613 [S:13380/B:13628/G:13863] | SEHP=13005 | UltR=17.0m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0879):** early_4.8k=0.1462 (Fl=133g) | mid_14.4k=0.0811 (Fl=829g) | late_25.6k=0.0769 (Fl=1386g) | end_38.4k=0.0751 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0882):** early_4.8k=0.1416 (Fl=267g) | mid_14.4k=0.0848 (Fl=667g) | late_25.6k=0.0799 (Fl=686g) | end_38.4k=0.0693 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (3 AP) -> Blasted T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Rising Ram T1 (11 AP) -> Chain Gang T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9585, J_42m=0.9590 (+8.7% J_32m / +9.3% J_42m vs Phantom_Cluster0_Bashdown; +7.5% J_32m / +8.8% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8819, J_42m=0.8777 | trips=17 (4, 5, 4, 4) | farm_loss=1518g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8916, J_42m=0.8815 | trips=16 (3, 5, 4, 4) | farm_loss=1475g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9394 (raw=0.9544, pres=-0.0150) | trips=18 (4, 4, 4, 6) | farm_loss=1879g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(7373.0, 12717.0, 23511.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Close Quarters`
  - `V04 @  7m ( 4666g, sl= 4, +1600g): Enchanter's Emblem`
  - `V05 @ 10m ( 7373g, sl= 5, +3200g): Bullet Resilience`
  - `V06 @ 11m ( 8355g, sl= 6, + 800g): Spirit Strike`
  - `V07 @ 13m (10473g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V08 @ 15m (12717g, sl= 6, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V09 @ 18m (16190g, sl= 7, +3200g): Spirit Resilience`
  - `V10 @ 20m (18518g, sl= 8, +1600g): Enduring Speed`
  - `V11 @ 22m (20994g, sl= 9, +2800g): Melee Charge + Debuff Reducer (SELL:Extra Health)`
  - `V12 @ 24m (23511g, sl=10, +3200g): Hunter's Aura`
  - `V13 @ 26m (26067g, sl=10, +2400g): Point Blank (UPG:Close Quarters)`
  - `V14 @ 29m (30020g, sl=11, +3200g): Greater Expansion`
  - `V15 @ 32m (33889g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V16 @ 35m (37908g, sl=12, +3200g): Superior Cooldown`
  - `V17 @ 39m (42930g, sl=12, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V18 @ 42m (47150g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R0/CG1 @6AP]):** Score=0.419 (Spi=0.44/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=87 (TeamShred=0) | 5s=510 | FEHP=2003 [S:2057/B:1999/G:1948] | SEHP=1982 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Enchanter's Emblem (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Enchanter's Emblem (@7m/4.7k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl1/R2/CG2 @17AP]):** Score=1.183 (Spi=1.18/Gun=1.19) | Cost=12,800 | Sl=6 (Act=0) | W/V/S=800/5600/6400 | DPS=210 (TeamShred=4) | 5s=1226 | FEHP=5168 [S:5116/B:5172/G:5224] | SEHP=4941 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Close Quarters (T1), Enchanter's Emblem (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Bullet Resilience (@10m/7.4k, +3200g) -> Spirit Strike (@11m/8.4k, +800g) -> Spirit Snatch (@13m/10.5k, +2400g, upg:Spirit Strike) -> Rapid Recharge (@15m/12.7k, +2400g, upg:Extra Charge)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=2.029 (Spi=2.05/Gun=2.02) | Cost=23,200 (+400 loss) | Sl=10 (Act=0) | W/V/S=5600/11200/6400 | DPS=327 (TeamShred=13) | 5s=1701 | FEHP=9216 [S:9274/B:9212/G:9154] | SEHP=8999 | UltR=12.0m | ShredB=9%
    Items: Close Quarters (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Spirit Resilience (@18m/16.2k, +3200g) -> Enduring Speed (@20m/18.5k, +1600g) -> Melee Charge + Debuff Reducer (@22m/21.0k, +2800g, sell:Extra Health) -> Hunter's Aura (@24m/23.5k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=2.063 (Spi=2.09/Gun=2.05) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=4800/12800/8000 | DPS=329 (TeamShred=15) | 5s=1713 | FEHP=9565 [S:9750/B:9550/G:9369] | SEHP=9299 | UltR=12.0m | ShredB=15%
    Items: Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Fortitude (T3), Spirit Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.259 (Spi=3.23/Gun=3.33) | Cost=36,800 (+400 loss) | Sl=12 (Act=0) | W/V/S=8000/16000/12800 | DPS=465 (TeamShred=18) | 5s=2312 | FEHP=13060 [S:12557/B:13086/G:13619] | SEHP=13090 | UltR=22.1m | ShredB=9%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4)
    Stage 2 Visits: Point Blank (@26m/26.1k, +2400g, upg:Close Quarters) -> Greater Expansion (@29m/30.0k, +3200g) -> Juggernaut (@32m/33.9k, +4800g, upg:Enduring Speed) -> Superior Cooldown (@35m/37.9k, +3200g)
- **`end_38.4k` Stage-1 Alt:** Score=3.155 (Spi=3.12/Gun=3.24) | Cost=35,200 (+2,400 loss) | Sl=12 (Act=0) | W/V/S=6400/16000/12800 | DPS=439 (TeamShred=21) | 5s=2207 | FEHP=12875 [S:12379/B:12900/G:13425] | SEHP=12909 | UltR=22.1m | ShredB=15%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=4.202 (Spi=4.21/Gun=4.23) | Cost=46,400 (+400 loss) | Sl=12 (Act=0) | W/V/S=12800/20800/12800 | DPS=554 (TeamShred=30) | 5s=2634 | FEHP=17945 [S:17904/B:17948/G:17989] | SEHP=18323 | UltR=22.1m | ShredB=25%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)
    Stage 2 Visits: Spellbreaker (@39m/42.9k, +4800g, upg:Debuff Reducer) -> Crushing Fists (@42m/47.1k, +4800g, upg:Melee Charge)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats (~29% Bullet / 71% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (3 AP) -> Blasted T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Rising Ram T1 (11 AP) -> Rising Ram T2 (13 AP) -> Chain Gang T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T3 (25 AP) -> Blasted T2 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9415 (vs Blind in spirit_skew: +2.4% J_32m / +2.6% J_42m) | trips=20 (4, 7, 4, 5) | farm_loss=1850g | sell_loss=1200g (sells=3, rebuys=0) | 4.8k=(6554.0, 12033.0, 21420.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  7m ( 4690g, sl= 4, +1600g): Enchanter's Emblem`
  - `V05 @  8m ( 5607g, sl= 5, + 800g): Sprint Boots`
  - `V06 @  8m ( 5583g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @  9m ( 6554g, sl= 6, + 800g): Melee Lifesteal`
  - `V08 @ 10m ( 7599g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 12m ( 9725g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 14m (12033g, sl= 7, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V11 @ 16m (14332g, sl= 6, +2400g): Spirit Resilience (SELL:Monster Rounds+Melee Lifesteal)`
  - `V12 @ 18m (16633g, sl= 7, +1600g): Melee Charge`
  - `V13 @ 21m (20229g, sl= 9, +3200g): Debuff Reducer + Slowing Bullets`
  - `V14 @ 22m (21420g, sl= 9, +1600g): Weighted Shots (UPG:Slowing Bullets)`
  - `V15 @ 24m (23952g, sl=10, +3200g): Greater Expansion`
  - `V16 @ 27m (27830g, sl=10, +2800g): Bullet Resilience (SELL:Extra Health)`
  - `V17 @ 31m (33057g, sl=11, +6400g): Witchmail`
  - `V18 @ 34m (37063g, sl=12, +3200g): Hunter's Aura`
  - `V19 @ 38m (42157g, sl=12, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V20 @ 41m (46137g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B2/Bl1/R0/CG1 @6AP], -13.6% end vs Blind in `spirit_skew`):** Score=0.362 (Spi=0.38/Gun=0.35) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=79 (TeamShred=0) | 5s=471 | FEHP=1987 [S:2040/B:1983/G:1932] | SEHP=1966 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Monster Rounds (T1), Enchanter's Emblem (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Enchanter's Emblem (@7m/4.7k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl1/R2/CG2 @17AP], +9.5% end vs Blind in `spirit_skew`):** Score=1.295 (Spi=1.29/Gun=1.29) | Cost=13,600 (+800 loss) | Sl=6 (Act=0) | W/V/S=0/7200/6400 | DPS=202 (TeamShred=5) | 5s=1184 | FEHP=5745 [S:5745/B:5745/G:5745] | SEHP=5495 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Sprint Boots (@8m/5.6k, +800g) -> Enduring Speed (@8m/5.6k, +800g, upg:Sprint Boots) -> Melee Lifesteal (@9m/6.6k, +800g) -> Spirit Strike (@10m/7.6k, +800g) -> Spirit Snatch (@12m/9.7k, +2400g, upg:Spirit Strike) -> Rapid Recharge (@14m/12.0k, +2400g, upg:Extra Charge) -> Spirit Resilience (@16m/14.3k, +2400g, sell:Monster Rounds+Melee Lifesteal)
- **`late_25.6k` Branch (Skills[B3/Bl1/R3/CG2 @24AP], -3.1% end vs Blind in `spirit_skew`):** Score=1.989 (Spi=1.99/Gun=1.99) | Cost=23,200 (+800 loss) | Sl=10 (Act=0) | W/V/S=4800/8800/9600 | DPS=334 (TeamShred=8) | 5s=1791 | FEHP=8063 [S:8063/B:8063/G:8063] | SEHP=7836 | UltR=15.6m | ShredB=0%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Spirit Resilience (T3), Weighted Shots (T3)
    Stage 2 Visits: Melee Charge (@18m/16.6k, +1600g) -> Debuff Reducer + Slowing Bullets (@21m/20.2k, +3200g) -> Weighted Shots (@22m/21.4k, +1600g, upg:Slowing Bullets) -> Greater Expansion (@24m/24.0k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +1.4% end vs Blind in `spirit_skew`):** Score=3.264 (Spi=3.26/Gun=3.26) | Cost=35,200 (+1,200 loss) | Sl=12 (Act=0) | W/V/S=8000/17600/9600 | DPS=470 (TeamShred=17) | 5s=2346 | FEHP=12625 [S:12625/B:12625/G:12625] | SEHP=12606 | UltR=22.1m | ShredB=9%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Witchmail (T4)
    Stage 2 Visits: Bullet Resilience (@27m/27.8k, +2800g, sell:Extra Health) -> Witchmail (@31m/33.1k, +6400g) -> Hunter's Aura (@34m/37.1k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +1.5% end vs Blind in `spirit_skew`):** Score=4.278 (Spi=4.28/Gun=4.28) | Cost=44,800 (+1,200 loss) | Sl=12 (Act=0) | W/V/S=12800/22400/9600 | DPS=557 (TeamShred=26) | 5s=2661 | FEHP=18129 [S:18129/B:18129/G:18129] | SEHP=18448 | UltR=22.1m | ShredB=26%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Spellbreaker (T4), Witchmail (T4), Crushing Fists (T4)
    Stage 2 Visits: Spellbreaker (@38m/42.2k, +4800g, upg:Debuff Reducer) -> Crushing Fists (@41m/46.1k, +4800g, upg:Melee Charge)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=3 gun/melee carries (~63% Bullet / 37% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (3 AP) -> Blasted T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Blasted T2 (6 AP) -> Chain Gang T1 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9207 (vs Blind in gun_skew: +0.6% J_32m / +0.6% J_42m) | trips=18 (4, 5, 4, 5) | farm_loss=1688g | sell_loss=400g (sells=1, rebuys=0) | 4.8k=(6375.0, 18501.0, 23480.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Sprint Boots`
  - `V04 @  6m ( 3799g, sl= 3, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V05 @  8m ( 5494g, sl= 4, +1600g): Battle Vest`
  - `V06 @  9m ( 6375g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @ 10m ( 7385g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 13m (10564g, sl= 7, +3200g): Bullet Resilience`
  - `V09 @ 15m (12781g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 18m (16234g, sl= 8, +3200g): Hunter's Aura`
  - `V11 @ 20m (18501g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V12 @ 22m (20969g, sl= 9, +1600g): Melee Charge`
  - `V13 @ 24m (23480g, sl=10, +3200g): Greater Expansion`
  - `V14 @ 28m (28696g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V15 @ 30m (31232g, sl=11, +3200g): Rapid Recharge`
  - `V16 @ 33m (35100g, sl=11, +2800g): Superior Cooldown (SELL:Extra Health)`
  - `V17 @ 35m (37691g, sl=12, +3200g): Spirit Resilience`
  - `V18 @ 39m (42684g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B2/Bl2/R0/CG0 @6AP], +12.7% end vs Blind in `gun_skew`):** Score=0.472 (Spi=0.47/Gun=0.48) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=94 (TeamShred=0) | 5s=492 | FEHP=1976 [S:1925/B:1979/G:2033] | SEHP=2010 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Sprint Boots (@4m/2.4k, +800g) -> Enduring Speed (@6m/3.8k, +800g, upg:Sprint Boots) -> Battle Vest (@8m/5.5k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +2.2% end vs Blind in `gun_skew`):** Score=1.218 (Spi=1.22/Gun=1.22) | Cost=12,800 | Sl=7 (Act=0) | W/V/S=800/8800/3200 | DPS=175 (TeamShred=2) | 5s=1020 | FEHP=5841 [S:5841/B:5841/G:5841] | SEHP=5602 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@9m/6.4k, +1600g) -> Spirit Strike (@10m/7.4k, +800g) -> Bullet Resilience (@13m/10.6k, +3200g) -> Spirit Snatch (@15m/12.8k, +2400g, upg:Spirit Strike)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], -2.1% end vs Blind in `gun_skew`):** Score=1.977 (Spi=1.98/Gun=1.98) | Cost=23,200 | Sl=10 (Act=0) | W/V/S=8000/8800/6400 | DPS=313 (TeamShred=14) | 5s=1695 | FEHP=8873 [S:8873/B:8873/G:8873] | SEHP=9177 | UltR=15.6m | ShredB=9%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Hunter's Aura (@18m/16.2k, +3200g) -> Escalating Resilience (@20m/18.5k, +2400g, upg:Extended Magazine) -> Melee Charge (@22m/21.0k, +1600g) -> Greater Expansion (@24m/23.5k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], -0.4% end vs Blind in `gun_skew`):** Score=3.343 (Spi=3.34/Gun=3.34) | Cost=36,800 (+400 loss) | Sl=12 (Act=0) | W/V/S=8000/16000/12800 | DPS=433 (TeamShred=20) | 5s=2180 | FEHP=14157 [S:14157/B:14157/G:14157] | SEHP=15259 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@28m/28.7k, +4800g, upg:Enduring Speed) -> Rapid Recharge (@30m/31.2k, +3200g) -> Superior Cooldown (@33m/35.1k, +2800g, sell:Extra Health) -> Spirit Resilience (@35m/37.7k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], -6.8% end vs Blind in `gun_skew`):** Score=3.949 (Spi=3.95/Gun=3.95) | Cost=41,600 (+400 loss) | Sl=12 (Act=0) | W/V/S=12800/16000/12800 | DPS=518 (TeamShred=35) | 5s=2498 | FEHP=15868 [S:15868/B:15868/G:15868] | SEHP=17828 | UltR=22.1m | ShredB=25%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists (@39m/42.7k, +4800g, upg:Melee Charge)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls; 12,800g spent, 1,600g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Rapid Recharge (+Extra Charge) | -5.2% | binary | -16.0% | +5.7% | -4.8k S | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Rapid Recharge (+Extra Charge) | -7.7% | Sus:-6.9% | -15.3% | +1.6% | -4.8k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Rapid Recharge (+Extra Charge) | -7.0% | binary | -12.4% | -1.4% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Return Fire | T2 vit | Rapid Recharge (+Extra Charge) | -8.0% | Gun:-7.2% | -17.3% | +4.3% | -4.8k S | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Dispel Magic | T3 vit | Bullet Resilience | -7.7% | binary | +2.3% | -11.6% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Counterspell | T3 vit | Bullet Resilience | -12.8% | Spi:-7.7% | +0.8% | -17.3% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Greater Expansion | T3 spi | Spirit Snatch | -8.2% | binary | -17.2% | -7.1% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Metal Skin | T3 vit | Bullet Resilience | -7.3% | Gun:-8.6% | -3.3% | -2.3% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Bullet Resilience | -10.7% | binary | +1.2% | -16.9% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Spirit Snatch | -11.9% | Sus:-11.2% | -13.2% | -11.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Stamina Mastery | T3 vit | Bullet Resilience | -11.2% | binary | +2.1% | -19.0% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Warp Stone | T3 vit | Spirit Snatch | -14.0% | Gun:-11.4% | -26.9% | -5.6% | +8.0k V, -4.8k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Superior Duration | T3 spi | Spirit Snatch | -11.6% | binary | -19.4% | -6.6% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Spirit Snatch | -13.1% | binary | -20.3% | -10.8% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Toxic Bullets | T3 wea | Spirit Snatch | -15.3% | Sus:-15.0% | -16.9% | -14.0% | -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,600g spent, 2,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Witchmail | T4 vit | Enduring Speed + Hunter's Aura | -6.6% | Spi:-0.9% | -6.4% | +1.8% | -4.8k W, +16.0k V | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Healbane | T2 vit | Enduring Speed | -2.7% | Sus:-0.9% | +0.5% | -1.3% | OK | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Enduring Speed | -2.9% | Gun:-2.2% | -2.3% | +1.7% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Greater Expansion | T3 spi | Spirit Resilience | -2.6% | binary | +6.7% | -15.9% | -11.2k V, +8.0k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Hunter's Aura + upg:Debuff Reducer | -8.0% | Spi:-3.3% | -15.3% | +9.7% | -4.8k W, +16.0k V | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Toxic Bullets | T3 wea | Hunter's Aura | -4.2% | Sus:-3.5% | +2.5% | -9.4% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Enduring Speed + Debuff Reducer | -4.0% | binary | -3.4% | +1.7% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Enduring Speed | -4.0% | binary | -1.1% | -4.3% | -11.2k V, +8.0k S | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Warp Stone | T3 vit | Spirit Resilience | -8.4% | Gun:-4.1% | +0.4% | -16.1% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Hunter's Aura | -6.1% | Sus:-4.1% | -4.5% | -7.5% | -4.8k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Unstoppable | T4 vit | Hunter's Aura + upg:Debuff Reducer | -5.5% | binary | -11.4% | -1.7% | -4.8k W, +16.0k V | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Plated Armor | T4 vit | Spirit Resilience + Debuff Reducer | -12.7% | Gun:-6.0% | -2.5% | -11.0% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Metal Skin | T3 vit | Spirit Resilience | -12.3% | Gun:-6.2% | -6.0% | -9.2% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Superior Duration | T3 spi | Hunter's Aura | -6.8% | binary | -12.0% | -2.1% | -4.8k W, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Scourge | T4 spi | Melee Charge + Hunter's Aura | -11.0% | Spi:-7.9% | -10.1% | -1.5% | -4.8k W, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Majestic Leap | T3 vit | Enduring Speed + Debuff Reducer | -8.0% | binary | -4.8% | -5.3% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Enduring Speed + Debuff Reducer | -8.0% | binary | -4.0% | -7.2% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Enduring Speed + Debuff Reducer | -8.2% | binary | -3.3% | -8.3% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Hunter's Aura | -10.5% | Spi:-8.6% | -15.0% | -6.6% | -4.8k W | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Focus Lens | T4 spi | Melee Charge + Hunter's Aura | -11.8% | Spi:-9.2% | -6.8% | -8.2% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Transcendent Cooldown | T4 spi | Melee Charge + Hunter's Aura | -9.2% | binary | -10.3% | -9.4% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Silencer | T4 wea | Melee Charge + Hunter's Aura | -13.5% | Spi:-10.0% | -12.2% | -5.2% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Spirit Resilience + Debuff Reducer | -10.8% | binary | -0.3% | -13.0% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Inhibitor | T4 vit | Spirit Resilience + Debuff Reducer | -14.6% | Gun:-11.4% | +0.8% | -21.0% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Melee Charge + Hunter's Aura | -12.0% | Sus:-11.5% | -6.8% | -8.9% | OK | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Spirit Resilience + Debuff Reducer | -11.9% | binary | +0.6% | -17.7% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Enduring Speed + Hunter's Aura | -12.1% | binary | -6.9% | -7.9% | -4.8k W, +16.0k V | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Melee Charge + Hunter's Aura | -17.8% | binary | -22.8% | -7.4% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Melee Charge + Hunter's Aura | -18.2% | binary | -18.4% | -11.3% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Melee Charge + Hunter's Aura | -19.6% | binary | -24.1% | -10.1% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.2% | Spi:+3.6% | -0.8% | +0.1% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut + Superior Cooldown (+Enduring Speed) | -4.9% | Spi:+1.2% | +0.8% | -7.5% | -11.2k S | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.5% | binary | +4.1% | -10.7% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Decay | T3 spi | Superior Cooldown | -3.4% | Sus:-1.6% | +0.6% | -0.3% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Superior Cooldown | -3.5% | Sus:-2.8% | +2.7% | -2.1% | +11.2k W, -11.2k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Superior Cooldown | -2.8% | binary | -7.2% | +7.8% | -11.2k S | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Healbane | T2 vit | Point Blank | -5.0% | Sus:-3.0% | -10.0% | -1.6% | -8.0k W | 400 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Superior Duration | T3 spi | Superior Cooldown | -4.5% | binary | -5.6% | +3.2% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Return Fire | T2 vit | Point Blank | -5.9% | Gun:-4.9% | -12.8% | +0.6% | -8.0k W | 400 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Knockdown | T3 spi | Superior Cooldown | -5.2% | binary | -6.5% | -0.2% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Warp Stone | T3 vit | Superior Cooldown | -6.2% | Gun:-5.5% | -8.2% | +1.9% | -11.2k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Superior Cooldown | -8.3% | Gun:-6.0% | -12.7% | +10.3% | -11.2k S | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Scourge | T4 spi | Hunter's Aura + Juggernaut (+Enduring Speed) | -11.0% | Spi:-6.1% | -1.9% | -17.2% | -8.0k W, -16.0k V, +16.0k S | 1600 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Majestic Leap | T3 vit | Superior Cooldown | -6.5% | binary | -8.1% | +0.8% | -11.2k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Focus Lens | T4 spi | Juggernaut + Superior Cooldown (+Enduring Speed) | -9.5% | Spi:-6.6% | +7.8% | -16.2% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Slowing Hex | T2 spi | Point Blank | -6.8% | binary | -13.4% | -2.5% | -8.0k W | 400 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Counterspell | T3 vit | Superior Cooldown | -7.0% | Spi:-6.8% | -8.6% | +0.9% | -11.2k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Stamina Mastery | T3 vit | Superior Cooldown | -7.0% | binary | -8.0% | -1.1% | -11.2k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Transcendent Cooldown | T4 spi | Juggernaut + upg:Superior Cooldown (+Enduring Speed) | -7.2% | binary | +2.8% | -17.2% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Plated Armor | T4 vit | Greater Expansion + Superior Cooldown | -10.9% | Gun:-7.3% | -14.4% | +10.3% | +22.4k V, -11.2k S | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Silencer | T4 wea | Point Blank + Juggernaut (+Enduring Speed) | -12.0% | Spi:-8.6% | -8.0% | -14.0% | +11.2k W, -16.0k V | 400 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Point Blank + Juggernaut (+Enduring Speed) | -9.3% | binary | -12.5% | -7.8% | -8.0k W | 400 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Point Blank + Juggernaut (+Enduring Speed) | -10.3% | binary | -11.6% | -12.4% | -8.0k W | 400 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Crippling Headshot | T4 wea | Point Blank + Juggernaut (+Enduring Speed) | -11.4% | Sus:-11.0% | -3.5% | -17.8% | +11.2k W, -16.0k V | 400 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Phantom Strike | T4 vit | Point Blank + Juggernaut (+Enduring Speed) | -11.2% | binary | -5.7% | -17.0% | -8.0k W | 400 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Inhibitor | T4 vit | Greater Expansion + Superior Cooldown | -12.4% | Gun:-11.7% | -11.5% | -1.7% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Ethereal Shift | T4 spi | Point Blank + Juggernaut (+Enduring Speed) | -15.3% | binary | -15.8% | -16.1% | -8.0k W, -16.0k V, +16.0k S | 400 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Point Blank + Juggernaut (+Enduring Speed) | -15.8% | binary | -11.6% | -19.8% | -8.0k W, -16.0k V, +16.0k S | 400 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Greater Expansion + Superior Cooldown | -17.3% | binary | -16.8% | -6.2% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |