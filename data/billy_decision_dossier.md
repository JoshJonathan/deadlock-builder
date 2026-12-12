# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 3 core archetypes and 2 draft branches, producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_timeline_calibration.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_timeline_calibration.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.442 (Spi=0.44/Gun=0.44) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=116 (TeamShred=1) | 5s=729 | FEHP=1656 [S:1657/B:1656/G:1653] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.457 (Spi=0.45/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=111 (TeamShred=1) | 5s=712 | FEHP=1891 [S:1843/B:1891/G:1948] | SEHP=1850 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.169 (Spi=1.18/Gun=1.16) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=261 (TeamShred=5) | 5s=1495 | FEHP=4532 [S:4540/B:4535/G:4518] | SEHP=4107 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.244 (Spi=1.24/Gun=1.25) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=301 (TeamShred=6) | 5s=1713 | FEHP=4733 [S:4686/B:4737/G:4783] | SEHP=4322 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.763 (Spi=1.81/Gun=1.73) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=383 (TeamShred=10) | 5s=2124 | FEHP=7029 [S:7282/B:7023/G:6736] | SEHP=6439 | UltR=12.7m | ShredB=19%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.803 (Spi=1.85/Gun=1.78) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=409 (TeamShred=10) | 5s=2028 | FEHP=7199 [S:7389/B:7197/G:6975] | SEHP=6604 | UltR=12.0m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.564 (Spi=2.57/Gun=2.56) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=429 (TeamShred=14) | 5s=2316 | FEHP=11104 [S:11098/B:11110/G:11099] | SEHP=10136 | UltR=23.2m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.749 (Spi=2.75/Gun=2.76) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=440 (TeamShred=11) | 5s=2151 | FEHP=13960 [S:13687/B:13969/G:14271] | SEHP=12277 | UltR=17.0m | ShredB=13%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0842):** early_4.8k=0.1416 (Fl=133g) | mid_14.4k=0.0836 (Fl=938g) | late_25.6k=0.0722 (Fl=1586g) | end_38.4k=0.0655 (Fl=2184g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0866):** early_4.8k=0.1394 (Fl=267g) | mid_14.4k=0.0864 (Fl=667g) | late_25.6k=0.0775 (Fl=686g) | end_38.4k=0.0653 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve:** `0.0910` (+8.0% vs Phantom_Cluster0_Bashdown, +5.1% vs Phantom_Cluster1_Brawler)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9929 (raw=1.0065, pres=-0.0136) | trips=18 (5, 5, 3, 5) | farm_loss=1706g | sell_loss=1600g (sells=3, rebuys=0) | cult_div=0g | 4.8k=(6791.0, 12429.0, 17094.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extra Health`
  - `V02 @  3m ( 1807g, sl= 2, + 800g): Monster Rounds`
  - `V03 @  4m ( 2468g, sl= 3, + 800g): Extended Magazine`
  - `V04 @  6m ( 3948g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4815g, sl= 5, +1600g): Battle Vest`
  - `V06 @  9m ( 6791g, sl= 6, +1600g): Enchanter's Emblem`
  - `V07 @ 10m ( 7844g, sl= 6, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V08 @ 11m ( 8955g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 14m (12429g, sl= 8, +4000g): Spirit Snatch + Cold Front (UPG:Spirit Strike)`
  - `V10 @ 16m (14757g, sl= 8, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V11 @ 18m (17094g, sl= 8, +2800g): Hunter's Aura (SELL:Monster Rounds)`
  - `V12 @ 21m (20738g, sl= 9, +3200g): Spirit Resilience`
  - `V13 @ 24m (24665g, sl=10, +4400g): Bullet Resilience + Stalker (SELL:Extra Health)`
  - `V14 @ 29m (31392g, sl=11, +6400g): Mystic Expansion + Scourge (SELL:Cold Front)`
  - `V15 @ 31m (33907g, sl=11, +2400g): Greater Expansion (UPG:Mystic Expansion)`
  - `V16 @ 35m (39316g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 36m (40515g, sl=12, +1600g): Debuff Reducer`
  - `V18 @ 40m (45737g, sl=12, +4800g): Spellbreaker (UPG:Debuff Reducer)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.438 (Spi=0.45/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=96 (TeamShred=-0) | 5s=586 | FEHP=2051 [S:1999/B:2051/G:2113] | SEHP=1946 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Extended Magazine (T1), Monster Rounds (T1), Battle Vest (T2)
    Buy Order (Curve=0.1475, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Battle Vest (@3.2k, +1600) -> Monster Rounds (@4.0k, +800) -> Sprint Boots (@4.8k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.277 (Spi=1.28/Gun=1.27) | Cost=14,400 | Sl=8 (Act=1) | W/V/S=4000/5600/4800 | DPS=231 (TeamShred=4) | 5s=1373 | FEHP=5303 [S:5387/B:5304/G:5201] | SEHP=4921 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Monster Rounds (T1), Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0884, AvgFloat=533g): Enchanter's Emblem (@6.4k, +1600) -> Enduring Speed (@7.2k, +800, upg:Sprint Boots) -> Spirit Strike* (@8.0k, +800) -> Spirit Snatch (@10.4k, +2400, upg:Spirit Strike) -> Cold Front (@12.0k, +1600) -> Escalating Resilience (@14.4k, +2400, upg:Extended Magazine)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.969 (Spi=1.95/Gun=2.01) | Cost=24,000 (+800 loss) | Sl=10 (Act=1) | W/V/S=8000/11200/4800 | DPS=335 (TeamShred=15) | 5s=1823 | FEHP=10112 [S:9950/B:10118/G:10295] | SEHP=9419 | UltR=12.0m | ShredB=15%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Buy Order (Curve=0.0797, AvgFloat=914g): Stalker (@16.0k, +1600) -> Bullet Resilience (@19.2k, +3200) -> Spirit Resilience (@22.0k, +2800, sell:Extra Health) -> Hunter's Aura (@24.8k, +2800, sell:Monster Rounds)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.939 (Spi=2.87/Gun=3.08) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=440 (TeamShred=21) | 5s=2306 | FEHP=15882 [S:15205/B:15881/G:16694] | SEHP=15007 | UltR=15.6m | ShredB=15%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0740, AvgFloat=2300g): Scourge (@31.2k, +6400) -> Greater Expansion (@34.4k, +3200) -> Juggernaut (@38.4k, +4000, upg:Enduring Speed, sell:Cold Front)
- **`end_38.4k` Traj #2:** Score=2.960 (Spi=2.87/Gun=3.14) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=8000/17600/11200 | DPS=463 (TeamShred=23) | 5s=2431 | FEHP=16781 [S:15778/B:16765/G:18012] | SEHP=15614 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.670 (Spi=3.64/Gun=3.75) | Cost=43,200 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/12800 | DPS=464 (TeamShred=25) | 5s=2425 | FEHP=22098 [S:22170/B:22106/G:21997] | SEHP=20364 | UltR=22.1m | ShredB=15%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0747, AvgFloat=2600g): Debuff Reducer* (@40.0k, +1600) -> Spellbreaker (@44.8k, +4800, upg:Debuff Reducer)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve:** `0.1165`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9717 (raw=0.9884, pres=-0.0167) | trips=18 (3, 5, 5, 5) | farm_loss=1910g | sell_loss=0g (sells=0, rebuys=0) | cult_div=0g | 4.8k=(5636.0, 15471.0, 30441.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Extra Health`
  - `V02 @  3m ( 1802g, sl= 2, + 800g): Sprint Boots`
  - `V03 @  4m ( 2435g, sl= 2, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V04 @  8m ( 5636g, sl= 3, +3200g): Bullet Resilience`
  - `V05 @ 10m ( 7638g, sl= 4, +1600g): Enchanter's Emblem`
  - `V06 @ 12m ( 9816g, sl= 6, +2400g): Spirit Strike + Debuff Reducer`
  - `V07 @ 14m (12058g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V08 @ 15m (13176g, sl= 7, + 800g): Mystic Expansion`
  - `V09 @ 17m (15471g, sl= 7, +2400g): Greater Expansion (UPG:Mystic Expansion)`
  - `V10 @ 20m (19024g, sl= 8, +3200g): Spirit Resilience`
  - `V11 @ 21m (20200g, sl= 9, +1600g): Battle Vest`
  - `V12 @ 23m (22747g, sl=10, + 800g): Extended Magazine`
  - `V13 @ 24m (23939g, sl=10, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V14 @ 28m (29214g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V15 @ 29m (30441g, sl=11, +1600g): Stalker`
  - `V16 @ 34m (37055g, sl=12, +6400g): Compress Cooldown + Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 38m (42358g, sl=12, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V18 @ 39m (43554g, sl=12, +1600g): Superior Cooldown (UPG:Compress Cooldown)`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.337 (Spi=0.35/Gun=0.32) | Cost=2,400 | Sl=2 (Act=0) | W/V/S=0/2400/0 | DPS=83 (TeamShred=0) | 5s=540 | FEHP=1889 [S:1888/B:1889/G:1891] | SEHP=1747 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Enduring Speed (T2)
    Buy Order (Curve=0.1281, AvgFloat=800g): Extra Health (@0.8k, +800) -> Sprint Boots* (@1.6k, +800) -> Enduring Speed (@2.4k, +800, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.525 (Spi=1.51/Gun=1.55) | Cost=12,800 | Sl=7 (Act=0) | W/V/S=0/8800/4000 | DPS=188 (TeamShred=6) | 5s=1123 | FEHP=6330 [S:6221/B:6332/G:6456] | SEHP=4959 | UltR=14.4m | ShredB=0%
    Items: Mystic Expansion (T1), Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Buy Order (Curve=0.1124, AvgFloat=533g): Bullet Resilience (@5.6k, +3200) -> Enchanter's Emblem (@7.2k, +1600) -> Spirit Strike* (@8.0k, +800) -> Spirit Snatch (@10.4k, +2400, upg:Spirit Strike) -> Debuff Reducer (@12.0k, +1600) -> Mystic Expansion (@12.8k, +800)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.733 (Spi=2.75/Gun=2.74) | Cost=23,200 | Sl=10 (Act=0) | W/V/S=3200/13600/6400 | DPS=276 (TeamShred=8) | 5s=1517 | FEHP=10310 [S:10389/B:10312/G:10212] | SEHP=8871 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.1128, AvgFloat=914g): Spirit Resilience (@16.0k, +3200) -> Battle Vest (@17.6k, +1600) -> Escalating Resilience (@20.8k, +3200) -> Greater Expansion (@23.2k, +2400, upg:Mystic Expansion)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.720 (Spi=4.63/Gun=4.93) | Cost=36,800 | Sl=12 (Act=1) | W/V/S=4800/24000/8000 | DPS=385 (TeamShred=16) | 5s=1966 | FEHP=17680 [S:16913/B:17676/G:18608] | SEHP=14649 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
    Buy Order (Curve=0.1200, AvgFloat=1300g): Colossus (@28.8k, +5600, upg:Extra Health) -> Stalker (@30.4k, +1600) -> Compress Cooldown (@32.0k, +1600) -> Juggernaut (@36.8k, +4800, upg:Enduring Speed)
- **`end_38.4k` Traj #2:** Score=4.855 (Spi=4.76/Gun=5.08) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=4800/24000/9600 | DPS=395 (TeamShred=16) | 5s=2054 | FEHP=18149 [S:17362/B:18145/G:19102] | SEHP=14981 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=5.923 (Spi=5.92/Gun=5.99) | Cost=43,200 | Sl=12 (Act=1) | W/V/S=4800/28800/9600 | DPS=402 (TeamShred=19) | 5s=2095 | FEHP=24061 [S:24103/B:24068/G:23999] | SEHP=20141 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1227, AvgFloat=3400g): Spellbreaker (@41.6k, +4800, upg:Debuff Reducer) -> Superior Cooldown (@43.2k, +1600, upg:Compress Cooldown)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Blasted T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T3 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve:** `0.0827`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9948 (raw=1.0089, pres=-0.0142) | trips=18 (4, 5, 4, 5) | farm_loss=1787g | sell_loss=800g (sells=1, rebuys=0) | cult_div=1396g | 4.8k=(11379.0, 13711.0, 22393.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Monster Rounds`
  - `V02 @  3m ( 1822g, sl= 2, + 800g): Extra Health`
  - `V03 @  5m ( 3184g, sl= 3, +1600g): Stalker`
  - `V04 @  6m ( 3980g, sl= 4, + 800g): Spirit Strike`
  - `V05 @  8m ( 5865g, sl= 6, +1600g): Close Quarters + Sprint Boots`
  - `V06 @ 10m ( 7959g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V07 @ 11m ( 9081g, sl= 6, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V08 @ 13m (11379g, sl= 7, +1600g): Bullet Resist Shredder`
  - `V09 @ 15m (13711g, sl= 8, +3200g): Hunter's Aura`
  - `V10 @ 17m (16071g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V11 @ 19m (18421g, sl= 8, +2400g): Cultist Sacrifice (UPG:Monster Rounds)`
  - `V12 @ 22m (22393g, sl= 9, +3200g): Bullet Resilience`
  - `V13 @ 24m (25081g, sl=10, +3200g): Spirit Resilience`
  - `V14 @ 29m (32139g, sl=11, +6400g): Scourge`
  - `V15 @ 32m (36147g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V16 @ 36m (41949g, sl=11, +5600g): Colossus (UPG:Extra Health)`
  - `V17 @ 37m (43180g, sl=12, +1600g): Swift Striker`
  - `V18 @ 41m (48917g, sl=12, +5600g): Spellbreaker (SELL:Bullet Resist Shredder)`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R1/CG1 @6AP]):** Score=0.437 (Spi=0.44/Gun=0.43) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=2400/800/800 | DPS=105 (TeamShred=1) | 5s=668 | FEHP=1760 [S:1761/B:1759/G:1757] | SEHP=1707 | UltR=12.0m | ShredB=6%
    Items: Spirit Strike (T1), Extra Health (T1), Monster Rounds (T1), Stalker (T2)
    Buy Order (Curve=0.1353, AvgFloat=267g): Spirit Strike (@0.8k, +800) -> Stalker (@2.4k, +1600) -> Extra Health (@3.2k, +800) -> Monster Rounds (@4.0k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.140 (Spi=1.13/Gun=1.15) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=6400/2400/4800 | DPS=287 (TeamShred=7) | 5s=1622 | FEHP=4037 [S:3970/B:4041/G:4111] | SEHP=3745 | UltR=12.0m | ShredB=25%
    Items: Extra Health (T1), Close Quarters (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Hunter's Aura (T3)
    Buy Order (Curve=0.0806, AvgFloat=733g): Spirit Snatch (@6.4k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@8.0k, +1600) -> Close Quarters (@8.8k, +800) -> Hunter's Aura (@12.0k, +3200) -> Enduring Speed (@13.6k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.771 (Spi=1.76/Gun=1.79) | Cost=24,800 (+608 CultistDiv) | Sl=10 (Act=1) | W/V/S=11200/8800/4800 | DPS=370 (TeamShred=10) | 5s=1974 | FEHP=8922 [S:8665/B:8929/G:9219] | SEHP=8238 | UltR=12.7m | ShredB=24%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3)
    Buy Order (Curve=0.0730, AvgFloat=1147g): Point Blank (@15.9k, +2400, upg:Close Quarters) -> Spirit Resilience (@19.0k, +3200) -> Bullet Resilience (@22.0k, +3200) -> Cultist Sacrifice (@24.3k, +2400, upg:Monster Rounds)
- **`late_25.6k` Traj #2:** Score=1.819 (Spi=1.81/Gun=1.83) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=12800/6400/4800 | DPS=419 (TeamShred=10) | 5s=2210 | FEHP=7776 [S:7677/B:7782/G:7884] | SEHP=7584 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.425 (Spi=2.38/Gun=2.52) | Cost=36,000 (+998 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/13600/11200 | DPS=469 (TeamShred=14) | 5s=2459 | FEHP=13834 [S:13074/B:13829/G:14756] | SEHP=12865 | UltR=12.7m | ShredB=24%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0652, AvgFloat=3027g): Scourge (@30.4k, +6400) -> Juggernaut (@35.1k, +4800, upg:Enduring Speed)
- **`end_38.4k` Traj #2:** Score=2.595 (Spi=2.57/Gun=2.65) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/14400/11200 | DPS=501 (TeamShred=12) | 5s=2619 | FEHP=14291 [S:14013/B:14301/G:14606] | SEHP=14097 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.090 (Spi=3.08/Gun=3.10) | Cost=48,000 (+800 loss, +1,396 CultistDiv) | Sl=12 (Act=3) | W/V/S=12800/25600/9600 | DPS=517 (TeamShred=15) | 5s=2677 | FEHP=22040 [S:22167/B:22051/G:21868] | SEHP=19096 | UltR=18.1m | ShredB=18%
    Items: Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0629, AvgFloat=2622g): Colossus (@40.5k, +5600, upg:Extra Health) -> Swift Striker (@42.1k, +1600) -> Spellbreaker (@47.5k, +5600, sell:Bullet Resist Shredder)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=1.0116 | trips=18 (3, 6, 4, 5) | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(5824.0, 16027.0, 17152.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Monster Rounds`
  - `V02 @  3m ( 1824g, sl= 2, + 800g): Extra Health`
  - `V03 @  7m ( 4845g, sl= 3, +3200g): Spirit Resilience`
  - `V04 @  8m ( 5824g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  9m ( 6838g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @ 11m ( 9049g, sl= 6, +2400g): Enchanter's Emblem + Spirit Strike`
  - `V07 @ 13m (11391g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V08 @ 14m (12562g, sl= 7, + 800g): Close Quarters`
  - `V09 @ 15m (13678g, sl= 8, +1600g): Stalker`
  - `V10 @ 17m (16027g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V11 @ 18m (17152g, sl= 8, +1200g): Bullet Resist Shredder (SELL:Monster Rounds)`
  - `V12 @ 20m (19512g, sl= 9, +1600g): Debuff Reducer`
  - `V13 @ 24m (24687g, sl= 9, +5600g): Colossus (UPG:Extra Health)`
  - `V14 @ 27m (28638g, sl=10, +3200g): Greater Expansion`
  - `V15 @ 29m (31255g, sl=11, +3200g): Hunter's Aura`
  - `V16 @ 33m (36459g, sl=11, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V17 @ 35m (39216g, sl=12, +3200g): Bullet Resilience`
  - `V18 @ 39m (44412g, sl=12, +5600g): Scourge (SELL:Bullet Resist Shredder)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -28.8% end / -22.1% curve vs Blind in `spirit_skew`):** Score=0.312 (Spi=0.34/Gun=0.29) | Cost=4,800 | Sl=3 (Act=0) | W/V/S=800/4000/0 | DPS=81 (TeamShred=-0) | 5s=531 | FEHP=2299 [S:2441/B:2292/G:2142] | SEHP=2182 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Monster Rounds (T1), Spirit Resilience (T3)
    Buy Order (Curve=0.1149, AvgFloat=800g): Extra Health (@0.8k, +800) -> Monster Rounds (@1.6k, +800) -> Spirit Resilience (@4.8k, +3200)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +4.9% end / +6.3% curve vs Blind in `spirit_skew`):** Score=1.354 (Spi=1.35/Gun=1.35) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=3200/7200/3200 | DPS=221 (TeamShred=6) | 5s=1279 | FEHP=6279 [S:6279/B:6279/G:6279] | SEHP=5393 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Close Quarters (T1), Monster Rounds (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0962, AvgFloat=400g): Sprint Boots* (@5.6k, +800) -> Enduring Speed (@6.4k, +800, upg:Sprint Boots) -> Spirit Strike* (@7.2k, +800) -> Spirit Snatch (@9.6k, +2400, upg:Spirit Strike) -> Enchanter's Emblem (@11.2k, +1600) -> Close Quarters (@12.0k, +800) -> Stalker (@13.6k, +1600)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +4.6% end / +2.4% curve vs Blind in `spirit_skew`):** Score=2.027 (Spi=2.03/Gun=2.03) | Cost=24,000 (+400 loss) | Sl=9 (Act=1) | W/V/S=4800/14400/4800 | DPS=351 (TeamShred=10) | 5s=1882 | FEHP=10220 [S:10220/B:10220/G:10220] | SEHP=8422 | UltR=12.0m | ShredB=12%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Point Blank (T3), Colossus (T4)
    Buy Order (Curve=0.0834, AvgFloat=1543g): Point Blank (@16.0k, +2400, upg:Close Quarters) -> Bullet Resist Shredder (@17.6k, +1600) -> Debuff Reducer (@19.2k, +1600) -> Colossus (@24.4k, +5200, upg:Extra Health, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +2.2% end / +4.2% curve vs Blind in `spirit_skew`):** Score=2.888 (Spi=2.89/Gun=2.89) | Cost=35,200 (+400 loss) | Sl=11 (Act=1) | W/V/S=8000/19200/8000 | DPS=424 (TeamShred=19) | 5s=2217 | FEHP=15360 [S:15360/B:15360/G:15360] | SEHP=12446 | UltR=22.1m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0760, AvgFloat=2400g): Greater Expansion (@27.6k, +3200) -> Hunter's Aura (@30.8k, +3200) -> Spellbreaker (@35.6k, +4800, upg:Debuff Reducer)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +2.0% end / +4.1% curve vs Blind in `spirit_skew`):** Score=3.700 (Spi=3.70/Gun=3.70) | Cost=43,200 (+1,200 loss) | Sl=12 (Act=2) | W/V/S=8000/22400/12800 | DPS=494 (TeamShred=22) | 5s=2566 | FEHP=22415 [S:22415/B:22415/G:22415] | SEHP=18303 | UltR=22.1m | ShredB=15%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Colossus (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0760, AvgFloat=3300g): Bullet Resilience (@38.8k, +3200) -> Scourge (@44.4k, +5600, sell:Bullet Resist Shredder)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=1.0060 | trips=16 (2, 6, 3, 5) | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(5789.0, 13606.0, 17158.0)`
  - `V01 @  2m ( 1188g, sl= 1, + 800g): Monster Rounds`
  - `V02 @  4m ( 2483g, sl= 2, +1600g): Battle Vest`
  - `V03 @  8m ( 5789g, sl= 3, +3200g): Bullet Resilience`
  - `V04 @ 10m ( 7890g, sl= 4, +1600g): Stalker`
  - `V05 @ 11m ( 9014g, sl= 5, +1600g): Enduring Speed`
  - `V06 @ 12m (10116g, sl= 6, + 800g): Extended Magazine`
  - `V07 @ 13m (11269g, sl= 7, +1600g): Bullet Resist Shredder`
  - `V08 @ 15m (13606g, sl= 7, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V09 @ 18m (17158g, sl= 8, +3200g): Spirit Snatch`
  - `V10 @ 21m (20838g, sl= 9, +3200g): Hunter's Aura`
  - `V11 @ 24m (24770g, sl= 9, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V12 @ 26m (27395g, sl=10, +2000g): Debuff Reducer + Mystic Expansion (SELL:Monster Rounds)`
  - `V13 @ 28m (30023g, sl=11, +3200g): Spirit Resilience`
  - `V14 @ 30m (32637g, sl=11, +2400g): Greater Expansion (UPG:Mystic Expansion)`
  - `V15 @ 35m (39422g, sl=12, +6400g): Scourge`
  - `V16 @ 39m (44638g, sl=12, +5600g): Plated Armor (SELL:Bullet Resist Shredder)`
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -35.3% end / -23.0% curve vs Blind in `gun_skew`):** Score=0.283 (Spi=0.29/Gun=0.28) | Cost=2,400 | Sl=2 (Act=0) | W/V/S=800/1600/0 | DPS=84 (TeamShred=-0) | 5s=558 | FEHP=1700 [S:1657/B:1700/G:1751] | SEHP=1618 | UltR=12.0m | ShredB=0%
    Items: Monster Rounds (T1), Battle Vest (T2)
    Buy Order (Curve=0.1137, AvgFloat=933g): Monster Rounds (@0.8k, +800) -> Battle Vest (@2.4k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +5.7% end / +9.2% curve vs Blind in `gun_skew`):** Score=1.336 (Spi=1.34/Gun=1.34) | Cost=13,600 | Sl=7 (Act=0) | W/V/S=5600/6400/1600 | DPS=217 (TeamShred=5) | 5s=1196 | FEHP=5947 [S:5947/B:5947/G:5947] | SEHP=5517 | UltR=12.0m | ShredB=13%
    Items: Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0956, AvgFloat=467g): Bullet Resilience (@5.6k, +3200) -> Stalker (@7.2k, +1600) -> Extended Magazine* (@8.0k, +800) -> Escalating Resilience (@10.4k, +2400, upg:Extended Magazine) -> Enduring Speed (@12.0k, +1600) -> Bullet Resist Shredder (@13.6k, +1600)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +5.0% end / +0.1% curve vs Blind in `gun_skew`):** Score=2.139 (Spi=2.14/Gun=2.14) | Cost=24,800 | Sl=9 (Act=0) | W/V/S=8800/11200/4800 | DPS=340 (TeamShred=21) | 5s=1834 | FEHP=11207 [S:11207/B:11207/G:11207] | SEHP=10572 | UltR=12.0m | ShredB=20%
    Items: Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Buy Order (Curve=0.0828, AvgFloat=1943g): Spirit Snatch (@16.8k, +3200) -> Hunter's Aura (@20.0k, +3200) -> Juggernaut (@24.8k, +4800, upg:Enduring Speed)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], -7.7% end / +2.2% curve vs Blind in `gun_skew`):** Score=2.919 (Spi=2.92/Gun=2.92) | Cost=32,000 (+400 loss) | Sl=11 (Act=0) | W/V/S=8000/16000/8000 | DPS=386 (TeamShred=29) | 5s=2039 | FEHP=16093 [S:16093/B:16093/G:16093] | SEHP=15394 | UltR=22.1m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Buy Order (Curve=0.0806, AvgFloat=2600g): Debuff Reducer (@26.4k, +1600) -> Spirit Resilience (@29.6k, +3200) -> Greater Expansion (@32.4k, +2800, sell:Monster Rounds)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +4.2% end / +3.8% curve vs Blind in `gun_skew`):** Score=3.931 (Spi=3.93/Gun=3.93) | Cost=43,200 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/12800 | DPS=468 (TeamShred=31) | 5s=2439 | FEHP=24643 [S:24643/B:24643/G:24643] | SEHP=23485 | UltR=22.1m | ShredB=15%
    Items: Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Plated Armor (T4)
    Buy Order (Curve=0.0810, AvgFloat=3300g): Scourge (@38.8k, +6400) -> Plated Armor (@44.4k, +5600, sell:Bullet Resist Shredder)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -5.9% | Gun:-1.0% | -0.4% | -5.1% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Cold Front | -1.7% | binary | -11.1% | +4.1% | -4.8k S | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Cold Front | -3.9% | Sus:-2.2% | -10.2% | +0.0% | -4.8k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Enchanter's Emblem + Cold Front | -9.7% | Gun:-3.7% | -12.9% | -2.7% | -4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Slowing Hex | T2 spi | Cold Front | -4.1% | binary | -6.8% | -2.8% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Enchanter's Emblem + Cold Front | -13.0% | Gun:-4.4% | -19.4% | +4.7% | -4.8k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Dispel Magic | T3 vit | Enchanter's Emblem + Cold Front | -6.0% | binary | -12.5% | -0.1% | -4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Enchanter's Emblem + Cold Front | -7.4% | binary | -12.7% | -4.2% | -4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Cold Front + Escalating Resilience (+Extended Magazine) | -9.4% | Sus:-7.8% | -2.0% | -8.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Counterspell | T3 vit | Battle Vest + Escalating Resilience (+Extended Magazine) | -14.2% | Spi:-8.4% | -5.9% | -13.6% | OK | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Greater Expansion | T3 spi | Cold Front + Escalating Resilience (+Extended Magazine) | -9.0% | binary | -9.4% | -6.3% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Enduring Speed + Escalating Resilience (+Sprint Boots) | -9.7% | binary | -9.9% | -4.8% | +8.0k V | 400 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Toxic Bullets | T3 wea | Cold Front + Escalating Resilience (+Extended Magazine) | -10.9% | Sus:-10.2% | -0.6% | -11.4% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Cold Front + Escalating Resilience (+Extended Magazine) | -10.2% | binary | -9.0% | -7.1% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Cold Front + Escalating Resilience (+Extended Magazine) | -12.0% | binary | -10.3% | -8.4% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Scourge | T4 spi | Hunter's Aura + Bullet Resilience | -6.4% | Spi:+2.8% | +14.4% | -18.0% | -8.0k W, -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Hunter's Aura + Bullet Resilience | -9.4% | Spi:+1.9% | -9.1% | -10.5% | -8.0k W | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Hunter's Aura + Bullet Resilience | -11.2% | Spi:-0.1% | -4.0% | -18.9% | -8.0k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Debuff Reducer | T2 vit | Stalker | -0.2% | binary | -7.4% | +5.8% | -8.0k W | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Stalker | -2.9% | Sus:-2.0% | -6.1% | -0.5% | -8.0k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Hunter's Aura | -2.5% | binary | -6.6% | -5.1% | -8.0k W, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Warp Stone | T3 vit | Spirit Resilience | -9.8% | Gun:-2.8% | +0.2% | -14.0% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Hunter's Aura | -4.1% | Sus:-3.1% | +1.5% | -7.2% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Hunter's Aura | -4.0% | Sus:-3.6% | +0.8% | -9.3% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Counterspell | T3 vit | Bullet Resilience | -8.1% | Spi:-3.7% | +1.1% | -17.2% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Superior Duration | T3 spi | Hunter's Aura | -4.2% | binary | -5.8% | -4.0% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Return Fire | T2 vit | Stalker | -5.2% | Gun:-4.2% | -8.9% | +2.1% | -8.0k W | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Dispel Magic | T3 vit | Hunter's Aura | -4.5% | binary | -9.5% | +0.7% | -8.0k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Focus Lens | T4 spi | Hunter's Aura + Bullet Resilience | -12.1% | Spi:-5.0% | +9.8% | -26.2% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Slowing Hex | T2 spi | Stalker | -5.2% | binary | -7.5% | -1.1% | -8.0k W | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Plated Armor | T4 vit | Hunter's Aura + Spirit Resilience | -13.1% | Gun:-5.9% | -10.8% | -11.8% | -8.0k W | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Majestic Leap | T3 vit | Bullet Resilience | -6.6% | binary | +0.3% | -13.4% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Metal Skin | T3 vit | Spirit Resilience | -15.0% | Gun:-6.7% | -5.9% | -9.8% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Stamina Mastery | T3 vit | Hunter's Aura | -7.0% | binary | -10.5% | -7.9% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Hunter's Aura | -7.5% | binary | -7.5% | -7.1% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Unstoppable | T4 vit | Spirit Resilience + Bullet Resilience | -8.2% | binary | +4.2% | -23.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Silencer | T4 wea | Hunter's Aura + Bullet Resilience | -16.3% | Spi:-8.4% | -4.0% | -25.8% | +11.2k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Inhibitor | T4 vit | Hunter's Aura + Spirit Resilience | -11.0% | Gun:-8.7% | -6.8% | -15.1% | -8.0k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Indomitable | T4 vit | Spirit Resilience + Bullet Resilience | -10.5% | binary | +1.4% | -21.7% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Crippling Headshot | T4 wea | Hunter's Aura + Spirit Resilience | -11.2% | Sus:-10.8% | +7.9% | -24.7% | +11.2k W, -11.2k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Hunter's Aura + Spirit Resilience | -11.7% | binary | -0.8% | -24.0% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Spirit Resilience + Bullet Resilience | -12.3% | binary | +1.6% | -24.2% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Spirit Resilience + Bullet Resilience | -14.5% | binary | +10.5% | -31.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Hunter's Aura + Spirit Resilience | -19.3% | binary | -6.0% | -26.7% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Hunter's Aura + Spirit Resilience | -19.3% | binary | -6.0% | -26.7% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Hunter's Aura + Spirit Resilience | -21.3% | binary | -11.1% | -26.7% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Escalating Resilience + Juggernaut (+Enduring Speed) | -5.8% | Spi:+3.1% | -6.2% | -2.7% | -8.0k W | 1600 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Escalating Resilience + Juggernaut (+Enduring Speed) | -7.1% | Spi:+1.2% | -2.0% | -12.9% | -8.0k W | 1600 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Debuff Reducer | T2 vit | Escalating Resilience | -2.5% | binary | -5.9% | +1.1% | -8.0k W | 1600 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Decay | T3 spi | Greater Expansion | -4.1% | Sus:-3.1% | +7.6% | -2.6% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Dispel Magic | T3 vit | Greater Expansion | -3.2% | binary | -1.4% | +5.8% | -11.2k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Toxic Bullets | T3 wea | Greater Expansion | -3.6% | Sus:-3.2% | +7.4% | -4.5% | +11.2k W, -11.2k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Healbane | T2 vit | Escalating Resilience | -4.5% | Sus:-3.5% | -3.7% | -4.9% | -8.0k W | 1600 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Plated Armor | T4 vit | Scourge | -10.2% | Gun:-3.5% | -20.7% | +0.3% | +22.4k V, -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Scourge | -3.9% | binary | -17.4% | +0.2% | +22.4k V, -11.2k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Superior Duration | T3 spi | Greater Expansion | -4.1% | binary | +1.0% | +0.3% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Greater Expansion | -6.9% | Gun:-4.3% | -2.2% | +1.3% | -11.2k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Juggernaut (+Debuff Reducer) | -7.8% | Spi:-4.7% | -0.5% | -13.2% | -16.0k V | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Return Fire | T2 vit | Spirit Resilience | -10.6% | Gun:-5.1% | +0.6% | -16.8% | -16.0k V | 1600 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Focus Lens | T4 spi | Escalating Resilience + Juggernaut (+Enduring Speed) | -10.1% | Spi:-5.2% | +9.0% | -21.5% | -8.0k W, -16.0k V, +16.0k S | 1600 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Inhibitor | T4 vit | Scourge | -7.1% | Gun:-5.3% | -16.8% | -1.8% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Stamina Mastery | T3 vit | Greater Expansion | -6.0% | binary | -2.1% | -3.2% | -11.2k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Greater Expansion | -6.0% | binary | -2.2% | +0.6% | -11.2k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Greater Expansion | -6.8% | binary | -0.8% | -2.7% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Escalating Resilience + Juggernaut (+Enduring Speed) | -12.5% | Spi:-6.9% | -1.8% | -20.5% | +11.2k W, -16.0k V | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Metal Skin | T3 vit | Greater Expansion | -11.7% | Gun:-7.5% | -6.7% | +6.3% | -11.2k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Escalating Resilience | -7.8% | binary | -7.0% | -5.7% | -8.0k W | 1600 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Crippling Headshot | T4 wea | Escalating Resilience + Juggernaut (+Enduring Speed) | -8.4% | Sus:-7.9% | +9.8% | -21.4% | +11.2k W, -16.0k V | 1600 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Scourge | -8.9% | binary | -19.5% | -2.1% | +22.4k V, -11.2k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Greater Expansion + Juggernaut (+Enduring Speed) | -8.9% | binary | +3.0% | -16.5% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Scourge | -8.9% | binary | -19.3% | -4.9% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Scourge | -10.6% | binary | -12.6% | -12.9% | +22.4k V, -11.2k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge | -15.2% | binary | -18.3% | -15.5% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -15.2% | binary | -18.3% | -15.5% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -17.2% | binary | -22.5% | -15.5% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls; 36,800g spent, 1,600g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.2% | Spi:+7.5% | -0.2% | -0.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Battle Vest + Juggernaut (+Enduring Speed) | -4.2% | Spi:+6.7% | +4.7% | -12.7% | OK | 800 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Scourge | T4 spi | Battle Vest + Juggernaut (+Enduring Speed) | -5.0% | Spi:+3.0% | +24.2% | -13.1% | -22.4k V, +11.2k S | 800 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Plated Armor | T4 vit | Colossus | -8.1% | Gun:-1.4% | -5.2% | -6.0% | OK | 400 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Healbane | T2 vit | Compress Cooldown | -2.1% | Sus:-1.4% | +1.3% | +0.8% | -8.0k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.6% | binary | +2.1% | -9.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Compress Cooldown | -4.1% | Gun:-2.8% | -1.9% | +2.9% | -8.0k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Stalker + Compress Cooldown | -4.6% | Sus:-4.3% | +0.2% | -1.1% | -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Stalker + Compress Cooldown | -4.5% | binary | -15.0% | +8.6% | -4.8k W, -8.0k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Compress Cooldown | -4.8% | binary | -0.8% | +0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Indomitable | T4 vit | Compress Cooldown + Juggernaut (+Enduring Speed) | -5.1% | binary | -1.1% | -4.6% | -8.0k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Superior Duration | T3 spi | Stalker + Compress Cooldown | -5.2% | binary | -10.9% | +3.8% | -4.8k W | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Transcendent Cooldown | T4 spi | Juggernaut + upg:Compress Cooldown (+Enduring Speed) | -5.2% | binary | +5.0% | -13.6% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Silencer | T4 wea | Battle Vest + Juggernaut (+Enduring Speed) | -12.5% | Spi:-5.6% | +4.8% | -20.5% | +11.2k W, -22.4k V | 800 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Decay | T3 spi | Stalker + Compress Cooldown | -6.5% | Sus:-5.8% | -4.6% | +0.4% | -4.8k W | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Stalker + Compress Cooldown | -7.9% | Gun:-6.3% | -15.8% | +4.9% | -4.8k W, -8.0k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Focus Lens | T4 spi | Battle Vest + Juggernaut (+Enduring Speed) | -12.1% | Spi:-6.6% | +16.8% | -22.2% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Divine Barrier | T4 vit | Colossus | -7.0% | binary | -3.7% | -12.6% | OK | 400 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Majestic Leap | T3 vit | Stalker + Compress Cooldown | -7.3% | binary | -15.7% | +3.7% | -4.8k W, -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Stalker + Compress Cooldown | -7.4% | binary | -15.7% | +0.2% | -4.8k W, -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Crippling Headshot | T4 wea | Stalker + Juggernaut (+Enduring Speed) | -7.8% | Sus:-7.5% | +10.2% | -16.7% | +8.0k W, -22.4k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Knockdown | T3 spi | Stalker + Compress Cooldown | -7.7% | binary | -13.9% | +0.5% | -4.8k W | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Metal Skin | T3 vit | Stalker + Compress Cooldown | -11.7% | Gun:-8.1% | -19.8% | +10.4% | -4.8k W, -8.0k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Counterspell | T3 vit | Stalker + Compress Cooldown | -8.3% | Spi:-8.1% | -14.7% | -0.1% | -4.8k W, -8.0k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Inhibitor | T4 vit | Colossus | -9.2% | Gun:-8.6% | -1.1% | -12.6% | OK | 400 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Phantom Strike | T4 vit | Juggernaut | -11.0% | binary | +9.0% | -17.1% | OK | 800 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Compress Cooldown + Juggernaut (+Enduring Speed) | -15.1% | binary | +0.6% | -17.8% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Compress Cooldown + Juggernaut (+Enduring Speed) | -15.1% | binary | +0.6% | -17.8% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Compress Cooldown + Juggernaut (+Enduring Speed) | -16.4% | binary | -4.8% | -17.8% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |