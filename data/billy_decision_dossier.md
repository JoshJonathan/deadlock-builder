# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 1 unimodal core spine (`bashdown_tempo`) and 2 empirically calibrated draft pivots (`spirit_skew`, `gun_skew`), producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.422 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=112 (TeamShred=1) | 5s=665 | FEHP=1657 [S:1659/B:1657/G:1655] | SEHP=1630 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.447 (Spi=0.44/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=109 (TeamShred=1) | 5s=660 | FEHP=1881 [S:1836/B:1883/G:1930] | SEHP=1838 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.156 (Spi=1.17/Gun=1.15) | Cost=14,400 (+300 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=262 (TeamShred=5) | 5s=1485 | FEHP=4510 [S:4523/B:4509/G:4494] | SEHP=4099 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.224 (Spi=1.22/Gun=1.23) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=297 (TeamShred=6) | 5s=1706 | FEHP=4719 [S:4682/B:4722/G:4758] | SEHP=4278 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.846 (Spi=1.90/Gun=1.82) | Cost=25,600 (+700 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=408 (TeamShred=12) | 5s=2145 | FEHP=7058 [S:7307/B:7035/G:6799] | SEHP=6556 | UltR=12.7m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.800 (Spi=1.84/Gun=1.78) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=407 (TeamShred=11) | 5s=2049 | FEHP=7230 [S:7419/B:7214/G:7031] | SEHP=6605 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.669 (Spi=2.68/Gun=2.67) | Cost=38,400 (+850 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=455 (TeamShred=17) | 5s=2343 | FEHP=11104 [S:11112/B:11104/G:11094] | SEHP=10225 | UltR=23.2m | ShredB=21%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.721 (Spi=2.73/Gun=2.74) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=436 (TeamShred=13) | 5s=2171 | FEHP=13923 [S:13685/B:13940/G:14181] | SEHP=12202 | UltR=17.0m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0853):** early_4.8k=0.1432 (Fl=133g) | mid_14.4k=0.0815 (Fl=829g) | late_25.6k=0.0743 (Fl=1386g) | end_38.4k=0.0686 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0865):** early_4.8k=0.1412 (Fl=267g) | mid_14.4k=0.0854 (Fl=667g) | late_25.6k=0.0774 (Fl=686g) | end_38.4k=0.0650 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Bashdown T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9612, J_42m=0.9614 (+8.6% J_32m / +8.9% J_42m vs Phantom_Cluster0_Bashdown; +9.9% J_32m / +10.3% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8850, J_42m=0.8825 | trips=17 (4, 5, 4, 4) | farm_loss=1515g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8750, J_42m=0.8716 | trips=16 (3, 6, 3, 4) | farm_loss=1490g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9239 (raw=0.9364, pres=-0.0126) | trips=18 (5, 5, 3, 5) | farm_loss=1613g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(6451.0, 10683.0, 19912.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1796g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2424g, sl= 3, + 800g): Melee Lifesteal`
  - `V04 @  6m ( 3838g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4646g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5565g, sl= 5, + 800g): Spirit Strike`
  - `V07 @  9m ( 6451g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 11m ( 8541g, sl= 7, +1600g): Bullet Resist Shredder`
  - `V09 @ 13m (10683g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14056g, sl= 8, +3200g): Bullet Resilience`
  - `V11 @ 18m (16357g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V12 @ 21m (19912g, sl= 9, +3200g): Hunter's Aura`
  - `V13 @ 23m (22425g, sl=10, +3200g): Spirit Resilience`
  - `V14 @ 28m (28897g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V15 @ 30m (31418g, sl=11, +3200g): Rapid Recharge`
  - `V16 @ 34m (36705g, sl=12, +4400g): Melee Charge + Weighted Shots (SELL:Melee Lifesteal)`
  - `V17 @ 37m (40494g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V18 @ 41m (45714g, sl=12, +4800g): Juggernaut (UPG:Enduring Speed)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R0/CG1 @6AP]):** Score=0.463 (Spi=0.47/Gun=0.46) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/3200/800 | DPS=97 (TeamShred=1) | 5s=602 | FEHP=2009 [S:2008/B:2010/G:2011] | SEHP=1956 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Enduring Speed (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Melee Lifesteal (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.8k, +800g) -> Enduring Speed (@7m/4.6k, +800g, upg:Sprint Boots) -> Spirit Strike (@8m/5.6k, +800g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.245 (Spi=1.24/Gun=1.26) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=800/8000/4800 | DPS=217 (TeamShred=5) | 5s=1330 | FEHP=5989 [S:5861/B:5998/G:6129] | SEHP=5176 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@9m/6.5k, +1600g) -> Bullet Resist Shredder (@11m/8.5k, +1600g) -> Spirit Snatch (@13m/10.7k, +2400g, upg:Spirit Strike) -> Bullet Resilience (@16m/14.1k, +3200g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.829 (Spi=1.84/Gun=1.83) | Cost=22,400 | Sl=10 (Act=0) | W/V/S=6400/11200/4800 | DPS=320 (TeamShred=14) | 5s=1762 | FEHP=9600 [S:9633/B:9599/G:9565] | SEHP=8398 | UltR=12.0m | ShredB=15%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Point Blank (@18m/16.4k, +2400g, upg:Close Quarters) -> Hunter's Aura (@21m/19.9k, +3200g) -> Spirit Resilience (@23m/22.4k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=1.982 (Spi=2.01/Gun=1.97) | Cost=25,600 | Sl=9 (Act=0) | W/V/S=8000/11200/6400 | DPS=365 (TeamShred=12) | 5s=1985 | FEHP=8589 [S:8762/B:8575/G:8405] | SEHP=8011 | UltR=12.0m | ShredB=21%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Crushing Fists (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.823 (Spi=2.83/Gun=2.84) | Cost=35,200 (+400 loss) | Sl=12 (Act=1) | W/V/S=11200/16000/8000 | DPS=480 (TeamShred=20) | 5s=2555 | FEHP=13580 [S:13472/B:13588/G:13694] | SEHP=12065 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Colossus (T4)
    Stage 2 Visits: Colossus (@28m/28.9k, +5600g, upg:Extra Health) -> Rapid Recharge (@30m/31.4k, +3200g) -> Melee Charge + Weighted Shots (@34m/36.7k, +4400g, sell:Melee Lifesteal)
- **`end_38.4k` Stage-1 Alt:** Score=2.965 (Spi=2.93/Gun=3.05) | Cost=38,400 | Sl=12 (Act=0) | W/V/S=8000/17600/12800 | DPS=449 (TeamShred=18) | 5s=2338 | FEHP=13736 [S:13118/B:13767/G:14422] | SEHP=12802 | UltR=15.6m | ShredB=23%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4), Crushing Fists (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.532 (Spi=3.47/Gun=3.67) | Cost=44,800 (+400 loss) | Sl=12 (Act=1) | W/V/S=16000/20800/8000 | DPS=570 (TeamShred=31) | 5s=2909 | FEHP=16934 [S:15965/B:16973/G:18026] | SEHP=15086 | UltR=17.0m | ShredB=28%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists (@37m/40.5k, +4800g, upg:Melee Charge) -> Juggernaut (@41m/45.7k, +4800g, upg:Enduring Speed)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats (~29% Bullet / 71% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Bashdown T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9564 (vs Blind in spirit_skew: +4.4% J_32m / +4.4% J_42m) | trips=17 (5, 4, 4, 4) | farm_loss=1472g | sell_loss=400g (sells=1, rebuys=0) | 4.8k=(5584.0, 15394.0, 20113.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2431g, sl= 3, + 800g): Melee Lifesteal`
  - `V04 @  6m ( 3855g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4663g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5584g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @  9m ( 6559g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9725g, sl= 7, +3200g): Spirit Resilience`
  - `V09 @ 14m (11934g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 17m (15394g, sl= 8, +3200g): Rapid Recharge`
  - `V11 @ 19m (17702g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V12 @ 21m (20113g, sl= 9, +1600g): Melee Charge`
  - `V13 @ 23m (22673g, sl=10, +3200g): Bullet Resilience`
  - `V14 @ 27m (27946g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V15 @ 30m (31866g, sl=11, +3200g): Hunter's Aura`
  - `V16 @ 34m (37154g, sl=11, +6000g): Witchmail (SELL:Melee Lifesteal)`
  - `V17 @ 39m (43546g, sl=12, +6400g): Crushing Fists + Debuff Reducer (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R0/CG1 @6AP], -6.9% end vs Blind in `spirit_skew`):** Score=0.431 (Spi=0.44/Gun=0.42) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/3200/0 | DPS=88 (TeamShred=0) | 5s=541 | FEHP=2006 [S:2004/B:2006/G:2007] | SEHP=1951 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Enduring Speed (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Melee Lifesteal (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], -2.0% end vs Blind in `spirit_skew`):** Score=1.212 (Spi=1.21/Gun=1.21) | Cost=12,000 | Sl=7 (Act=0) | W/V/S=800/8000/3200 | DPS=192 (TeamShred=5) | 5s=1164 | FEHP=6150 [S:6150/B:6150/G:6150] | SEHP=5289 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.6k, +1600g) -> Spirit Strike (@9m/6.6k, +800g) -> Spirit Resilience (@12m/9.7k, +3200g) -> Spirit Snatch (@14m/11.9k, +2400g, upg:Spirit Strike)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +2.0% end vs Blind in `spirit_skew`):** Score=1.885 (Spi=1.89/Gun=1.89) | Cost=22,400 | Sl=10 (Act=0) | W/V/S=4800/11200/6400 | DPS=330 (TeamShred=8) | 5s=1834 | FEHP=9001 [S:9001/B:9001/G:9001] | SEHP=8053 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Point Blank (T3)
    Stage 2 Visits: Rapid Recharge (@17m/15.4k, +3200g) -> Point Blank (@19m/17.7k, +2400g, upg:Close Quarters) -> Melee Charge (@21m/20.1k, +1600g) -> Bullet Resilience (@23m/22.7k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +4.2% end vs Blind in `spirit_skew`):** Score=2.953 (Spi=2.95/Gun=2.95) | Cost=36,800 (+400 loss) | Sl=11 (Act=1) | W/V/S=8000/22400/6400 | DPS=441 (TeamShred=17) | 5s=2399 | FEHP=15139 [S:15139/B:15139/G:15139] | SEHP=13482 | UltR=12.0m | ShredB=9%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Witchmail (T4)
    Stage 2 Visits: Colossus (@27m/27.9k, +5600g, upg:Extra Health) -> Hunter's Aura (@30m/31.9k, +3200g) -> Witchmail (@34m/37.2k, +6000g, sell:Melee Lifesteal)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +3.9% end vs Blind in `spirit_skew`):** Score=3.593 (Spi=3.59/Gun=3.59) | Cost=43,200 (+400 loss) | Sl=12 (Act=1) | W/V/S=12800/24000/6400 | DPS=536 (TeamShred=26) | 5s=2815 | FEHP=17313 [S:17313/B:17313/G:17313] | SEHP=15130 | UltR=17.0m | ShredB=25%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Witchmail (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists + Debuff Reducer (@39m/43.5k, +6400g, upg:Melee Charge)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=3 gun/melee carries (~63% Bullet / 37% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Blasted T1 (2 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Rising Ram T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9462 (vs Blind in gun_skew: +2.9% J_32m / +2.9% J_42m) | trips=19 (5, 5, 3, 6) | farm_loss=1834g | sell_loss=1200g (sells=3, rebuys=0) | 4.8k=(6452.0, 14035.0, 17502.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2429g, sl= 3, + 800g): Melee Lifesteal`
  - `V04 @  6m ( 3826g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4645g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5566g, sl= 5, + 800g): Spirit Strike`
  - `V07 @  9m ( 6452g, sl= 6, +1600g): Battle Vest`
  - `V08 @ 12m ( 9629g, sl= 7, +3200g): Bullet Resilience`
  - `V09 @ 15m (12943g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14035g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V11 @ 19m (17502g, sl= 8, +4000g): Stalker + Hunter's Aura (SELL:Extended Magazine+Melee Lifesteal)`
  - `V12 @ 21m (19919g, sl= 9, +1600g): Debuff Reducer`
  - `V13 @ 23m (22466g, sl=10, +3200g): Spirit Resilience`
  - `V14 @ 26m (26349g, sl=10, +2800g): Rapid Recharge (SELL:Extra Health)`
  - `V15 @ 29m (30283g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V16 @ 30m (31470g, sl=11, +1600g): Melee Charge`
  - `V17 @ 35m (38213g, sl=12, +6400g): Colossus`
  - `V18 @ 39m (43265g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V19 @ 42m (47505g, sl=12, +4800g): Spellbreaker (UPG:Debuff Reducer)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +2.3% end vs Blind in `gun_skew`):** Score=0.474 (Spi=0.48/Gun=0.47) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/3200/800 | DPS=105 (TeamShred=1) | 5s=644 | FEHP=1993 [S:1992/B:1994/G:1995] | SEHP=1940 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Melee Lifesteal (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.8k, +800g) -> Enduring Speed (@7m/4.6k, +800g, upg:Sprint Boots) -> Spirit Strike (@8m/5.6k, +800g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], -0.7% end vs Blind in `gun_skew`):** Score=1.259 (Spi=1.26/Gun=1.26) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=800/8000/4800 | DPS=211 (TeamShred=4) | 5s=1301 | FEHP=6171 [S:6171/B:6171/G:6171] | SEHP=5343 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Battle Vest (@9m/6.5k, +1600g) -> Bullet Resilience (@12m/9.6k, +3200g) -> Spirit Snatch (@15m/12.9k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@16m/14.0k, +1600g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +9.8% end vs Blind in `gun_skew`):** Score=2.005 (Spi=2.00/Gun=2.00) | Cost=24,000 (+1,200 loss) | Sl=10 (Act=0) | W/V/S=4800/11200/8000 | DPS=342 (TeamShred=19) | 5s=1921 | FEHP=9806 [S:9806/B:9806/G:9806] | SEHP=8721 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enduring Speed (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Stalker + Hunter's Aura (@19m/17.5k, +4000g, sell:Extended Magazine+Melee Lifesteal) -> Debuff Reducer (@21m/19.9k, +1600g) -> Spirit Resilience (@23m/22.5k, +3200g) -> Rapid Recharge (@26m/26.3k, +2800g, sell:Extra Health)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +7.3% end vs Blind in `gun_skew`):** Score=3.051 (Spi=3.05/Gun=3.05) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=6400/22400/8000 | DPS=420 (TeamShred=26) | 5s=2280 | FEHP=17698 [S:17698/B:17698/G:17698] | SEHP=15800 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Melee Charge (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@29m/30.3k, +4800g, upg:Enduring Speed) -> Melee Charge (@30m/31.5k, +1600g) -> Colossus (@35m/38.2k, +6400g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +3.9% end vs Blind in `gun_skew`):** Score=3.852 (Spi=3.85/Gun=3.85) | Cost=46,400 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=11200/27200/8000 | DPS=507 (TeamShred=40) | 5s=2642 | FEHP=22614 [S:22614/B:22614/G:22614] | SEHP=19704 | UltR=17.0m | ShredB=33%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists (@39m/43.3k, +4800g, upg:Melee Charge) -> Spellbreaker (@42m/47.5k, +4800g, upg:Debuff Reducer)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -5.3% | Gun:-2.1% | -0.3% | -7.7% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -2.5% | binary | +0.9% | -5.9% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -3.6% | binary | -7.1% | -3.3% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Healbane | T2 vit | Bullet Resist Shredder | -4.6% | Sus:-3.8% | -10.4% | -2.8% | -4.8k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Bullet Resilience | -6.1% | binary | +1.8% | -10.3% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Greater Expansion | T3 spi | Enchanter's Emblem + Bullet Resist Shredder | -6.6% | binary | -5.8% | -9.9% | -8.0k V | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Majestic Leap | T3 vit | Bullet Resilience | -6.7% | binary | +1.6% | -13.5% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Counterspell | T3 vit | Bullet Resilience | -11.5% | Spi:-7.4% | +1.5% | -17.6% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Decay | T3 spi | Enchanter's Emblem + Bullet Resist Shredder | -8.1% | Sus:-7.4% | +2.1% | -13.2% | -8.0k V | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -10.8% | Gun:-8.5% | -13.3% | -7.7% | -4.8k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Bullet Resilience | -9.4% | binary | +1.7% | -17.7% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Enchanter's Emblem + Bullet Resist Shredder | -9.8% | binary | -5.2% | -12.8% | -8.0k V | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -14.4% | Gun:-10.7% | -19.5% | -1.9% | -4.8k S | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Knockdown | T3 spi | Enchanter's Emblem + Bullet Resist Shredder | -10.8% | binary | -6.7% | -13.2% | -8.0k V | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Toxic Bullets | T3 wea | Enchanter's Emblem + Bullet Resist Shredder | -12.0% | Sus:-11.7% | -4.4% | -15.9% | -8.0k V, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 22,400g spent, 3,200g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Spellbreaker | T4 vit | Hunter's Aura | -6.9% | Spi:-2.1% | -14.3% | +17.3% | -4.8k W, +16.0k V | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Warp Stone | T3 vit | Spirit Resilience | -7.6% | Gun:-3.1% | +0.8% | -13.9% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Dispel Magic | T3 vit | Spirit Resilience | -3.4% | binary | +2.1% | -9.5% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Witchmail | T4 vit | Hunter's Aura | -8.3% | Spi:-3.6% | -9.0% | +4.8% | -4.8k W, +16.0k V | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Decay | T3 spi | Hunter's Aura | -5.8% | Sus:-3.8% | -4.0% | -7.3% | -4.8k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Hunter's Aura | -4.9% | Sus:-4.0% | +0.7% | -9.2% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Greater Expansion | T3 spi | Spirit Resilience | -4.4% | binary | +4.1% | -15.9% | -11.2k V, +8.0k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Plated Armor | T4 vit | Spirit Resilience | -10.9% | Gun:-4.4% | +0.0% | -5.4% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Spirit Resilience | -5.1% | binary | +5.3% | -9.3% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Spirit Resilience | -8.6% | Gun:-5.3% | +4.4% | -7.7% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Return Fire | T2 vit | Spirit Resilience | -9.7% | Gun:-5.5% | +0.8% | -18.3% | -11.2k V | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Scourge | T4 spi | Hunter's Aura | -8.2% | Spi:-5.7% | -1.4% | +1.6% | -4.8k W, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Majestic Leap | T3 vit | Spirit Resilience | -6.3% | binary | +0.9% | -14.2% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Debuff Reducer | T2 vit | Spirit Resilience | -6.5% | binary | +2.5% | -15.8% | -11.2k V | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Crippling Headshot | T4 wea | Hunter's Aura | -7.7% | Sus:-6.7% | +6.5% | -6.4% | +8.0k W | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Focus Lens | T4 spi | Hunter's Aura | -8.9% | Spi:-6.8% | +3.2% | -6.3% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Metal Skin | T3 vit | Spirit Resilience | -12.7% | Gun:-6.9% | -6.5% | -9.2% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Superior Duration | T3 spi | Spirit Resilience | -7.0% | binary | +5.0% | -16.6% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Healbane | T2 vit | Spirit Resilience | -9.2% | Sus:-7.5% | +3.3% | -20.0% | -11.2k V | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Stamina Mastery | T3 vit | Spirit Resilience | -8.1% | binary | +0.9% | -17.8% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Spirit Resilience | -8.8% | binary | +3.2% | -18.9% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Transcendent Cooldown | T4 spi | Spirit Resilience | -9.3% | binary | +10.2% | -17.4% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Indomitable | T4 vit | Spirit Resilience | -9.4% | binary | +1.6% | -7.7% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Counterspell | T3 vit | Hunter's Aura | -11.3% | Spi:-9.6% | -15.3% | -8.0% | -4.8k W | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Silencer | T4 wea | Hunter's Aura | -12.3% | Spi:-9.7% | -5.4% | -4.7% | +8.0k W | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Divine Barrier | T4 vit | Spirit Resilience | -9.7% | binary | +2.4% | -10.9% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Slowing Hex | T2 spi | Spirit Resilience | -9.8% | binary | +2.2% | -20.5% | -11.2k V | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Phantom Strike | T4 vit | Spirit Resilience | -11.7% | binary | +11.4% | -18.7% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Spirit Resilience | -12.9% | binary | +2.9% | -11.9% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spirit Resilience | -16.1% | binary | +4.5% | -20.3% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spirit Resilience | -18.1% | binary | -1.0% | -20.3% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 35,600g spent, 2,800g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Spellbreaker | T4 vit | Melee Charge + Weighted Shots | -1.9% | Spi:+1.1% | -15.6% | +23.0% | -11.2k W, +22.4k V | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Colossus | -1.6% | Spi:+0.5% | +2.3% | -7.9% | OK | 400 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Greater Expansion | T3 spi | Weighted Shots | -0.2% | binary | -7.6% | -0.0% | -11.2k W, +11.2k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Melee Charge | -3.3% | Sus:-1.5% | -5.6% | -1.2% | -11.2k W | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Debuff Reducer | T2 vit | Melee Charge | -1.6% | binary | -7.1% | +3.8% | -11.2k W | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Decay | T3 spi | Weighted Shots | -3.8% | Sus:-1.9% | -1.3% | -2.6% | -11.2k W, +11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Weighted Shots | -3.2% | Sus:-2.3% | -1.1% | -4.4% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Weighted Shots | -2.9% | binary | -8.7% | +5.6% | -11.2k W | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Plated Armor | T4 vit | Colossus | -6.7% | Gun:-3.2% | -5.1% | -5.3% | OK | 400 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Melee Charge + Weighted Shots | -3.4% | binary | -13.6% | +10.4% | -11.2k W, +22.4k V | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Superior Duration | T3 spi | Weighted Shots | -3.4% | binary | -7.1% | +0.6% | -11.2k W, +11.2k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Return Fire | T2 vit | Melee Charge | -5.0% | Gun:-4.7% | -8.0% | +1.3% | -11.2k W | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Warp Stone | T3 vit | Weighted Shots | -6.1% | Gun:-5.1% | -9.9% | +1.9% | -11.2k W | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Inhibitor | T4 vit | Colossus | -5.4% | Gun:-5.3% | -1.4% | -9.3% | OK | 400 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Stamina Mastery | T3 vit | Weighted Shots | -5.6% | binary | -9.8% | -3.1% | -11.2k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Transcendent Cooldown | T4 spi | Bullet Resist Shredder + Weighted Shots | -5.7% | binary | -8.5% | -1.6% | -11.2k W, +11.2k S | 800 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Majestic Leap | T3 vit | Weighted Shots | -5.9% | binary | -9.8% | +0.1% | -11.2k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Crippling Headshot | T4 wea | Melee Charge + Weighted Shots | -7.1% | Sus:-6.1% | -3.5% | -4.2% | OK | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Scourge | T4 spi | Bullet Resist Shredder + Weighted Shots | -7.4% | Spi:-6.2% | -5.7% | +2.8% | -11.2k W, +11.2k S | 800 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Slowing Hex | T2 spi | Melee Charge | -6.5% | binary | -8.5% | -2.1% | -11.2k W | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Counterspell | T3 vit | Weighted Shots | -6.3% | Spi:-6.5% | -9.3% | -3.3% | -11.2k W | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Indomitable | T4 vit | Colossus | -6.5% | binary | -3.6% | -9.5% | OK | 400 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Knockdown | T3 spi | Weighted Shots | -6.5% | binary | -8.7% | -2.8% | -11.2k W, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Focus Lens | T4 spi | Bullet Resist Shredder + Weighted Shots | -7.7% | Spi:-7.0% | -0.2% | -4.7% | -11.2k W, +11.2k S | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Divine Barrier | T4 vit | Colossus | -7.1% | binary | -3.5% | -12.7% | OK | 400 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Metal Skin | T3 vit | Weighted Shots | -10.0% | Gun:-7.8% | -14.6% | +7.8% | -11.2k W | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Phantom Strike | T4 vit | Colossus | -9.3% | binary | +2.9% | -19.4% | OK | 400 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Melee Charge + Weighted Shots | -10.7% | Spi:-9.9% | -13.6% | -2.0% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Colossus | -12.2% | binary | -6.0% | -15.6% | -16.0k V, +11.2k S | 400 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Bullet Resist Shredder + Weighted Shots | -14.8% | binary | -14.0% | -7.1% | -11.2k W, +11.2k S | 800 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Bullet Resist Shredder + Weighted Shots | -16.8% | binary | -18.5% | -7.1% | -11.2k W, +11.2k S | 800 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |