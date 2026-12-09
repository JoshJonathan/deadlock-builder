# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.9 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.9 Physics & Continuous-Progression Architecture (True 6v6 + Component-Stepped Buy Curves)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Continuous Soul-Curve & Component-Stepping Optimization:** Evaluates every phase transition across exact intermediate soul grids (`800g..51.2k`) via precedence-DAG buy-order DP with automatic zero-sell-loss intermediate component stepping (`*`) and universal sawtooth cash-float accounting, eliminating 5-checkpoint teleportation blind spots.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and empirical match-reach phase weights.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.434 (Spi=0.44/Gun=0.43) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=110 (TeamShred=1) | 5s=729 | FEHP=1656 [S:1657/B:1656/G:1653] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.434 (Spi=0.43/Gun=0.43) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=101 (TeamShred=1) | 5s=646 | FEHP=1891 [S:1843/B:1891/G:1948] | SEHP=1850 | UltR=12.0m | ShredB=6%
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
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0840):** early_4.8k=0.1404 (Fl=133g) | mid_14.4k=0.0831 (Fl=938g) | late_25.6k=0.0722 (Fl=1586g) | end_38.4k=0.0657 (Fl=2084g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0864):** early_4.8k=0.1351 (Fl=267g) | mid_14.4k=0.0864 (Fl=667g) | late_25.6k=0.0775 (Fl=686g) | end_38.4k=0.0674 (Fl=800g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0897` (+6.9% vs Phantom_Cluster0_Bashdown, +3.9% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.460 (Spi=0.46/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/3200/800 | DPS=107 (TeamShred=1) | 5s=657 | FEHP=1860 [S:1809/B:1860/G:1921] | SEHP=1773 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extended Magazine (T1), Battle Vest (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1423, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Sprint Boots* (@1.6k, +800) -> Enduring Speed (@2.4k, +800, upg:Sprint Boots) -> Battle Vest (@4.0k, +1600) -> Spirit Strike (@4.8k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @18AP]):** Score=1.216 (Spi=1.23/Gun=1.21) | Cost=14,400 (+500 CultistDiv) | Sl=8 (Act=1) | W/V/S=4800/4800/4800 | DPS=272 (TeamShred=5) | 5s=1572 | FEHP=4813 [S:4876/B:4814/G:4735] | SEHP=4158 | UltR=12.7m | ShredB=7%
    Items: Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Cultist Sacrifice (T3)
    Buy Order (Curve=0.0877, AvgFloat=804g): Enchanter's Emblem (@6.3k, +1600) -> Spirit Snatch (@8.6k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@10.1k, +1600) -> Monster Rounds* (@10.9k, +800) -> Close Quarters (@11.6k, +800) -> Cultist Sacrifice (@13.9k, +2400, upg:Monster Rounds)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.853 (Spi=1.85/Gun=1.87) | Cost=23,200 (+900 CultistDiv) | Sl=10 (Act=1) | W/V/S=7200/11200/4800 | DPS=314 (TeamShred=7) | 5s=1702 | FEHP=9466 [S:9366/B:9473/G:9575] | SEHP=8791 | UltR=12.7m | ShredB=6%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0772, AvgFloat=1871g): Bullet Resilience (@17.0k, +3200) -> Spirit Resilience (@20.1k, +3200) -> Escalating Resilience (@22.4k, +2400, upg:Extended Magazine)
- **`late_25.6k` Traj #2:** Score=1.947 (Spi=1.95/Gun=1.95) | Cost=25,600 (+300 CultistDiv) | Sl=10 (Act=2) | W/V/S=9600/11200/4800 | DPS=337 (TeamShred=6) | 5s=1798 | FEHP=9572 [S:9624/B:9576/G:9501] | SEHP=8927 | UltR=12.7m | ShredB=0%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=2.977 (Spi=2.92/Gun=3.10) | Cost=38,400 (+1,050 CultistDiv) | Sl=12 (Act=2) | W/V/S=9600/17600/11200 | DPS=471 (TeamShred=10) | 5s=2446 | FEHP=15790 [S:15135/B:15791/G:16573] | SEHP=14213 | UltR=18.1m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0770, AvgFloat=1684g): Scourge (@28.7k, +6400) -> Debuff Reducer (@30.2k, +1600) -> Juggernaut (@35.0k, +4800, upg:Enduring Speed) -> Point Blank (@37.4k, +2400, upg:Close Quarters)
- **`end_38.4k` Traj #2:** Score=2.908 (Spi=2.87/Gun=3.00) | Cost=36,800 (+1,600 loss, +500 CultistDiv) | Sl=12 (Act=2) | W/V/S=8000/17600/11200 | DPS=472 (TeamShred=11) | 5s=2456 | FEHP=15509 [S:15100/B:15517/G:15984] | SEHP=14062 | UltR=17.0m | ShredB=6%
    Items: Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.901 (Spi=3.87/Gun=3.98) | Cost=48,000 (+2,400 loss, +1,150 CultistDiv) | Sl=12 (Act=2) | W/V/S=9600/28800/9600 | DPS=487 (TeamShred=22) | 5s=2542 | FEHP=27011 [S:26932/B:27024/G:27084] | SEHP=23688 | UltR=17.0m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0762, AvgFloat=2006g): Spellbreaker (@42.1k, +4800, upg:Debuff Reducer) -> Hunter's Aura (@44.5k, +2400, sell:Bullet Resist Shredder) -> Colossus (@49.3k, +4800, sell:Cultist Sacrifice)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1200`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.528 (Spi=0.54/Gun=0.51) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=99 (TeamShred=0) | 5s=596 | FEHP=2079 [S:2076/B:2079/G:2081] | SEHP=1920 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Debuff Reducer (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1600, AvgFloat=133g): Extra Health (@0.8k, +800) -> Extended Magazine (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Debuff Reducer (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.513 (Spi=1.50/Gun=1.53) | Cost=12,800 | Sl=7 (Act=0) | W/V/S=800/8800/3200 | DPS=201 (TeamShred=6) | 5s=1181 | FEHP=6330 [S:6221/B:6332/G:6456] | SEHP=4959 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Buy Order (Curve=0.1076, AvgFloat=867g): Enchanter's Emblem (@6.4k, +1600) -> Bullet Resilience (@9.6k, +3200) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.743 (Spi=2.80/Gun=2.71) | Cost=23,200 | Sl=10 (Act=0) | W/V/S=4800/12000/6400 | DPS=322 (TeamShred=12) | 5s=1727 | FEHP=9649 [S:9932/B:9642/G:9320] | SEHP=8327 | UltR=22.1m | ShredB=6%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.1130, AvgFloat=800g): Spirit Resilience (@16.0k, +3200) -> Mystic Expansion* (@16.8k, +800) -> Escalating Resilience (@19.2k, +2400, upg:Extended Magazine) -> Stalker (@20.8k, +1600) -> Greater Expansion (@23.2k, +2400, upg:Mystic Expansion)
- **`late_25.6k` Traj #2:** Score=2.906 (Spi=2.93/Gun=2.91) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=800/16800/8000 | DPS=283 (TeamShred=8) | 5s=1552 | FEHP=11260 [S:11302/B:11263/G:11205] | SEHP=9204 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.855 (Spi=4.76/Gun=5.08) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=4800/24000/9600 | DPS=395 (TeamShred=16) | 5s=2054 | FEHP=18149 [S:17362/B:18145/G:19102] | SEHP=14981 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
    Buy Order (Curve=0.1205, AvgFloat=1100g): Colossus (@28.8k, +5600, upg:Extra Health) -> Battle Vest (@30.4k, +1600) -> Compress Cooldown* (@32.0k, +1600) -> Juggernaut (@36.8k, +4800, upg:Enduring Speed) -> Superior Cooldown (@38.4k, +1600, upg:Compress Cooldown)
- **`end_38.4k` Traj #2:** Score=4.723 (Spi=4.65/Gun=4.91) | Cost=38,400 | Sl=12 (Act=2) | W/V/S=8000/22400/8000 | DPS=435 (TeamShred=33) | 5s=2221 | FEHP=17993 [S:17456/B:17996/G:18631] | SEHP=14965 | UltR=22.1m | ShredB=11%
    Items: Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.608 (Spi=6.62/Gun=6.65) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/33600/9600 | DPS=435 (TeamShred=35) | 5s=2301 | FEHP=26566 [S:26449/B:26616/G:26617] | SEHP=22167 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.1246, AvgFloat=1900g): Spellbreaker (@43.2k, +4800, upg:Debuff Reducer) -> Witchmail (@48.8k, +5600, sell:Enchanter's Emblem) -> Hunter's Aura (@51.2k, +2400, sell:Stalker)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0864`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.464 (Spi=0.46/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=117 (TeamShred=0) | 5s=697 | FEHP=1851 [S:1805/B:1851/G:1908] | SEHP=1855 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1492, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Stalker (@2.4k, +1600) -> Melee Lifesteal (@3.2k, +800) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.208 (Spi=1.21/Gun=1.21) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/4800/4800 | DPS=302 (TeamShred=4) | 5s=1704 | FEHP=4431 [S:4399/B:4435/G:4461] | SEHP=4342 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3)
    Buy Order (Curve=0.0805, AvgFloat=467g): Close Quarters (@5.6k, +800) -> Lifestrike (@8.0k, +2400, upg:Melee Lifesteal) -> Rapid Rounds* (@8.8k, +800) -> Swift Striker (@9.6k, +800, upg:Rapid Rounds) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@14.4k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.789 (Spi=1.77/Gun=1.83) | Cost=24,000 | Sl=10 (Act=0) | W/V/S=12800/6400/4800 | DPS=424 (TeamShred=10) | 5s=2260 | FEHP=7324 [S:7045/B:7328/G:7652] | SEHP=7449 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Buy Order (Curve=0.0754, AvgFloat=800g): Hunter's Aura (@17.6k, +3200) -> Enchanter's Emblem (@19.2k, +1600) -> Escalating Resilience (@21.6k, +2400, upg:Extended Magazine) -> Point Blank (@24.0k, +2400, upg:Close Quarters)
- **`late_25.6k` Traj #2:** Score=1.880 (Spi=1.87/Gun=1.89) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=12800/8000/4800 | DPS=420 (TeamShred=10) | 5s=2235 | FEHP=8350 [S:8264/B:8357/G:8440] | SEHP=8539 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.598 (Spi=2.57/Gun=2.66) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=12800/12800/11200 | DPS=522 (TeamShred=14) | 5s=2723 | FEHP=13600 [S:13309/B:13609/G:13931] | SEHP=13449 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0691, AvgFloat=1200g): Spirit Resilience (@27.2k, +3200) -> Sprint Boots* (@28.0k, +800) -> Enduring Speed* (@28.8k, +800, upg:Sprint Boots) -> Scourge (@33.6k, +4800, sell:Lifestrike) -> Juggernaut (@38.4k, +4800, upg:Enduring Speed)
- **`end_38.4k` Traj #2:** Score=2.576 (Spi=2.53/Gun=2.66) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=12800/12800/11200 | DPS=523 (TeamShred=14) | 5s=2733 | FEHP=13271 [S:12754/B:13275/G:13885] | SEHP=12919 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.155 (Spi=3.14/Gun=3.18) | Cost=46,400 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=11200/24000/11200 | DPS=532 (TeamShred=15) | 5s=2763 | FEHP=20299 [S:20444/B:20308/G:20109] | SEHP=20728 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0625, AvgFloat=2300g): Spellbreaker (@44.0k, +5600, sell:Enchanter's Emblem) -> Inhibitor (@49.6k, +5600, sell:Stalker)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +10.0% end / +5.0% curve vs Blind in `spirit_skew`):** Score=0.496 (Spi=0.50/Gun=0.50) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=107 (TeamShred=-0) | 5s=633 | FEHP=2209 [S:2209/B:2209/G:2209] | SEHP=2099 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extra Stamina (T1), Close Quarters (T1), Extended Magazine (T1), Enchanter's Emblem (T2)
    Buy Order (Curve=0.1503, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Close Quarters (@2.4k, +800) -> Enchanter's Emblem (@4.0k, +1600) -> Extra Stamina (@4.8k, +800)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @18AP], +5.7% end / +2.5% curve vs Blind in `spirit_skew`):** Score=1.316 (Spi=1.32/Gun=1.32) | Cost=14,400 (+500 CultistDiv) | Sl=8 (Act=1) | W/V/S=4800/6400/3200 | DPS=233 (TeamShred=6) | 5s=1339 | FEHP=6294 [S:6294/B:6294/G:6294] | SEHP=5395 | UltR=12.7m | ShredB=0%
    Items: Extra Health (T1), Extra Stamina (T1), Close Quarters (T1), Extended Magazine (T1), Enchanter's Emblem (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3)
    Buy Order (Curve=0.0916, AvgFloat=1071g): Spirit Resilience (@7.8k, +3200) -> Spirit Strike* (@8.6k, +800) -> Spirit Snatch (@10.9k, +2400, upg:Spirit Strike) -> Monster Rounds* (@11.6k, +800) -> Cultist Sacrifice (@13.9k, +2400, upg:Monster Rounds)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +10.2% end / +4.1% curve vs Blind in `spirit_skew`):** Score=2.031 (Spi=2.03/Gun=2.03) | Cost=24,800 (+800 loss, +900 CultistDiv) | Sl=10 (Act=2) | W/V/S=5600/14400/4800 | DPS=349 (TeamShred=9) | 5s=1849 | FEHP=10171 [S:10171/B:10171/G:10171] | SEHP=8378 | UltR=12.7m | ShredB=6%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Colossus (T4)
    Buy Order (Curve=0.0823, AvgFloat=1243g): Enduring Speed (@15.5k, +1600) -> Rapid Rounds* (@16.2k, +800) -> Bullet Resist Shredder (@17.4k, +1200, sell:Extended Magazine) -> Debuff Reducer (@18.6k, +1200, sell:Extra Stamina) -> Colossus (@24.0k, +5600, upg:Extra Health) -> Swift Striker (@24.7k, +800, upg:Rapid Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +2.5% end / +3.8% curve vs Blind in `spirit_skew`):** Score=2.957 (Spi=2.96/Gun=2.96) | Cost=36,800 (+800 loss, +1,050 CultistDiv) | Sl=12 (Act=2) | W/V/S=8000/20800/8000 | DPS=438 (TeamShred=13) | 5s=2267 | FEHP=15403 [S:15403/B:15403/G:15403] | SEHP=12477 | UltR=23.2m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Swift Striker (T2), Greater Expansion (T3), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Point Blank (T3), Colossus (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0791, AvgFloat=1084g): Point Blank (@27.1k, +2400, upg:Close Quarters) -> Battle Vest (@28.7k, +1600) -> Mystic Expansion* (@29.5k, +800) -> Greater Expansion (@31.8k, +2400, upg:Mystic Expansion) -> Spellbreaker (@36.6k, +4800, upg:Debuff Reducer)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +1.1% end / +1.7% curve vs Blind in `spirit_skew`):** Score=3.896 (Spi=3.90/Gun=3.90) | Cost=48,000 (+2,400 loss, +1,150 CultistDiv) | Sl=12 (Act=3) | W/V/S=11200/24000/12800 | DPS=540 (TeamShred=21) | 5s=2764 | FEHP=22338 [S:22338/B:22338/G:22338] | SEHP=18314 | UltR=23.2m | ShredB=9%
    Items: Enchanter's Emblem (T2), Swift Striker (T2), Greater Expansion (T3), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0764, AvgFloat=2006g): Juggernaut (@41.3k, +4800, upg:Enduring Speed) -> Hunter's Aura (@43.7k, +2400, sell:Battle Vest) -> Scourge (@49.3k, +5600, sell:Bullet Resist Shredder)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +4.9% end / +3.5% curve vs Blind in `gun_skew`):** Score=0.491 (Spi=0.49/Gun=0.49) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=112 (TeamShred=1) | 5s=668 | FEHP=2147 [S:2147/B:2147/G:2147] | SEHP=2039 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1441, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +10.6% end / +6.1% curve vs Blind in `gun_skew`):** Score=1.316 (Spi=1.32/Gun=1.32) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=4800/6400/2400 | DPS=223 (TeamShred=5) | 5s=1245 | FEHP=6263 [S:6263/B:6263/G:6263] | SEHP=5799 | UltR=12.0m | ShredB=13%
    Items: Spirit Strike (T1), Extra Health (T1), Extra Stamina (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0922, AvgFloat=733g): Bullet Resilience (@8.0k, +3200) -> Escalating Resilience (@10.4k, +2400, upg:Extended Magazine) -> Extra Stamina (@11.2k, +800) -> Bullet Resist Shredder (@12.8k, +1600) -> Spirit Strike (@13.6k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +16.7% end / +11.0% curve vs Blind in `gun_skew`):** Score=2.194 (Spi=2.19/Gun=2.19) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=8000/12800/4800 | DPS=341 (TeamShred=21) | 5s=1845 | FEHP=11896 [S:11896/B:11896/G:11896] | SEHP=11191 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Extra Stamina (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Buy Order (Curve=0.0876, AvgFloat=914g): Spirit Snatch (@16.0k, +2400, upg:Spirit Strike) -> Sprint Boots* (@16.8k, +800) -> Enduring Speed* (@17.6k, +800, upg:Sprint Boots) -> Hunter's Aura (@20.8k, +3200) -> Juggernaut (@25.6k, +4800, upg:Enduring Speed)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +1.6% end / +3.5% curve vs Blind in `gun_skew`):** Score=3.214 (Spi=3.21/Gun=3.21) | Cost=36,800 (+1,200 loss) | Sl=11 (Act=1) | W/V/S=6400/22400/8000 | DPS=372 (TeamShred=25) | 5s=1976 | FEHP=20376 [S:20376/B:20376/G:20376] | SEHP=18708 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4)
    Buy Order (Curve=0.0836, AvgFloat=1150g): Debuff Reducer (@27.2k, +1600) -> Spirit Resilience (@30.4k, +3200) -> Mystic Expansion* (@30.8k, +400, sell:Extra Stamina) -> Greater Expansion (@33.2k, +2400, upg:Mystic Expansion) -> Colossus (@38.0k, +4800, upg:Extra Health, sell:Stalker)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +2.0% end / +0.8% curve vs Blind in `gun_skew`):** Score=4.093 (Spi=4.09/Gun=4.09) | Cost=46,400 (+2,800 loss) | Sl=12 (Act=2) | W/V/S=12800/22400/11200 | DPS=550 (TeamShred=35) | 5s=2815 | FEHP=24973 [S:24973/B:24973/G:24973] | SEHP=23156 | UltR=17.0m | ShredB=26%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)
    Buy Order (Curve=0.0810, AvgFloat=1800g): Melee Charge* (@39.6k, +1600) -> Crushing Fists (@44.4k, +4800, upg:Melee Charge) -> Scourge (@49.2k, +4800, sell:Greater Expansion)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Cultist Sacrifice (+Monster Rounds) | +1.3% | binary | -11.9% | +4.5% | -4.8k W | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Enchanter's Emblem | -3.6% | Gun:+1.2% | -0.3% | -5.3% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Cultist Sacrifice (+Monster Rounds) | -1.1% | Sus:+0.4% | -11.4% | +0.4% | -4.8k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Cultist Sacrifice (+Extra Health) | -3.1% | binary | -12.2% | +3.7% | -4.8k W | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -10.5% | Gun:-4.2% | -18.9% | +5.5% | -4.8k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Warp Stone | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -7.6% | Gun:-4.2% | -11.9% | -2.9% | -4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Dispel Magic | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -5.0% | binary | -11.5% | -1.1% | -4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -5.6% | binary | -11.7% | -4.6% | -4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -7.9% | binary | -11.3% | -9.8% | -4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Close Quarters + Spirit Snatch (+Spirit Strike) | -13.1% | Sus:-11.6% | -17.8% | -10.4% | -4.8k W | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Greater Expansion | T3 spi | Close Quarters + Spirit Snatch (+Spirit Strike) | -12.1% | binary | -23.6% | -7.9% | -4.8k W | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Counterspell | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -11.0% | Spi:-12.3% | -12.0% | -9.5% | -4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Toxic Bullets | T3 wea | Close Quarters + Spirit Snatch (+Spirit Strike) | -13.6% | Sus:-12.9% | -13.6% | -13.4% | -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Enchanter's Emblem + Bullet Resist Shredder | -14.2% | binary | -5.6% | -19.7% | -4.8k V | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Enchanter's Emblem + Bullet Resist Shredder | -15.4% | binary | -6.7% | -20.3% | -4.8k V | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,200g spent, 3,300g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Scourge | T4 spi | Bullet Resilience | -1.2% | Spi:+5.9% | +27.1% | -7.5% | -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Bullet Resilience | -5.1% | Spi:+4.3% | +2.6% | +1.2% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Bullet Resilience | -7.8% | Spi:+1.0% | +6.2% | -8.7% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Warp Stone | T3 vit | Spirit Resilience | -8.0% | Gun:-0.6% | +1.4% | -13.9% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Plated Armor | T4 vit | Spirit Resilience | -11.5% | Gun:-1.2% | +0.0% | -4.8% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Focus Lens | T4 spi | Bullet Resilience | -7.1% | Spi:-2.0% | +23.0% | -17.4% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Dispel Magic | T3 vit | Bullet Resilience | -3.3% | binary | +2.2% | -10.0% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Inhibitor | T4 vit | Spirit Resilience | -9.0% | Gun:-3.5% | +4.3% | -7.5% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Greater Expansion | T3 spi | Bullet Resilience | -3.5% | binary | +4.5% | -16.8% | -11.2k V, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Return Fire | T2 vit | Spirit Resilience | -10.3% | Gun:-3.6% | +0.8% | -18.3% | -11.2k V | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Unstoppable | T4 vit | Bullet Resilience | -3.6% | binary | +5.5% | -7.5% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Decay | T3 spi | Bullet Resilience | -4.5% | Sus:-3.6% | +13.0% | -18.3% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Counterspell | T3 vit | Bullet Resilience | -8.5% | Spi:-3.8% | +1.2% | -17.1% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Metal Skin | T3 vit | Spirit Resilience | -12.8% | Gun:-4.2% | -6.1% | -9.7% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Bullet Resilience | -4.8% | binary | +1.7% | -13.2% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Superior Duration | T3 spi | Bullet Resilience | -5.1% | binary | +5.5% | -14.9% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Debuff Reducer | T2 vit | Bullet Resilience | -5.3% | binary | +2.6% | -14.8% | -11.2k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Stamina Mastery | T3 vit | Bullet Resilience | -5.4% | binary | +2.1% | -16.8% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Toxic Bullets | T3 wea | Bullet Resilience | -6.7% | Sus:-6.3% | +10.3% | -20.2% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Healbane | T2 vit | Escalating Resilience | -8.1% | Sus:-7.1% | -10.2% | -5.5% | -4.8k W | 400 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Crippling Headshot | T4 wea | Escalating Resilience + Close Quarters | -8.1% | Sus:-7.6% | +5.0% | -4.0% | +8.0k W | 800 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Knockdown | T3 spi | Bullet Resilience | -7.6% | binary | +3.5% | -18.3% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Bullet Resilience | -13.6% | Spi:-7.7% | +5.1% | -16.7% | +11.2k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Divine Barrier | T4 vit | Bullet Resilience | -8.1% | binary | +2.7% | -9.5% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Indomitable | T4 vit | Bullet Resilience | -8.4% | binary | +1.7% | -6.8% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Slowing Hex | T2 spi | Bullet Resilience | -8.8% | binary | +2.4% | -20.0% | -11.2k V | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Transcendent Cooldown | T4 spi | Bullet Resilience | -9.1% | binary | +8.9% | -16.8% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Phantom Strike | T4 vit | Bullet Resilience | -10.2% | binary | +12.3% | -17.9% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Bullet Resilience | -15.1% | binary | +5.0% | -19.7% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Bullet Resilience | -15.1% | binary | +5.0% | -19.7% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Bullet Resilience | -17.2% | binary | -0.7% | -19.7% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.8% | Spi:+5.5% | -0.3% | -2.3% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut + Debuff Reducer (+Enduring Speed) | -4.0% | Spi:+2.5% | +3.0% | -13.1% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Greater Expansion | T3 spi | Battle Vest + Point Blank (+Close Quarters) | -0.2% | binary | -6.8% | -4.2% | -8.0k W | 800 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Debuff Reducer | -2.0% | Sus:-1.1% | +1.9% | -5.6% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Debuff Reducer | -4.3% | Gun:-3.1% | -0.9% | -3.5% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Battle Vest + Point Blank (+Close Quarters) | -3.6% | Sus:-3.2% | +0.5% | -8.3% | OK | 800 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Focus Lens | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -6.5% | Spi:-3.3% | +16.5% | -21.5% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Plated Armor | T4 vit | Scourge | -9.9% | Gun:-3.4% | -20.3% | +0.2% | +22.4k V, -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.5% | binary | +1.3% | -11.4% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Decay | T3 spi | Battle Vest + Point Blank (+Close Quarters) | -4.6% | Sus:-3.6% | +0.1% | -6.8% | -8.0k W | 800 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Dispel Magic | T3 vit | Battle Vest + Point Blank (+Close Quarters) | -3.8% | binary | -7.3% | +0.3% | -8.0k W | 800 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Battle Vest + Point Blank (+Close Quarters) | -4.3% | binary | -6.0% | -3.4% | -8.0k W | 800 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Enchanter's Emblem + Point Blank (+Close Quarters) | -8.3% | Gun:-4.6% | -7.1% | -4.8% | -8.0k W | 800 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Battle Vest + Point Blank (+Close Quarters) | -4.9% | binary | -7.5% | -6.9% | -8.0k W | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Crippling Headshot | T4 wea | Juggernaut + Debuff Reducer (+Enduring Speed) | -5.5% | Sus:-5.1% | +15.4% | -21.6% | +16.0k W, -16.0k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Slowing Hex | T2 spi | Debuff Reducer | -5.2% | binary | -1.2% | -6.3% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Counterspell | T3 vit | Battle Vest + Point Blank (+Close Quarters) | -6.3% | Spi:-5.2% | -7.0% | -7.2% | -8.0k W | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Inhibitor | T4 vit | Scourge | -7.1% | Gun:-5.3% | -16.8% | -2.1% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Majestic Leap | T3 vit | Battle Vest + Point Blank (+Close Quarters) | -5.6% | binary | -7.7% | -3.2% | -8.0k W | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Silencer | T4 wea | Juggernaut + Debuff Reducer (+Enduring Speed) | -9.8% | Spi:-5.9% | +2.5% | -20.4% | +16.0k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Juggernaut + Debuff Reducer (+Enduring Speed) | -6.1% | binary | -0.7% | -12.1% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Juggernaut + Debuff Reducer (+Enduring Speed) | -7.1% | binary | -0.2% | -14.5% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -7.2% | binary | +2.0% | -19.6% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Knockdown | T3 spi | Battle Vest + Point Blank (+Close Quarters) | -7.2% | binary | -7.8% | -6.7% | -8.0k W | 800 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Metal Skin | T3 vit | Enchanter's Emblem + Point Blank (+Close Quarters) | -12.7% | Gun:-7.4% | -12.1% | -0.0% | -8.0k W | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Phantom Strike | T4 vit | Juggernaut + Debuff Reducer (+Enduring Speed) | -9.6% | binary | +6.3% | -21.7% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -14.1% | binary | -0.5% | -23.6% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -14.1% | binary | -0.5% | -23.6% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -16.2% | binary | -5.9% | -23.6% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Witchmail | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -3.0% | Spi:+7.5% | +5.2% | -12.6% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.2% | Spi:+7.5% | -0.2% | -0.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Scourge | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -3.5% | Spi:+4.6% | +25.9% | -12.9% | -22.4k V, +16.0k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Battle Vest | -1.3% | Sus:-0.6% | +2.8% | -5.2% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Superior Cooldown | -2.3% | binary | -3.9% | +6.8% | -8.0k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Plated Armor | T4 vit | Enchanter's Emblem + Colossus (+Extra Health) | -11.4% | Gun:-2.4% | -5.8% | -11.5% | OK | 800 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.6% | binary | +2.1% | -9.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Superior Duration | T3 spi | Superior Cooldown | -3.2% | binary | -0.1% | +2.1% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Superior Cooldown | -4.0% | Sus:-3.7% | +6.7% | -2.7% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Slowing Hex | T2 spi | Battle Vest | -3.9% | binary | +0.7% | -5.9% | +11.2k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Warp Stone | T3 vit | Superior Cooldown | -5.8% | Gun:-3.9% | -4.8% | +3.2% | -8.0k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Superior Cooldown | -4.7% | Sus:-4.1% | +6.1% | -1.2% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Return Fire | T2 vit | Battle Vest | -3.0% | Gun:-4.2% | -0.5% | -2.8% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Stamina Mastery | T3 vit | Superior Cooldown | -4.6% | binary | -4.6% | -1.4% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Silencer | T4 wea | Juggernaut + Battle Vest (+Enduring Speed) | -11.5% | Spi:-4.7% | +4.6% | -20.5% | +11.2k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Focus Lens | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -10.4% | Spi:-4.7% | +19.0% | -22.1% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Metal Skin | T3 vit | Superior Cooldown | -8.9% | Gun:-4.9% | -8.5% | +8.7% | -8.0k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Superior Cooldown | -5.3% | binary | -4.8% | +1.9% | -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Indomitable | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -5.5% | binary | -0.3% | -11.1% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Knockdown | T3 spi | Superior Cooldown | -5.7% | binary | -3.0% | -1.1% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Superior Cooldown | -6.2% | Spi:-6.1% | -3.8% | -1.7% | -8.0k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Divine Barrier | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -7.1% | binary | +0.1% | -15.0% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Juggernaut + upg:Superior Cooldown (+Enduring Speed) | -7.9% | binary | +2.4% | -15.8% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Crippling Headshot | T4 wea | Juggernaut + Battle Vest (+Enduring Speed) | -8.9% | Sus:-8.6% | +18.7% | -21.9% | +11.2k W, -22.4k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Inhibitor | T4 vit | Enchanter's Emblem + Colossus (+Extra Health) | -12.1% | Gun:-9.0% | -1.9% | -16.8% | OK | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Phantom Strike | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -11.3% | binary | +8.1% | -21.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -15.2% | binary | +2.2% | -23.4% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -15.2% | binary | +2.2% | -23.4% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -16.5% | binary | -3.3% | -23.4% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |