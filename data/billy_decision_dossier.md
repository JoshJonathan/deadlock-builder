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
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9559, J_42m=0.9585 (+16.7% J_32m / +17.4% J_42m vs Phantom_Cluster0_Bashdown; +14.4% J_32m / +15.3% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8193, J_42m=0.8161 | trips=17 (5, 4, 4, 4) | farm_loss=1500g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8354, J_42m=0.8316 | trips=16 (4, 4, 4, 4) | farm_loss=1528g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9430 (raw=0.9559, pres=-0.0129) | trips=18 (5, 6, 2, 5) | farm_loss=1586g | sell_loss=800g (sells=2, rebuys=0) | cult_div=0g | 4.8k=(7730.0, 14437.0, 20473.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3918g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4785g, sl= 5, +1600g): Battle Vest`
  - `V06 @  8m ( 5746g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @ 10m ( 7730g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 11m ( 8835g, sl= 7, +1600g): Stalker`
  - `V09 @ 12m ( 9939g, sl= 8, + 800g): Spirit Strike`
  - `V10 @ 14m (12154g, sl= 8, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V11 @ 16m (14437g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V12 @ 21m (20473g, sl= 8, +6000g): Scourge (SELL:Monster Rounds)`
  - `V13 @ 24m (24334g, sl= 9, +3200g): Bullet Resilience`
  - `V14 @ 26m (26878g, sl=10, +3200g): Spirit Resilience`
  - `V15 @ 29m (30823g, sl=11, +3200g): Hunter's Aura`
  - `V16 @ 32m (34709g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 37m (41310g, sl=12, +6400g): Spellbreaker`
  - `V18 @ 40m (45143g, sl=12, +2800g): Greater Expansion (SELL:Extra Health)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.435 (Spi=0.45/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=96 (TeamShred=0) | 5s=584 | FEHP=2052 [S:2000/B:2052/G:2115] | SEHP=1947 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Extended Magazine (T1), Monster Rounds (T1), Battle Vest (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Battle Vest (@7m/4.8k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.288 (Spi=1.29/Gun=1.29) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=5600/5600/3200 | DPS=247 (TeamShred=5) | 5s=1412 | FEHP=5191 [S:5234/B:5194/G:5136] | SEHP=4781 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Monster Rounds (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Escalating Resilience (T3)
    Stage 2 Visits: Enduring Speed (@8m/5.7k, +800g, upg:Sprint Boots) -> Enchanter's Emblem (@10m/7.7k, +1600g) -> Stalker (@11m/8.8k, +1600g) -> Spirit Strike (@12m/9.9k, +800g) -> Spirit Snatch (@14m/12.2k, +2400g, upg:Spirit Strike) -> Escalating Resilience (@16m/14.4k, +2400g, upg:Extended Magazine)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.895 (Spi=1.87/Gun=1.95) | Cost=23,200 (+400 loss) | Sl=9 (Act=1) | W/V/S=4800/8800/9600 | DPS=359 (TeamShred=8) | 5s=1956 | FEHP=9090 [S:8933/B:9096/G:9268] | SEHP=8040 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Scourge (T4)
    Stage 2 Visits: Scourge (@21m/20.5k, +6000g, sell:Monster Rounds) -> Bullet Resilience (@24m/24.3k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=1.995 (Spi=1.99/Gun=2.01) | Cost=24,000 (+400 loss) | Sl=10 (Act=1) | W/V/S=8000/11200/4800 | DPS=337 (TeamShred=15) | 5s=1809 | FEHP=10037 [S:10081/B:10041/G:9975] | SEHP=9354 | UltR=12.0m | ShredB=15%
    Items: Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.764 (Spi=2.69/Gun=2.92) | Cost=34,400 (+400 loss) | Sl=11 (Act=1) | W/V/S=8000/16800/9600 | DPS=428 (TeamShred=21) | 5s=2244 | FEHP=15828 [S:15013/B:15820/G:16818] | SEHP=14756 | UltR=12.0m | ShredB=15%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Spirit Resilience (@26m/26.9k, +3200g) -> Hunter's Aura (@29m/30.8k, +3200g) -> Juggernaut (@32m/34.7k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=2.969 (Spi=2.88/Gun=3.15) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=8000/17600/11200 | DPS=466 (TeamShred=23) | 5s=2437 | FEHP=16363 [S:15391/B:16348/G:17558] | SEHP=14687 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.665 (Spi=3.63/Gun=3.74) | Cost=43,200 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/12800 | DPS=463 (TeamShred=26) | 5s=2416 | FEHP=22101 [S:22173/B:22108/G:21999] | SEHP=20366 | UltR=22.1m | ShredB=15%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@37m/41.3k, +6400g) -> Greater Expansion (@40m/45.1k, +2800g, sell:Extra Health)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9046 (raw=0.9181, pres=-0.0136) | trips=17 (5, 2, 5, 5) | farm_loss=1705g | sell_loss=0g (sells=0, rebuys=0) | cult_div=80g | 4.8k=(7386.0, 17465.0, 36643.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Sprint Boots`
  - `V04 @  6m ( 3809g, sl= 3, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V05 @  7m ( 4648g, sl= 4, + 800g): Monster Rounds`
  - `V06 @ 10m ( 7386g, sl= 5, +3200g): Bullet Resilience`
  - `V07 @ 14m (11752g, sl= 7, +4000g): Spirit Snatch + Mystic Expansion`
  - `V08 @ 17m (15164g, sl= 8, +3200g): Spirit Resilience`
  - `V09 @ 19m (17465g, sl= 8, +2400g): Greater Expansion (UPG:Mystic Expansion)`
  - `V10 @ 20m (18587g, sl= 9, +1600g): Debuff Reducer`
  - `V11 @ 24m (23724g, sl= 9, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V12 @ 25m (24895g, sl=10, +1600g): Enchanter's Emblem`
  - `V13 @ 27m (27455g, sl=10, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V14 @ 31m (32665g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V15 @ 34m (36643g, sl=11, +4000g): Compress Cooldown + Cultist Sacrifice (UPG:Monster Rounds)`
  - `V16 @ 38m (41800g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V17 @ 41m (45791g, sl=12, +3200g): Hunter's Aura`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.503 (Spi=0.52/Gun=0.49) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=100 (TeamShred=0) | 5s=590 | FEHP=1890 [S:1888/B:1890/G:1892] | SEHP=1748 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Sprint Boots (@4m/2.4k, +800g) -> Enduring Speed (@6m/3.8k, +800g, upg:Sprint Boots) -> Monster Rounds (@7m/4.6k, +800g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.602 (Spi=1.63/Gun=1.58) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=1600/8800/4000 | DPS=195 (TeamShred=6) | 5s=1143 | FEHP=6681 [S:6778/B:6681/G:6565] | SEHP=5270 | UltR=14.4m | ShredB=0%
    Items: Mystic Expansion (T1), Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
    Stage 2 Visits: Bullet Resilience (@10m/7.4k, +3200g) -> Spirit Snatch + Mystic Expansion (@14m/11.8k, +4000g) -> Spirit Resilience (@17m/15.2k, +3200g)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.803 (Spi=2.81/Gun=2.82) | Cost=24,800 | Sl=10 (Act=0) | W/V/S=1600/16800/6400 | DPS=261 (TeamShred=8) | 5s=1433 | FEHP=10926 [S:10890/B:10930/G:10960] | SEHP=8907 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
    Stage 2 Visits: Greater Expansion (@19m/17.5k, +2400g, upg:Mystic Expansion) -> Debuff Reducer (@20m/18.6k, +1600g) -> Juggernaut (@24m/23.7k, +4800g, upg:Enduring Speed) -> Enchanter's Emblem (@25m/24.9k, +1600g)
- **`late_25.6k` Stage-1 Alt:** Score=2.712 (Spi=2.73/Gun=2.70) | Cost=24,800 (+250 CultistDiv) | Sl=10 (Act=2) | W/V/S=6400/10400/8000 | DPS=338 (TeamShred=8) | 5s=1798 | FEHP=9045 [S:9170/B:9045/G:8894] | SEHP=7767 | UltR=23.2m | ShredB=0%
    Items: Extra Health (T1), Cold Front (T2), Debuff Reducer (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.633 (Spi=4.59/Gun=4.75) | Cost=36,800 (+29 CultistDiv) | Sl=11 (Act=2) | W/V/S=6400/22400/8000 | DPS=375 (TeamShred=12) | 5s=1891 | FEHP=16756 [S:16357/B:16761/G:17224] | SEHP=13900 | UltR=23.2m | ShredB=0%
    Items: Compress Cooldown (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Escalating Resilience (@27m/27.5k, +2400g, upg:Extended Magazine) -> Colossus (@31m/32.7k, +5600g, upg:Extra Health) -> Compress Cooldown + Cultist Sacrifice (@34m/36.6k, +4000g, upg:Monster Rounds)
- **`end_38.4k` Stage-1 Alt:** Score=4.708 (Spi=4.63/Gun=4.89) | Cost=38,400 (+400 CultistDiv) | Sl=12 (Act=3) | W/V/S=6400/24000/8000 | DPS=393 (TeamShred=12) | 5s=2011 | FEHP=18338 [S:17644/B:18337/G:19170] | SEHP=15245 | UltR=23.2m | ShredB=0%
    Items: Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=5.870 (Spi=5.88/Gun=5.92) | Cost=44,800 (+80 CultistDiv) | Sl=12 (Act=2) | W/V/S=9600/27200/8000 | DPS=422 (TeamShred=35) | 5s=2135 | FEHP=22692 [S:22913/B:22694/G:22426] | SEHP=19112 | UltR=23.2m | ShredB=6%
    Items: Compress Cooldown (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spellbreaker (@38m/41.8k, +4800g, upg:Debuff Reducer) -> Hunter's Aura (@41m/45.8k, +3200g)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9340 (raw=0.9490, pres=-0.0149) | trips=20 (5, 5, 5, 5) | farm_loss=1922g | sell_loss=2400g (sells=4, rebuys=0) | cult_div=0g | 4.8k=(6709.0, 15608.0, 16710.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Monster Rounds`
  - `V03 @  4m ( 2411g, sl= 3, + 800g): Extra Health`
  - `V04 @  6m ( 3890g, sl= 4, + 800g): Close Quarters`
  - `V05 @  7m ( 4743g, sl= 5, + 800g): Melee Lifesteal`
  - `V06 @  8m ( 5701g, sl= 6, +1600g): Stalker`
  - `V07 @  9m ( 6709g, sl= 7, + 800g): Rapid Rounds`
  - `V08 @ 11m ( 8903g, sl= 7, +2400g): Lifestrike (UPG:Melee Lifesteal)`
  - `V09 @ 14m (12237g, sl= 8, +3200g): Spirit Snatch`
  - `V10 @ 16m (14513g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V11 @ 17m (15608g, sl= 8, +1200g): Bullet Resist Shredder (SELL:Monster Rounds)`
  - `V12 @ 18m (16710g, sl= 8, +1200g): Enchanter's Emblem (SELL:Extra Health)`
  - `V13 @ 21m (20313g, sl= 9, +3200g): Hunter's Aura`
  - `V14 @ 22m (21520g, sl= 9, + 800g): Swift Striker (UPG:Rapid Rounds)`
  - `V15 @ 24m (24045g, sl= 9, +2400g): Point Blank (UPG:Close Quarters)`
  - `V16 @ 29m (30577g, sl=10, +6400g): Scourge`
  - `V17 @ 34m (37166g, sl=11, +6400g): Juggernaut`
  - `V18 @ 36m (39692g, sl=12, +3200g): Spirit Resilience`
  - `V19 @ 38m (42119g, sl=12, +2400g): Bullet Resilience (SELL:Bullet Resist Shredder)`
  - `V20 @ 42m (47607g, sl=12, +5600g): Spellbreaker (SELL:Enchanter's Emblem)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.431 (Spi=0.44/Gun=0.42) | Cost=4,000 | Sl=5 (Act=0) | W/V/S=2400/1600/0 | DPS=103 (TeamShred=0) | 5s=608 | FEHP=1835 [S:1837/B:1835/G:1833] | SEHP=1833 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Monster Rounds (T1)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Monster Rounds (@3m/1.8k, +800g) -> Extra Health (@4m/2.4k, +800g) -> Close Quarters (@6m/3.9k, +800g) -> Melee Lifesteal (@7m/4.7k, +800g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.107 (Spi=1.11/Gun=1.10) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=7200/4000/3200 | DPS=260 (TeamShred=3) | 5s=1455 | FEHP=4049 [S:4095/B:4052/G:3990] | SEHP=4242 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Close Quarters (T1), Monster Rounds (T1), Rapid Rounds (T1), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Escalating Resilience (T3)
    Stage 2 Visits: Stalker (@8m/5.7k, +1600g) -> Rapid Rounds (@9m/6.7k, +800g) -> Lifestrike (@11m/8.9k, +2400g, upg:Melee Lifesteal) -> Spirit Snatch (@14m/12.2k, +3200g) -> Escalating Resilience (@16m/14.5k, +2400g, upg:Extended Magazine)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.694 (Spi=1.68/Gun=1.71) | Cost=22,400 (+800 loss) | Sl=9 (Act=0) | W/V/S=12800/4800/4800 | DPS=410 (TeamShred=10) | 5s=2174 | FEHP=6633 [S:6531/B:6639/G:6744] | SEHP=6798 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Bullet Resist Shredder (@17m/15.6k, +1200g, sell:Monster Rounds) -> Enchanter's Emblem (@18m/16.7k, +1200g, sell:Extra Health) -> Hunter's Aura (@21m/20.3k, +3200g) -> Swift Striker (@22m/21.5k, +800g, upg:Rapid Rounds) -> Point Blank (@24m/24.0k, +2400g, upg:Close Quarters)
- **`late_25.6k` Stage-1 Alt:** Score=1.801 (Spi=1.80/Gun=1.80) | Cost=24,800 (+400 loss) | Sl=10 (Act=1) | W/V/S=8000/5600/11200 | DPS=431 (TeamShred=10) | 5s=2339 | FEHP=7560 [S:7664/B:7563/G:7430] | SEHP=6816 | UltR=12.0m | ShredB=24%
    Items: Melee Lifesteal (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.420 (Spi=2.38/Gun=2.51) | Cost=35,200 (+800 loss) | Sl=11 (Act=1) | W/V/S=12800/11200/11200 | DPS=516 (TeamShred=14) | 5s=2687 | FEHP=11215 [S:10748/B:11218/G:11769] | SEHP=11341 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Scourge (@29m/30.6k, +6400g) -> Juggernaut (@34m/37.2k, +6400g)
- **`end_38.4k` Stage-1 Alt:** Score=2.547 (Spi=2.56/Gun=2.54) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/14400/11200 | DPS=510 (TeamShred=12) | 5s=2651 | FEHP=13015 [S:13386/B:13010/G:12577] | SEHP=13772 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.012 (Spi=2.98/Gun=3.08) | Cost=44,800 (+2,400 loss) | Sl=12 (Act=1) | W/V/S=12800/22400/9600 | DPS=497 (TeamShred=15) | 5s=2585 | FEHP=20076 [S:19754/B:20092/G:20435] | SEHP=19741 | UltR=17.0m | ShredB=18%
    Items: Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Stage 2 Visits: Spirit Resilience (@36m/39.7k, +3200g) -> Bullet Resilience (@38m/42.1k, +2400g, sell:Bullet Resist Shredder) -> Spellbreaker (@42m/47.6k, +5600g, sell:Enchanter's Emblem)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9388 (vs Blind in spirit_skew: +6.4% J_32m / +6.7% J_42m) | trips=18 (5, 5, 3, 5) | farm_loss=1625g | sell_loss=800g (sells=2, rebuys=0) | 4.8k=(9740.0, 16610.0, 24124.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3865g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4668g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5609g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @  9m ( 6567g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9740g, sl= 7, +3200g): Spirit Resilience`
  - `V09 @ 14m (11989g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14291g, sl= 7, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V11 @ 18m (16610g, sl= 8, +1600g): Stalker`
  - `V12 @ 19m (17722g, sl= 9, +1600g): Debuff Reducer`
  - `V13 @ 24m (24124g, sl= 9, +6000g): Scourge (SELL:Monster Rounds)`
  - `V14 @ 26m (26686g, sl=10, +3200g): Bullet Resilience`
  - `V15 @ 29m (30634g, sl=11, +3200g): Greater Expansion`
  - `V16 @ 33m (35887g, sl=11, +6000g): Witchmail (SELL:Extra Health)`
  - `V17 @ 37m (41117g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V18 @ 40m (44935g, sl=12, +3200g): Hunter's Aura`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -1.4% end vs Blind in `spirit_skew`):** Score=0.429 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=0) | 5s=575 | FEHP=1853 [S:1851/B:1853/G:1855] | SEHP=1762 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +4.6% end vs Blind in `spirit_skew`):** Score=1.352 (Spi=1.35/Gun=1.35) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=4000/7200/3200 | DPS=199 (TeamShred=6) | 5s=1171 | FEHP=6569 [S:6569/B:6569/G:6569] | SEHP=5969 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Monster Rounds (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.6k, +1600g) -> Spirit Strike (@9m/6.6k, +800g) -> Spirit Resilience (@12m/9.7k, +3200g) -> Spirit Snatch (@14m/12.0k, +2400g, upg:Spirit Strike) -> Escalating Resilience (@16m/14.3k, +2400g, upg:Extended Magazine)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +8.4% end vs Blind in `spirit_skew`):** Score=2.007 (Spi=2.01/Gun=2.01) | Cost=23,200 (+400 loss) | Sl=9 (Act=1) | W/V/S=4800/8800/9600 | DPS=357 (TeamShred=10) | 5s=1935 | FEHP=9916 [S:9916/B:9916/G:9916] | SEHP=8750 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4)
    Stage 2 Visits: Stalker (@18m/16.6k, +1600g) -> Debuff Reducer (@19m/17.7k, +1600g) -> Scourge (@24m/24.1k, +6000g, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +10.1% end vs Blind in `spirit_skew`):** Score=2.910 (Spi=2.91/Gun=2.91) | Cost=35,200 (+800 loss) | Sl=11 (Act=1) | W/V/S=4800/17600/12800 | DPS=419 (TeamShred=14) | 5s=2230 | FEHP=15134 [S:15134/B:15134/G:15134] | SEHP=13951 | UltR=15.6m | ShredB=6%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Witchmail (T4)
    Stage 2 Visits: Bullet Resilience (@26m/26.7k, +3200g) -> Greater Expansion (@29m/30.6k, +3200g) -> Witchmail (@33m/35.9k, +6000g, sell:Extra Health)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +2.8% end vs Blind in `spirit_skew`):** Score=3.723 (Spi=3.72/Gun=3.72) | Cost=43,200 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/12800 | DPS=471 (TeamShred=22) | 5s=2489 | FEHP=21525 [S:21525/B:21525/G:21525] | SEHP=19273 | UltR=22.1m | ShredB=15%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Spellbreaker (T4), Witchmail (T4)
    Stage 2 Visits: Spellbreaker (@37m/41.1k, +4800g, upg:Debuff Reducer) -> Hunter's Aura (@40m/44.9k, +3200g)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9190 (vs Blind in gun_skew: +7.6% J_32m / +7.2% J_42m) | trips=18 (5, 5, 3, 5) | farm_loss=1592g | sell_loss=2000g (sells=4, rebuys=0) | 4.8k=(6547.0, 10872.0, 18886.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3865g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4688g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5592g, sl= 5, +1600g): Battle Vest`
  - `V07 @  9m ( 6547g, sl= 6, + 800g): Grit`
  - `V08 @ 11m ( 8716g, sl= 7, +1600g): Stalker`
  - `V09 @ 13m (10872g, sl= 7, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V10 @ 15m (13137g, sl= 7, +2800g): Bullet Resilience (SELL:Monster Rounds)`
  - `V11 @ 17m (15417g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V12 @ 20m (18886g, sl= 9, +4000g): Weapon Shielding + Spirit Snatch (UPG:Grit)`
  - `V13 @ 23m (22687g, sl=10, +3200g): Hunter's Aura`
  - `V14 @ 27m (27874g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V15 @ 32m (34311g, sl=11, +6400g): Scourge`
  - `V16 @ 34m (36916g, sl=12, +3600g): Close Quarters + Greater Expansion (SELL:Extra Health)`
  - `V17 @ 36m (39457g, sl=12, +2800g): Spirit Resilience (SELL:Close Quarters)`
  - `V18 @ 41m (45939g, sl=12, +5600g): Plated Armor (SELL:Battle Vest)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -1.4% end vs Blind in `gun_skew`):** Score=0.429 (Spi=0.45/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=1600/2400/0 | DPS=98 (TeamShred=0) | 5s=575 | FEHP=1853 [S:1851/B:1853/G:1855] | SEHP=1762 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.7k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], -0.4% end vs Blind in `gun_skew`):** Score=1.279 (Spi=1.28/Gun=1.28) | Cost=12,800 (+400 loss) | Sl=7 (Act=1) | W/V/S=4800/8000/0 | DPS=191 (TeamShred=2) | 5s=1049 | FEHP=6344 [S:6344/B:6344/G:6344] | SEHP=5859 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Grit (T1), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Battle Vest (@8m/5.6k, +1600g) -> Grit (@9m/6.5k, +800g) -> Stalker (@11m/8.7k, +1600g) -> Escalating Resilience (@13m/10.9k, +2400g, upg:Extended Magazine) -> Bullet Resilience (@15m/13.1k, +2800g, sell:Monster Rounds)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], -0.9% end vs Blind in `gun_skew`):** Score=1.958 (Spi=1.96/Gun=1.96) | Cost=21,600 (+400 loss) | Sl=10 (Act=0) | W/V/S=8000/8800/4800 | DPS=336 (TeamShred=21) | 5s=1814 | FEHP=9953 [S:9953/B:9953/G:9953] | SEHP=9240 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Weapon Shielding (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Bullet Resist Shredder (@17m/15.4k, +1600g) -> Weapon Shielding + Spirit Snatch (@20m/18.9k, +4000g, upg:Grit) -> Hunter's Aura (@23m/22.7k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +4.6% end vs Blind in `gun_skew`):** Score=3.146 (Spi=3.15/Gun=3.15) | Cost=36,000 (+800 loss) | Sl=12 (Act=1) | W/V/S=8800/12800/14400 | DPS=485 (TeamShred=29) | 5s=2511 | FEHP=15890 [S:15890/B:15890/G:15890] | SEHP=14447 | UltR=22.1m | ShredB=20%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Weapon Shielding (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@27m/27.9k, +4800g, upg:Enduring Speed) -> Scourge (@32m/34.3k, +6400g) -> Close Quarters + Greater Expansion (@34m/36.9k, +3600g, sell:Extra Health)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +0.7% end vs Blind in `gun_skew`):** Score=3.796 (Spi=3.80/Gun=3.80) | Cost=43,200 (+2,000 loss) | Sl=12 (Act=1) | W/V/S=8000/20800/14400 | DPS=476 (TeamShred=35) | 5s=2459 | FEHP=22893 [S:22893/B:22893/G:22893] | SEHP=21663 | UltR=22.1m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Weapon Shielding (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Plated Armor (T4)
    Stage 2 Visits: Spirit Resilience (@36m/39.5k, +2800g, sell:Close Quarters) -> Plated Armor (@41m/45.9k, +5600g, sell:Battle Vest)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -4.7% | Gun:+0.4% | -0.2% | -5.5% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -2.4% | binary | +0.9% | -4.5% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Stalker | -4.8% | Sus:-3.2% | -16.1% | +2.0% | -4.8k W | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Spirit Snatch | -9.5% | Gun:-4.4% | -18.7% | -0.3% | +8.0k V | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Slowing Hex | T2 spi | Stalker | -5.1% | binary | -12.9% | -0.9% | -4.8k W, +4.8k S | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Spirit Snatch | -5.6% | binary | -17.8% | +2.4% | +8.0k V | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Metal Skin | T3 vit | Spirit Snatch | -13.4% | Gun:-5.9% | -25.5% | +7.3% | +8.0k V | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Spirit Snatch | -7.3% | binary | -18.7% | -1.9% | +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Spirit Snatch | -9.9% | Sus:-8.3% | -8.8% | -9.8% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Greater Expansion | T3 spi | Spirit Snatch | -8.4% | binary | -14.9% | -7.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Spirit Snatch | -10.2% | binary | -18.6% | -6.9% | +8.0k V | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Counterspell | T3 vit | Battle Vest + Escalating Resilience (+Extended Magazine) | -16.3% | Spi:-10.8% | -13.0% | -13.2% | -4.8k W | 800 | -4.84% (12.1%) | Skill-check parry cleanse |
| Toxic Bullets | T3 wea | Spirit Snatch | -11.8% | Sus:-11.1% | -9.2% | -12.5% | +8.0k W | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Spirit Snatch | -11.1% | binary | -14.4% | -8.9% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Spirit Snatch | -12.1% | binary | -15.5% | -9.7% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,600g spent, 2,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Escalating Resilience + Bullet Resilience | -12.2% | Spi:-1.3% | -10.4% | -6.1% | -4.8k W, +11.2k V | 1600 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Escalating Resilience + Bullet Resilience | -13.0% | Spi:-2.0% | -4.4% | -14.0% | -4.8k W, +11.2k V | 1600 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Counterspell | T3 vit | Bullet Resilience | -7.8% | Spi:-3.6% | +1.2% | -17.2% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Debuff Reducer | T2 vit | Bullet Resilience (+Monster Rounds) | -4.5% | binary | +1.7% | -15.3% | -8.0k V | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Dispel Magic | T3 vit | Bullet Resilience | -4.6% | binary | +1.4% | -10.4% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Warp Stone | T3 vit | Scourge (+Bullet Resist Shredder) | -10.3% | Gun:-5.4% | -16.0% | -8.0% | +11.2k V, -8.0k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Greater Expansion | T3 spi | Bullet Resilience | -5.5% | binary | +2.6% | -18.7% | -8.0k V, +11.2k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Bullet Resilience (+Monster Rounds) | -6.6% | Sus:-5.9% | +3.3% | -19.4% | -8.0k V | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Majestic Leap | T3 vit | Bullet Resilience | -6.1% | binary | +0.5% | -13.4% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Scourge (+Debuff Reducer) | -7.2% | Sus:-6.3% | -10.1% | -10.1% | -8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Bullet Resilience | -6.8% | Sus:-6.5% | +11.1% | -21.9% | +8.0k W, -8.0k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Bullet Resilience | -6.5% | binary | +3.4% | -16.9% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Bullet Resilience | -6.6% | binary | +0.6% | -17.0% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Plated Armor | T4 vit | Scourge | -13.5% | Gun:-6.8% | -25.6% | -1.0% | +11.2k V, -8.0k S | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Scourge | -7.5% | binary | -21.8% | -5.1% | +11.2k V, -8.0k S | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Metal Skin | T3 vit | Scourge (+Bullet Resist Shredder) | -15.3% | Gun:-9.0% | -21.6% | -3.5% | +11.2k V, -8.0k S | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Inhibitor | T4 vit | Scourge | -11.1% | Gun:-9.0% | -21.9% | -4.3% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Slowing Hex | T2 spi | Escalating Resilience | -9.1% | binary | -9.8% | -6.2% | -4.8k W, +11.2k S | 1600 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Focus Lens | T4 spi | Scourge | -8.6% | Spi:-9.7% | -5.3% | -14.0% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Return Fire | T2 vit | Spirit Snatch | -13.0% | Gun:-9.8% | -16.6% | -7.6% | -8.0k S | 1600 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Transcendent Cooldown | T4 spi | Scourge | -10.1% | binary | -14.4% | -14.0% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Knockdown | T3 spi | Bullet Resilience | -10.2% | binary | +1.8% | -20.3% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Scourge | -10.8% | Sus:-10.4% | -9.0% | -15.1% | +11.2k W, -8.0k S | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Escalating Resilience + Bullet Resilience | -18.6% | Spi:-10.8% | -0.5% | -25.0% | +8.0k W, -8.0k V | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Scourge | -11.9% | binary | -24.4% | -4.3% | +11.2k V, -8.0k S | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Scourge | -12.1% | binary | -23.9% | -7.1% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Ethereal Shift | T4 spi | Scourge | -13.8% | binary | -20.3% | -8.4% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Phantom Strike | T4 vit | Scourge | -13.8% | binary | -16.3% | -15.5% | +11.2k V, -8.0k S | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Refresher | T4 spi | Scourge | -16.9% | binary | -19.0% | -17.0% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -18.9% | binary | -23.4% | -17.0% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 34,800g spent, 3,600g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Juggernaut (+Enduring Speed) | +1.8% | Spi:+8.5% | +1.1% | +6.3% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut (+Enduring Speed) | -0.6% | Spi:+5.6% | +4.8% | -5.7% | OK | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Greater Expansion | T3 spi | Hunter's Aura | +0.3% | binary | -7.1% | -3.3% | -8.0k W, +11.2k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Unstoppable | T4 vit | Juggernaut (+Enduring Speed) | -0.1% | binary | +2.8% | -3.6% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Focus Lens | T4 spi | Juggernaut (+Enduring Speed) | -3.3% | Spi:-0.1% | +19.1% | -14.7% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Plated Armor | T4 vit | Spirit Resilience | -9.7% | Gun:-0.5% | +0.0% | -6.4% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Inhibitor | T4 vit | Spirit Resilience | -6.4% | Gun:-1.7% | +4.0% | -7.3% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Toxic Bullets | T3 wea | Hunter's Aura | -2.7% | Sus:-2.2% | +1.1% | -7.5% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Debuff Reducer | T2 vit | Escalating Resilience | -2.4% | binary | -6.0% | +1.1% | -8.0k W | 1600 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Decay | T3 spi | Hunter's Aura | -3.5% | Sus:-2.4% | +0.7% | -5.6% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Crippling Headshot | T4 wea | Hunter's Aura | -3.0% | Sus:-2.5% | +8.5% | -5.1% | +11.2k W | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Dispel Magic | T3 vit | Hunter's Aura | -3.1% | binary | -8.6% | +2.3% | -8.0k W | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Transcendent Cooldown | T4 spi | Juggernaut (+Enduring Speed) | -3.4% | binary | +5.5% | -12.5% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Healbane | T2 vit | Escalating Resilience | -4.4% | Sus:-3.4% | -3.8% | -4.7% | -8.0k W | 1600 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Spirit Resilience | -9.6% | Gun:-3.6% | +0.2% | -13.9% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Superior Duration | T3 spi | Hunter's Aura | -3.6% | binary | -6.1% | -2.6% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Indomitable | T4 vit | Juggernaut (+Enduring Speed) | -3.7% | binary | +0.7% | -5.3% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Silencer | T4 wea | Juggernaut (+Enduring Speed) | -8.1% | Spi:-4.4% | +2.0% | -14.1% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Divine Barrier | T4 vit | Juggernaut (+Enduring Speed) | -4.8% | binary | +1.0% | -8.1% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Counterspell | T3 vit | Juggernaut (+Debuff Reducer) | -7.8% | Spi:-4.9% | -0.5% | -12.8% | -16.0k V | 800 | -4.84% (12.1%) | Skill-check parry cleanse |
| Return Fire | T2 vit | Spirit Resilience | -11.2% | Gun:-5.6% | +0.6% | -17.7% | -16.0k V | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Stamina Mastery | T3 vit | Hunter's Aura | -5.7% | binary | -9.3% | -6.1% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Hunter's Aura | -5.8% | binary | -9.3% | -2.6% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Hunter's Aura | -6.5% | binary | -7.9% | -5.7% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Phantom Strike | T4 vit | Juggernaut (+Enduring Speed) | -6.8% | binary | +8.4% | -15.5% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Slowing Hex | T2 spi | Escalating Resilience | -6.9% | binary | -5.7% | -5.2% | -8.0k W, +11.2k S | 1600 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Spirit Resilience | -14.5% | Gun:-7.1% | -4.4% | -10.5% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Ethereal Shift | T4 spi | Juggernaut (+Enduring Speed) | -8.8% | binary | +0.4% | -9.7% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut (+Enduring Speed) | -11.2% | binary | +2.4% | -17.2% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut (+Enduring Speed) | -13.3% | binary | -3.0% | -17.2% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls; 36,800g spent, 1,629g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Witchmail | T4 vit | Escalating Resilience + Cultist Sacrifice (+Extended Magazine) | -1.5% | Spi:+5.3% | -10.0% | +6.6% | -4.8k W, +28.8k V | 400 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Scourge | T4 spi | Escalating Resilience + Cultist Sacrifice (+Extended Magazine) | -1.6% | Spi:+2.3% | +9.7% | +6.2% | -4.8k W, +11.2k S | 400 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Escalating Resilience + Cultist Sacrifice + upg:Debuff Reducer (+Extended Magazine) | -4.7% | Spi:+1.8% | -16.7% | +9.4% | -4.8k W | 400 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Colossus (+Extra Health) | -5.8% | Gun:+1.0% | -5.0% | -0.9% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Healbane | T2 vit | Compress Cooldown | -2.2% | Sus:-1.5% | +1.3% | +0.8% | -8.0k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Compress Cooldown | -4.0% | Gun:-2.6% | -1.9% | +3.3% | -8.0k S | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Warp Stone | T3 vit | Colossus (+Battle Vest) | -9.9% | Gun:-4.6% | -3.5% | -12.1% | -22.4k V | 400 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Indomitable | T4 vit | Escalating Resilience + Cultist Sacrifice (+Extended Magazine) | -4.7% | binary | -15.5% | +7.5% | -4.8k W, +28.8k V | 400 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Slowing Hex | T2 spi | Compress Cooldown | -4.8% | binary | -0.8% | +0.0% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Unstoppable | T4 vit | Compress Cooldown + Cultist Sacrifice + upg:Debuff Reducer | -4.9% | binary | -13.1% | +4.9% | -4.8k W, -8.0k S | 400 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Toxic Bullets | T3 wea | Compress Cooldown + Cultist Sacrifice (+Monster Rounds) | -6.0% | Sus:-5.7% | +1.3% | -2.0% | -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Crippling Headshot | T4 wea | Escalating Resilience + Cultist Sacrifice | -6.2% | Sus:-5.8% | +5.5% | -5.4% | OK | 800 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Escalating Resilience + Cultist Sacrifice | -9.0% | Spi:-6.1% | -8.5% | -3.4% | OK | 800 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Dispel Magic | T3 vit | Compress Cooldown + Cultist Sacrifice (+Monster Rounds) | -6.1% | binary | -14.2% | +7.3% | -4.8k W, -8.0k S | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Divine Barrier | T4 vit | Colossus (+Extra Health) | -6.3% | binary | -3.7% | -9.1% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Superior Duration | T3 spi | Compress Cooldown + Cultist Sacrifice (+Monster Rounds) | -6.4% | binary | -10.0% | +3.2% | -4.8k W | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Colossus (+Battle Vest) | -13.7% | Gun:-6.6% | -9.0% | -7.4% | -22.4k V | 400 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Transcendent Cooldown | T4 spi | Escalating Resilience + Cultist Sacrifice + upg:Compress Cooldown (+Extended Magazine) | -6.7% | binary | -10.9% | -2.8% | -4.8k W, +11.2k S | 400 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Inhibitor | T4 vit | Colossus (+Extra Health) | -7.6% | Gun:-7.1% | -1.0% | -8.9% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Decay | T3 spi | Compress Cooldown + Cultist Sacrifice (+Monster Rounds) | -7.8% | Sus:-7.1% | -3.5% | -0.5% | -4.8k W | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Focus Lens | T4 spi | Escalating Resilience + Cultist Sacrifice (+Extended Magazine) | -10.1% | Spi:-8.1% | -0.7% | -6.2% | -4.8k W, +11.2k S | 400 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Majestic Leap | T3 vit | Compress Cooldown + Cultist Sacrifice (+Monster Rounds) | -8.7% | binary | -14.9% | +2.8% | -4.8k W, -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Compress Cooldown + Cultist Sacrifice (+Monster Rounds) | -8.8% | binary | -14.9% | -0.6% | -4.8k W, -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Compress Cooldown + Cultist Sacrifice (+Monster Rounds) | -9.1% | binary | -13.1% | -0.4% | -4.8k W | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Escalating Resilience + Compress Cooldown (+Extended Magazine) | -10.9% | Spi:-9.1% | -11.6% | -5.0% | -4.8k W, -8.0k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Phantom Strike | T4 vit | Colossus (+Extra Health) | -9.8% | binary | +4.8% | -15.9% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Colossus (+Extra Health) | -10.9% | binary | -5.1% | -11.0% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Colossus (+Extra Health) | -14.8% | binary | -3.2% | -18.7% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Colossus (+Extra Health) | -16.1% | binary | -8.4% | -18.7% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |