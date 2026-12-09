# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.9 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.9 Physics & Continuous-Progression Architecture (True 6v6 + Component-Stepped Buy Curves)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Continuous Soul-Curve & Component-Stepping Optimization:** Evaluates every phase transition across exact intermediate soul grids (`800g..51.2k`) via precedence-DAG buy-order DP with automatic zero-sell-loss intermediate component stepping (`*`) and universal sawtooth cash-float accounting, eliminating 5-checkpoint teleportation blind spots.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and empirical match-reach phase weights.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.417 (Spi=0.42/Gun=0.41) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=109 (TeamShred=1) | 5s=722 | FEHP=1550 [S:1552/B:1550/G:1549] | SEHP=1632 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.434 (Spi=0.43/Gun=0.44) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=105 (TeamShred=1) | 5s=708 | FEHP=1771 [S:1726/B:1771/G:1825] | SEHP=1856 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.216 (Spi=1.22/Gun=1.21) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=264 (TeamShred=6) | 5s=1506 | FEHP=4807 [S:4811/B:4810/G:4796] | SEHP=4397 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.243 (Spi=1.24/Gun=1.25) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=303 (TeamShred=7) | 5s=1724 | FEHP=4775 [S:4724/B:4779/G:4830] | SEHP=4288 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.861 (Spi=1.91/Gun=1.83) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=390 (TeamShred=12) | 5s=2153 | FEHP=7519 [S:7783/B:7513/G:7214] | SEHP=6899 | UltR=12.7m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.883 (Spi=1.93/Gun=1.85) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=415 (TeamShred=11) | 5s=2060 | FEHP=7589 [S:7783/B:7587/G:7361] | SEHP=6944 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.851 (Spi=2.85/Gun=2.85) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=456 (TeamShred=19) | 5s=2419 | FEHP=12174 [S:12144/B:12180/G:12202] | SEHP=10774 | UltR=21.8m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.931 (Spi=2.93/Gun=2.94) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=461 (TeamShred=15) | 5s=2251 | FEHP=14751 [S:14478/B:14758/G:15067] | SEHP=12504 | UltR=15.5m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0855):** early_4.8k=0.1379 (Fl=133g) | mid_14.4k=0.0816 (Fl=938g) | late_25.6k=0.0751 (Fl=1586g) | end_38.4k=0.0717 (Fl=1394g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0873):** early_4.8k=0.1341 (Fl=267g) | mid_14.4k=0.0842 (Fl=667g) | late_25.6k=0.0800 (Fl=686g) | end_38.4k=0.0713 (Fl=800g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0921` (+7.7% vs Phantom_Cluster0_Bashdown, +5.4% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.476 (Spi=0.48/Gun=0.47) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=107 (TeamShred=-0) | 5s=630 | FEHP=1993 [S:1991/B:1993/G:1995] | SEHP=1964 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Enduring Speed (T2)
    Buy Order (Curve=0.1489, AvgFloat=0g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Close Quarters (@2.4k, +800) -> Melee Lifesteal (@3.2k, +800) -> Sprint Boots* (@4.0k, +800) -> Enduring Speed (@4.8k, +800, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.275 (Spi=1.29/Gun=1.27) | Cost=14,400 | Sl=10 (Act=0) | W/V/S=3200/6400/4800 | DPS=268 (TeamShred=7) | 5s=1567 | FEHP=5307 [S:5374/B:5309/G:5226] | SEHP=4539 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3)
    Buy Order (Curve=0.0874, AvgFloat=467g): Battle Vest (@6.4k, +1600) -> Enchanter's Emblem (@8.0k, +1600) -> Spirit Strike* (@8.8k, +800) -> Spirit Snatch (@11.2k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@12.8k, +1600) -> Stalker (@14.4k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=2.014 (Spi=2.00/Gun=2.04) | Cost=24,000 (+1,200 loss) | Sl=10 (Act=0) | W/V/S=8000/11200/4800 | DPS=359 (TeamShred=11) | 5s=1911 | FEHP=9760 [S:9639/B:9766/G:9895] | SEHP=8831 | UltR=12.0m | ShredB=11%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Weighted Shots (T3)
    Buy Order (Curve=0.0798, AvgFloat=971g): Escalating Resilience (@16.8k, +2400, upg:Extended Magazine) -> Spirit Resilience (@19.6k, +2800, sell:Close Quarters) -> Bullet Resilience (@22.4k, +2800, sell:Extra Health) -> Slowing Bullets* (@23.6k, +1200, sell:Melee Lifesteal) -> Weighted Shots (@25.2k, +1600, upg:Slowing Bullets)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.133 (Spi=3.12/Gun=3.17) | Cost=35,200 (+2,000 loss) | Sl=12 (Act=1) | W/V/S=11200/11200/12800 | DPS=527 (TeamShred=30) | 5s=2670 | FEHP=13542 [S:13716/B:13542/G:13332] | SEHP=11647 | UltR=22.1m | ShredB=12%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Scourge (T4)
    Buy Order (Curve=0.0794, AvgFloat=1400g): Mystic Expansion* (@26.0k, +800) -> Greater Expansion (@28.4k, +2400, upg:Mystic Expansion) -> Scourge (@34.8k, +6400) -> Hunter's Aura (@37.2k, +2400, sell:Bullet Resist Shredder)
- **`end_38.4k` Traj #2:** Score=3.170 (Spi=3.11/Gun=3.30) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=8000/17600/11200 | DPS=509 (TeamShred=17) | 5s=2608 | FEHP=16190 [S:15550/B:16189/G:16957] | SEHP=13792 | UltR=17.0m | ShredB=11%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=4.053 (Spi=4.04/Gun=4.10) | Cost=46,400 (+3,600 loss) | Sl=12 (Act=1) | W/V/S=11200/19200/16000 | DPS=560 (TeamShred=36) | 5s=2881 | FEHP=20163 [S:20475/B:20161/G:19792] | SEHP=17455 | UltR=22.1m | ShredB=12%
    Items: Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0786, AvgFloat=2000g): Juggernaut (@42.0k, +4800, upg:Enduring Speed) -> Debuff Reducer* (@42.8k, +800, sell:Battle Vest) -> Spellbreaker (@47.6k, +4800, upg:Debuff Reducer) -> Compress Cooldown* (@48.4k, +800, sell:Enchanter's Emblem) -> Superior Cooldown (@50.0k, +1600, upg:Compress Cooldown)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1152`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.518 (Spi=0.52/Gun=0.51) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=800/2400/1600 | DPS=110 (TeamShred=-0) | 5s=664 | FEHP=1913 [S:1928/B:1913/G:1897] | SEHP=1828 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1559, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Cold Front (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.585 (Spi=1.62/Gun=1.57) | Cost=14,400 | Sl=7 (Act=1) | W/V/S=800/8800/4800 | DPS=219 (TeamShred=5) | 5s=1294 | FEHP=6746 [S:6900/B:6744/G:6564] | SEHP=5553 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0984, AvgFloat=1000g): Bullet Resilience (@8.0k, +3200) -> Spirit Resilience (@11.2k, +3200) -> Spirit Strike* (@12.0k, +800) -> Spirit Snatch (@14.4k, +2400, upg:Spirit Strike)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.841 (Spi=2.86/Gun=2.83) | Cost=24,800 (+800 loss) | Sl=10 (Act=0) | W/V/S=6400/12000/6400 | DPS=323 (TeamShred=21) | 5s=1736 | FEHP=10210 [S:10383/B:10209/G:10005] | SEHP=8796 | UltR=22.1m | ShredB=6%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Buy Order (Curve=0.1113, AvgFloat=457g): Mystic Expansion* (@15.2k, +800) -> Escalating Resilience (@17.6k, +2400, upg:Extended Magazine) -> Debuff Reducer (@19.2k, +1600) -> Enchanter's Emblem (@20.8k, +1600) -> Greater Expansion (@23.2k, +2400, upg:Mystic Expansion) -> Hunter's Aura (@25.6k, +2400, sell:Cold Front)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.627 (Spi=4.65/Gun=4.64) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=6400/22400/8000 | DPS=389 (TeamShred=29) | 5s=1973 | FEHP=17471 [S:17804/B:17467/G:17079] | SEHP=14102 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Battle Vest (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1162, AvgFloat=1000g): Battle Vest (@27.2k, +1600) -> Compress Cooldown (@28.8k, +1600) -> Colossus (@34.4k, +5600, upg:Extra Health) -> Spellbreaker (@38.4k, +4000, upg:Debuff Reducer, sell:Enchanter's Emblem)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.273 (Spi=6.17/Gun=6.52) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/30400/12800 | DPS=429 (TeamShred=35) | 5s=2262 | FEHP=25252 [S:24559/B:25259/G:26073] | SEHP=21240 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Transcendent Cooldown (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1207, AvgFloat=400g): Superior Cooldown* (@40.0k, +1600, upg:Compress Cooldown) -> Juggernaut (@44.8k, +4800, upg:Enduring Speed) -> Melee Lifesteal* (@45.6k, +800) -> Lifestrike (@48.0k, +2400, upg:Melee Lifesteal) -> Transcendent Cooldown (@51.2k, +3200, upg:Superior Cooldown)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0861`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.465 (Spi=0.47/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=3200/1600/0 | DPS=126 (TeamShred=0) | 5s=717 | FEHP=1636 [S:1634/B:1636/G:1637] | SEHP=1594 | UltR=12.0m | ShredB=6%
    Items: Close Quarters (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
    Buy Order (Curve=0.1492, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Stalker (@2.4k, +1600) -> Sprint Boots* (@3.2k, +800) -> Enduring Speed (@4.0k, +800, upg:Sprint Boots) -> Close Quarters (@4.8k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.213 (Spi=1.21/Gun=1.21) | Cost=14,400 | Sl=9 (Act=0) | W/V/S=4800/4800/4800 | DPS=310 (TeamShred=4) | 5s=1723 | FEHP=4277 [S:4237/B:4282/G:4318] | SEHP=4158 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Bullet Lifesteal (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3)
    Buy Order (Curve=0.0810, AvgFloat=400g): Battle Vest (@6.4k, +1600) -> Bullet Lifesteal (@8.0k, +1600) -> Rapid Rounds* (@8.8k, +800) -> Swift Striker (@9.6k, +800, upg:Rapid Rounds) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@14.4k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.819 (Spi=1.81/Gun=1.83) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=12800/6400/4800 | DPS=419 (TeamShred=10) | 5s=2210 | FEHP=7776 [S:7677/B:7782/G:7884] | SEHP=7584 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Buy Order (Curve=0.0750, AvgFloat=914g): Hunter's Aura (@17.6k, +3200) -> Point Blank (@20.0k, +2400, upg:Close Quarters) -> Escalating Resilience (@22.4k, +2400, upg:Extended Magazine) -> Spirit Resilience (@24.8k, +2400, sell:Bullet Lifesteal)
- **`late_25.6k` Traj #2:** Score=1.819 (Spi=1.81/Gun=1.83) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=11200/8000/4800 | DPS=401 (TeamShred=9) | 5s=2120 | FEHP=8082 [S:7981/B:8089/G:8192] | SEHP=8255 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Bullet Lifesteal (T2), Enduring Speed (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.595 (Spi=2.57/Gun=2.65) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/14400/11200 | DPS=501 (TeamShred=12) | 5s=2619 | FEHP=14291 [S:14013/B:14301/G:14606] | SEHP=14097 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0677, AvgFloat=1600g): Debuff Reducer (@26.4k, +1600) -> Enchanter's Emblem (@28.0k, +1600) -> Scourge (@33.6k, +5600, sell:Stalker) -> Juggernaut (@38.4k, +4800, upg:Enduring Speed)
- **`end_38.4k` Traj #2:** Score=2.555 (Spi=2.55/Gun=2.56) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=11200/14400/11200 | DPS=519 (TeamShred=12) | 5s=2703 | FEHP=13623 [S:13816/B:13626/G:13385] | SEHP=12678 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enduring Speed (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Colossus (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.230 (Spi=3.19/Gun=3.32) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/11200 | DPS=520 (TeamShred=15) | 5s=2682 | FEHP=22816 [S:22199/B:22830/G:23531] | SEHP=23044 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0629, AvgFloat=1800g): Spellbreaker (@43.2k, +4800, upg:Debuff Reducer) -> Bullet Resilience (@45.6k, +2400, sell:Battle Vest) -> Inhibitor (@51.2k, +5600, sell:Enchanter's Emblem)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +2.2% end / +0.0% curve vs Blind in `spirit_skew`):** Score=0.490 (Spi=0.49/Gun=0.49) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=106 (TeamShred=-0) | 5s=633 | FEHP=2260 [S:2260/B:2260/G:2260] | SEHP=2225 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Enchanter's Emblem (T2)
    Buy Order (Curve=0.1514, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Close Quarters (@2.4k, +800) -> Enchanter's Emblem (@4.0k, +1600) -> Melee Lifesteal (@4.8k, +800)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +7.9% end / +1.1% curve vs Blind in `spirit_skew`):** Score=1.402 (Spi=1.40/Gun=1.40) | Cost=14,400 | Sl=9 (Act=1) | W/V/S=1600/8000/4800 | DPS=236 (TeamShred=6) | 5s=1385 | FEHP=6738 [S:6738/B:6738/G:6738] | SEHP=5779 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0914, AvgFloat=667g): Sprint Boots* (@5.6k, +800) -> Enduring Speed (@6.4k, +800, upg:Sprint Boots) -> Spirit Resilience (@9.6k, +3200) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike) -> Cold Front (@14.4k, +1600)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +4.7% end / +3.8% curve vs Blind in `spirit_skew`):** Score=2.093 (Spi=2.09/Gun=2.09) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=6400/14400/4800 | DPS=336 (TeamShred=10) | 5s=1791 | FEHP=11241 [S:11241/B:11241/G:11241] | SEHP=9891 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Spellbreaker (T4)
    Buy Order (Curve=0.0846, AvgFloat=1029g): Escalating Resilience (@16.8k, +2400, upg:Extended Magazine) -> Point Blank (@19.2k, +2400, upg:Close Quarters) -> Debuff Reducer* (@20.8k, +1600) -> Spellbreaker (@25.6k, +4800, upg:Debuff Reducer)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +6.9% end / +5.3% curve vs Blind in `spirit_skew`):** Score=3.345 (Spi=3.35/Gun=3.35) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=493 (TeamShred=18) | 5s=2495 | FEHP=16934 [S:16934/B:16934/G:16934] | SEHP=13851 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0835, AvgFloat=500g): Mystic Expansion* (@26.4k, +800) -> Greater Expansion (@28.8k, +2400, upg:Mystic Expansion) -> Bullet Resilience (@32.0k, +3200) -> Stalker (@33.2k, +1200, sell:Extra Health) -> Scourge (@38.4k, +5200, sell:Melee Lifesteal+Cold Front)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +8.8% end / +5.9% curve vs Blind in `spirit_skew`):** Score=4.397 (Spi=4.40/Gun=4.40) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/12800 | DPS=530 (TeamShred=22) | 5s=2751 | FEHP=25109 [S:25109/B:25109/G:25109] | SEHP=21445 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0843, AvgFloat=1600g): Witchmail (@44.8k, +6400) -> Juggernaut (@49.6k, +4800, upg:Enduring Speed) -> Slowing Bullets* (@49.6k, +0, sell:Point Blank) -> Weighted Shots (@51.2k, +1600, upg:Slowing Bullets)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +0.4% end / -3.6% curve vs Blind in `gun_skew`):** Score=0.468 (Spi=0.47/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=1600/3200/0 | DPS=103 (TeamShred=-0) | 5s=620 | FEHP=1965 [S:1965/B:1965/G:1965] | SEHP=1893 | UltR=12.0m | ShredB=0%
    Items: Close Quarters (T1), Extended Magazine (T1), Battle Vest (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1409, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Close Quarters (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +12.0% end / +1.9% curve vs Blind in `gun_skew`):** Score=1.405 (Spi=1.41/Gun=1.41) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=4800/6400/3200 | DPS=225 (TeamShred=2) | 5s=1300 | FEHP=6329 [S:6329/B:6329/G:6329] | SEHP=5896 | UltR=12.0m | ShredB=0%
    Items: Close Quarters (T1), Monster Rounds (T1), Battle Vest (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0899, AvgFloat=800g): Bullet Resilience (@8.0k, +3200) -> Escalating Resilience (@10.4k, +2400, upg:Extended Magazine) -> Monster Rounds (@11.2k, +800) -> Spirit Strike* (@12.0k, +800) -> Spirit Snatch (@14.4k, +2400, upg:Spirit Strike)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +7.9% end / +6.7% curve vs Blind in `gun_skew`):** Score=2.218 (Spi=2.22/Gun=2.22) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=8000/12800/4800 | DPS=341 (TeamShred=21) | 5s=1831 | FEHP=11851 [S:11851/B:11851/G:11851] | SEHP=10881 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Buy Order (Curve=0.0877, AvgFloat=914g): Bullet Resist Shredder (@16.0k, +1600) -> Debuff Reducer (@17.6k, +1600) -> Hunter's Aura (@20.8k, +3200) -> Juggernaut (@25.6k, +4800, upg:Enduring Speed)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +10.1% end / +7.2% curve vs Blind in `gun_skew`):** Score=3.488 (Spi=3.49/Gun=3.49) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/14400/14400 | DPS=520 (TeamShred=41) | 5s=2650 | FEHP=16804 [S:16804/B:16804/G:16804] | SEHP=14810 | UltR=22.1m | ShredB=17%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0873, AvgFloat=900g): Stalker (@27.2k, +1600) -> Enchanter's Emblem (@28.8k, +1600) -> Mystic Expansion* (@29.2k, +400, sell:Close Quarters) -> Scourge (@35.2k, +6000, sell:Monster Rounds) -> Greater Expansion (@37.6k, +2400, upg:Mystic Expansion)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +9.6% end / +7.9% curve vs Blind in `gun_skew`):** Score=4.511 (Spi=4.51/Gun=4.51) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=6400/28800/12800 | DPS=515 (TeamShred=37) | 5s=2568 | FEHP=28210 [S:28210/B:28210/G:28210] | SEHP=25345 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Diviner's Kevlar (T4), Juggernaut (T4), Plated Armor (T4)
    Buy Order (Curve=0.0862, AvgFloat=2000g): Plated Armor (@43.2k, +5600, sell:Bullet Resist Shredder) -> Spirit Resilience (@45.6k, +2400, sell:Enchanter's Emblem) -> Diviner's Kevlar (@51.2k, +5600, sell:Stalker)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Spirit Snatch + Enchanter's Emblem (+Bullet Resilience) | -11.0% | Gun:+4.0% | -21.0% | -1.9% | +8.0k V, -4.8k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Stalker | +0.6% | binary | -9.1% | +6.2% | +8.0k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Stalker | -1.9% | Sus:-0.4% | -8.7% | +2.1% | +8.0k V | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Enchanter's Emblem + Stalker | -7.0% | Gun:-1.9% | -10.9% | -0.5% | +8.0k V | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Enchanter's Emblem + Stalker | -9.9% | Gun:-2.1% | -17.4% | +7.5% | +8.0k V | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Dispel Magic | T3 vit | Enchanter's Emblem + Stalker | -3.7% | binary | -10.4% | +1.9% | +8.0k V | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Stalker | -3.8% | binary | -8.7% | -1.3% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Enchanter's Emblem + Stalker | -4.9% | binary | -10.7% | -2.3% | +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Stalker + Bullet Resist Shredder | -6.4% | Sus:-4.9% | -8.7% | -3.3% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Greater Expansion | T3 spi | Stalker + Bullet Resist Shredder | -5.7% | binary | -15.0% | -0.9% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Stalker | -6.8% | binary | -10.3% | -7.1% | +8.0k V | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Stalker + Bullet Resist Shredder | -7.1% | binary | -14.6% | -1.8% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Stalker + Bullet Resist Shredder | -8.0% | Sus:-7.3% | -7.6% | -6.3% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Counterspell | T3 vit | Stalker + Battle Vest | -10.7% | Spi:-7.9% | -11.9% | -6.7% | +8.0k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Stalker + Bullet Resist Shredder | -8.9% | binary | -15.8% | -3.3% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Scourge | T4 spi | Escalating Resilience + Bullet Resilience | -5.5% | Spi:+4.2% | +16.3% | -15.8% | -8.0k W, -11.2k V, +11.2k S | 400 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Escalating Resilience + Bullet Resilience | -10.0% | Spi:+1.4% | -6.7% | -8.7% | -8.0k W | 400 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Return Fire | T2 vit | Enchanter's Emblem + Spirit Resilience (+Lifestrike) | -9.0% | Gun:+0.7% | +2.2% | -20.4% | OK | 400 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Battle Vest + Weighted Shots (+Point Blank) | +0.7% | binary | +1.6% | -1.2% | OK | 400 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Warp Stone | T3 vit | Spirit Resilience + Weighted Shots (+Hunter's Aura) | -9.9% | Gun:-0.1% | -3.1% | -11.8% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Witchmail | T4 vit | Escalating Resilience + Bullet Resilience | -11.3% | Spi:-0.1% | -2.4% | -16.4% | -8.0k W | 400 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Greater Expansion | T3 spi | Escalating Resilience | -0.5% | binary | -4.1% | -2.0% | -8.0k W, +8.0k S | 400 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Escalating Resilience | -2.0% | Sus:-1.2% | +3.3% | -4.3% | -8.0k W, +8.0k S | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Healbane | T2 vit | Battle Vest + Weighted Shots (+Point Blank) | -2.3% | Sus:-1.5% | +2.3% | -7.1% | OK | 400 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Weighted Shots | -2.6% | binary | -11.6% | +6.8% | -8.0k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Counterspell | T3 vit | Escalating Resilience + Bullet Resilience (+Greater Expansion) | -11.0% | Spi:-3.0% | -3.0% | -20.8% | -8.0k W, +8.0k S | 400 | -4.51% (12.2%) | Skill-check parry cleanse |
| Toxic Bullets | T3 wea | Escalating Resilience | -3.4% | Sus:-3.0% | +2.8% | -6.5% | OK | 400 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Escalating Resilience | -3.0% | binary | -3.0% | -1.0% | -8.0k W, +8.0k S | 400 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Focus Lens | T4 spi | Escalating Resilience + Bullet Resilience | -11.3% | Spi:-3.9% | +12.5% | -25.0% | -8.0k W, -11.2k V, +11.2k S | 400 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Metal Skin | T3 vit | Escalating Resilience + Spirit Resilience (+Hunter's Aura) | -13.0% | Gun:-3.9% | -4.6% | -8.4% | OK | 400 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Bullet Resist Shredder + Weighted Shots (+Point Blank) | -4.0% | binary | -4.6% | -4.3% | OK | 400 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Plated Armor | T4 vit | Escalating Resilience + Spirit Resilience | -12.0% | Gun:-4.1% | -8.3% | -10.1% | -8.0k W | 400 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Majestic Leap | T3 vit | Escalating Resilience | -4.2% | binary | -8.0% | -0.9% | -8.0k W | 400 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Bullet Resist Shredder + Escalating Resilience (+Bullet Resist Shredder) | -5.0% | binary | -5.0% | -4.3% | -8.0k W, +8.0k S | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Escalating Resilience | -5.0% | binary | -7.7% | -5.1% | -8.0k W | 400 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Unstoppable | T4 vit | Bullet Resilience + Weighted Shots | -6.1% | binary | -8.8% | -10.7% | -8.0k W | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Spirit Resilience + Weighted Shots | -12.7% | Gun:-7.3% | -9.6% | -12.5% | -8.0k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Escalating Resilience + Weighted Shots | -7.9% | Sus:-7.4% | -3.5% | -7.2% | OK | 400 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Escalating Resilience + Bullet Resilience | -16.3% | Spi:-8.2% | -1.5% | -23.7% | +11.2k W, -11.2k V | 400 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Spirit Resilience + Bullet Resilience | -10.6% | binary | +1.4% | -21.8% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Escalating Resilience + Weighted Shots | -10.7% | binary | -16.8% | -6.4% | -8.0k W, +11.2k S | 400 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Bullet Resilience + Weighted Shots | -10.7% | binary | -11.4% | -12.9% | -8.0k W | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Escalating Resilience + Weighted Shots | -12.7% | binary | -15.7% | -7.8% | -8.0k W, +16.0k V | 400 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Escalating Resilience + Weighted Shots | -17.2% | binary | -21.1% | -9.7% | -8.0k W, +11.2k S | 400 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Escalating Resilience + Weighted Shots | -17.2% | binary | -21.1% | -9.7% | -8.0k W, +11.2k S | 400 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Escalating Resilience + Weighted Shots | -19.2% | binary | -25.3% | -9.7% | -8.0k W, +11.2k S | 400 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -0.3% | Spi:+3.6% | -3.6% | +17.9% | -11.2k W, +16.0k V | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -1.2% | Spi:+2.3% | +0.4% | +5.7% | -11.2k W, +16.0k V | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Plated Armor | T4 vit | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -3.5% | Gun:+1.5% | -4.7% | +14.5% | -11.2k W, +16.0k V | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Debuff Reducer | T2 vit | Enduring Speed | -0.2% | binary | -0.9% | +3.4% | OK | 800 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Enchanter's Emblem | -3.8% | Gun:-0.6% | -0.1% | -3.5% | OK | 800 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Greater Expansion + Enduring Speed (+Greater Expansion) | -1.5% | Sus:-0.7% | +0.8% | -1.4% | OK | 800 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Superior Duration | T3 spi | Hunter's Aura | -2.2% | binary | -3.6% | -1.6% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Decay | T3 spi | Hunter's Aura | -3.3% | Sus:-2.5% | +1.2% | -5.4% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Hunter's Aura | -3.0% | Sus:-2.6% | +0.8% | -7.1% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Warp Stone | T3 vit | Greater Expansion + Enchanter's Emblem (+Bullet Resist Shredder) | -8.4% | Gun:-2.7% | +2.2% | -2.0% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Battle Vest + Hunter's Aura (+Debuff Reducer) | -6.5% | Spi:-2.7% | -6.5% | -8.5% | -11.2k W | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Unstoppable | T4 vit | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -2.8% | binary | -2.3% | +5.8% | -11.2k W, +16.0k V | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Stamina Mastery | T3 vit | Hunter's Aura + Enduring Speed (+Debuff Reducer) | -3.2% | binary | -6.3% | -2.2% | -11.2k W | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Dispel Magic | T3 vit | Hunter's Aura | -3.5% | binary | -6.7% | +1.3% | -11.2k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Indomitable | T4 vit | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -3.7% | binary | -3.5% | +7.2% | -11.2k W, +16.0k V | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Inhibitor | T4 vit | Enchanter's Emblem + Scourge (+Bullet Resist Shredder) | -9.4% | Gun:-3.9% | -11.6% | -8.4% | +16.0k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -4.3% | Sus:-3.9% | +9.1% | -4.9% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -4.1% | binary | -0.5% | -2.4% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Majestic Leap | T3 vit | Hunter's Aura + Enduring Speed (+Debuff Reducer) | -4.3% | binary | -7.1% | +1.6% | -11.2k W | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Focus Lens | T4 spi | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -4.7% | Spi:-4.5% | +12.7% | -5.5% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Metal Skin | T3 vit | Greater Expansion + Enduring Speed (+Bullet Resist Shredder) | -10.0% | Gun:-4.7% | -3.7% | +10.7% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Hunter's Aura + Enduring Speed (+Lifestrike) | -5.0% | binary | -6.4% | -3.1% | -11.2k W | 800 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Divine Barrier | T4 vit | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -5.0% | binary | -3.5% | +3.4% | -11.2k W, +16.0k V | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Knockdown | T3 spi | Greater Expansion + Hunter's Aura (+Greater Expansion) | -5.6% | binary | -5.8% | -5.3% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -8.5% | Spi:-7.6% | -2.6% | -3.5% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -7.7% | binary | +2.8% | -5.0% | -11.2k W, +16.0k V | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -12.1% | binary | -3.3% | -7.4% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -12.1% | binary | -3.3% | -7.4% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Greater Expansion + Hunter's Aura (+Bullet Resist Shredder) | -14.2% | binary | -8.5% | -7.4% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -6.9% | Gun:+5.0% | -2.6% | -2.1% | -8.0k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Battle Vest + Colossus (+Enchanter's Emblem) | -6.1% | Spi:+3.3% | -0.0% | -12.7% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Scourge | T4 spi | Battle Vest + Colossus (+Enchanter's Emblem) | -5.6% | Spi:+1.1% | +19.3% | -13.5% | -22.4k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Compress Cooldown | -2.3% | Sus:-1.6% | +1.2% | +0.8% | -8.0k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Enduring Speed + Spellbreaker (+Enchanter's Emblem) | -2.2% | binary | +0.8% | -5.7% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Warp Stone | T3 vit | Spellbreaker (+Debuff Reducer) | -9.6% | Gun:-2.4% | +0.3% | -14.0% | -22.4k V | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Return Fire | T2 vit | Greater Expansion + Compress Cooldown (+Greater Expansion) | -3.7% | Gun:-2.6% | -1.8% | +3.6% | -8.0k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Inhibitor | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -8.5% | Gun:-3.3% | +1.4% | -9.8% | -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Metal Skin | T3 vit | Spellbreaker (+Debuff Reducer) | -13.3% | Gun:-4.1% | -5.5% | -9.2% | -22.4k V | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Greater Expansion + Compress Cooldown (+Greater Expansion) | -4.8% | binary | -0.8% | +0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Battle Vest + Compress Cooldown | -5.2% | binary | -2.8% | +0.3% | -8.0k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Indomitable | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -5.4% | binary | +0.0% | -11.9% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Debuff Reducer | T2 vit | Spellbreaker (+Lifestrike) | -5.6% | binary | +2.2% | -14.6% | -22.4k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Transcendent Cooldown | T4 spi | Spellbreaker + upg:Compress Cooldown (+Debuff Reducer) | -5.9% | binary | +5.1% | -15.0% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Superior Duration | T3 spi | Battle Vest + Compress Cooldown | -6.0% | binary | +1.0% | -4.9% | -22.4k V | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Battle Vest + Compress Cooldown | -6.0% | binary | -3.3% | -6.1% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Counterspell | T3 vit | Battle Vest + Compress Cooldown | -8.2% | Spi:-6.1% | -2.8% | -6.6% | -8.0k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Divine Barrier | T4 vit | Colossus + Compress Cooldown (+Enchanter's Emblem) | -6.4% | binary | -5.5% | -6.1% | -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Majestic Leap | T3 vit | Battle Vest + Compress Cooldown | -7.0% | binary | -3.6% | -3.1% | -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Toxic Bullets | T3 wea | Hunter's Aura + Compress Cooldown | -7.7% | Sus:-7.4% | -1.9% | -6.4% | -8.0k S | 1600 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Battle Vest + Compress Cooldown | -8.2% | Sus:-7.6% | +7.3% | -8.8% | -22.4k V | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Focus Lens | T4 spi | Battle Vest + Colossus (+Enchanter's Emblem) | -12.5% | Spi:-7.9% | +10.9% | -21.8% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Knockdown | T3 spi | Battle Vest + Compress Cooldown | -9.1% | binary | -2.0% | -8.8% | -22.4k V | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Battle Vest + Colossus (+Enchanter's Emblem) | -14.9% | Spi:-9.4% | -1.8% | -20.5% | +11.2k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Crippling Headshot | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -9.7% | Sus:-9.4% | +16.8% | -22.6% | +11.2k W, -22.4k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Phantom Strike | T4 vit | Colossus + Compress Cooldown (+Enchanter's Emblem) | -10.7% | binary | +2.7% | -13.6% | -8.0k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Colossus + Compress Cooldown (+Enchanter's Emblem) | -15.6% | binary | -4.1% | -16.4% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Colossus + Compress Cooldown (+Enchanter's Emblem) | -15.6% | binary | -4.1% | -16.4% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Colossus + Compress Cooldown (+Enchanter's Emblem) | -16.9% | binary | -9.0% | -16.4% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |