# Deadlock Patch 5044 Decision Dossier: Billy (Solver v8.4 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v8.4.1 Physics & Continuous-Progression Architecture (True 6v6 + Component-Stepped Buy Curves)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Continuous Soul-Curve & Component-Stepping Optimization:** Evaluates every phase transition across exact intermediate soul grids (`800g..51.2k`) via precedence-DAG buy-order DP with automatic zero-sell-loss intermediate component stepping (`*`) and universal sawtooth cash-float accounting, eliminating 5-checkpoint teleportation blind spots.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and empirical match-reach phase weights.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.442 (Spi=0.44/Gun=0.44) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=116 (TeamShred=1) | 5s=729 | FEHP=1656 [S:1657/B:1656/G:1653] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.457 (Spi=0.45/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=111 (TeamShred=1) | 5s=712 | FEHP=1891 [S:1843/B:1891/G:1948] | SEHP=1850 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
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
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0919` (+9.1% vs Phantom_Cluster0_Bashdown, +6.2% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.480 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/3200/800 | DPS=107 (TeamShred=1) | 5s=644 | FEHP=1996 [S:1994/B:1996/G:1998] | SEHP=1947 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Enduring Speed (T2)
    Buy Order (Curve=0.1505, AvgFloat=0g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Melee Lifesteal (@2.4k, +800) -> Sprint Boots* (@3.2k, +800) -> Enduring Speed (@4.0k, +800, upg:Sprint Boots) -> Spirit Strike (@4.8k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.227 (Spi=1.24/Gun=1.22) | Cost=13,600 | Sl=9 (Act=0) | W/V/S=2400/6400/4800 | DPS=250 (TeamShred=6) | 5s=1480 | FEHP=5217 [S:5285/B:5218/G:5132] | SEHP=4534 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3)
    Buy Order (Curve=0.0884, AvgFloat=533g): Battle Vest (@6.4k, +1600) -> Enchanter's Emblem (@8.0k, +1600) -> Spirit Snatch (@10.4k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@12.0k, +1600) -> Stalker (@13.6k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.988 (Spi=1.97/Gun=2.03) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=8000/11200/4800 | DPS=337 (TeamShred=16) | 5s=1831 | FEHP=10149 [S:10022/B:10155/G:10289] | SEHP=9412 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Buy Order (Curve=0.0806, AvgFloat=629g): Escalating Resilience (@16.0k, +2400, upg:Extended Magazine) -> Spirit Resilience (@19.2k, +3200) -> Bullet Resilience (@22.0k, +2800, sell:Extra Health) -> Debuff Reducer (@23.2k, +1200, sell:Melee Lifesteal) -> Hunter's Aura (@25.6k, +2400, sell:Battle Vest)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.956 (Spi=2.97/Gun=2.96) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=8000/17600/11200 | DPS=461 (TeamShred=23) | 5s=2417 | FEHP=16808 [S:17393/B:16794/G:16132] | SEHP=15543 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0751, AvgFloat=1800g): Scourge (@32.0k, +6400) -> Battle Vest (@33.6k, +1600) -> Spellbreaker (@38.4k, +4800, upg:Debuff Reducer)
- **`end_38.4k` Traj #2:** Score=2.960 (Spi=2.87/Gun=3.14) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=8000/17600/11200 | DPS=463 (TeamShred=23) | 5s=2431 | FEHP=16781 [S:15778/B:16765/G:18012] | SEHP=15614 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.970 (Spi=3.94/Gun=4.03) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=2) | W/V/S=6400/28800/12800 | DPS=452 (TeamShred=22) | 5s=2371 | FEHP=27486 [S:27649/B:27494/G:27275] | SEHP=24355 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0749, AvgFloat=1700g): Juggernaut (@43.2k, +4800, upg:Enduring Speed) -> Greater Expansion (@45.6k, +2400, sell:Bullet Resist Shredder) -> Colossus (@51.2k, +5600, sell:Stalker)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (4 AP) -> Bashdown T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Chain Gang T2 (14 AP) -> Chain Gang T3 (19 AP) -> Rising Ram T1 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1193`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R0/CG1 @6AP]):** Score=0.503 (Spi=0.51/Gun=0.50) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=102 (TeamShred=1) | 5s=585 | FEHP=1893 [S:1892/B:1893/G:1895] | SEHP=1752 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2)
    Buy Order (Curve=0.1579, AvgFloat=133g): Extra Health (@0.8k, +800) -> Extended Magazine (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Spirit Strike (@4.0k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R0/CG2 @17AP]):** Score=1.537 (Spi=1.52/Gun=1.56) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=800/8800/4000 | DPS=193 (TeamShred=6) | 5s=1095 | FEHP=6330 [S:6221/B:6332/G:6456] | SEHP=4959 | UltR=14.4m | ShredB=0%
    Items: Mystic Expansion (T1), Extra Health (T1), Extended Magazine (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Buy Order (Curve=0.1073, AvgFloat=733g): Bullet Resilience (@7.2k, +3200) -> Spirit Snatch (@9.6k, +2400, upg:Spirit Strike) -> Enchanter's Emblem (@11.2k, +1600) -> Debuff Reducer (@12.8k, +1600) -> Mystic Expansion (@13.6k, +800)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.733 (Spi=2.75/Gun=2.74) | Cost=23,200 | Sl=10 (Act=0) | W/V/S=3200/13600/6400 | DPS=276 (TeamShred=8) | 5s=1517 | FEHP=10310 [S:10389/B:10312/G:10212] | SEHP=8871 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.1122, AvgFloat=914g): Greater Expansion (@16.0k, +2400, upg:Mystic Expansion) -> Spirit Resilience (@19.2k, +3200) -> Battle Vest (@20.8k, +1600) -> Escalating Resilience (@23.2k, +2400, upg:Extended Magazine)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.855 (Spi=4.76/Gun=5.08) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=4800/24000/9600 | DPS=395 (TeamShred=16) | 5s=2054 | FEHP=18149 [S:17362/B:18145/G:19102] | SEHP=14981 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
    Buy Order (Curve=0.1204, AvgFloat=1100g): Colossus (@28.8k, +5600, upg:Extra Health) -> Stalker (@30.4k, +1600) -> Compress Cooldown* (@32.0k, +1600) -> Juggernaut (@36.8k, +4800, upg:Enduring Speed) -> Superior Cooldown (@38.4k, +1600, upg:Compress Cooldown)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.608 (Spi=6.62/Gun=6.65) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/33600/9600 | DPS=435 (TeamShred=35) | 5s=2301 | FEHP=26566 [S:26449/B:26616/G:26617] | SEHP=22167 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.1246, AvgFloat=1900g): Spellbreaker (@43.2k, +4800, upg:Debuff Reducer) -> Witchmail (@48.8k, +5600, sell:Enchanter's Emblem) -> Hunter's Aura (@51.2k, +2400, sell:Stalker)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Blasted T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0866`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.463 (Spi=0.47/Gun=0.46) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=2400/1600/800 | DPS=117 (TeamShred=1) | 5s=728 | FEHP=1818 [S:1820/B:1818/G:1816] | SEHP=1766 | UltR=12.0m | ShredB=6%
    Items: Spirit Strike (T1), Extra Health (T1), Sprint Boots (T1), Close Quarters (T1), Stalker (T2)
    Buy Order (Curve=0.1510, AvgFloat=133g): Close Quarters (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Spirit Strike (@2.4k, +800) -> Stalker (@4.0k, +1600) -> Sprint Boots (@4.8k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.206 (Spi=1.21/Gun=1.21) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/4800/4800 | DPS=295 (TeamShred=4) | 5s=1669 | FEHP=4618 [S:4573/B:4622/G:4663] | SEHP=4288 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Point Blank (T3)
    Buy Order (Curve=0.0816, AvgFloat=533g): Enduring Speed (@5.6k, +800, upg:Sprint Boots) -> Melee Lifesteal (@6.4k, +800) -> Battle Vest (@8.0k, +1600) -> Spirit Snatch (@10.4k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@12.0k, +1600) -> Point Blank (@14.4k, +2400, upg:Close Quarters)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.819 (Spi=1.81/Gun=1.83) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=12800/6400/4800 | DPS=419 (TeamShred=10) | 5s=2210 | FEHP=7776 [S:7677/B:7782/G:7884] | SEHP=7584 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Buy Order (Curve=0.0748, AvgFloat=857g): Hunter's Aura (@17.6k, +3200) -> Spirit Resilience (@20.8k, +3200) -> Escalating Resilience (@23.6k, +2800, sell:Extra Health) -> Swift Striker (@24.8k, +1200, sell:Melee Lifesteal)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.595 (Spi=2.57/Gun=2.65) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/14400/11200 | DPS=501 (TeamShred=12) | 5s=2619 | FEHP=14291 [S:14013/B:14301/G:14606] | SEHP=14097 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0681, AvgFloat=1600g): Enchanter's Emblem (@26.4k, +1600) -> Debuff Reducer (@28.0k, +1600) -> Scourge (@33.6k, +5600, sell:Stalker) -> Juggernaut (@38.4k, +4800, upg:Enduring Speed)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.230 (Spi=3.19/Gun=3.32) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/11200 | DPS=520 (TeamShred=15) | 5s=2682 | FEHP=22816 [S:22199/B:22830/G:23531] | SEHP=23044 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0633, AvgFloat=1700g): Spellbreaker (@43.2k, +4800, upg:Debuff Reducer) -> Bullet Resilience (@45.6k, +2400, sell:Battle Vest) -> Inhibitor (@51.2k, +5600, sell:Enchanter's Emblem)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +1.1% end / +0.1% curve vs Blind in `spirit_skew`):** Score=0.485 (Spi=0.49/Gun=0.48) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=110 (TeamShred=-0) | 5s=635 | FEHP=2007 [S:2006/B:2008/G:2010] | SEHP=1958 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Enduring Speed (T2)
    Buy Order (Curve=0.1507, AvgFloat=0g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Melee Lifesteal (@2.4k, +800) -> Sprint Boots* (@3.2k, +800) -> Enduring Speed (@4.0k, +800, upg:Sprint Boots) -> Close Quarters (@4.8k, +800)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +3.9% end / +0.4% curve vs Blind in `spirit_skew`):** Score=1.299 (Spi=1.30/Gun=1.30) | Cost=14,400 | Sl=9 (Act=0) | W/V/S=3200/8000/3200 | DPS=210 (TeamShred=6) | 5s=1228 | FEHP=6424 [S:6424/B:6424/G:6424] | SEHP=5570 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Slowing Bullets (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0915, AvgFloat=733g): Enchanter's Emblem (@6.4k, +1600) -> Spirit Resilience (@9.6k, +3200) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike) -> Slowing Bullets (@14.4k, +1600)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +5.4% end / +1.7% curve vs Blind in `spirit_skew`):** Score=2.068 (Spi=2.07/Gun=2.07) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=7200/13600/4800 | DPS=356 (TeamShred=9) | 5s=1900 | FEHP=10307 [S:10307/B:10307/G:10307] | SEHP=8997 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Weighted Shots (T3), Colossus (T4)
    Buy Order (Curve=0.0829, AvgFloat=1257g): Weighted Shots (@16.0k, +1600, upg:Slowing Bullets) -> Bullet Resist Shredder (@17.6k, +1600) -> Escalating Resilience (@20.0k, +2400, upg:Extended Magazine) -> Colossus (@25.6k, +5600, upg:Extra Health)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +2.8% end / +5.2% curve vs Blind in `spirit_skew`):** Score=3.069 (Spi=3.07/Gun=3.07) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=11200/22400/4800 | DPS=468 (TeamShred=13) | 5s=2410 | FEHP=16209 [S:16209/B:16209/G:16209] | SEHP=14257 | UltR=17.0m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Weighted Shots (T3), Colossus (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0785, AvgFloat=900g): Swift Striker (@27.2k, +1600) -> Debuff Reducer* (@28.8k, +1600) -> Spellbreaker (@33.6k, +4800, upg:Debuff Reducer) -> Lifestrike (@36.0k, +2400, upg:Melee Lifesteal) -> Point Blank (@38.4k, +2400, upg:Close Quarters)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +0.5% end / +1.9% curve vs Blind in `spirit_skew`):** Score=3.956 (Spi=3.96/Gun=3.96) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=2) | W/V/S=6400/30400/11200 | DPS=490 (TeamShred=16) | 5s=2628 | FEHP=26222 [S:26222/B:26222/G:26222] | SEHP=23277 | UltR=17.0m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Weighted Shots (T3), Scourge (T4), Colossus (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0758, AvgFloat=1700g): Bullet Resilience (@40.8k, +2400, sell:Enduring Speed) -> Scourge (@46.4k, +5600, sell:Swift Striker) -> Witchmail (@51.2k, +4800, sell:Point Blank)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -1.5% end / -0.9% curve vs Blind in `gun_skew`):** Score=0.473 (Spi=0.48/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=100 (TeamShred=-0) | 5s=597 | FEHP=2096 [S:2039/B:2096/G:2165] | SEHP=1993 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1492, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +9.2% end / +4.1% curve vs Blind in `gun_skew`):** Score=1.318 (Spi=1.32/Gun=1.32) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=4800/8000/800 | DPS=207 (TeamShred=3) | 5s=1150 | FEHP=6309 [S:6309/B:6309/G:6309] | SEHP=5900 | UltR=12.0m | ShredB=6%
    Items: Spirit Strike (T1), Extra Health (T1), Melee Lifesteal (T1), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0925, AvgFloat=733g): Melee Lifesteal (@5.6k, +800) -> Bullet Resilience (@8.8k, +3200) -> Stalker (@10.4k, +1600) -> Escalating Resilience (@12.8k, +2400, upg:Extended Magazine) -> Spirit Strike (@13.6k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +6.7% end / +2.9% curve vs Blind in `gun_skew`):** Score=2.187 (Spi=2.19/Gun=2.19) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=8000/12800/4800 | DPS=345 (TeamShred=21) | 5s=1865 | FEHP=11906 [S:11906/B:11906/G:11906] | SEHP=11268 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Buy Order (Curve=0.0869, AvgFloat=914g): Spirit Snatch (@16.0k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@17.6k, +1600) -> Hunter's Aura (@20.8k, +3200) -> Juggernaut (@25.6k, +4800, upg:Enduring Speed)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +9.0% end / +6.8% curve vs Blind in `gun_skew`):** Score=3.214 (Spi=3.21/Gun=3.21) | Cost=36,800 (+1,200 loss) | Sl=11 (Act=1) | W/V/S=6400/22400/8000 | DPS=372 (TeamShred=25) | 5s=1976 | FEHP=20376 [S:20376/B:20376/G:20376] | SEHP=18708 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4)
    Buy Order (Curve=0.0834, AvgFloat=1200g): Debuff Reducer (@27.2k, +1600) -> Spirit Resilience (@30.4k, +3200) -> Greater Expansion (@33.2k, +2800, sell:Melee Lifesteal) -> Colossus (@38.0k, +4800, upg:Extra Health, sell:Stalker)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +1.4% end / +5.1% curve vs Blind in `gun_skew`):** Score=4.113 (Spi=4.11/Gun=4.11) | Cost=48,000 (+2,800 loss) | Sl=12 (Act=1) | W/V/S=16000/24000/8000 | DPS=512 (TeamShred=36) | 5s=2617 | FEHP=23941 [S:23941/B:23941/G:23941] | SEHP=21961 | UltR=22.1m | ShredB=26%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)
    Buy Order (Curve=0.0810, AvgFloat=1600g): Melee Charge* (@39.6k, +1600) -> Crushing Fists (@44.4k, +4800, upg:Melee Charge) -> Spellbreaker (@49.2k, +4800, upg:Debuff Reducer) -> Weighted Shots (@50.8k, +1600, sell:Spirit Resilience)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -4.1% | Gun:+0.5% | -0.3% | -5.3% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Stalker | +0.3% | binary | -9.6% | +6.1% | +8.0k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Stalker | -2.0% | Sus:-0.5% | -8.9% | +2.0% | +8.0k V | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Enchanter's Emblem + Stalker | -7.2% | Gun:-2.3% | -11.5% | -0.4% | +8.0k V | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Enchanter's Emblem + Stalker | -10.2% | Gun:-2.4% | -17.7% | +7.6% | +8.0k V | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Stalker | -3.9% | binary | -8.9% | -1.3% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Enchanter's Emblem + Stalker | -4.0% | binary | -11.0% | +1.9% | +8.0k V | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Bullet Resist Shredder + Stalker | -6.4% | Sus:-4.8% | -8.6% | -3.4% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Enchanter's Emblem + Stalker | -5.2% | binary | -11.2% | -2.3% | +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Greater Expansion | T3 spi | Bullet Resist Shredder + Stalker | -6.0% | binary | -15.4% | -1.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Superior Duration | T3 spi | Bullet Resist Shredder + Stalker | -7.2% | binary | -15.0% | -1.8% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Stalker | -8.0% | binary | -11.1% | -7.2% | +8.0k V | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Counterspell | T3 vit | Battle Vest + Stalker | -11.0% | Spi:-8.1% | -12.4% | -6.7% | +8.0k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Toxic Bullets | T3 wea | Enchanter's Emblem + Bullet Resist Shredder | -9.8% | Sus:-9.1% | +2.7% | -15.3% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Bullet Resist Shredder + Stalker | -9.2% | binary | -16.3% | -3.3% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Scourge | T4 spi | Hunter's Aura + Bullet Resilience | -5.9% | Spi:+3.8% | +14.1% | -19.4% | -8.0k W, -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Witchmail | T4 vit | Hunter's Aura + Bullet Resilience | -11.7% | Spi:-0.2% | -4.1% | -19.8% | -8.0k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Warp Stone | T3 vit | Spirit Resilience | -8.4% | Gun:-1.1% | +0.4% | -14.1% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Hunter's Aura | -2.7% | Sus:-1.8% | +1.4% | -7.2% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Healbane | T2 vit | Debuff Reducer | -2.8% | Sus:-2.0% | +0.9% | -5.7% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Debuff Reducer | -3.4% | Gun:-2.2% | -1.6% | -3.1% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Greater Expansion | T3 spi | Hunter's Aura | -2.5% | binary | -6.6% | -4.9% | -8.0k W, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Bullet Resilience + Escalating Resilience + upg:Debuff Reducer (+Extended Magazine) | -14.2% | Spi:-2.9% | -7.2% | -15.0% | -8.0k W | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Toxic Bullets | T3 wea | Hunter's Aura | -3.9% | Sus:-3.5% | +1.1% | -9.3% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Hunter's Aura | -3.6% | binary | -9.5% | -0.1% | -8.0k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Focus Lens | T4 spi | Hunter's Aura + Bullet Resilience | -11.4% | Spi:-3.8% | +9.8% | -27.2% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Counterspell | T3 vit | Bullet Resilience | -8.8% | Spi:-4.0% | +1.1% | -18.3% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Superior Duration | T3 spi | Hunter's Aura | -4.1% | binary | -5.8% | -3.8% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Slowing Hex | T2 spi | Debuff Reducer | -4.5% | binary | -0.2% | -8.5% | -11.2k V | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Spirit Resilience | -13.4% | Gun:-4.6% | -6.3% | -9.6% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Hunter's Aura | -5.1% | binary | -10.2% | -4.0% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Plated Armor | T4 vit | Hunter's Aura + Spirit Resilience | -13.1% | Gun:-5.7% | -10.6% | -12.3% | -8.0k W | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Knockdown | T3 spi | Hunter's Aura | -6.1% | binary | -7.4% | -7.2% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Hunter's Aura | -6.8% | binary | -10.2% | -7.9% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Silencer | T4 wea | Hunter's Aura + Bullet Resilience | -16.5% | Spi:-8.2% | -3.4% | -26.7% | +11.2k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Inhibitor | T4 vit | Hunter's Aura + Spirit Resilience | -11.0% | Gun:-8.5% | -6.5% | -15.6% | -8.0k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Hunter's Aura + Spirit Resilience | -11.4% | Sus:-10.9% | +7.8% | -25.1% | +11.2k W, -11.2k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Spirit Resilience + Bullet Resilience | -11.3% | binary | +1.3% | -23.1% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Unstoppable | T4 vit | Spirit Resilience + Escalating Resilience + upg:Debuff Reducer (+Extended Magazine) | -11.4% | binary | -4.9% | -19.9% | -8.0k W | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Transcendent Cooldown | T4 spi | Hunter's Aura + Spirit Resilience | -12.0% | binary | -1.0% | -24.4% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Spirit Resilience + Bullet Resilience | -12.0% | binary | +1.6% | -26.0% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Spirit Resilience + Bullet Resilience | -13.5% | binary | +10.8% | -32.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Hunter's Aura + Spirit Resilience | -18.1% | binary | -6.1% | -27.1% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Hunter's Aura + Spirit Resilience | -18.1% | binary | -6.1% | -27.1% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Hunter's Aura + Spirit Resilience | -20.1% | binary | -11.2% | -27.1% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Plated Armor | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -4.4% | Gun:+3.2% | -1.8% | -5.3% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Inhibitor | T4 vit | Spirit Resilience + Spellbreaker (+Debuff Reducer) | -9.1% | Gun:+0.1% | +3.9% | -20.9% | OK | 1600 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Witchmail | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -2.1% | Spi:-0.4% | +3.3% | -12.0% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Healbane | T2 vit | Battle Vest | -2.3% | Sus:-1.4% | +1.5% | -7.2% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Spellbreaker | -2.1% | binary | +1.7% | -9.6% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Spirit Resilience | -7.7% | Gun:-2.2% | +0.6% | -11.1% | OK | 1600 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Indomitable | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -5.1% | binary | -0.8% | -11.8% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Crippling Headshot | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -5.6% | Sus:-5.1% | +11.8% | -21.3% | +11.2k W, -16.0k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -5.4% | binary | +2.5% | -18.6% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Slowing Hex | T2 spi | Battle Vest | -5.4% | binary | -1.6% | -8.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Warp Stone | T3 vit | Spellbreaker | -11.6% | Gun:-6.1% | -1.1% | -17.8% | -16.0k V | 800 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Greater Expansion | T3 spi | Spellbreaker | -6.5% | binary | -0.7% | -20.1% | -16.0k V | 800 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Focus Lens | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -5.2% | Spi:-6.5% | +15.9% | -20.8% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Divine Barrier | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -6.6% | binary | -0.6% | -14.8% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -8.1% | binary | +6.7% | -21.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Dispel Magic | T3 vit | Spellbreaker | -8.5% | binary | -0.3% | -15.1% | -16.0k V | 800 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Scourge | -9.6% | Sus:-8.6% | -10.6% | -11.8% | -11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Debuff Reducer | T2 vit | Spellbreaker | -8.6% | binary | +0.0% | -17.5% | -16.0k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Toxic Bullets | T3 wea | Spellbreaker | -9.2% | Sus:-8.8% | +8.0% | -23.2% | +11.2k W, -16.0k V | 800 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Metal Skin | T3 vit | Spellbreaker | -16.0% | Gun:-9.0% | -6.4% | -13.1% | -16.0k V | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Silencer | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -9.2% | Spi:-9.9% | +0.8% | -19.9% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Superior Duration | T3 spi | Spellbreaker | -10.1% | binary | +0.3% | -19.3% | -16.0k V | 800 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Spellbreaker | -10.9% | binary | -1.1% | -22.0% | -16.0k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Spellbreaker | -11.0% | binary | -1.1% | -18.9% | -16.0k V | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Scourge | -12.5% | binary | -18.3% | -11.9% | -11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Ethereal Shift | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -12.9% | binary | -0.4% | -23.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -12.9% | binary | -0.4% | -23.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Counterspell | T3 vit | Spellbreaker | -11.9% | Spi:-14.7% | -0.7% | -22.2% | -16.0k V | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Cursed Relic | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -14.9% | binary | -5.7% | -23.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.2% | Spi:+7.5% | -0.2% | -0.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut + Stalker (+Enduring Speed) | -2.6% | Spi:+5.7% | -6.3% | -6.3% | -4.8k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Scourge | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -2.6% | Spi:+3.2% | +14.1% | -6.5% | -4.8k W, -22.4k V, +16.0k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Stalker | -2.4% | Sus:-1.6% | -8.9% | -0.1% | -4.8k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Superior Cooldown | -2.3% | binary | -3.9% | +6.8% | -8.0k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Plated Armor | T4 vit | Colossus + Enchanter's Emblem (+Extra Health) | -11.4% | Gun:-2.4% | -5.8% | -11.5% | OK | 800 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.6% | binary | +2.1% | -9.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Superior Duration | T3 spi | Superior Cooldown | -3.2% | binary | -0.1% | +2.1% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Return Fire | T2 vit | Stalker | -4.5% | Gun:-3.4% | -12.2% | +2.0% | -4.8k W | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Superior Cooldown | -4.0% | Sus:-3.7% | +6.7% | -2.7% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Warp Stone | T3 vit | Superior Cooldown | -5.8% | Gun:-3.9% | -4.8% | +3.2% | -8.0k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Superior Cooldown | -4.7% | Sus:-4.1% | +6.1% | -1.2% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Superior Cooldown | -8.9% | Gun:-4.9% | -8.5% | +8.7% | -8.0k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Stalker | -5.0% | binary | -10.9% | -0.8% | -4.8k W, +11.2k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Superior Cooldown | -5.3% | binary | -4.8% | +1.9% | -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Superior Cooldown | -5.4% | binary | -4.8% | -1.4% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Superior Cooldown | -5.7% | binary | -3.0% | -1.1% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Juggernaut + Stalker (+Enduring Speed) | -10.5% | Spi:-5.7% | -4.0% | -15.1% | +8.0k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Juggernaut + Stalker (+Enduring Speed) | -6.0% | binary | -12.0% | -5.3% | -4.8k W | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Counterspell | T3 vit | Superior Cooldown | -6.2% | Spi:-6.1% | -3.8% | -1.7% | -8.0k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Focus Lens | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -10.4% | Spi:-6.8% | +5.5% | -17.0% | -4.8k W, -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Divine Barrier | T4 vit | Juggernaut + Stalker (+Enduring Speed) | -7.5% | binary | -11.7% | -9.3% | -4.8k W | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Crippling Headshot | T4 wea | Juggernaut + Stalker (+Enduring Speed) | -7.9% | Sus:-7.5% | +10.1% | -16.7% | +8.0k W, -22.4k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Juggernaut + upg:Superior Cooldown (+Enduring Speed) | -7.9% | binary | +2.4% | -15.8% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Inhibitor | T4 vit | Colossus + Enchanter's Emblem (+Extra Health) | -12.1% | Gun:-9.0% | -1.9% | -16.8% | OK | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Phantom Strike | T4 vit | Juggernaut + Stalker (+Enduring Speed) | -11.2% | binary | -3.7% | -16.0% | -4.8k W | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -15.3% | binary | -9.5% | -18.4% | -4.8k W, -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -15.3% | binary | -9.5% | -18.4% | -4.8k W, -22.4k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -16.6% | binary | -14.3% | -18.4% | -4.8k W, -22.4k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |