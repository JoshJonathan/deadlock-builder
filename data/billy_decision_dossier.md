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
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9392, J_42m=0.9405 (+14.8% J_32m / +15.6% J_42m vs Phantom_Cluster0_Bashdown; +11.5% J_32m / +12.6% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8178, J_42m=0.8137 | trips=17 (5, 4, 4, 4) | farm_loss=1511g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8421, J_42m=0.8352 | trips=16 (4, 4, 4, 4) | farm_loss=1527g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9748 (raw=0.9890, pres=-0.0142) | trips=18 (5, 5, 4, 4) | farm_loss=1676g | sell_loss=2000g (sells=4, rebuys=0) | cult_div=0g | 4.8k=(6741.0, 14616.0, 16907.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3949g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4816g, sl= 5, +1600g): Enduring Speed + Melee Lifesteal (UPG:Sprint Boots)`
  - `V06 @  9m ( 6741g, sl= 6, +1600g): Enchanter's Emblem`
  - `V07 @ 11m ( 8919g, sl= 6, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V08 @ 12m (10036g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 14m (12291g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14616g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V11 @ 18m (16907g, sl= 8, +2800g): Hunter's Aura (SELL:Monster Rounds)`
  - `V12 @ 20m (19238g, sl= 9, +2800g): Debuff Reducer + Stalker (SELL:Melee Lifesteal)`
  - `V13 @ 23m (23076g, sl=10, +3200g): Bullet Resilience`
  - `V14 @ 25m (25583g, sl=10, +2800g): Spirit Resilience (SELL:Extra Health)`
  - `V15 @ 30m (32214g, sl=11, +6400g): Scourge`
  - `V16 @ 34m (37464g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 36m (40116g, sl=12, +3200g): Greater Expansion`
  - `V18 @ 40m (45291g, sl=12, +5600g): Colossus (SELL:Stalker)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.470 (Spi=0.48/Gun=0.46) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=100 (TeamShred=-0) | 5s=591 | FEHP=1992 [S:1990/B:1992/G:1994] | SEHP=1942 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed + Melee Lifesteal (@7m/4.8k, +1600g, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.215 (Spi=1.23/Gun=1.21) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=4000/4800/4800 | DPS=230 (TeamShred=5) | 5s=1371 | FEHP=4981 [S:5089/B:4981/G:4853] | SEHP=4676 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Melee Lifesteal (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Escalating Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@9m/6.7k, +1600g) -> Escalating Resilience (@11m/8.9k, +2400g, upg:Extended Magazine) -> Spirit Strike (@12m/10.0k, +800g) -> Spirit Snatch (@14m/12.3k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@16m/14.6k, +1600g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.988 (Spi=1.97/Gun=2.03) | Cost=24,000 (+1,200 loss) | Sl=10 (Act=0) | W/V/S=8000/11200/4800 | DPS=337 (TeamShred=16) | 5s=1831 | FEHP=10149 [S:10022/B:10155/G:10289] | SEHP=9412 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Hunter's Aura (@18m/16.9k, +2800g, sell:Monster Rounds) -> Debuff Reducer + Stalker (@20m/19.2k, +2800g, sell:Melee Lifesteal) -> Bullet Resilience (@23m/23.1k, +3200g) -> Spirit Resilience (@25m/25.6k, +2800g, sell:Extra Health)
- **`late_25.6k` Stage-1 Alt:** Score=1.852 (Spi=1.85/Gun=1.86) | Cost=21,600 (+400 loss) | Sl=10 (Act=0) | W/V/S=4800/12000/4800 | DPS=301 (TeamShred=9) | 5s=1654 | FEHP=9699 [S:9785/B:9703/G:9589] | SEHP=8993 | UltR=12.0m | ShredB=12%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.867 (Spi=2.80/Gun=3.00) | Cost=35,200 (+1,200 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/11200 | DPS=455 (TeamShred=23) | 5s=2376 | FEHP=15786 [S:15152/B:15787/G:16544] | SEHP=14774 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Scourge (@30m/32.2k, +6400g) -> Juggernaut (@34m/37.5k, +4800g, upg:Enduring Speed)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.610 (Spi=3.55/Gun=3.75) | Cost=43,200 (+2,000 loss) | Sl=12 (Act=2) | W/V/S=6400/22400/14400 | DPS=467 (TeamShred=25) | 5s=2433 | FEHP=21646 [S:21031/B:21654/G:22370] | SEHP=19428 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Greater Expansion (@36m/40.1k, +3200g) -> Colossus (@40m/45.3k, +5600g, sell:Stalker)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9618 (raw=0.9779, pres=-0.0161) | trips=19 (4, 6, 4, 5) | farm_loss=1857g | sell_loss=0g (sells=0, rebuys=0) | cult_div=0g | 4.8k=(6436.0, 16253.0, 31384.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extra Health`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extended Magazine`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Sprint Boots`
  - `V04 @  6m ( 3874g, sl= 3, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V05 @  8m ( 5584g, sl= 4, +1600g): Debuff Reducer`
  - `V06 @  9m ( 6436g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @ 12m ( 9559g, sl= 6, +3200g): Bullet Resilience`
  - `V08 @ 13m (10615g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 15m (12869g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (13957g, sl= 8, + 800g): Mystic Expansion`
  - `V11 @ 18m (16253g, sl= 8, +2400g): Greater Expansion (UPG:Mystic Expansion)`
  - `V12 @ 21m (19841g, sl= 9, +3200g): Spirit Resilience`
  - `V13 @ 23m (22359g, sl= 9, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V14 @ 24m (23556g, sl=10, +1600g): Battle Vest`
  - `V15 @ 28m (28834g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V16 @ 30m (31384g, sl=11, +1600g): Stalker`
  - `V17 @ 33m (35242g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V18 @ 37m (40654g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V19 @ 39m (43155g, sl=12, +3200g): Superior Cooldown`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.540 (Spi=0.55/Gun=0.53) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=101 (TeamShred=0) | 5s=596 | FEHP=2079 [S:2076/B:2079/G:2081] | SEHP=1920 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Debuff Reducer (T2), Enduring Speed (T2)
    Stage 2 Visits: Extra Health (@2m/1.2k, +800g) -> Extended Magazine (@3m/1.8k, +800g) -> Sprint Boots (@4m/2.4k, +800g) -> Enduring Speed (@6m/3.9k, +800g, upg:Sprint Boots) -> Debuff Reducer (@8m/5.6k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.554 (Spi=1.54/Gun=1.58) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=800/8800/4000 | DPS=201 (TeamShred=6) | 5s=1181 | FEHP=6330 [S:6221/B:6332/G:6456] | SEHP=4959 | UltR=14.4m | ShredB=0%
    Items: Mystic Expansion (T1), Extra Health (T1), Extended Magazine (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@9m/6.4k, +1600g) -> Bullet Resilience (@12m/9.6k, +3200g) -> Spirit Strike (@13m/10.6k, +800g) -> Spirit Snatch (@15m/12.9k, +2400g, upg:Spirit Strike) -> Mystic Expansion (@16m/14.0k, +800g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.733 (Spi=2.75/Gun=2.74) | Cost=23,200 | Sl=10 (Act=0) | W/V/S=3200/13600/6400 | DPS=276 (TeamShred=8) | 5s=1517 | FEHP=10310 [S:10389/B:10312/G:10212] | SEHP=8871 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Greater Expansion (@18m/16.3k, +2400g, upg:Mystic Expansion) -> Spirit Resilience (@21m/19.8k, +3200g) -> Escalating Resilience (@23m/22.4k, +2400g, upg:Extended Magazine) -> Battle Vest (@24m/23.6k, +1600g)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.517 (Spi=4.43/Gun=4.72) | Cost=35,200 | Sl=11 (Act=1) | W/V/S=4800/24000/6400 | DPS=375 (TeamShred=16) | 5s=1931 | FEHP=17653 [S:16887/B:17648/G:18579] | SEHP=14612 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@28m/28.8k, +5600g, upg:Extra Health) -> Stalker (@30m/31.4k, +1600g) -> Juggernaut (@33m/35.2k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=4.667 (Spi=4.72/Gun=4.65) | Cost=36,800 (+1,600 loss) | Sl=10 (Act=1) | W/V/S=1600/28800/6400 | DPS=329 (TeamShred=16) | 5s=1707 | FEHP=20584 [S:20930/B:20581/G:20173] | SEHP=15830 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=5.923 (Spi=5.92/Gun=5.99) | Cost=43,200 | Sl=12 (Act=1) | W/V/S=4800/28800/9600 | DPS=402 (TeamShred=19) | 5s=2095 | FEHP=24061 [S:24103/B:24068/G:23999] | SEHP=20141 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@37m/40.7k, +4800g, upg:Debuff Reducer) -> Superior Cooldown (@39m/43.2k, +3200g)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9686 (raw=0.9815, pres=-0.0129) | trips=18 (4, 6, 3, 5) | farm_loss=1645g | sell_loss=2400g (sells=4, rebuys=0) | cult_div=0g | 4.8k=(8704.0, 11951.0, 15405.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Spirit Strike`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Extra Health`
  - `V04 @  7m ( 4733g, sl= 4, +1600g): Stalker`
  - `V05 @  8m ( 5665g, sl= 5, +1600g): Battle Vest`
  - `V06 @  9m ( 6637g, sl= 6, + 800g): Sprint Boots`
  - `V07 @ 10m ( 7639g, sl= 6, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V08 @ 11m ( 8704g, sl= 7, + 800g): Melee Lifesteal`
  - `V09 @ 13m (10854g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 14m (11951g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V11 @ 17m (15405g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V12 @ 19m (17709g, sl= 9, +3200g): Hunter's Aura`
  - `V13 @ 24m (24078g, sl=10, +6400g): Scourge`
  - `V14 @ 28m (29362g, sl=11, +4400g): Enchanter's Emblem + Spirit Resilience (SELL:Extra Health)`
  - `V15 @ 30m (31918g, sl=11, +3600g): Swift Striker + Escalating Resilience (SELL:Melee Lifesteal+Stalker)`
  - `V16 @ 34m (37190g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 36m (39849g, sl=12, +3200g): Bullet Resilience`
  - `V18 @ 41m (46575g, sl=12, +5600g): Spellbreaker (SELL:Enchanter's Emblem)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.453 (Spi=0.46/Gun=0.45) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=2400/800/800 | DPS=117 (TeamShred=1) | 5s=728 | FEHP=1779 [S:1780/B:1778/G:1776] | SEHP=1728 | UltR=12.0m | ShredB=6%
    Items: Spirit Strike (T1), Extra Health (T1), Close Quarters (T1), Stalker (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Spirit Strike (@3m/1.8k, +800g) -> Extra Health (@4m/2.4k, +800g) -> Stalker (@7m/4.7k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.206 (Spi=1.21/Gun=1.21) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/4800/4800 | DPS=295 (TeamShred=4) | 5s=1669 | FEHP=4618 [S:4573/B:4622/G:4663] | SEHP=4288 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Point Blank (T3)
    Stage 2 Visits: Battle Vest (@8m/5.7k, +1600g) -> Sprint Boots (@9m/6.6k, +800g) -> Enduring Speed (@10m/7.6k, +800g, upg:Sprint Boots) -> Melee Lifesteal (@11m/8.7k, +800g) -> Spirit Snatch (@13m/10.9k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@14m/12.0k, +1600g) -> Point Blank (@17m/15.4k, +2400g, upg:Close Quarters)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.761 (Spi=1.75/Gun=1.78) | Cost=24,000 | Sl=10 (Act=1) | W/V/S=8000/4800/11200 | DPS=428 (TeamShred=10) | 5s=2318 | FEHP=7317 [S:7247/B:7323/G:7389] | SEHP=6528 | UltR=12.0m | ShredB=24%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4)
    Stage 2 Visits: Hunter's Aura (@19m/17.7k, +3200g) -> Scourge (@24m/24.1k, +6400g)
- **`late_25.6k` Stage-1 Alt:** Score=1.819 (Spi=1.81/Gun=1.83) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=12800/6400/4800 | DPS=419 (TeamShred=10) | 5s=2210 | FEHP=7776 [S:7677/B:7782/G:7884] | SEHP=7584 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.505 (Spi=2.48/Gun=2.56) | Cost=35,200 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=11200/12800/11200 | DPS=495 (TeamShred=12) | 5s=2583 | FEHP=13446 [S:13159/B:13455/G:13772] | SEHP=13306 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Enchanter's Emblem + Spirit Resilience (@28m/29.4k, +4400g, sell:Extra Health) -> Swift Striker + Escalating Resilience (@30m/31.9k, +3600g, sell:Melee Lifesteal+Stalker) -> Juggernaut (@34m/37.2k, +4800g, upg:Enduring Speed)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=2.988 (Spi=2.93/Gun=3.10) | Cost=43,200 (+2,400 loss) | Sl=12 (Act=1) | W/V/S=11200/20800/11200 | DPS=511 (TeamShred=15) | 5s=2658 | FEHP=20130 [S:19195/B:20130/G:21252] | SEHP=18906 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Bullet Resilience (@36m/39.8k, +3200g) -> Spellbreaker (@41m/46.6k, +5600g, sell:Enchanter's Emblem)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9751 (vs Blind in spirit_skew: +0.2% J_32m / +0.6% J_42m) | trips=19 (5, 5, 3, 6) | farm_loss=1826g | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(5619.0, 16637.0, 24063.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Melee Lifesteal`
  - `V04 @  6m ( 3874g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4713g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5619g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @  9m ( 6567g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9800g, sl= 7, +3200g): Spirit Resilience`
  - `V09 @ 14m (12050g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14335g, sl= 7, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V11 @ 18m (16637g, sl= 8, +1600g): Stalker`
  - `V12 @ 19m (17733g, sl= 9, +1600g): Debuff Reducer`
  - `V13 @ 24m (24063g, sl=10, +6400g): Scourge`
  - `V14 @ 26m (26606g, sl=10, +2400g): Lifestrike (UPG:Melee Lifesteal)`
  - `V15 @ 29m (30611g, sl=11, +3200g): Hunter's Aura`
  - `V16 @ 32m (34392g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V17 @ 34m (37098g, sl=11, +2800g): Bullet Resilience (SELL:Extra Health)`
  - `V18 @ 37m (41083g, sl=12, +3200g): Greater Expansion`
  - `V19 @ 41m (46502g, sl=12, +5600g): Witchmail (SELL:Stalker)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -6.1% end vs Blind in `spirit_skew`):** Score=0.442 (Spi=0.46/Gun=0.43) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/3200/0 | DPS=98 (TeamShred=-0) | 5s=584 | FEHP=1992 [S:1990/B:1992/G:1994] | SEHP=1942 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Melee Lifesteal (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +9.1% end vs Blind in `spirit_skew`):** Score=1.348 (Spi=1.35/Gun=1.35) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=3200/8000/3200 | DPS=204 (TeamShred=6) | 5s=1200 | FEHP=6829 [S:6829/B:6829/G:6829] | SEHP=6260 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.6k, +1600g) -> Spirit Strike (@9m/6.6k, +800g) -> Spirit Resilience (@12m/9.8k, +3200g) -> Spirit Snatch (@14m/12.1k, +2400g, upg:Spirit Strike) -> Escalating Resilience (@16m/14.3k, +2400g, upg:Extended Magazine)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +4.3% end vs Blind in `spirit_skew`):** Score=2.046 (Spi=2.05/Gun=2.05) | Cost=24,000 | Sl=10 (Act=1) | W/V/S=4800/9600/9600 | DPS=367 (TeamShred=10) | 5s=1971 | FEHP=10044 [S:10044/B:10044/G:10044] | SEHP=8921 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Melee Lifesteal (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4)
    Stage 2 Visits: Stalker (@18m/16.6k, +1600g) -> Debuff Reducer (@19m/17.7k, +1600g) -> Scourge (@24m/24.1k, +6400g)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +8.4% end vs Blind in `spirit_skew`):** Score=2.989 (Spi=2.99/Gun=2.99) | Cost=36,800 (+400 loss) | Sl=11 (Act=1) | W/V/S=8000/19200/9600 | DPS=433 (TeamShred=18) | 5s=2269 | FEHP=17234 [S:17234/B:17234/G:17234] | SEHP=15287 | UltR=17.0m | ShredB=15%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Spellbreaker (T4)
    Stage 2 Visits: Lifestrike (@26m/26.6k, +2400g, upg:Melee Lifesteal) -> Hunter's Aura (@29m/30.6k, +3200g) -> Spellbreaker (@32m/34.4k, +4800g, upg:Debuff Reducer) -> Bullet Resilience (@34m/37.1k, +2800g, sell:Extra Health)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +8.2% end vs Blind in `spirit_skew`):** Score=3.793 (Spi=3.79/Gun=3.79) | Cost=44,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=6400/25600/12800 | DPS=452 (TeamShred=21) | 5s=2415 | FEHP=22493 [S:22493/B:22493/G:22493] | SEHP=20858 | UltR=22.1m | ShredB=9%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Spellbreaker (T4), Witchmail (T4)
    Stage 2 Visits: Greater Expansion (@37m/41.1k, +3200g) -> Witchmail (@41m/46.5k, +5600g, sell:Stalker)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9882 (vs Blind in gun_skew: +5.4% J_32m / +5.3% J_42m) | trips=18 (5, 5, 3, 5) | farm_loss=1721g | sell_loss=800g (sells=1, rebuys=0) | 4.8k=(8871.0, 16927.0, 27084.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2441g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3949g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4816g, sl= 5, +1600g): Battle Vest`
  - `V06 @  8m ( 5784g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 11m ( 8871g, sl= 6, +3200g): Bullet Resilience`
  - `V08 @ 12m ( 9977g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 14m (12276g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14575g, sl= 7, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V11 @ 18m (16927g, sl= 8, +1600g): Stalker`
  - `V12 @ 20m (19274g, sl= 9, +3200g): Hunter's Aura`
  - `V13 @ 24m (24484g, sl= 9, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V14 @ 26m (27084g, sl=10, +3200g): Greater Expansion`
  - `V15 @ 29m (31109g, sl=11, +4000g): Cultist Sacrifice + Bullet Resist Shredder (UPG:Monster Rounds)`
  - `V16 @ 34m (37799g, sl=12, +6400g): Scourge`
  - `V17 @ 38m (43180g, sl=12, +5600g): Colossus (UPG:Extra Health)`
  - `V18 @ 42m (49034g, sl=12, +5600g): Plated Armor (SELL:Battle Vest)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -7.0% end vs Blind in `gun_skew`):** Score=0.438 (Spi=0.45/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=96 (TeamShred=-0) | 5s=586 | FEHP=2051 [S:1999/B:2051/G:2113] | SEHP=1946 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Extended Magazine (T1), Monster Rounds (T1), Battle Vest (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Battle Vest (@7m/4.8k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +13.5% end vs Blind in `gun_skew`):** Score=1.358 (Spi=1.36/Gun=1.36) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=4000/7200/3200 | DPS=192 (TeamShred=2) | 5s=1149 | FEHP=6650 [S:6650/B:6650/G:6650] | SEHP=6268 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Monster Rounds (T1), Battle Vest (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Enduring Speed (@8m/5.8k, +800g, upg:Sprint Boots) -> Bullet Resilience (@11m/8.9k, +3200g) -> Spirit Strike (@12m/10.0k, +800g) -> Spirit Snatch (@14m/12.3k, +2400g, upg:Spirit Strike) -> Escalating Resilience (@16m/14.6k, +2400g, upg:Extended Magazine)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +0.0% end vs Blind in `gun_skew`):** Score=2.049 (Spi=2.05/Gun=2.05) | Cost=24,000 | Sl=9 (Act=0) | W/V/S=8800/12000/3200 | DPS=306 (TeamShred=18) | 5s=1641 | FEHP=11329 [S:11329/B:11329/G:11329] | SEHP=10650 | UltR=12.0m | ShredB=15%
    Items: Extra Health (T1), Monster Rounds (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Stage 2 Visits: Stalker (@18m/16.9k, +1600g) -> Hunter's Aura (@20m/19.3k, +3200g) -> Juggernaut (@24m/24.5k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +4.4% end vs Blind in `gun_skew`):** Score=3.218 (Spi=3.22/Gun=3.22) | Cost=37,600 (+89 CultistDiv) | Sl=12 (Act=2) | W/V/S=11200/12000/14400 | DPS=500 (TeamShred=29) | 5s=2583 | FEHP=15743 [S:15743/B:15743/G:15743] | SEHP=14471 | UltR=23.2m | ShredB=20%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Greater Expansion (@26m/27.1k, +3200g) -> Cultist Sacrifice + Bullet Resist Shredder (@29m/31.1k, +4000g, upg:Monster Rounds) -> Scourge (@34m/37.8k, +6400g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +6.5% end vs Blind in `gun_skew`):** Score=4.068 (Spi=4.07/Gun=4.07) | Cost=48,000 (+800 loss, +141 CultistDiv) | Sl=12 (Act=3) | W/V/S=11200/22400/14400 | DPS=529 (TeamShred=35) | 5s=2728 | FEHP=24157 [S:24157/B:24157/G:24157] | SEHP=21606 | UltR=23.2m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Plated Armor (T4)
    Stage 2 Visits: Colossus (@38m/43.2k, +5600g, upg:Extra Health) -> Plated Armor (@42m/49.0k, +5600g, sell:Battle Vest)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -4.3% | Gun:+0.5% | -0.2% | -4.9% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -1.9% | binary | +0.9% | -4.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Bullet Resist Shredder | -4.2% | Sus:-2.5% | -10.3% | -1.5% | -4.8k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -4.5% | binary | -6.9% | -4.3% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Warp Stone | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -8.8% | Gun:-5.4% | -13.2% | -2.5% | -4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -11.7% | Gun:-5.5% | -19.5% | +5.9% | -4.8k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Dispel Magic | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -6.2% | binary | -12.7% | -1.3% | -4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -7.0% | binary | -12.9% | -5.1% | -4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Spirit Snatch | -10.0% | Sus:-8.3% | -10.4% | -9.4% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Greater Expansion | T3 spi | Spirit Snatch | -8.8% | binary | -16.8% | -6.8% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Counterspell | T3 vit | Escalating Resilience + Bullet Resist Shredder (+Extended Magazine) | -14.1% | Spi:-9.5% | -16.7% | -7.4% | +8.0k V, -4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Toxic Bullets | T3 wea | Spirit Snatch | -10.4% | Sus:-9.6% | -5.7% | -12.4% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -9.8% | binary | -12.9% | -9.8% | -4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Escalating Resilience + Bullet Resist Shredder (+Extended Magazine) | -10.9% | binary | -9.1% | -8.5% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Spirit Snatch | -12.5% | binary | -17.6% | -9.4% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Scourge | T4 spi | Hunter's Aura + Bullet Resilience | -6.0% | Spi:+3.7% | +14.1% | -19.4% | -8.0k W, -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Witchmail | T4 vit | Hunter's Aura + Bullet Resilience | -11.7% | Spi:-0.3% | -4.1% | -19.8% | -8.0k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Spellbreaker | T4 vit | Stalker + Bullet Resilience + upg:Debuff Reducer | -9.7% | Spi:-0.5% | -9.8% | -7.9% | -8.0k W | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Warp Stone | T3 vit | Spirit Resilience | -8.4% | Gun:-1.1% | +0.4% | -14.1% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Hunter's Aura | -2.7% | Sus:-1.8% | +1.4% | -7.2% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Healbane | T2 vit | Debuff Reducer | -2.8% | Sus:-2.0% | +0.9% | -5.7% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Debuff Reducer | -3.4% | Gun:-2.2% | -1.6% | -3.1% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Greater Expansion | T3 spi | Hunter's Aura | -2.5% | binary | -6.6% | -4.9% | -8.0k W, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Toxic Bullets | T3 wea | Hunter's Aura | -3.9% | Sus:-3.5% | +1.1% | -9.3% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Hunter's Aura | -3.6% | binary | -9.5% | -0.1% | -8.0k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Stalker | -3.8% | binary | -7.6% | -1.1% | -8.0k W | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Focus Lens | T4 spi | Hunter's Aura + Bullet Resilience | -11.4% | Spi:-3.8% | +9.8% | -27.2% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Counterspell | T3 vit | Bullet Resilience | -8.8% | Spi:-4.0% | +1.1% | -18.3% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Superior Duration | T3 spi | Hunter's Aura | -4.1% | binary | -5.8% | -3.8% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Spirit Resilience | -13.4% | Gun:-4.6% | -6.3% | -9.6% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Hunter's Aura | -5.1% | binary | -10.2% | -4.0% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Plated Armor | T4 vit | Hunter's Aura + Spirit Resilience | -13.1% | Gun:-5.8% | -10.6% | -12.3% | -8.0k W | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Knockdown | T3 spi | Hunter's Aura | -6.1% | binary | -7.4% | -7.2% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Hunter's Aura | -6.8% | binary | -10.2% | -7.9% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Silencer | T4 wea | Hunter's Aura + Bullet Resilience | -16.6% | Spi:-8.2% | -3.4% | -26.7% | +11.2k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Unstoppable | T4 vit | Stalker + Bullet Resilience + upg:Debuff Reducer | -8.4% | binary | -7.3% | -15.9% | -8.0k W | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Hunter's Aura + Spirit Resilience | -11.0% | Gun:-8.5% | -6.5% | -15.6% | -8.0k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Hunter's Aura + Spirit Resilience | -11.4% | Sus:-11.0% | +7.8% | -25.1% | +11.2k W, -11.2k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Bullet Resilience + Spirit Resilience | -11.3% | binary | +1.3% | -23.1% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Hunter's Aura + Spirit Resilience | -12.0% | binary | -1.0% | -24.4% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Bullet Resilience + Spirit Resilience | -12.0% | binary | +1.6% | -26.0% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Bullet Resilience + Spirit Resilience | -13.5% | binary | +10.8% | -32.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Hunter's Aura + Spirit Resilience | -15.3% | binary | -7.9% | -19.5% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Hunter's Aura + Spirit Resilience | -18.2% | binary | -6.1% | -27.1% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Hunter's Aura + Spirit Resilience | -20.1% | binary | -11.2% | -27.1% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 36,400g spent, 2,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Witchmail | T4 vit | Juggernaut (+Enduring Speed) | -1.1% | Spi:+5.5% | +4.9% | -6.3% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.6% | Spi:+5.3% | -0.3% | -2.2% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Focus Lens | T4 spi | Juggernaut (+Enduring Speed) | -4.3% | Spi:-0.9% | +17.6% | -15.7% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Greater Expansion | T3 spi | Juggernaut (+Enduring Speed) | -2.6% | binary | +0.7% | -15.1% | -16.0k V | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.9% | binary | +1.4% | -10.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Plated Armor | T4 vit | Juggernaut (+Enduring Speed) | -3.4% | Gun:-3.3% | -0.3% | +0.9% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Healbane | T2 vit | Escalating Resilience | -4.6% | Sus:-3.7% | -4.0% | -5.1% | -8.0k W | 1600 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Indomitable | T4 vit | Juggernaut (+Enduring Speed) | -4.1% | binary | +0.7% | -6.1% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Crippling Headshot | T4 wea | Juggernaut (+Enduring Speed) | -4.7% | Sus:-4.2% | +13.5% | -16.2% | +11.2k W, -16.0k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Juggernaut (+Enduring Speed) | -8.2% | Spi:-4.4% | +2.3% | -14.7% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Transcendent Cooldown | T4 spi | Juggernaut (+Enduring Speed) | -4.5% | binary | +4.0% | -13.3% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Toxic Bullets | T3 wea | Juggernaut (+Enduring Speed) | -5.2% | Sus:-4.8% | +9.5% | -18.3% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Counterspell | T3 vit | Juggernaut (+Enduring Speed) | -8.1% | Spi:-5.2% | +0.7% | -17.3% | -16.0k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Return Fire | T2 vit | Spirit Resilience | -11.0% | Gun:-5.2% | +0.6% | -17.7% | -16.0k V | 1600 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Inhibitor | T4 vit | Scourge | -7.4% | Gun:-5.4% | -17.1% | -2.4% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Dispel Magic | T3 vit | Juggernaut (+Enduring Speed) | -5.4% | binary | +0.6% | -10.7% | -16.0k V | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Juggernaut (+Enduring Speed) | -6.4% | Sus:-5.5% | +8.0% | -16.9% | -16.0k V | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Divine Barrier | T4 vit | Juggernaut (+Enduring Speed) | -5.6% | binary | +0.8% | -9.3% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Superior Duration | T3 spi | Juggernaut (+Enduring Speed) | -6.0% | binary | +1.7% | -13.8% | -16.0k V | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Scourge (+Battle Vest) | -11.8% | Gun:-6.5% | -19.0% | -7.3% | -11.2k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Juggernaut (+Battle Vest) | -7.1% | binary | +0.5% | -12.9% | -16.0k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Phantom Strike | T4 vit | Juggernaut (+Enduring Speed) | -7.2% | binary | +8.3% | -16.1% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Majestic Leap | T3 vit | Juggernaut (+Enduring Speed) | -7.3% | binary | +0.0% | -13.9% | -16.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Slowing Hex | T2 spi | Escalating Resilience | -7.9% | binary | -7.2% | -5.9% | -8.0k W | 1600 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Knockdown | T3 spi | Juggernaut (+Enduring Speed) | -9.0% | binary | -0.1% | -17.0% | -16.0k V | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Ethereal Shift | T4 spi | Juggernaut (+Enduring Speed) | -9.8% | binary | -1.1% | -10.7% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Metal Skin | T3 vit | Scourge (+Battle Vest) | -16.8% | Gun:-10.1% | -23.6% | -3.5% | -11.2k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Refresher | T4 spi | Juggernaut (+Enduring Speed) | -12.0% | binary | +1.1% | -18.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut (+Enduring Speed) | -14.1% | binary | -4.2% | -18.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls; 35,200g spent, 3,200g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Witchmail | T4 vit | Juggernaut (+Enduring Speed) | +0.3% | Spi:+8.9% | +6.9% | -5.5% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.3% | Spi:+7.4% | -0.2% | -0.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Scourge | T4 spi | Juggernaut (+Enduring Speed) | -0.6% | Spi:+5.2% | +27.9% | -5.6% | -22.4k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Plated Armor | T4 vit | Colossus (+Extra Health) | -6.6% | Gun:+0.1% | -5.4% | -1.9% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Stalker + upg:Debuff Reducer | -0.9% | binary | -11.7% | +9.3% | -4.8k W, +28.8k V | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Healbane | T2 vit | Stalker | -2.7% | Sus:-1.8% | -9.7% | -0.1% | -4.8k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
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
| Inhibitor | T4 vit | Colossus (+Extra Health) | -7.7% | Gun:-7.1% | -1.2% | -8.8% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Stamina Mastery | T3 vit | Juggernaut (+Enduring Speed) | -7.2% | binary | +0.1% | -14.2% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Juggernaut (+Compress Cooldown) | -8.0% | Sus:-7.4% | +12.1% | -18.4% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Colossus (+Weapon Shielding) | -13.5% | Gun:-8.0% | -9.7% | -5.7% | OK | 400 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Knockdown | T3 spi | Juggernaut (+Compress Cooldown) | -8.8% | binary | +2.5% | -18.3% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Phantom Strike | T4 vit | Juggernaut (+Enduring Speed) | -9.1% | binary | +9.6% | -15.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Juggernaut (+Enduring Speed) | -9.9% | binary | +1.2% | -10.3% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut (+Enduring Speed) | -13.1% | binary | +3.3% | -17.6% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut (+Enduring Speed) | -14.4% | binary | -2.2% | -17.6% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |