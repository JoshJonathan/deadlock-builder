# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 3 core archetypes and 2 draft branches, producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.441 (Spi=0.44/Gun=0.44) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=116 (TeamShred=1) | 5s=727 | FEHP=1656 [S:1658/B:1656/G:1654] | SEHP=1628 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.449 (Spi=0.45/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=106 (TeamShred=1) | 5s=644 | FEHP=1892 [S:1844/B:1892/G:1949] | SEHP=1851 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.162 (Spi=1.17/Gun=1.16) | Cost=14,400 (+300 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=260 (TeamShred=5) | 5s=1487 | FEHP=4506 [S:4515/B:4508/G:4490] | SEHP=4084 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.242 (Spi=1.24/Gun=1.25) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=300 (TeamShred=6) | 5s=1708 | FEHP=4726 [S:4680/B:4730/G:4774] | SEHP=4316 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.755 (Spi=1.80/Gun=1.72) | Cost=25,600 (+700 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=381 (TeamShred=10) | 5s=2113 | FEHP=7000 [S:7251/B:6995/G:6710] | SEHP=6415 | UltR=12.7m | ShredB=19%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.798 (Spi=1.84/Gun=1.77) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=407 (TeamShred=10) | 5s=2020 | FEHP=7182 [S:7371/B:7180/G:6960] | SEHP=6591 | UltR=12.0m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.557 (Spi=2.56/Gun=2.55) | Cost=38,400 (+850 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=427 (TeamShred=14) | 5s=2305 | FEHP=11091 [S:11086/B:11098/G:11087] | SEHP=10124 | UltR=23.2m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.743 (Spi=2.74/Gun=2.75) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=438 (TeamShred=11) | 5s=2141 | FEHP=13960 [S:13687/B:13968/G:14271] | SEHP=12275 | UltR=17.0m | ShredB=13%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0841):** early_4.8k=0.1422 (Fl=133g) | mid_14.4k=0.0832 (Fl=829g) | late_25.6k=0.0719 (Fl=1386g) | end_38.4k=0.0653 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0869):** early_4.8k=0.1415 (Fl=267g) | mid_14.4k=0.0867 (Fl=667g) | late_25.6k=0.0773 (Fl=686g) | end_38.4k=0.0651 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9662, J_42m=0.9671 (+14.3% J_32m / +15.1% J_42m vs Phantom_Cluster0_Bashdown; +12.3% J_32m / +13.1% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8451, J_42m=0.8405 | trips=17 (5, 5, 3, 4) | farm_loss=1506g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8601, J_42m=0.8548 | trips=16 (4, 4, 4, 4) | farm_loss=1536g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9461 (raw=0.9602, pres=-0.0141) | trips=19 (5, 6, 3, 5) | farm_loss=1735g | sell_loss=1600g (sells=1, rebuys=0) | cult_div=476g | 4.8k=(7686.0, 12139.0, 16782.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3918g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4770g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5705g, sl= 5, +1600g): Battle Vest`
  - `V07 @ 10m ( 7686g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 11m ( 8787g, sl= 7, +1600g): Bullet Resist Shredder`
  - `V09 @ 12m ( 9890g, sl= 8, + 800g): Spirit Strike`
  - `V10 @ 14m (12139g, sl= 8, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V11 @ 16m (14448g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V12 @ 18m (16782g, sl= 8, +2400g): Cultist Sacrifice (UPG:Monster Rounds)`
  - `V13 @ 21m (20541g, sl= 9, +3200g): Spirit Resilience`
  - `V14 @ 23m (23169g, sl=10, +3200g): Bullet Resilience`
  - `V15 @ 27m (28531g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V16 @ 29m (31174g, sl=11, +3200g): Greater Expansion`
  - `V17 @ 34m (37914g, sl=11, +5600g): Colossus (UPG:Extra Health)`
  - `V18 @ 36m (40508g, sl=12, +3200g): Hunter's Aura`
  - `V19 @ 40m (45679g, sl=12, +4800g): Spellbreaker (SELL:Hunter's Aura)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.429 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=0) | 5s=575 | FEHP=1853 [S:1851/B:1853/G:1855] | SEHP=1762 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.8k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.251 (Spi=1.25/Gun=1.25) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4000/5600/4800 | DPS=231 (TeamShred=5) | 5s=1380 | FEHP=5153 [S:5193/B:5155/G:5101] | SEHP=4823 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Escalating Resilience (T3)
    Stage 2 Visits: Battle Vest (@8m/5.7k, +1600g) -> Enchanter's Emblem (@10m/7.7k, +1600g) -> Bullet Resist Shredder (@11m/8.8k, +1600g) -> Spirit Strike (@12m/9.9k, +800g) -> Spirit Snatch (@14m/12.1k, +2400g, upg:Spirit Strike) -> Escalating Resilience (@16m/14.4k, +2400g, upg:Extended Magazine)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.822 (Spi=1.82/Gun=1.83) | Cost=23,200 (+274 CultistDiv) | Sl=10 (Act=1) | W/V/S=6400/12000/4800 | DPS=298 (TeamShred=7) | 5s=1625 | FEHP=9512 [S:9497/B:9518/G:9520] | SEHP=8912 | UltR=12.7m | ShredB=6%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3)
    Stage 2 Visits: Cultist Sacrifice (@18m/16.8k, +2400g, upg:Monster Rounds) -> Spirit Resilience (@21m/20.5k, +3200g) -> Bullet Resilience (@23m/23.2k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=1.965 (Spi=1.95/Gun=2.00) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=8000/11200/4800 | DPS=353 (TeamShred=17) | 5s=1920 | FEHP=9867 [S:9679/B:9873/G:10082] | SEHP=8649 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=2.788 (Spi=2.74/Gun=2.89) | Cost=36,800 (+405 CultistDiv) | Sl=11 (Act=2) | W/V/S=6400/22400/8000 | DPS=357 (TeamShred=10) | 5s=1886 | FEHP=15938 [S:15211/B:15937/G:16813] | SEHP=14389 | UltR=23.2m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@27m/28.5k, +4800g, upg:Enduring Speed) -> Greater Expansion (@29m/31.2k, +3200g) -> Colossus (@34m/37.9k, +5600g, upg:Extra Health)
- **`end_38.4k` Stage-1 Alt:** Score=2.875 (Spi=2.85/Gun=2.94) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/6400 | DPS=402 (TeamShred=23) | 5s=2132 | FEHP=17973 [S:17584/B:17983/G:18424] | SEHP=16044 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.421 (Spi=3.41/Gun=3.44) | Cost=43,200 (+1,600 loss, +476 CultistDiv) | Sl=12 (Act=2) | W/V/S=6400/28800/8000 | DPS=370 (TeamShred=12) | 5s=1958 | FEHP=22482 [S:22484/B:22493/G:22459] | SEHP=20503 | UltR=23.2m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Hunter's Aura (@36m/40.5k, +3200g) -> Spellbreaker (@40m/45.7k, +4800g, sell:Hunter's Aura)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9198 (raw=0.9335, pres=-0.0137) | trips=19 (5, 4, 3, 7) | farm_loss=1908g | sell_loss=400g (sells=1, rebuys=0) | cult_div=0g | 4.8k=(7689.0, 16755.0, 45938.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3918g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4786g, sl= 5, +1600g): Debuff Reducer`
  - `V06 @  8m ( 5745g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 10m ( 7689g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 13m (10994g, sl= 7, +3200g): Bullet Resilience`
  - `V09 @ 16m (14457g, sl= 8, +3200g): Spirit Snatch`
  - `V10 @ 18m (16755g, sl= 9, +3200g): Greater Expansion`
  - `V11 @ 22m (21709g, sl= 8, +4400g): Juggernaut (UPG:Enduring Speed, SELL:Monster Rounds)`
  - `V12 @ 25m (25489g, sl= 9, +3200g): Spirit Resilience`
  - `V13 @ 26m (26673g, sl=10, +1600g): Battle Vest`
  - `V14 @ 30m (31939g, sl=10, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V15 @ 31m (33095g, sl=11, +1600g): Compress Cooldown`
  - `V16 @ 35m (38388g, sl=11, +5600g): Colossus (UPG:Extra Health)`
  - `V17 @ 36m (39563g, sl=11, +1600g): Superior Cooldown (UPG:Compress Cooldown)`
  - `V18 @ 38m (41975g, sl=11, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V19 @ 41m (45938g, sl=12, +3200g): Hunter's Aura`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.497 (Spi=0.52/Gun=0.48) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=97 (TeamShred=0) | 5s=586 | FEHP=2034 [S:2035/B:2034/G:2031] | SEHP=1876 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Extended Magazine (T1), Monster Rounds (T1), Debuff Reducer (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Debuff Reducer (@7m/4.8k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.552 (Spi=1.54/Gun=1.57) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=1600/8800/3200 | DPS=202 (TeamShred=6) | 5s=1189 | FEHP=6320 [S:6214/B:6322/G:6442] | SEHP=4953 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Enduring Speed (@8m/5.7k, +800g, upg:Sprint Boots) -> Enchanter's Emblem (@10m/7.7k, +1600g) -> Bullet Resilience (@13m/11.0k, +3200g) -> Spirit Snatch (@16m/14.5k, +3200g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.764 (Spi=2.77/Gun=2.78) | Cost=24,000 (+400 loss) | Sl=9 (Act=0) | W/V/S=800/16800/6400 | DPS=258 (TeamShred=8) | 5s=1422 | FEHP=10926 [S:10890/B:10930/G:10960] | SEHP=8907 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
    Stage 2 Visits: Greater Expansion (@18m/16.8k, +3200g) -> Juggernaut (@22m/21.7k, +4400g, upg:Enduring Speed, sell:Monster Rounds) -> Spirit Resilience (@25m/25.5k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=2.859 (Spi=2.88/Gun=2.87) | Cost=24,800 (+800 loss) | Sl=9 (Act=1) | W/V/S=0/16800/8000 | DPS=268 (TeamShred=8) | 5s=1482 | FEHP=11230 [S:11268/B:11233/G:11178] | SEHP=9185 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.742 (Spi=4.81/Gun=4.72) | Cost=37,600 (+400 loss) | Sl=11 (Act=1) | W/V/S=800/28800/8000 | DPS=317 (TeamShred=12) | 5s=1623 | FEHP=20421 [S:20764/B:20418/G:20013] | SEHP=15723 | UltR=22.1m | ShredB=0%
    Items: Extended Magazine (T1), Compress Cooldown (T2), Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Battle Vest (@26m/26.7k, +1600g) -> Spellbreaker (@30m/31.9k, +4800g, upg:Debuff Reducer) -> Compress Cooldown (@31m/33.1k, +1600g) -> Colossus (@35m/38.4k, +5600g, upg:Extra Health)
- **`end_38.4k` Stage-1 Alt:** Score=4.663 (Spi=4.72/Gun=4.64) | Cost=36,800 (+1,600 loss) | Sl=10 (Act=1) | W/V/S=1600/28800/6400 | DPS=328 (TeamShred=16) | 5s=1700 | FEHP=20586 [S:20933/B:20583/G:20175] | SEHP=15831 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=5.997 (Spi=5.97/Gun=6.10) | Cost=44,800 (+400 loss) | Sl=12 (Act=1) | W/V/S=6400/28800/9600 | DPS=411 (TeamShred=35) | 5s=2135 | FEHP=24429 [S:24417/B:24435/G:24431] | SEHP=20640 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Superior Cooldown (@36m/39.6k, +1600g, upg:Compress Cooldown) -> Escalating Resilience (@38m/42.0k, +2400g, upg:Extended Magazine) -> Hunter's Aura (@41m/45.9k, +3200g)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9291 (raw=0.9426, pres=-0.0134) | trips=18 (4, 6, 3, 5) | farm_loss=1654g | sell_loss=1200g (sells=2, rebuys=0) | cult_div=0g | 4.8k=(9472.0, 12711.0, 16226.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1769g, sl= 2, + 800g): Monster Rounds`
  - `V03 @  6m ( 3655g, sl= 3, +1600g): Stalker`
  - `V04 @  7m ( 4478g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  8m ( 5359g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  9m ( 6299g, sl= 5, + 800g): Spirit Strike`
  - `V07 @ 10m ( 7311g, sl= 6, +1600g): Battle Vest`
  - `V08 @ 12m ( 9472g, sl= 7, +1600g): Enchanter's Emblem`
  - `V09 @ 14m (11606g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 15m (12711g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V11 @ 18m (16226g, sl= 9, +3200g): Hunter's Aura`
  - `V12 @ 21m (19904g, sl= 9, +2800g): Spirit Resilience (SELL:Monster Rounds)`
  - `V13 @ 24m (23754g, sl=10, +4000g): Swift Striker + Point Blank (UPG:Close Quarters)`
  - `V14 @ 27m (27660g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V15 @ 30m (31597g, sl=11, +3200g): Weighted Shots`
  - `V16 @ 34m (36932g, sl=11, +5600g): Focus Lens (SELL:Stalker)`
  - `V17 @ 35m (38143g, sl=12, +1600g): Melee Charge`
  - `V18 @ 39m (43185g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.457 (Spi=0.46/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=3200/1600/0 | DPS=114 (TeamShred=0) | 5s=693 | FEHP=1636 [S:1635/B:1636/G:1638] | SEHP=1595 | UltR=12.0m | ShredB=6%
    Items: Close Quarters (T1), Monster Rounds (T1), Enduring Speed (T2), Stalker (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Monster Rounds (@3m/1.8k, +800g) -> Stalker (@6m/3.7k, +1600g) -> Sprint Boots (@7m/4.5k, +800g) -> Enduring Speed (@8m/5.4k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.115 (Spi=1.13/Gun=1.11) | Cost=12,800 | Sl=8 (Act=0) | W/V/S=3200/4800/4800 | DPS=246 (TeamShred=4) | 5s=1451 | FEHP=4533 [S:4609/B:4535/G:4440] | SEHP=4195 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3)
    Stage 2 Visits: Spirit Strike (@9m/6.3k, +800g) -> Battle Vest (@10m/7.3k, +1600g) -> Enchanter's Emblem (@12m/9.5k, +1600g) -> Spirit Snatch (@14m/11.6k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@15m/12.7k, +1600g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.728 (Spi=1.76/Gun=1.71) | Cost=22,400 (+400 loss) | Sl=10 (Act=0) | W/V/S=9600/8000/4800 | DPS=388 (TeamShred=10) | 5s=2073 | FEHP=7898 [S:8131/B:7895/G:7623] | SEHP=7319 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Hunter's Aura (@18m/16.2k, +3200g) -> Spirit Resilience (@21m/19.9k, +2800g, sell:Monster Rounds) -> Swift Striker + Point Blank (@24m/23.8k, +4000g, upg:Close Quarters)
- **`late_25.6k` Stage-1 Alt:** Score=1.802 (Spi=1.79/Gun=1.82) | Cost=24,000 (+1,200 loss) | Sl=10 (Act=0) | W/V/S=8000/11200/4800 | DPS=360 (TeamShred=9) | 5s=1942 | FEHP=9757 [S:9485/B:9764/G:10070] | SEHP=9084 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.474 (Spi=2.46/Gun=2.50) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=12800/12800/11200 | DPS=532 (TeamShred=14) | 5s=2814 | FEHP=11636 [S:11244/B:11651/G:12078] | SEHP=11334 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Focus Lens (T4), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@27m/27.7k, +4800g, upg:Enduring Speed) -> Weighted Shots (@30m/31.6k, +3200g) -> Focus Lens (@34m/36.9k, +5600g, sell:Stalker) -> Melee Charge (@35m/38.1k, +1600g)
- **`end_38.4k` Stage-1 Alt:** Score=2.464 (Spi=2.40/Gun=2.59) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=0) | W/V/S=16000/16000/4800 | DPS=491 (TeamShred=16) | 5s=2508 | FEHP=13141 [S:11906/B:13092/G:14712] | SEHP=12839 | UltR=12.0m | ShredB=35%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4), Crushing Fists (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=2.815 (Spi=2.79/Gun=2.86) | Cost=41,600 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=17600/12800/11200 | DPS=623 (TeamShred=19) | 5s=3149 | FEHP=12355 [S:11829/B:12366/G:12965] | SEHP=12055 | UltR=17.0m | ShredB=31%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Focus Lens (T4), Juggernaut (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists (@39m/43.2k, +4800g, upg:Melee Charge)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9231 (vs Blind in spirit_skew: +6.9% J_32m / +7.2% J_42m) | trips=17 (5, 5, 2, 5) | farm_loss=1506g | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(9698.0, 14091.0, 17575.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3857g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4659g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5601g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @  9m ( 6558g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9698g, sl= 7, +3200g): Spirit Resilience`
  - `V09 @ 15m (13011g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14091g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V11 @ 19m (17575g, sl= 9, +4000g): Escalating Resilience + Stalker (UPG:Extended Magazine)`
  - `V12 @ 23m (22697g, sl= 8, +5200g): Colossus (UPG:Extra Health, SELL:Monster Rounds)`
  - `V13 @ 26m (26560g, sl= 9, +3200g): Greater Expansion`
  - `V14 @ 28m (29141g, sl=10, +3200g): Point Blank`
  - `V15 @ 33m (35716g, sl=11, +6400g): Spellbreaker`
  - `V16 @ 36m (39663g, sl=12, +3200g): Bullet Resilience`
  - `V17 @ 40m (44738g, sl=12, +5600g): Witchmail (SELL:Bullet Resist Shredder)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +0.0% end vs Blind in `spirit_skew`):** Score=0.429 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=0) | 5s=575 | FEHP=1853 [S:1851/B:1853/G:1855] | SEHP=1762 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +7.5% end vs Blind in `spirit_skew`):** Score=1.345 (Spi=1.34/Gun=1.34) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=1600/7200/4800 | DPS=215 (TeamShred=6) | 5s=1286 | FEHP=6379 [S:6379/B:6379/G:6379] | SEHP=5509 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.6k, +1600g) -> Spirit Strike (@9m/6.6k, +800g) -> Spirit Resilience (@12m/9.7k, +3200g) -> Spirit Snatch (@15m/13.0k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@16m/14.1k, +1600g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +4.3% end vs Blind in `spirit_skew`):** Score=1.900 (Spi=1.90/Gun=1.90) | Cost=22,400 (+400 loss) | Sl=8 (Act=1) | W/V/S=4800/12800/4800 | DPS=320 (TeamShred=10) | 5s=1720 | FEHP=9591 [S:9591/B:9591/G:9591] | SEHP=8430 | UltR=12.0m | ShredB=12%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4)
    Stage 2 Visits: Escalating Resilience + Stalker (@19m/17.6k, +4000g, upg:Extended Magazine) -> Colossus (@23m/22.7k, +5200g, upg:Extra Health, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +5.1% end vs Blind in `spirit_skew`):** Score=2.849 (Spi=2.85/Gun=2.85) | Cost=35,200 (+400 loss) | Sl=11 (Act=1) | W/V/S=8000/19200/8000 | DPS=415 (TeamShred=15) | 5s=2167 | FEHP=14547 [S:14547/B:14547/G:14547] | SEHP=12647 | UltR=22.1m | ShredB=12%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Colossus (T4), Spellbreaker (T4)
    Stage 2 Visits: Greater Expansion (@26m/26.6k, +3200g) -> Point Blank (@28m/29.1k, +3200g) -> Spellbreaker (@33m/35.7k, +6400g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +4.6% end vs Blind in `spirit_skew`):** Score=3.577 (Spi=3.58/Gun=3.58) | Cost=43,200 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=8000/28800/6400 | DPS=414 (TeamShred=16) | 5s=2231 | FEHP=21565 [S:21565/B:21565/G:21565] | SEHP=19176 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Colossus (T4), Spellbreaker (T4), Witchmail (T4)
    Stage 2 Visits: Bullet Resilience (@36m/39.7k, +3200g) -> Witchmail (@40m/44.7k, +5600g, sell:Bullet Resist Shredder)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9338 (vs Blind in gun_skew: +6.5% J_32m / +6.4% J_42m) | trips=17 (3, 5, 4, 5) | farm_loss=1663g | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(6594.0, 12050.0, 15554.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  8m ( 5653g, sl= 4, +3200g): Bullet Resilience`
  - `V05 @  9m ( 6594g, sl= 5, + 800g): Sprint Boots`
  - `V06 @ 10m ( 7645g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 11m ( 8745g, sl= 6, +1600g): Bullet Resist Shredder`
  - `V08 @ 14m (12050g, sl= 7, +3200g): Spirit Snatch`
  - `V09 @ 17m (15554g, sl= 8, +3200g): Hunter's Aura`
  - `V10 @ 19m (17864g, sl= 9, +1600g): Battle Vest`
  - `V11 @ 22m (21620g, sl= 9, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V12 @ 25m (25482g, sl=10, +3200g): Close Quarters + Escalating Resilience (UPG:Extended Magazine)`
  - `V13 @ 29m (30775g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V14 @ 32m (34690g, sl=11, +4000g): Point Blank + Swift Striker (UPG:Close Quarters)`
  - `V15 @ 35m (38703g, sl=12, +3200g): Spirit Resilience`
  - `V16 @ 37m (41145g, sl=12, +2800g): Greater Expansion (SELL:Monster Rounds)`
  - `V17 @ 41m (46416g, sl=12, +5600g): Plated Armor (SELL:Battle Vest)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -18.1% end vs Blind in `gun_skew`):** Score=0.351 (Spi=0.37/Gun=0.34) | Cost=2,400 | Sl=3 (Act=0) | W/V/S=1600/800/0 | DPS=93 (TeamShred=0) | 5s=557 | FEHP=1732 [S:1734/B:1732/G:1730] | SEHP=1646 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], -2.2% end vs Blind in `gun_skew`):** Score=1.225 (Spi=1.23/Gun=1.23) | Cost=12,000 | Sl=7 (Act=0) | W/V/S=1600/5600/4800 | DPS=206 (TeamShred=4) | 5s=1249 | FEHP=5568 [S:5568/B:5568/G:5568] | SEHP=4819 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Bullet Resilience (@8m/5.7k, +3200g) -> Sprint Boots (@9m/6.6k, +800g) -> Enduring Speed (@10m/7.6k, +800g, upg:Sprint Boots) -> Bullet Resist Shredder (@11m/8.7k, +1600g) -> Spirit Snatch (@14m/12.1k, +3200g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +14.8% end vs Blind in `gun_skew`):** Score=2.108 (Spi=2.11/Gun=2.11) | Cost=24,800 | Sl=10 (Act=0) | W/V/S=8000/12000/4800 | DPS=327 (TeamShred=18) | 5s=1762 | FEHP=11295 [S:11295/B:11295/G:11295] | SEHP=10774 | UltR=12.0m | ShredB=15%
    Items: Extra Health (T1), Close Quarters (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Stage 2 Visits: Hunter's Aura (@17m/15.6k, +3200g) -> Battle Vest (@19m/17.9k, +1600g) -> Juggernaut (@22m/21.6k, +4800g, upg:Enduring Speed) -> Close Quarters + Escalating Resilience (@25m/25.5k, +3200g, upg:Extended Magazine)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +5.6% end vs Blind in `gun_skew`):** Score=3.112 (Spi=3.11/Gun=3.11) | Cost=37,600 | Sl=12 (Act=1) | W/V/S=12000/20800/4800 | DPS=439 (TeamShred=25) | 5s=2265 | FEHP=17603 [S:17603/B:17603/G:17603] | SEHP=16357 | UltR=17.0m | ShredB=15%
    Items: Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@29m/30.8k, +5600g, upg:Extra Health) -> Point Blank + Swift Striker (@32m/34.7k, +4000g, upg:Close Quarters) -> Spirit Resilience (@35m/38.7k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +11.0% end vs Blind in `gun_skew`):** Score=3.831 (Spi=3.83/Gun=3.83) | Cost=44,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/8000 | DPS=457 (TeamShred=30) | 5s=2346 | FEHP=23323 [S:23323/B:23323/G:23323] | SEHP=22083 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Plated Armor (T4)
    Stage 2 Visits: Greater Expansion (@37m/41.1k, +2800g, sell:Monster Rounds) -> Plated Armor (@41m/46.4k, +5600g, sell:Battle Vest)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -4.8% | Gun:+0.3% | -0.3% | -5.5% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Bullet Resist Shredder | -1.8% | binary | -11.3% | +2.6% | -4.8k S | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Bullet Resist Shredder | -3.9% | Sus:-2.2% | -10.4% | -1.2% | -4.8k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -4.2% | binary | -7.0% | -4.1% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Enduring Speed + Escalating Resilience (+Extended Magazine) | -7.5% | Gun:-4.8% | -12.6% | +14.6% | OK | 800 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Dispel Magic | T3 vit | Enchanter's Emblem + Escalating Resilience (+Extended Magazine) | -5.0% | binary | -4.9% | -0.8% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Warp Stone | T3 vit | Enchanter's Emblem + Escalating Resilience (+Extended Magazine) | -8.2% | Gun:-5.1% | -5.4% | -3.1% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Bullet Resist Shredder + Escalating Resilience (+Extended Magazine) | -7.6% | Sus:-6.0% | -2.2% | -6.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Enchanter's Emblem + Escalating Resilience (+Extended Magazine) | -6.1% | binary | -5.1% | -4.7% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Counterspell | T3 vit | Battle Vest + Escalating Resilience (+Extended Magazine) | -11.9% | Spi:-7.3% | -6.4% | -9.2% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Greater Expansion | T3 spi | Bullet Resist Shredder + Escalating Resilience (+Extended Magazine) | -7.3% | binary | -9.6% | -3.7% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Toxic Bullets | T3 wea | Bullet Resist Shredder + Escalating Resilience (+Extended Magazine) | -9.2% | Sus:-8.5% | -0.8% | -9.0% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Bullet Resist Shredder + Escalating Resilience (+Extended Magazine) | -8.5% | binary | -9.2% | -4.5% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Escalating Resilience (+Extended Magazine) | -9.0% | binary | -5.0% | -9.7% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Bullet Resist Shredder + Escalating Resilience (+Extended Magazine) | -10.3% | binary | -10.5% | -5.9% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,200g spent, 2,674g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Spellbreaker | T4 vit | Battle Vest + Bullet Resilience | -10.5% | Spi:+1.1% | +0.3% | -11.4% | OK | 800 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Warp Stone | T3 vit | Spirit Resilience | -7.6% | Gun:-0.3% | +1.4% | -13.2% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Witchmail | T4 vit | Battle Vest + Bullet Resilience | -12.5% | Spi:-1.4% | +4.4% | -18.9% | OK | 800 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Spirit Resilience | -9.9% | Gun:-3.2% | +0.8% | -17.6% | -11.2k V | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Dispel Magic | T3 vit | Spirit Resilience | -3.3% | binary | +2.2% | -8.8% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Plated Armor | T4 vit | Enchanter's Emblem + Spirit Resilience | -15.9% | Gun:-3.4% | -1.1% | -14.8% | OK | 800 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Greater Expansion | T3 spi | Spirit Resilience | -3.6% | binary | +4.7% | -15.4% | -11.2k V, +8.0k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Debuff Reducer | T2 vit | Cultist Sacrifice | -3.6% | binary | -12.2% | +4.6% | -4.8k W | 400 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Metal Skin | T3 vit | Spirit Resilience | -12.3% | Gun:-3.6% | -6.0% | -8.5% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Decay | T3 spi | Bullet Resilience | -4.8% | Sus:-3.9% | +13.7% | -19.1% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Scourge | T4 spi | Cultist Sacrifice + Bullet Resilience (+Monster Rounds) | -9.8% | Spi:-4.0% | +2.1% | -14.4% | -4.8k W, -11.2k V, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Counterspell | T3 vit | Bullet Resilience | -9.0% | Spi:-4.1% | +1.2% | -18.0% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Healbane | T2 vit | Cultist Sacrifice | -6.1% | Sus:-5.0% | -10.6% | -1.4% | -4.8k W | 400 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Focus Lens | T4 spi | Battle Vest + Bullet Resilience | -12.9% | Spi:-5.3% | +20.7% | -27.9% | -11.2k V, +11.2k S | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Superior Duration | T3 spi | Bullet Resilience | -5.4% | binary | +5.8% | -15.5% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Inhibitor | T4 vit | Enchanter's Emblem + Spirit Resilience | -13.2% | Gun:-5.4% | +3.3% | -16.6% | OK | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Majestic Leap | T3 vit | Bullet Resilience | -5.4% | binary | +1.6% | -14.3% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Unstoppable | T4 vit | Spirit Resilience + Bullet Resilience | -6.4% | binary | +5.5% | -23.7% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Toxic Bullets | T3 wea | Bullet Resilience | -7.0% | Sus:-6.5% | +10.8% | -20.9% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Slowing Hex | T2 spi | Cultist Sacrifice | -6.8% | binary | -12.0% | -2.1% | -4.8k W | 400 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Crippling Headshot | T4 wea | Escalating Resilience + Cultist Sacrifice (+Monster Rounds) | -7.7% | Sus:-7.2% | +2.3% | -2.5% | OK | 1600 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Stamina Mastery | T3 vit | Bullet Resilience | -7.2% | binary | +1.7% | -17.8% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Bullet Resilience | -8.1% | binary | +3.7% | -19.1% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Cultist Sacrifice + Bullet Resilience (+Monster Rounds) | -14.3% | Spi:-8.3% | -2.7% | -19.4% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Transcendent Cooldown | T4 spi | Escalating Resilience + Cultist Sacrifice (+Monster Rounds) | -10.4% | binary | -11.3% | -1.6% | -4.8k W, +11.2k S | 1600 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Indomitable | T4 vit | Spirit Resilience + Bullet Resilience | -10.5% | binary | +1.8% | -21.9% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Spirit Resilience + Bullet Resilience | -10.5% | binary | +2.7% | -24.6% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Escalating Resilience + Cultist Sacrifice (+Monster Rounds) | -11.8% | binary | -9.3% | -3.0% | -4.8k W, +16.0k V | 1600 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Escalating Resilience + Cultist Sacrifice (+Monster Rounds) | -14.5% | binary | -17.3% | +3.8% | -4.8k W, +11.2k S | 1600 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Escalating Resilience + Cultist Sacrifice (+Monster Rounds) | -16.9% | binary | -16.3% | -5.0% | -4.8k W, +11.2k S | 1600 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Escalating Resilience + Cultist Sacrifice (+Monster Rounds) | -18.9% | binary | -20.8% | -5.0% | -4.8k W, +11.2k S | 1600 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 36,800g spent, 2,005g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Juggernaut (+Enduring Speed) | +0.5% | Spi:+8.0% | +1.5% | +4.8% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut (+Enduring Speed) | -1.7% | Spi:+5.0% | +5.4% | -7.1% | OK | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Plated Armor | T4 vit | Colossus (+Extra Health) | -6.1% | Gun:-0.5% | -5.3% | -1.8% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Scourge | T4 spi | Juggernaut (+Enduring Speed) | -4.5% | Spi:-0.5% | +11.9% | -10.8% | -22.4k V, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Unstoppable | T4 vit | Juggernaut (+Enduring Speed) | -1.3% | binary | +3.6% | -5.0% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Focus Lens | T4 spi | Juggernaut (+Enduring Speed) | -4.7% | Spi:-1.3% | +18.2% | -17.1% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Decay | T3 spi | Greater Expansion | -3.9% | Sus:-2.8% | +8.7% | -3.3% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Crippling Headshot | T4 wea | Juggernaut (+Enduring Speed) | -3.4% | Sus:-2.8% | +18.2% | -17.1% | +11.2k W, -22.4k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Inhibitor | T4 vit | Colossus (+Extra Health) | -3.5% | Gun:-3.0% | -0.7% | -5.2% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Dispel Magic | T3 vit | Colossus (+Stalker) | -3.3% | binary | +5.4% | -13.0% | +8.0k W, -22.4k V | 400 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Debuff Reducer | T2 vit | Cultist Sacrifice | -3.4% | binary | -11.8% | +4.9% | -4.8k W | 1600 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Toxic Bullets | T3 wea | Greater Expansion | -4.2% | Sus:-3.7% | +6.2% | -4.9% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Healbane | T2 vit | Cultist Sacrifice | -5.2% | Sus:-4.0% | -9.4% | -1.2% | -4.8k W | 1600 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Indomitable | T4 vit | Juggernaut (+Enduring Speed) | -4.0% | binary | +1.0% | -6.4% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Silencer | T4 wea | Juggernaut (+Enduring Speed) | -8.1% | Spi:-4.0% | +4.1% | -15.6% | +11.2k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Superior Duration | T3 spi | Greater Expansion | -4.1% | binary | +0.9% | -0.2% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Colossus (+Stalker) | -7.0% | Gun:-4.6% | +4.3% | -16.7% | +8.0k W, -22.4k V | 400 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Juggernaut (+Stalker) | -7.8% | Spi:-5.0% | +7.2% | -19.2% | +8.0k W, -22.4k V | 800 | -4.84% (12.1%) | Skill-check parry cleanse |
| Transcendent Cooldown | T4 spi | Juggernaut (+Enduring Speed) | -5.3% | binary | +4.5% | -14.9% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Return Fire | T2 vit | Spirit Resilience | -11.3% | Gun:-5.7% | +0.7% | -18.5% | -22.4k V | 1600 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Divine Barrier | T4 vit | Colossus (+Extra Health) | -5.9% | binary | -3.9% | -8.4% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Majestic Leap | T3 vit | Colossus (+Stalker) | -6.0% | binary | +4.3% | -17.1% | +8.0k W, -22.4k V | 400 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Juggernaut (+Stalker) | -6.2% | binary | +8.4% | -18.9% | +8.0k W, -22.4k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Phantom Strike | T4 vit | Colossus (+Extra Health) | -6.9% | binary | +4.6% | -15.9% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Metal Skin | T3 vit | Colossus (+Stalker) | -11.1% | Gun:-7.0% | -1.8% | -12.3% | +8.0k W, -22.4k V | 400 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Knockdown | T3 spi | Greater Expansion | -7.1% | binary | -1.3% | -3.2% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Slowing Hex | T2 spi | Cultist Sacrifice | -8.7% | binary | -13.2% | -1.8% | -4.8k W | 1600 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Ethereal Shift | T4 spi | Colossus (+Extra Health) | -10.1% | binary | -5.8% | -10.9% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Colossus (+Extra Health) | -12.4% | binary | -3.8% | -18.6% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Colossus (+Extra Health) | -14.5% | binary | -8.9% | -18.6% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -6.0% | Gun:+5.6% | -3.2% | -1.8% | -8.0k S | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -1.9% | Spi:+0.6% | +6.5% | -12.6% | OK | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Healbane | T2 vit | Compress Cooldown | -2.1% | Sus:-1.3% | +1.6% | +0.8% | -8.0k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Spellbreaker (+Debuff Reducer) | -8.9% | Gun:-1.9% | +0.2% | -13.5% | -28.8k V | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Return Fire | T2 vit | Compress Cooldown | -3.5% | Gun:-2.4% | -2.4% | +3.7% | -8.0k S | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Metal Skin | T3 vit | Spellbreaker (+Debuff Reducer) | -11.9% | Gun:-2.7% | -4.3% | -8.3% | -28.8k V | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Inhibitor | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -7.7% | Gun:-2.8% | +1.6% | -9.6% | -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Unstoppable | T4 vit | Spellbreaker | -2.9% | binary | +2.3% | -10.8% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Transcendent Cooldown | T4 spi | Spellbreaker + upg:Compress Cooldown (+Debuff Reducer) | -4.8% | binary | +6.8% | -14.7% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Slowing Hex | T2 spi | Compress Cooldown | -4.8% | binary | -1.0% | +0.0% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Indomitable | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -5.2% | binary | +0.0% | -11.8% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Dispel Magic | T3 vit | Battle Vest + Compress Cooldown | -6.0% | binary | -3.5% | -0.1% | -8.0k S | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Battle Vest + Compress Cooldown | -6.0% | binary | +1.5% | -4.9% | -28.8k V | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Counterspell | T3 vit | Battle Vest + Compress Cooldown | -8.6% | Spi:-6.3% | -3.1% | -6.8% | -8.0k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Crippling Headshot | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -6.6% | Sus:-6.3% | +27.1% | -22.4% | +4.8k W, -28.8k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -6.9% | binary | +0.3% | -15.7% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Decay | T3 spi | Spellbreaker (+Debuff Reducer) | -7.7% | Sus:-7.0% | +13.9% | -17.7% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Spellbreaker (+Debuff Reducer) | -7.5% | Sus:-7.1% | +12.6% | -18.9% | -28.8k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Stamina Mastery | T3 vit | Battle Vest + Compress Cooldown | -7.7% | binary | -4.2% | -6.4% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Battle Vest + Compress Cooldown | -7.7% | binary | -4.3% | -3.3% | -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Scourge | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -7.5% | Spi:-8.5% | +14.7% | -16.5% | -28.8k V, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Knockdown | T3 spi | Spellbreaker (+Debuff Reducer) | -9.0% | binary | +2.5% | -17.6% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -9.4% | Spi:-10.3% | +10.4% | -20.7% | +4.8k W, -28.8k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Debuff Reducer | T2 vit | Spellbreaker | -10.5% | binary | +0.0% | -18.9% | -28.8k V | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Phantom Strike | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -10.6% | binary | +10.2% | -21.8% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -11.7% | binary | -0.8% | -11.3% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Focus Lens | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -10.4% | Spi:-12.3% | +17.5% | -23.1% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Refresher | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -15.0% | binary | +1.0% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -16.3% | binary | -4.4% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |