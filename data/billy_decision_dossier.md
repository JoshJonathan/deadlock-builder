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
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.939 (Spi=2.94/Gun=2.95) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=440 (TeamShred=13) | 5s=2077 | FEHP=13599 [S:13366/B:13614/G:13850] | SEHP=13100 | UltR=17.0m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0879):** early_4.8k=0.1462 (Fl=133g) | mid_14.4k=0.0811 (Fl=829g) | late_25.6k=0.0769 (Fl=1386g) | end_38.4k=0.0751 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0882):** early_4.8k=0.1416 (Fl=267g) | mid_14.4k=0.0848 (Fl=667g) | late_25.6k=0.0799 (Fl=686g) | end_38.4k=0.0694 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Blasted T1 (2 AP) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T2 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9511, J_42m=0.9527 (+7.5% J_32m / +8.0% J_42m vs Phantom_Cluster0_Bashdown; +7.0% J_32m / +8.2% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8850, J_42m=0.8822 | trips=17 (4, 5, 4, 4) | farm_loss=1519g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8891, J_42m=0.8807 | trips=16 (3, 6, 3, 4) | farm_loss=1482g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9241 (raw=0.9382, pres=-0.0140) | trips=18 (4, 5, 3, 6) | farm_loss=1760g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(6376.0, 16104.0, 26024.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Close Quarters`
  - `V04 @  6m ( 3862g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  9m ( 6376g, sl= 5, +3200g): Bullet Resilience`
  - `V06 @ 10m ( 7375g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 11m ( 8358g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 13m (10458g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V09 @ 15m (12677g, sl= 7, +1600g): Enchanter's Emblem`
  - `V10 @ 18m (16104g, sl= 8, +4000g): Rapid Recharge + Debuff Reducer (UPG:Extra Charge)`
  - `V11 @ 21m (19655g, sl= 9, +3200g): Spirit Resilience`
  - `V12 @ 24m (23483g, sl=10, +4400g): Greater Expansion + Melee Charge (SELL:Extra Health)`
  - `V13 @ 26m (26024g, sl=10, +2400g): Point Blank (UPG:Close Quarters)`
  - `V14 @ 28m (28608g, sl=11, +1600g): Bullet Resist Shredder`
  - `V15 @ 31m (32475g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V16 @ 34m (36435g, sl=12, +3200g): Hunter's Aura`
  - `V17 @ 37m (40266g, sl=12, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V18 @ 41m (45521g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R0/CG1 @6AP]):** Score=0.383 (Spi=0.39/Gun=0.38) | Cost=3,200 | Sl=4 (Act=0) | W/V/S=800/1600/800 | DPS=86 (TeamShred=0) | 5s=498 | FEHP=1764 [S:1765/B:1764/G:1763] | SEHP=1746 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Sprint Boots (T1), Close Quarters (T1)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.155 (Spi=1.15/Gun=1.16) | Cost=12,000 | Sl=7 (Act=0) | W/V/S=800/7200/4000 | DPS=187 (TeamShred=4) | 5s=1049 | FEHP=5110 [S:5048/B:5115/G:5177] | SEHP=4946 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Bullet Resilience (@9m/6.4k, +3200g) -> Enduring Speed (@10m/7.4k, +800g, upg:Sprint Boots) -> Spirit Strike (@11m/8.4k, +800g) -> Spirit Snatch (@13m/10.5k, +2400g, upg:Spirit Strike) -> Enchanter's Emblem (@15m/12.7k, +1600g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.958 (Spi=2.02/Gun=1.92) | Cost=23,200 (+400 loss) | Sl=10 (Act=0) | W/V/S=2400/11200/9600 | DPS=297 (TeamShred=6) | 5s=1596 | FEHP=8787 [S:9126/B:8757/G:8436] | SEHP=8640 | UltR=15.6m | ShredB=0%
    Items: Close Quarters (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
    Stage 2 Visits: Rapid Recharge + Debuff Reducer (@18m/16.1k, +4000g, upg:Extra Charge) -> Spirit Resilience (@21m/19.7k, +3200g) -> Greater Expansion + Melee Charge (@24m/23.5k, +4400g, sell:Extra Health)
- **`late_25.6k` Stage-1 Alt:** Score=2.080 (Spi=2.10/Gun=2.07) | Cost=24,000 (+1,200 loss) | Sl=10 (Act=1) | W/V/S=4800/11200/8000 | DPS=334 (TeamShred=13) | 5s=1748 | FEHP=9411 [S:9533/B:9402/G:9281] | SEHP=9213 | UltR=12.0m | ShredB=9%
    Items: Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.136 (Spi=3.09/Gun=3.23) | Cost=35,200 (+400 loss) | Sl=12 (Act=0) | W/V/S=8000/16000/11200 | DPS=457 (TeamShred=20) | 5s=2296 | FEHP=13180 [S:12553/B:13209/G:13881] | SEHP=13157 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4)
    Stage 2 Visits: Point Blank (@26m/26.0k, +2400g, upg:Close Quarters) -> Bullet Resist Shredder (@28m/28.6k, +1600g) -> Juggernaut (@31m/32.5k, +4800g, upg:Enduring Speed) -> Hunter's Aura (@34m/36.4k, +3200g)
- **`end_38.4k` Stage-1 Alt:** Score=3.114 (Spi=3.10/Gun=3.15) | Cost=35,200 (+2,800 loss) | Sl=12 (Act=1) | W/V/S=4800/16000/14400 | DPS=440 (TeamShred=20) | 5s=2242 | FEHP=12313 [S:12072/B:12328/G:12574] | SEHP=12208 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Unstoppable (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=4.013 (Spi=4.00/Gun=4.06) | Cost=44,800 (+400 loss) | Sl=12 (Act=0) | W/V/S=12800/20800/11200 | DPS=538 (TeamShred=31) | 5s=2591 | FEHP=18063 [S:17852/B:18077/G:18292] | SEHP=18228 | UltR=22.1m | ShredB=28%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)
    Stage 2 Visits: Spellbreaker (@37m/40.3k, +4800g, upg:Debuff Reducer) -> Crushing Fists (@41m/45.5k, +4800g, upg:Melee Charge)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats (~29% Bullet / 71% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (3 AP) -> Blasted T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Rising Ram T1 (11 AP) -> Rising Ram T2 (13 AP) -> Chain Gang T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T3 (25 AP) -> Blasted T2 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9458 (vs Blind in spirit_skew: +3.7% J_32m / +3.8% J_42m) | trips=19 (5, 5, 4, 5) | farm_loss=1692g | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(6533.0, 15286.0, 18736.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Close Quarters`
  - `V04 @  6m ( 3863g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4672g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5590g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @  9m ( 6533g, sl= 6, + 800g): Melee Lifesteal`
  - `V08 @ 10m ( 7554g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 12m ( 9643g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 15m (13010g, sl= 7, +2800g): Spirit Resilience (SELL:Melee Lifesteal)`
  - `V11 @ 17m (15286g, sl= 7, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V12 @ 18m (16392g, sl= 8, +1600g): Melee Charge`
  - `V13 @ 20m (18736g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V14 @ 23m (22557g, sl=10, +3200g): Debuff Reducer + Bullet Resist Shredder`
  - `V15 @ 27m (27770g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V16 @ 30m (31682g, sl=11, +3200g): Greater Expansion`
  - `V17 @ 34m (36942g, sl=11, +5600g): Witchmail (SELL:Enduring Speed)`
  - `V18 @ 36m (39476g, sl=12, +3200g): Bullet Resilience`
  - `V19 @ 40m (44573g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B2/Bl1/R0/CG1 @6AP], +11.0% end vs Blind in `spirit_skew`):** Score=0.425 (Spi=0.43/Gun=0.42) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=89 (TeamShred=0) | 5s=511 | FEHP=1844 [S:1841/B:1844/G:1846] | SEHP=1827 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Enduring Speed (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl1/R2/CG2 @17AP], +3.2% end vs Blind in `spirit_skew`):** Score=1.192 (Spi=1.19/Gun=1.19) | Cost=12,000 (+400 loss) | Sl=7 (Act=0) | W/V/S=800/7200/4000 | DPS=183 (TeamShred=5) | 5s=1048 | FEHP=5668 [S:5668/B:5668/G:5668] | SEHP=5287 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.6k, +1600g) -> Melee Lifesteal (@9m/6.5k, +800g) -> Spirit Strike (@10m/7.6k, +800g) -> Spirit Snatch (@12m/9.6k, +2400g, upg:Spirit Strike) -> Spirit Resilience (@15m/13.0k, +2800g, sell:Melee Lifesteal)
- **`late_25.6k` Branch (Skills[B3/Bl1/R3/CG2 @24AP], -5.0% end vs Blind in `spirit_skew`):** Score=1.933 (Spi=1.93/Gun=1.93) | Cost=21,600 (+400 loss) | Sl=10 (Act=0) | W/V/S=4800/8800/8000 | DPS=347 (TeamShred=9) | 5s=1814 | FEHP=7967 [S:7967/B:7967/G:7967] | SEHP=7708 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Spirit Resilience (T3), Point Blank (T3)
    Stage 2 Visits: Rapid Recharge (@17m/15.3k, +2400g, upg:Extra Charge) -> Melee Charge (@18m/16.4k, +1600g) -> Point Blank (@20m/18.7k, +2400g, upg:Close Quarters) -> Debuff Reducer + Bullet Resist Shredder (@23m/22.6k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +4.6% end vs Blind in `spirit_skew`):** Score=3.225 (Spi=3.23/Gun=3.23) | Cost=35,200 (+1,200 loss) | Sl=11 (Act=1) | W/V/S=4800/19200/11200 | DPS=486 (TeamShred=12) | 5s=2438 | FEHP=12362 [S:12362/B:12362/G:12362] | SEHP=11718 | UltR=22.1m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Spirit Resilience (T3), Point Blank (T3), Colossus (T4), Witchmail (T4)
    Stage 2 Visits: Colossus (@27m/27.8k, +5600g, upg:Extra Health) -> Greater Expansion (@30m/31.7k, +3200g) -> Witchmail (@34m/36.9k, +5600g, sell:Enduring Speed)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +4.3% end vs Blind in `spirit_skew`):** Score=4.178 (Spi=4.18/Gun=4.18) | Cost=43,200 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=9600/22400/11200 | DPS=581 (TeamShred=20) | 5s=2779 | FEHP=16806 [S:16806/B:16806/G:16806] | SEHP=16824 | UltR=22.1m | ShredB=23%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Point Blank (T3), Colossus (T4), Witchmail (T4), Crushing Fists (T4)
    Stage 2 Visits: Bullet Resilience (@36m/39.5k, +3200g) -> Crushing Fists (@40m/44.6k, +4800g, upg:Melee Charge)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=3 gun/melee carries (~63% Bullet / 37% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Blasted T1 (2 AP) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Rising Ram T1 (11 AP) -> Rising Ram T2 (13 AP) -> Chain Gang T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T3 (25 AP) -> Blasted T2 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9371 (vs Blind in gun_skew: +2.8% J_32m / +2.7% J_42m) | trips=18 (4, 5, 4, 5) | farm_loss=1768g | sell_loss=800g (sells=1, rebuys=0) | 4.8k=(6373.0, 12710.0, 19774.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Close Quarters`
  - `V04 @  6m ( 3862g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  9m ( 6373g, sl= 5, +3200g): Bullet Resilience`
  - `V06 @ 10m ( 7385g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 11m ( 8369g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 13m (10485g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V09 @ 15m (12710g, sl= 6, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V10 @ 18m (16194g, sl= 8, +3200g): Battle Vest + Melee Charge`
  - `V11 @ 21m (19774g, sl= 9, +3200g): Hunter's Aura`
  - `V12 @ 23m (22291g, sl=10, +3200g): Spirit Resilience`
  - `V13 @ 25m (24823g, sl=10, +2400g): Point Blank (UPG:Close Quarters)`
  - `V14 @ 28m (28748g, sl=11, +3200g): Greater Expansion`
  - `V15 @ 31m (32648g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V16 @ 34m (36635g, sl=12, +3200g): Superior Cooldown`
  - `V17 @ 38m (41737g, sl=12, +5600g): Colossus (UPG:Extra Health)`
  - `V18 @ 41m (45723g, sl=11, +4000g): Crushing Fists (UPG:Melee Charge, SELL:Battle Vest)`
- **`early_4.8k` Branch (Skills[B2/Bl1/R0/CG1 @6AP], +0.0% end vs Blind in `gun_skew`):** Score=0.383 (Spi=0.39/Gun=0.38) | Cost=3,200 | Sl=4 (Act=0) | W/V/S=800/1600/800 | DPS=86 (TeamShred=0) | 5s=498 | FEHP=1764 [S:1765/B:1764/G:1763] | SEHP=1746 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Sprint Boots (T1), Close Quarters (T1)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g)
- **`mid_14.4k` Branch (Skills[B3/Bl1/R2/CG2 @17AP], +4.1% end vs Blind in `gun_skew`):** Score=1.211 (Spi=1.21/Gun=1.21) | Cost=12,800 | Sl=6 (Act=0) | W/V/S=800/5600/6400 | DPS=213 (TeamShred=2) | 5s=1220 | FEHP=4968 [S:4968/B:4968/G:4968] | SEHP=4762 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Close Quarters (T1), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Bullet Resilience (@9m/6.4k, +3200g) -> Enduring Speed (@10m/7.4k, +800g, upg:Sprint Boots) -> Spirit Strike (@11m/8.4k, +800g) -> Spirit Snatch (@13m/10.5k, +2400g, upg:Spirit Strike) -> Rapid Recharge (@15m/12.7k, +2400g, upg:Extra Charge)
- **`late_25.6k` Branch (Skills[B3/Bl1/R3/CG2 @24AP], +8.2% end vs Blind in `gun_skew`):** Score=2.067 (Spi=2.07/Gun=2.07) | Cost=24,800 | Sl=10 (Act=0) | W/V/S=8000/10400/6400 | DPS=346 (TeamShred=14) | 5s=1808 | FEHP=9305 [S:9305/B:9305/G:9305] | SEHP=9051 | UltR=12.0m | ShredB=9%
    Items: Extra Health (T1), Battle Vest (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Battle Vest + Melee Charge (@18m/16.2k, +3200g) -> Hunter's Aura (@21m/19.8k, +3200g) -> Spirit Resilience (@23m/22.3k, +3200g) -> Point Blank (@25m/24.8k, +2400g, upg:Close Quarters)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +0.1% end vs Blind in `gun_skew`):** Score=3.259 (Spi=3.26/Gun=3.26) | Cost=36,000 | Sl=12 (Act=0) | W/V/S=8000/15200/12800 | DPS=455 (TeamShred=20) | 5s=2271 | FEHP=13394 [S:13394/B:13394/G:13394] | SEHP=13378 | UltR=22.1m | ShredB=9%
    Items: Extra Health (T1), Battle Vest (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4)
    Stage 2 Visits: Greater Expansion (@28m/28.7k, +3200g) -> Juggernaut (@31m/32.6k, +4800g, upg:Enduring Speed) -> Superior Cooldown (@34m/36.6k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +1.8% end vs Blind in `gun_skew`):** Score=4.147 (Spi=4.15/Gun=4.15) | Cost=44,800 (+800 loss) | Sl=11 (Act=1) | W/V/S=12800/19200/12800 | DPS=568 (TeamShred=35) | 5s=2703 | FEHP=16916 [S:16916/B:16916/G:16916] | SEHP=16825 | UltR=22.1m | ShredB=25%
    Items: Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)
    Stage 2 Visits: Colossus (@38m/41.7k, +5600g, upg:Extra Health) -> Crushing Fists (@41m/45.7k, +4000g, upg:Melee Charge, sell:Battle Vest)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls; 12,000g spent, 2,400g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -5.8% | Gun:-2.5% | -0.4% | -7.4% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -3.3% | binary | +0.7% | -6.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Enchanter's Emblem | -5.3% | Sus:-4.5% | +1.8% | -9.4% | OK | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Enchanter's Emblem | -5.9% | binary | +5.2% | -12.1% | +4.8k S | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Counterspell | T3 vit | Bullet Resilience | -12.9% | Spi:-7.9% | +0.4% | -17.3% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Dispel Magic | T3 vit | Bullet Resilience | -8.0% | binary | +1.9% | -11.6% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Bullet Resilience | -8.4% | binary | +1.5% | -14.3% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Greater Expansion | T3 spi | Spirit Snatch | -8.6% | binary | -16.5% | -7.3% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Warp Stone | T3 vit | Spirit Snatch | -12.3% | Gun:-9.1% | -21.4% | -4.9% | +8.0k V | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Spirit Snatch | -11.2% | Sus:-10.4% | -11.1% | -11.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Spirit Snatch | -16.0% | Gun:-11.2% | -28.2% | +1.3% | +8.0k V | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Superior Duration | T3 spi | Spirit Snatch | -11.6% | binary | -18.0% | -7.7% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Bullet Resilience | -11.8% | binary | +1.5% | -19.0% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Toxic Bullets | T3 wea | Spirit Snatch | -12.6% | Sus:-12.3% | -10.5% | -13.5% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Spirit Snatch | -12.8% | binary | -19.1% | -10.9% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,600g spent, 2,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Toxic Bullets | T3 wea | Greater Expansion | -0.7% | Sus:+0.0% | +12.9% | -5.0% | +4.8k W, -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Witchmail | T4 vit | Debuff Reducer + Greater Expansion | -3.4% | Spi:-0.4% | +3.2% | +2.3% | +16.0k V, -8.0k S | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Decay | T3 spi | Greater Expansion | -2.6% | Sus:-0.6% | +5.1% | -3.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Healbane | T2 vit | Debuff Reducer | -2.8% | Sus:-0.8% | +1.2% | -5.5% | OK | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Spirit Resilience | -5.7% | Gun:-1.8% | +0.9% | -11.2% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Unstoppable | T4 vit | Greater Expansion + upg:Debuff Reducer | -2.1% | binary | -2.5% | +3.1% | +16.0k V, -8.0k S | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Debuff Reducer | -2.8% | Gun:-2.2% | -1.9% | -2.4% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Spellbreaker | T4 vit | Greater Expansion + upg:Debuff Reducer | -4.7% | Spi:-2.5% | -6.8% | +15.0% | +16.0k V, -8.0k S | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Dispel Magic | T3 vit | Spirit Resilience | -2.9% | binary | +1.6% | -8.7% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Greater Expansion | -3.4% | binary | -3.2% | +2.7% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Spirit Resilience | -9.4% | Gun:-4.0% | -5.6% | -5.3% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Plated Armor | T4 vit | Debuff Reducer + Spirit Resilience | -10.0% | Gun:-4.0% | -2.6% | -7.4% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Slowing Hex | T2 spi | Melee Charge | -4.5% | binary | -7.0% | -2.4% | +11.2k S | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Greater Expansion | -4.6% | binary | -5.8% | +0.5% | -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Greater Expansion | -5.1% | binary | -4.2% | -2.8% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Transcendent Cooldown | T4 spi | Greater Expansion + Melee Charge | -5.9% | binary | -1.3% | -5.0% | +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Stamina Mastery | T3 vit | Greater Expansion | -6.7% | binary | -5.8% | -3.9% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Scourge | T4 spi | Greater Expansion + Melee Charge | -7.7% | Spi:-7.1% | -1.1% | +3.3% | +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Counterspell | T3 vit | Greater Expansion | -7.3% | Spi:-7.8% | -6.4% | -2.1% | -8.0k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Indomitable | T4 vit | Debuff Reducer + Greater Expansion | -8.1% | binary | -7.0% | +4.0% | +16.0k V, -8.0k S | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Debuff Reducer + Greater Expansion | -8.3% | binary | -6.2% | +0.8% | +16.0k V, -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Crippling Headshot | T4 wea | Greater Expansion + Melee Charge | -8.8% | Sus:-8.3% | +2.6% | -4.5% | +4.8k W, -8.0k S | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Focus Lens | T4 spi | Greater Expansion + Melee Charge | -8.6% | Spi:-8.4% | +2.5% | -3.7% | +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Phantom Strike | T4 vit | Debuff Reducer + Greater Expansion | -8.9% | binary | +3.5% | -7.3% | +16.0k V, -8.0k S | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Greater Expansion + Melee Charge | -10.3% | Spi:-9.1% | -3.4% | -0.6% | +4.8k W, -8.0k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Inhibitor | T4 vit | Debuff Reducer + Spirit Resilience | -12.9% | Gun:-10.4% | +0.9% | -19.3% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Ethereal Shift | T4 spi | Greater Expansion + Melee Charge | -13.5% | binary | -12.8% | +1.6% | +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Greater Expansion + Melee Charge | -15.2% | binary | -10.3% | -7.0% | +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Greater Expansion + Melee Charge | -16.7% | binary | -16.5% | -5.7% | +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 35,600g spent, 2,800g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Witchmail | T4 vit | Bullet Resist Shredder + Juggernaut (+Enduring Speed) | -1.1% | Spi:+5.8% | +2.4% | -8.3% | -11.2k S | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.4% | Spi:+4.1% | -0.9% | +1.4% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Healbane | T2 vit | Bullet Resist Shredder | -2.1% | Sus:-0.2% | -3.7% | -2.1% | -11.2k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.0% | binary | +3.7% | -10.2% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Decay | T3 spi | Hunter's Aura | -3.7% | Sus:-1.8% | -2.6% | -6.1% | -8.0k W | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Hunter's Aura | -2.7% | Sus:-1.9% | +1.7% | -7.7% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Transcendent Cooldown | T4 spi | Point Blank + Bullet Resist Shredder (+Close Quarters) | -2.0% | binary | -4.5% | -2.3% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Scourge | T4 spi | Bullet Resist Shredder + Juggernaut (+Enduring Speed) | -6.0% | Spi:-2.1% | +2.8% | -11.1% | -16.0k V, +16.0k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Focus Lens | T4 spi | Bullet Resist Shredder + Juggernaut (+Enduring Speed) | -5.9% | Spi:-2.5% | +9.5% | -17.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Dispel Magic | T3 vit | Hunter's Aura | -2.6% | binary | -9.3% | +1.6% | -8.0k W | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Return Fire | T2 vit | Bullet Resist Shredder | -2.9% | Gun:-2.8% | -6.4% | +0.1% | -11.2k S | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -3.5% | binary | -5.8% | -2.8% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Plated Armor | T4 vit | Point Blank + Bullet Resist Shredder (+Close Quarters) | -6.2% | Gun:-3.9% | -16.6% | +14.4% | -8.0k W, +22.4k V, -11.2k S | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Superior Duration | T3 spi | Hunter's Aura | -4.9% | binary | -9.0% | -2.8% | -8.0k W | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Majestic Leap | T3 vit | Hunter's Aura | -5.0% | binary | -10.1% | -2.6% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Indomitable | T4 vit | Point Blank + Bullet Resist Shredder (+Close Quarters) | -5.1% | binary | -15.0% | +11.0% | -8.0k W, +22.4k V, -11.2k S | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Counterspell | T3 vit | Hunter's Aura | -6.7% | Spi:-5.6% | -10.6% | -4.8% | -8.0k W | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Hunter's Aura | -5.7% | binary | -9.8% | -6.0% | -8.0k W | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Point Blank + Bullet Resist Shredder (+Close Quarters) | -7.0% | Spi:-5.8% | -10.4% | +3.5% | +11.2k W, -11.2k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Divine Barrier | T4 vit | Point Blank + Bullet Resist Shredder (+Close Quarters) | -5.8% | binary | -14.6% | +6.8% | -8.0k W, +22.4k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Warp Stone | T3 vit | Hunter's Aura | -5.6% | Gun:-6.4% | -10.1% | -1.5% | -8.0k W | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Crippling Headshot | T4 wea | Point Blank + Bullet Resist Shredder (+Close Quarters) | -6.9% | Sus:-6.4% | -5.1% | -2.3% | +11.2k W, -11.2k S | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Phantom Strike | T4 vit | Point Blank + Bullet Resist Shredder (+Close Quarters) | -6.7% | binary | -8.1% | -0.5% | -8.0k W, +22.4k V, -11.2k S | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Stamina Mastery | T3 vit | Hunter's Aura | -6.7% | binary | -10.1% | -6.7% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Metal Skin | T3 vit | Hunter's Aura | -7.9% | Gun:-7.5% | -14.7% | +4.4% | -8.0k W | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Inhibitor | T4 vit | Point Blank + Bullet Resist Shredder (+Close Quarters) | -7.9% | Gun:-8.7% | -13.7% | +1.4% | -8.0k W, +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Ethereal Shift | T4 spi | Point Blank + Bullet Resist Shredder (+Close Quarters) | -9.5% | binary | -15.6% | +5.0% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Point Blank + Bullet Resist Shredder (+Close Quarters) | -11.3% | binary | -13.1% | -4.4% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Point Blank + Bullet Resist Shredder (+Close Quarters) | -13.0% | binary | -18.7% | -3.3% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |