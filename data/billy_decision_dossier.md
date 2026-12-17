# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 3 core archetypes and 2 draft branches, producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.421 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=111 (TeamShred=1) | 5s=662 | FEHP=1657 [S:1658/B:1657/G:1655] | SEHP=1630 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.447 (Spi=0.44/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=108 (TeamShred=1) | 5s=657 | FEHP=1891 [S:1843/B:1890/G:1948] | SEHP=1848 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.154 (Spi=1.16/Gun=1.15) | Cost=14,400 (+300 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=261 (TeamShred=5) | 5s=1481 | FEHP=4503 [S:4512/B:4506/G:4487] | SEHP=4092 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.223 (Spi=1.22/Gun=1.23) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=296 (TeamShred=6) | 5s=1702 | FEHP=4723 [S:4677/B:4727/G:4771] | SEHP=4281 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.836 (Spi=1.88/Gun=1.80) | Cost=25,600 (+700 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=407 (TeamShred=12) | 5s=2140 | FEHP=7002 [S:7253/B:6997/G:6711] | SEHP=6503 | UltR=12.7m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.791 (Spi=1.83/Gun=1.76) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=406 (TeamShred=11) | 5s=2044 | FEHP=7185 [S:7374/B:7183/G:6962] | SEHP=6564 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.667 (Spi=2.67/Gun=2.67) | Cost=38,400 (+850 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=454 (TeamShred=18) | 5s=2338 | FEHP=11094 [S:11089/B:11100/G:11089] | SEHP=10208 | UltR=23.2m | ShredB=21%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.721 (Spi=2.72/Gun=2.73) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=434 (TeamShred=13) | 5s=2162 | FEHP=13964 [S:13691/B:13973/G:14275] | SEHP=12235 | UltR=17.0m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0850):** early_4.8k=0.1428 (Fl=133g) | mid_14.4k=0.0814 (Fl=829g) | late_25.6k=0.0739 (Fl=1386g) | end_38.4k=0.0682 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0862):** early_4.8k=0.1403 (Fl=267g) | mid_14.4k=0.0854 (Fl=667g) | late_25.6k=0.0771 (Fl=686g) | end_38.4k=0.0648 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Bashdown T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9621, J_42m=0.9627 (+9.6% J_32m / +10.1% J_42m vs Phantom_Cluster0_Bashdown; +10.7% J_32m / +11.3% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8775, J_42m=0.8746 | trips=17 (4, 5, 4, 4) | farm_loss=1509g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8690, J_42m=0.8651 | trips=16 (3, 6, 3, 4) | farm_loss=1495g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9451 (raw=0.9593, pres=-0.0142) | trips=18 (4, 5, 4, 5) | farm_loss=1677g | sell_loss=800g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(6375.0, 15221.0, 22471.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2430g, sl= 3, + 800g): Sprint Boots`
  - `V04 @  6m ( 3783g, sl= 3, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V05 @  8m ( 5495g, sl= 4, +1600g): Battle Vest`
  - `V06 @  9m ( 6375g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @ 10m ( 7388g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9544g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V09 @ 15m (12937g, sl= 7, +3200g): Bullet Resilience`
  - `V10 @ 17m (15221g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V11 @ 19m (17501g, sl= 9, +3200g): Spirit Resilience`
  - `V12 @ 21m (19912g, sl= 9, +2400g): Point Blank (UPG:Close Quarters)`
  - `V13 @ 23m (22471g, sl=10, +1600g): Stalker`
  - `V14 @ 27m (27676g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V15 @ 29m (30259g, sl=11, +3200g): Rapid Recharge`
  - `V16 @ 33m (35503g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 36m (39453g, sl=12, +3200g): Hunter's Aura`
  - `V18 @ 40m (44528g, sl=12, +5600g): Spellbreaker (SELL:Battle Vest)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R0/CG1 @6AP]):** Score=0.452 (Spi=0.46/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=89 (TeamShred=0) | 5s=550 | FEHP=2111 [S:2054/B:2111/G:2181] | SEHP=2002 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Close Quarters (T1), Battle Vest (T2), Enduring Speed (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Sprint Boots (@4m/2.4k, +800g) -> Enduring Speed (@6m/3.8k, +800g, upg:Sprint Boots) -> Battle Vest (@8m/5.5k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.280 (Spi=1.26/Gun=1.32) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=800/8800/4800 | DPS=219 (TeamShred=5) | 5s=1338 | FEHP=6356 [S:6062/B:6355/G:6708] | SEHP=5450 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@9m/6.4k, +1600g) -> Spirit Strike (@10m/7.4k, +800g) -> Spirit Snatch (@12m/9.5k, +2400g, upg:Spirit Strike) -> Bullet Resilience (@15m/12.9k, +3200g) -> Bullet Resist Shredder (@17m/15.2k, +1600g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.808 (Spi=1.82/Gun=1.80) | Cost=21,600 | Sl=10 (Act=0) | W/V/S=4800/12000/4800 | DPS=318 (TeamShred=9) | 5s=1752 | FEHP=9382 [S:9408/B:9387/G:9343] | SEHP=8160 | UltR=12.0m | ShredB=12%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Point Blank (T3)
    Stage 2 Visits: Spirit Resilience (@19m/17.5k, +3200g) -> Point Blank (@21m/19.9k, +2400g, upg:Close Quarters) -> Stalker (@23m/22.5k, +1600g)
- **`late_25.6k` Stage-1 Alt:** Score=1.980 (Spi=1.99/Gun=1.98) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=6400/11200/6400 | DPS=345 (TeamShred=15) | 5s=1920 | FEHP=9441 [S:9496/B:9445/G:9368] | SEHP=8383 | UltR=12.0m | ShredB=15%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.952 (Spi=2.88/Gun=3.11) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=8000/22400/8000 | DPS=439 (TeamShred=23) | 5s=2358 | FEHP=16507 [S:15364/B:16480/G:17926] | SEHP=14874 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@27m/27.7k, +5600g, upg:Extra Health) -> Rapid Recharge (@29m/30.3k, +3200g) -> Juggernaut (@33m/35.5k, +4800g, upg:Enduring Speed) -> Hunter's Aura (@36m/39.5k, +3200g)
- **`end_38.4k` Stage-1 Alt:** Score=2.822 (Spi=2.78/Gun=2.92) | Cost=35,200 (+1,600 loss) | Sl=12 (Act=0) | W/V/S=6400/16000/12800 | DPS=408 (TeamShred=21) | 5s=2192 | FEHP=13775 [S:13206/B:13775/G:14457] | SEHP=12797 | UltR=15.6m | ShredB=15%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.504 (Spi=3.49/Gun=3.54) | Cost=43,200 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/8000 | DPS=453 (TeamShred=28) | 5s=2420 | FEHP=21273 [S:21171/B:21283/G:21376] | SEHP=18383 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@40m/44.5k, +5600g, sell:Battle Vest)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Blasted T1 (2 AP) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T2 (12 AP) -> Blasted T3 (17 AP) -> Chain Gang T2 (19 AP) -> Chain Gang T3 (24 AP) -> Rising Ram T1 (25 AP) -> Rising Ram T2 (27 AP) -> Rising Ram T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9190 (raw=0.9335, pres=-0.0145) | trips=20 (4, 6, 4, 6) | farm_loss=1952g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(6608.0, 13176.0, None)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Health`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Charge`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  7m ( 4777g, sl= 4, +1600g): Enchanter's Emblem`
  - `V05 @  8m ( 5661g, sl= 5, +1600g): Battle Vest`
  - `V06 @  9m ( 6608g, sl= 6, + 800g): Sprint Boots`
  - `V07 @ 10m ( 7638g, sl= 6, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V08 @ 11m ( 8738g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 13m (10910g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 15m (13176g, sl= 7, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V11 @ 18m (16617g, sl= 8, +3200g): Bullet Resilience`
  - `V12 @ 21m (20196g, sl= 9, +3200g): Spirit Resilience`
  - `V13 @ 22m (21394g, sl= 9, +1200g): Debuff Reducer (SELL:Monster Rounds)`
  - `V14 @ 24m (23897g, sl=10, +3200g): Greater Expansion`
  - `V15 @ 28m (29091g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V16 @ 32m (34344g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 33m (35574g, sl=11, +1600g): Compress Cooldown`
  - `V18 @ 35m (38189g, sl=11, +1600g): Superior Cooldown (UPG:Compress Cooldown)`
  - `V19 @ 38m (41907g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V20 @ 40m (44409g, sl=12, +1600g): Melee Charge`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R0/CG1 @6AP]):** Score=0.431 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=83 (TeamShred=0) | 5s=523 | FEHP=2045 [S:2103/B:2043/G:1979] | SEHP=1892 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Monster Rounds (T1), Enchanter's Emblem (T2)
    Stage 2 Visits: Extra Health (@2m/1.2k, +800g) -> Extra Charge (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Enchanter's Emblem (@7m/4.8k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl3/R0/CG1 @17AP]):** Score=1.482 (Spi=1.51/Gun=1.46) | Cost=12,800 | Sl=7 (Act=0) | W/V/S=800/5600/6400 | DPS=226 (TeamShred=6) | 5s=1334 | FEHP=5493 [S:5615/B:5491/G:5349] | SEHP=4639 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Monster Rounds (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3)
    Stage 2 Visits: Battle Vest (@8m/5.7k, +1600g) -> Sprint Boots (@9m/6.6k, +800g) -> Enduring Speed (@10m/7.6k, +800g, upg:Sprint Boots) -> Spirit Strike (@11m/8.7k, +800g) -> Spirit Snatch (@13m/10.9k, +2400g, upg:Spirit Strike) -> Rapid Recharge (@15m/13.2k, +2400g, upg:Extra Charge)
- **`late_25.6k` Traj #1 (Skills[B3/Bl3/R0/CG3 @24AP]):** Score=2.779 (Spi=2.83/Gun=2.75) | Cost=23,200 (+400 loss) | Sl=10 (Act=0) | W/V/S=0/13600/9600 | DPS=271 (TeamShred=8) | 5s=1459 | FEHP=10379 [S:10605/B:10376/G:10113] | SEHP=8823 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
    Stage 2 Visits: Bullet Resilience (@18m/16.6k, +3200g) -> Spirit Resilience (@21m/20.2k, +3200g) -> Debuff Reducer (@22m/21.4k, +1200g, sell:Monster Rounds) -> Greater Expansion (@24m/23.9k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=2.722 (Spi=2.84/Gun=2.64) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=0/14400/11200 | DPS=302 (TeamShred=8) | 5s=1664 | FEHP=9526 [S:10011/B:9507/G:8980] | SEHP=7729 | UltR=22.1m | ShredB=0%
    Items: Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Fortitude (T3), Spirit Resilience (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R2/CG3 @29AP]):** Score=4.614 (Spi=4.57/Gun=4.74) | Cost=36,800 (+400 loss) | Sl=11 (Act=1) | W/V/S=0/24000/12800 | DPS=348 (TeamShred=12) | 5s=1864 | FEHP=16460 [S:15963/B:16463/G:17051] | SEHP=13370 | UltR=22.1m | ShredB=0%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@28m/29.1k, +5600g, upg:Extra Health) -> Juggernaut (@32m/34.3k, +4800g, upg:Enduring Speed) -> Compress Cooldown (@33m/35.6k, +1600g) -> Superior Cooldown (@35m/38.2k, +1600g, upg:Compress Cooldown)
- **`end_38.4k` Stage-1 Alt:** Score=4.701 (Spi=4.74/Gun=4.69) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=1600/24000/11200 | DPS=410 (TeamShred=12) | 5s=2091 | FEHP=15920 [S:15809/B:15930/G:16036] | SEHP=13196 | UltR=22.1m | ShredB=0%
    Items: Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4), Witchmail (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.032 (Spi=6.08/Gun=6.03) | Cost=43,200 (+400 loss) | Sl=12 (Act=1) | W/V/S=1600/28800/12800 | DPS=406 (TeamShred=14) | 5s=2092 | FEHP=23445 [S:23660/B:23447/G:23183] | SEHP=18592 | UltR=22.1m | ShredB=0%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@38m/41.9k, +4800g, upg:Debuff Reducer) -> Melee Charge (@40m/44.4k, +1600g)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Blasted T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T3 (11 AP) -> Blasted T2 (13 AP) -> Blasted T3 (18 AP) -> Rising Ram T2 (20 AP) -> Rising Ram T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9400 (raw=0.9551, pres=-0.0151) | trips=19 (4, 6, 4, 5) | farm_loss=1762g | sell_loss=1200g (sells=2, rebuys=0) | cult_div=0g | 4.8k=(6427.0, 12865.0, 21125.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1785g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2423g, sl= 3, + 800g): High-Velocity Rounds`
  - `V04 @  6m ( 3804g, sl= 3, + 800g): Opening Rounds (UPG:High-Velocity Rounds)`
  - `V05 @  8m ( 5470g, sl= 4, +1600g): Stalker`
  - `V06 @  9m ( 6427g, sl= 5, +1600g): Melee Charge`
  - `V07 @ 10m ( 7443g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9546g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V09 @ 13m (10627g, sl= 7, + 800g): Melee Lifesteal`
  - `V10 @ 15m (12865g, sl= 7, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V11 @ 17m (15138g, sl= 7, +2400g): Lifestrike (UPG:Melee Lifesteal)`
  - `V12 @ 20m (18638g, sl= 8, +3200g): Hunter's Aura`
  - `V13 @ 22m (21125g, sl= 8, +2800g): Spirit Resilience (SELL:Extra Health)`
  - `V14 @ 24m (23653g, sl= 9, +1600g): Bullet Resist Shredder`
  - `V15 @ 26m (26177g, sl=10, +3200g): Point Blank`
  - `V16 @ 29m (30109g, sl=11, +3200g): Bullet Resilience`
  - `V17 @ 32m (33986g, sl=11, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V18 @ 37m (40556g, sl=12, +6400g): Witchmail`
  - `V19 @ 41m (45828g, sl=12, +5600g): Colossus (SELL:Stalker)`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R1/CG1 @6AP]):** Score=0.453 (Spi=0.46/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=3200/800/800 | DPS=115 (TeamShred=0) | 5s=741 | FEHP=1766 [S:1768/B:1766/G:1764] | SEHP=1719 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Extra Health (T1), Opening Rounds (T2), Stalker (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> High-Velocity Rounds (@4m/2.4k, +800g) -> Opening Rounds (@6m/3.8k, +800g, upg:High-Velocity Rounds) -> Stalker (@8m/5.5k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG1 @17AP]):** Score=1.033 (Spi=1.05/Gun=1.02) | Cost=12,800 | Sl=7 (Act=0) | W/V/S=4800/1600/6400 | DPS=285 (TeamShred=3) | 5s=1709 | FEHP=3380 [S:3454/B:3380/G:3289] | SEHP=3263 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Melee Lifesteal (T1), Melee Charge (T2), Opening Rounds (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3)
    Stage 2 Visits: Melee Charge (@9m/6.4k, +1600g) -> Spirit Strike (@10m/7.4k, +800g) -> Spirit Snatch (@12m/9.5k, +2400g, upg:Spirit Strike) -> Melee Lifesteal (@13m/10.6k, +800g) -> Rapid Recharge (@15m/12.9k, +2400g, upg:Extra Charge)
- **`late_25.6k` Traj #1 (Skills[B3/Bl3/R2/CG1 @24AP]):** Score=1.685 (Spi=1.71/Gun=1.67) | Cost=22,400 (+400 loss) | Sl=9 (Act=0) | W/V/S=8000/6400/8000 | DPS=378 (TeamShred=10) | 5s=2162 | FEHP=6762 [S:6935/B:6761/G:6555] | SEHP=7067 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Melee Charge (T2), Opening Rounds (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Lifestrike (@17m/15.1k, +2400g, upg:Melee Lifesteal) -> Hunter's Aura (@20m/18.6k, +3200g) -> Spirit Resilience (@22m/21.1k, +2800g, sell:Extra Health) -> Bullet Resist Shredder (@24m/23.7k, +1600g)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.346 (Spi=2.31/Gun=2.41) | Cost=33,600 (+400 loss) | Sl=11 (Act=0) | W/V/S=16000/9600/8000 | DPS=515 (TeamShred=18) | 5s=2711 | FEHP=9989 [S:9507/B:9989/G:10566] | SEHP=10397 | UltR=12.0m | ShredB=37%
    Items: Bullet Resist Shredder (T2), Opening Rounds (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Crushing Fists (T4)
    Stage 2 Visits: Point Blank (@26m/26.2k, +3200g) -> Bullet Resilience (@29m/30.1k, +3200g) -> Crushing Fists (@32m/34.0k, +4800g, upg:Melee Charge)
- **`end_38.4k` Stage-1 Alt:** Score=2.531 (Spi=2.48/Gun=2.63) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=0) | W/V/S=17600/11200/8000 | DPS=542 (TeamShred=18) | 5s=2829 | FEHP=11211 [S:10456/B:11198/G:12139] | SEHP=11665 | UltR=12.0m | ShredB=38%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Crushing Fists (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.021 (Spi=3.02/Gun=3.02) | Cost=44,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=14400/22400/8000 | DPS=556 (TeamShred=20) | 5s=2947 | FEHP=15619 [S:15411/B:15629/G:15852] | SEHP=15327 | UltR=17.0m | ShredB=35%
    Items: Bullet Resist Shredder (T2), Opening Rounds (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Witchmail (T4), Crushing Fists (T4)
    Stage 2 Visits: Witchmail (@37m/40.6k, +6400g) -> Colossus (@41m/45.8k, +5600g, sell:Stalker)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Bashdown T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9400 (vs Blind in spirit_skew: +3.7% J_32m / +3.9% J_42m) | trips=17 (5, 5, 2, 5) | farm_loss=1504g | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(6406.0, 10606.0, 17557.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1796g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2420g, sl= 3, + 800g): Melee Lifesteal`
  - `V04 @  6m ( 3816g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4606g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  9m ( 6406g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @ 10m ( 7379g, sl= 6, +1600g): Cold Front`
  - `V08 @ 11m ( 8449g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 13m (10606g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14053g, sl= 8, +3200g): Spirit Resilience`
  - `V11 @ 19m (17557g, sl= 9, +4000g): Point Blank + Melee Charge (UPG:Close Quarters)`
  - `V12 @ 24m (23924g, sl=10, +6400g): Witchmail`
  - `V13 @ 27m (27818g, sl=10, +3600g): Debuff Reducer + Rapid Recharge (SELL:Extra Health+Enduring Speed)`
  - `V14 @ 30m (31757g, sl=11, +4000g): Lifestrike + Battle Vest (UPG:Melee Lifesteal)`
  - `V15 @ 34m (37060g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V16 @ 36m (39620g, sl=12, +3200g): Hunter's Aura`
  - `V17 @ 40m (44710g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R0/CG1 @6AP], -5.6% end vs Blind in `spirit_skew`):** Score=0.426 (Spi=0.44/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/3200/0 | DPS=88 (TeamShred=0) | 5s=538 | FEHP=2006 [S:2004/B:2006/G:2008] | SEHP=1952 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Enduring Speed (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Melee Lifesteal (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.8k, +800g) -> Enduring Speed (@7m/4.6k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +8.1% end vs Blind in `spirit_skew`):** Score=1.340 (Spi=1.34/Gun=1.34) | Cost=13,600 | Sl=8 (Act=1) | W/V/S=800/8000/4800 | DPS=219 (TeamShred=6) | 5s=1323 | FEHP=6667 [S:6667/B:6667/G:6667] | SEHP=5764 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@9m/6.4k, +1600g) -> Cold Front (@10m/7.4k, +1600g) -> Spirit Strike (@11m/8.4k, +800g) -> Spirit Snatch (@13m/10.6k, +2400g, upg:Spirit Strike) -> Spirit Resilience (@16m/14.1k, +3200g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +4.9% end vs Blind in `spirit_skew`):** Score=1.918 (Spi=1.92/Gun=1.92) | Cost=24,000 | Sl=10 (Act=1) | W/V/S=4800/14400/4800 | DPS=334 (TeamShred=8) | 5s=1876 | FEHP=9348 [S:9348/B:9348/G:9348] | SEHP=8176 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Spirit Snatch (T3), Spirit Resilience (T3), Point Blank (T3), Witchmail (T4)
    Stage 2 Visits: Point Blank + Melee Charge (@19m/17.6k, +4000g, upg:Close Quarters) -> Witchmail (@24m/23.9k, +6400g)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +1.1% end vs Blind in `spirit_skew`):** Score=2.855 (Spi=2.85/Gun=2.85) | Cost=35,200 (+1,200 loss) | Sl=11 (Act=1) | W/V/S=4800/22400/8000 | DPS=419 (TeamShred=12) | 5s=2300 | FEHP=14926 [S:14926/B:14926/G:14926] | SEHP=13810 | UltR=12.0m | ShredB=0%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Point Blank (T3), Spellbreaker (T4), Witchmail (T4)
    Stage 2 Visits: Debuff Reducer + Rapid Recharge (@27m/27.8k, +3600g, sell:Extra Health+Enduring Speed) -> Lifestrike + Battle Vest (@30m/31.8k, +4000g, upg:Melee Lifesteal) -> Spellbreaker (@34m/37.1k, +4800g, upg:Debuff Reducer)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +3.4% end vs Blind in `spirit_skew`):** Score=3.610 (Spi=3.61/Gun=3.61) | Cost=43,200 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=12800/22400/8000 | DPS=545 (TeamShred=25) | 5s=2883 | FEHP=17431 [S:17431/B:17431/G:17431] | SEHP=16161 | UltR=17.0m | ShredB=25%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Spellbreaker (T4), Witchmail (T4), Crushing Fists (T4)
    Stage 2 Visits: Hunter's Aura (@36m/39.6k, +3200g) -> Crushing Fists (@40m/44.7k, +4800g, upg:Melee Charge)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9320 (vs Blind in gun_skew: +5.6% J_32m / +5.5% J_42m) | trips=19 (5, 5, 4, 5) | farm_loss=1826g | sell_loss=400g (sells=1, rebuys=0) | 4.8k=(6445.0, 13971.0, 19807.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2430g, sl= 3, + 800g): Melee Lifesteal`
  - `V04 @  6m ( 3846g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4650g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  9m ( 6445g, sl= 5, +1600g): Battle Vest`
  - `V07 @ 10m ( 7458g, sl= 6, +1600g): Bullet Resist Shredder`
  - `V08 @ 13m (10621g, sl= 7, +3200g): Bullet Resilience`
  - `V09 @ 14m (11715g, sl= 8, + 800g): Spirit Strike`
  - `V10 @ 16m (13971g, sl= 8, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V11 @ 19m (17435g, sl= 9, +3200g): Hunter's Aura`
  - `V12 @ 21m (19807g, sl= 9, +2400g): Point Blank (UPG:Close Quarters)`
  - `V13 @ 23m (22359g, sl=10, +3200g): Rapid Recharge`
  - `V14 @ 24m (23555g, sl=10, +1200g): Debuff Reducer (SELL:Melee Lifesteal)`
  - `V15 @ 28m (28745g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V16 @ 29m (29951g, sl=11, +1600g): Melee Charge`
  - `V17 @ 34m (36590g, sl=11, +5600g): Colossus (UPG:Extra Health)`
  - `V18 @ 36m (39122g, sl=12, +3200g): Spirit Resilience`
  - `V19 @ 40m (44203g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -0.1% end vs Blind in `gun_skew`):** Score=0.451 (Spi=0.46/Gun=0.45) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/3200/0 | DPS=93 (TeamShred=0) | 5s=603 | FEHP=2006 [S:2004/B:2006/G:2008] | SEHP=1952 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Enduring Speed (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Melee Lifesteal (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.8k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], -2.0% end vs Blind in `gun_skew`):** Score=1.325 (Spi=1.32/Gun=1.32) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=800/8000/4800 | DPS=215 (TeamShred=4) | 5s=1325 | FEHP=6677 [S:6677/B:6677/G:6677] | SEHP=5800 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Battle Vest (@9m/6.4k, +1600g) -> Bullet Resist Shredder (@10m/7.5k, +1600g) -> Bullet Resilience (@13m/10.6k, +3200g) -> Spirit Strike (@14m/11.7k, +800g) -> Spirit Snatch (@16m/14.0k, +2400g, upg:Spirit Strike)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +12.1% end vs Blind in `gun_skew`):** Score=2.012 (Spi=2.01/Gun=2.01) | Cost=23,200 (+400 loss) | Sl=10 (Act=0) | W/V/S=6400/8800/8000 | DPS=363 (TeamShred=18) | 5s=2023 | FEHP=9404 [S:9404/B:9404/G:9404] | SEHP=8324 | UltR=12.0m | ShredB=15%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Hunter's Aura (@19m/17.4k, +3200g) -> Point Blank (@21m/19.8k, +2400g, upg:Close Quarters) -> Rapid Recharge (@23m/22.4k, +3200g) -> Debuff Reducer (@24m/23.6k, +1200g, sell:Melee Lifesteal)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], -5.8% end vs Blind in `gun_skew`):** Score=3.023 (Spi=3.02/Gun=3.02) | Cost=35,200 (+400 loss) | Sl=11 (Act=1) | W/V/S=8000/19200/8000 | DPS=441 (TeamShred=25) | 5s=2383 | FEHP=16605 [S:16605/B:16605/G:16605] | SEHP=14757 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@28m/28.7k, +4800g, upg:Enduring Speed) -> Melee Charge (@29m/30.0k, +1600g) -> Colossus (@34m/36.6k, +5600g, upg:Extra Health)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +8.2% end vs Blind in `gun_skew`):** Score=3.847 (Spi=3.85/Gun=3.85) | Cost=43,200 (+400 loss) | Sl=12 (Act=1) | W/V/S=12800/22400/8000 | DPS=530 (TeamShred=42) | 5s=2732 | FEHP=21333 [S:21333/B:21333/G:21333] | SEHP=19034 | UltR=17.0m | ShredB=28%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)
    Stage 2 Visits: Spirit Resilience (@36m/39.1k, +3200g) -> Crushing Fists (@40m/44.2k, +4800g, upg:Melee Charge)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -5.2% | Gun:-0.4% | -0.3% | -8.0% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -2.4% | binary | +0.9% | -6.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Bullet Resist Shredder | -4.4% | Sus:-2.7% | -10.5% | -2.6% | -4.8k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -3.5% | binary | -7.1% | -3.2% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Bullet Resilience | -3.6% | binary | +1.8% | -9.2% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Bullet Resilience | -4.1% | binary | +1.6% | -12.5% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Counterspell | T3 vit | Bullet Resilience | -9.2% | Spi:-4.2% | +1.5% | -16.7% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Decay | T3 spi | Bullet Resilience | -7.3% | Sus:-5.9% | +12.9% | -19.6% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Greater Expansion | T3 spi | Enchanter's Emblem + Bullet Resist Shredder | -6.3% | binary | -5.9% | -9.8% | -8.0k V | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Bullet Resilience | -7.1% | binary | +1.7% | -16.9% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Warp Stone | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -10.7% | Gun:-7.3% | -13.3% | -8.1% | -4.8k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Superior Duration | T3 spi | Bullet Resilience | -8.1% | binary | +5.8% | -18.5% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -14.6% | Gun:-8.9% | -19.7% | -2.5% | -4.8k S | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Toxic Bullets | T3 wea | Bullet Resilience | -9.7% | Sus:-9.0% | +10.6% | -21.9% | -8.0k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Bullet Resilience | -9.8% | binary | +4.3% | -19.6% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 21,600g spent, 4,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Plated Armor | T4 vit | Spirit Resilience | -10.3% | Gun:+0.0% | +0.0% | -3.4% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Warp Stone | T3 vit | Spirit Resilience | -7.5% | Gun:-0.3% | +0.2% | -12.8% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Spellbreaker | T4 vit | Extra Health + Point Blank (+Close Quarters) | -6.2% | Spi:-2.2% | -13.8% | +20.5% | -4.8k W, +16.0k V | 400 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Return Fire | T2 vit | Spirit Resilience | -9.2% | Gun:-2.5% | +0.8% | -17.4% | -11.2k V | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Inhibitor | T4 vit | Spirit Resilience | -8.4% | Gun:-3.1% | +4.4% | -6.9% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Dispel Magic | T3 vit | Spirit Resilience | -3.3% | binary | +1.5% | -8.6% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Debuff Reducer | T2 vit | Stalker | -3.3% | binary | -13.4% | +5.6% | -4.8k W | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Witchmail | T4 vit | Battle Vest + Point Blank (+Close Quarters) | -9.7% | Spi:-3.8% | -10.4% | +4.0% | -4.8k W, +16.0k V | 800 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Metal Skin | T3 vit | Spirit Resilience | -12.6% | Gun:-3.9% | -6.5% | -7.9% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Greater Expansion | T3 spi | Spirit Resilience | -4.1% | binary | +4.1% | -15.2% | -11.2k V, +8.0k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Spirit Resilience | -5.3% | Sus:-4.5% | +12.5% | -18.1% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Healbane | T2 vit | Stalker | -5.8% | Sus:-4.8% | -12.2% | -0.4% | -4.8k W | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Spirit Resilience | -5.0% | binary | +4.6% | -8.0% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Toxic Bullets | T3 wea | Spirit Resilience | -6.4% | Sus:-6.0% | +12.5% | -19.9% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Majestic Leap | T3 vit | Spirit Resilience | -6.1% | binary | +0.3% | -13.2% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Crippling Headshot | T4 wea | Point Blank | -6.7% | Sus:-6.2% | +3.4% | +0.0% | +8.0k W | 400 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Superior Duration | T3 spi | Spirit Resilience | -6.4% | binary | +5.0% | -15.6% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Slowing Hex | T2 spi | Stalker | -6.6% | binary | -13.5% | -1.1% | -4.8k W | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Scourge | T4 spi | Extra Health + Point Blank (+Close Quarters) | -7.6% | Spi:-6.8% | -0.7% | +4.0% | -4.8k W, +11.2k S | 400 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Stamina Mastery | T3 vit | Spirit Resilience | -8.0% | binary | +0.3% | -16.9% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Spirit Resilience | -8.4% | binary | +3.2% | -18.1% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Focus Lens | T4 spi | Extra Health + Point Blank (+Close Quarters) | -8.4% | Spi:-8.4% | +3.8% | -4.4% | -4.8k W, +11.2k S | 400 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Transcendent Cooldown | T4 spi | Extra Health + Point Blank (+Close Quarters) | -8.7% | binary | -5.0% | -3.5% | -4.8k W, +11.2k S | 400 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Indomitable | T4 vit | Spirit Resilience | -9.1% | binary | +1.4% | -6.7% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Spirit Resilience | -9.6% | binary | +1.7% | -9.7% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Extra Health + Point Blank (+Close Quarters) | -11.3% | Spi:-10.1% | -3.2% | -2.8% | +8.0k W | 400 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Counterspell | T3 vit | Battle Vest + Point Blank (+Close Quarters) | -12.3% | Spi:-10.9% | -16.7% | -8.2% | -4.8k W | 800 | -4.84% (12.1%) | Skill-check parry cleanse |
| Phantom Strike | T4 vit | Extra Health + Point Blank (+Close Quarters) | -11.4% | binary | -4.6% | -4.9% | -4.8k W, +16.0k V | 400 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Spirit Resilience | -13.0% | binary | +2.3% | -11.2% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spirit Resilience | -15.8% | binary | +4.6% | -19.4% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spirit Resilience | -17.8% | binary | -1.0% | -19.4% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Spellbreaker | T4 vit | Bullet Resilience + Juggernaut (+Enduring Speed) | -7.4% | Spi:+4.3% | +1.7% | -14.9% | -22.4k V | 1600 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Bullet Resilience + Juggernaut (+Enduring Speed) | -7.4% | Spi:+3.6% | +7.1% | -23.0% | -22.4k V | 1600 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Greater Expansion | T3 spi | Hunter's Aura | -0.3% | binary | -7.5% | -2.3% | -8.0k W, +11.2k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Debuff Reducer | T2 vit | Point Blank | -2.4% | binary | -11.1% | +5.0% | -8.0k W | 1600 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Toxic Bullets | T3 wea | Hunter's Aura | -2.9% | Sus:-2.4% | +0.5% | -6.9% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Hunter's Aura | -3.8% | Sus:-2.8% | -0.3% | -5.2% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Dispel Magic | T3 vit | Hunter's Aura | -3.0% | binary | -8.7% | +3.3% | -8.0k W | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Unstoppable | T4 vit | Stalker + Colossus (+Extra Health) | -3.3% | binary | -8.8% | -4.5% | -8.0k W | 800 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Scourge | T4 spi | Bullet Resilience + Juggernaut (+Enduring Speed) | -11.9% | Spi:-3.6% | +10.0% | -25.9% | -22.4k V, +11.2k S | 1600 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Point Blank | -4.8% | Sus:-3.8% | -9.5% | -1.5% | -8.0k W | 1600 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Superior Duration | T3 spi | Hunter's Aura | -3.9% | binary | -6.7% | -2.3% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Plated Armor | T4 vit | Stalker + Colossus (+Extra Health) | -9.4% | Gun:-4.3% | -12.6% | -4.0% | -8.0k W | 800 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Focus Lens | T4 spi | Bullet Resilience + Juggernaut (+Enduring Speed) | -11.9% | Spi:-4.4% | +17.4% | -30.8% | -22.4k V, +11.2k S | 1600 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Counterspell | T3 vit | Hunter's Aura | -6.6% | Spi:-5.1% | -9.1% | -5.8% | -8.0k W | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Return Fire | T2 vit | Point Blank | -7.2% | Gun:-5.7% | -12.3% | +0.3% | -8.0k W | 1600 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Stamina Mastery | T3 vit | Hunter's Aura | -6.0% | binary | -9.7% | -5.6% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Inhibitor | T4 vit | Stalker + Colossus (+Extra Health) | -6.5% | Gun:-6.2% | -8.7% | -5.8% | -8.0k W | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Majestic Leap | T3 vit | Hunter's Aura | -6.3% | binary | -9.8% | -2.5% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Rapid Recharge | -8.1% | Gun:-6.8% | -9.1% | +3.3% | -8.0k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Knockdown | T3 spi | Hunter's Aura | -6.8% | binary | -8.5% | -5.3% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Transcendent Cooldown | T4 spi | Bullet Resist Shredder + Colossus (+Extra Health) | -6.9% | binary | -3.6% | -16.6% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Silencer | T4 wea | Juggernaut + Hunter's Aura (+Enduring Speed) | -12.5% | Spi:-6.9% | -4.7% | -20.7% | +11.2k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Crippling Headshot | T4 wea | Point Blank + Juggernaut (+Enduring Speed) | -7.6% | Sus:-7.1% | +3.3% | -17.3% | +11.2k W, -22.4k V | 1600 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Bullet Resist Shredder + Colossus (+Extra Health) | -7.9% | binary | -9.8% | -7.7% | -8.0k S | 800 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Slowing Hex | T2 spi | Point Blank | -8.1% | binary | -12.7% | -2.2% | -8.0k W | 1600 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Divine Barrier | T4 vit | Stalker + Colossus (+Extra Health) | -8.2% | binary | -11.0% | -9.0% | -8.0k W | 800 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Metal Skin | T3 vit | Rapid Recharge | -11.3% | Gun:-8.3% | -12.6% | +8.0% | -8.0k S | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Phantom Strike | T4 vit | Stalker + Colossus (+Extra Health) | -9.9% | binary | -4.2% | -16.3% | -8.0k W | 800 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Bullet Resist Shredder + Colossus (+Extra Health) | -11.9% | binary | -10.6% | -12.2% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Bullet Resist Shredder + Colossus (+Extra Health) | -14.3% | binary | -8.7% | -20.1% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Bullet Resist Shredder + Colossus (+Extra Health) | -16.3% | binary | -13.5% | -20.1% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.3% | Spi:+6.2% | -0.4% | -2.0% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut + Superior Cooldown (+Enduring Speed) | -6.5% | Spi:+1.8% | +1.5% | -9.0% | -11.2k S | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Plated Armor | T4 vit | Enchanter's Emblem + Colossus (+Extra Health) | -10.9% | Gun:-1.5% | -7.1% | -10.4% | OK | 800 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Dispel Magic | T3 vit | Superior Cooldown | -3.8% | binary | -6.8% | +7.7% | -11.2k S | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Return Fire | T2 vit | Spirit Resilience | -11.7% | Gun:-4.1% | +0.9% | -15.5% | OK | 1600 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -4.2% | binary | +2.1% | -10.5% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Toxic Bullets | T3 wea | Superior Cooldown | -4.7% | Sus:-4.4% | +5.9% | -1.9% | -11.2k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Superior Cooldown | -5.3% | Sus:-4.6% | +4.9% | +0.1% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Colossus (+Weapon Shielding) | -8.4% | Gun:-4.7% | -6.0% | -8.7% | OK | 400 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Healbane | T2 vit | Superior Cooldown | -5.9% | Sus:-5.1% | -3.5% | -0.7% | -11.2k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Superior Duration | T3 spi | Superior Cooldown | -5.2% | binary | -2.3% | +1.1% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Counterspell | T3 vit | Juggernaut (+Enduring Speed) | -9.3% | Spi:-5.4% | +1.1% | -15.1% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Metal Skin | T3 vit | Colossus (+Melee Charge) | -11.6% | Gun:-5.7% | -0.7% | -10.2% | -22.4k V | 400 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Superior Cooldown | -6.4% | binary | -7.5% | +3.1% | -11.2k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Superior Cooldown | -6.5% | binary | -7.5% | -0.4% | -11.2k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Scourge | T4 spi | Battle Vest + Colossus (+Extra Health) | -8.7% | Spi:-6.6% | +7.5% | -15.3% | -22.4k V, +16.0k S | 800 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Knockdown | T3 spi | Superior Cooldown | -6.8% | binary | -5.5% | -0.0% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Indomitable | T4 vit | Battle Vest + Colossus (+Extra Health) | -8.2% | binary | -6.7% | -10.9% | OK | 800 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Battle Vest + Colossus (+Extra Health) | -8.3% | binary | -5.7% | -14.7% | OK | 800 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Slowing Hex | T2 spi | Superior Cooldown | -8.5% | binary | -5.7% | -1.4% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Inhibitor | T4 vit | Enchanter's Emblem + Colossus (+Extra Health) | -12.2% | Gun:-8.7% | -2.7% | -16.4% | OK | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Silencer | T4 wea | Juggernaut + Superior Cooldown (+Enduring Speed) | -14.8% | Spi:-9.3% | +5.1% | -16.5% | +4.8k W, -22.4k V, -11.2k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Transcendent Cooldown | T4 spi | Juggernaut + upg:Superior Cooldown (+Enduring Speed) | -9.7% | binary | +1.8% | -16.6% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Crippling Headshot | T4 wea | Battle Vest + Colossus (+Extra Health) | -10.1% | Sus:-9.8% | +21.4% | -21.8% | +4.8k W, -22.4k V | 800 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Focus Lens | T4 spi | Juggernaut + Superior Cooldown (+Enduring Speed) | -15.4% | Spi:-11.5% | +11.2% | -18.3% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Phantom Strike | T4 vit | Battle Vest + Colossus (+Extra Health) | -12.4% | binary | +3.8% | -20.9% | OK | 800 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Battle Vest + Colossus (+Extra Health) | -13.1% | binary | -6.8% | -16.1% | -22.4k V, +16.0k S | 800 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Battle Vest + Colossus (+Extra Health) | -17.5% | binary | -5.4% | -23.3% | -22.4k V, +16.0k S | 800 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Battle Vest + Colossus (+Extra Health) | -18.8% | binary | -10.4% | -23.3% | -22.4k V, +16.0k S | 800 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |