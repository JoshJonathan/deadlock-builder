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
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0829):** early_4.8k=0.1328 (Fl=133g) | mid_14.4k=0.0831 (Fl=938g) | late_25.6k=0.0722 (Fl=1586g) | end_38.4k=0.0657 (Fl=2084g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0854):** early_4.8k=0.1281 (Fl=267g) | mid_14.4k=0.0864 (Fl=667g) | late_25.6k=0.0775 (Fl=686g) | end_38.4k=0.0674 (Fl=800g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0909` (+9.7% vs Phantom_Cluster0_Bashdown, +6.5% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.456 (Spi=0.47/Gun=0.44) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=98 (TeamShred=-0) | 5s=597 | FEHP=2096 [S:2039/B:2096/G:2165] | SEHP=1993 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1445, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @18AP]):** Score=1.195 (Spi=1.21/Gun=1.19) | Cost=14,400 (+500 CultistDiv) | Sl=8 (Act=1) | W/V/S=4000/5600/4800 | DPS=237 (TeamShred=5) | 5s=1409 | FEHP=5104 [S:5171/B:5106/G:5021] | SEHP=4393 | UltR=12.7m | ShredB=7%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Cultist Sacrifice (T3)
    Buy Order (Curve=0.0887, AvgFloat=804g): Enchanter's Emblem (@6.3k, +1600) -> Monster Rounds* (@7.1k, +800) -> Spirit Strike* (@7.8k, +800) -> Spirit Snatch (@10.1k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@11.6k, +1600) -> Cultist Sacrifice (@13.9k, +2400, upg:Monster Rounds)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.927 (Spi=1.94/Gun=1.92) | Cost=24,000 (+800 loss, +900 CultistDiv) | Sl=10 (Act=1) | W/V/S=8000/11200/4800 | DPS=359 (TeamShred=9) | 5s=1910 | FEHP=9200 [S:9225/B:9205/G:9160] | SEHP=8059 | UltR=12.7m | ShredB=12%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Point Blank (T3)
    Buy Order (Curve=0.0792, AvgFloat=957g): Stalker (@15.5k, +1600) -> Close Quarters* (@16.2k, +800) -> Bullet Resilience (@18.9k, +2800, sell:Extended Magazine) -> Spirit Resilience (@21.6k, +2800, sell:Extra Health) -> Point Blank (@24.0k, +2400, upg:Close Quarters)
- **`late_25.6k` Traj #2:** Score=1.962 (Spi=1.96/Gun=1.98) | Cost=25,600 (+900 CultistDiv) | Sl=10 (Act=1) | W/V/S=9600/11200/4800 | DPS=344 (TeamShred=7) | 5s=1839 | FEHP=9693 [S:9590/B:9700/G:9805] | SEHP=8998 | UltR=12.7m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=2.985 (Spi=2.93/Gun=3.11) | Cost=36,800 (+2,400 loss, +900 CultistDiv) | Sl=12 (Act=1) | W/V/S=8000/17600/11200 | DPS=493 (TeamShred=23) | 5s=2574 | FEHP=15899 [S:15173/B:15897/G:16776] | SEHP=13648 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0764, AvgFloat=1300g): Hunter's Aura (@27.1k, +3200) -> Debuff Reducer (@28.7k, +1600) -> Scourge (@33.5k, +4800, sell:Cultist Sacrifice) -> Juggernaut (@38.3k, +4800, upg:Enduring Speed)
- **`end_38.4k` Traj #2:** Score=2.871 (Spi=2.84/Gun=2.95) | Cost=35,200 (+2,400 loss, +900 CultistDiv) | Sl=11 (Act=1) | W/V/S=8000/16000/11200 | DPS=478 (TeamShred=10) | 5s=2453 | FEHP=14609 [S:14258/B:14617/G:15015] | SEHP=13147 | UltR=17.0m | ShredB=6%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.745 (Spi=3.72/Gun=3.81) | Cost=44,800 (+4,000 loss, +900 CultistDiv) | Sl=12 (Act=1) | W/V/S=9600/22400/12800 | DPS=479 (TeamShred=22) | 5s=2488 | FEHP=22400 [S:22472/B:22408/G:22299] | SEHP=20638 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0755, AvgFloat=1600g): Spellbreaker (@43.1k, +4800, upg:Debuff Reducer) -> Greater Expansion (@45.5k, +2400, sell:Bullet Resist Shredder) -> Escalating Resilience (@47.9k, +2400, sell:Stalker)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (4 AP) -> Rising Ram T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1190`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.528 (Spi=0.54/Gun=0.51) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=99 (TeamShred=0) | 5s=596 | FEHP=2079 [S:2076/B:2079/G:2081] | SEHP=1920 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Debuff Reducer (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1534, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Debuff Reducer (@4.8k, +1600)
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
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0859`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.464 (Spi=0.46/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=117 (TeamShred=0) | 5s=697 | FEHP=1851 [S:1805/B:1851/G:1908] | SEHP=1855 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1454, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Melee Lifesteal (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.208 (Spi=1.21/Gun=1.21) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/4800/4800 | DPS=302 (TeamShred=4) | 5s=1704 | FEHP=4431 [S:4399/B:4435/G:4461] | SEHP=4342 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3)
    Buy Order (Curve=0.0805, AvgFloat=467g): Close Quarters (@5.6k, +800) -> Lifestrike (@8.0k, +2400, upg:Melee Lifesteal) -> Rapid Rounds* (@8.8k, +800) -> Swift Striker (@9.6k, +800, upg:Rapid Rounds) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@14.4k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.789 (Spi=1.77/Gun=1.83) | Cost=24,000 | Sl=10 (Act=0) | W/V/S=12800/6400/4800 | DPS=424 (TeamShred=10) | 5s=2260 | FEHP=7324 [S:7045/B:7328/G:7652] | SEHP=7449 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Buy Order (Curve=0.0754, AvgFloat=800g): Hunter's Aura (@17.6k, +3200) -> Enchanter's Emblem (@19.2k, +1600) -> Escalating Resilience (@21.6k, +2400, upg:Extended Magazine) -> Point Blank (@24.0k, +2400, upg:Close Quarters)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.599 (Spi=2.57/Gun=2.66) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=16000/9600/11200 | DPS=561 (TeamShred=14) | 5s=2882 | FEHP=12388 [S:12118/B:12398/G:12693] | SEHP=12565 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Scourge (T4)
    Buy Order (Curve=0.0692, AvgFloat=1100g): Spirit Resilience (@27.2k, +3200) -> Slowing Bullets* (@28.8k, +1600) -> Weighted Shots (@30.4k, +1600, upg:Slowing Bullets) -> Bullet Resilience (@32.8k, +2400, sell:Battle Vest) -> Scourge (@38.4k, +5600, sell:Enchanter's Emblem)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.091 (Spi=3.10/Gun=3.09) | Cost=46,400 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=20800/16000/9600 | DPS=589 (TeamShred=16) | 5s=2935 | FEHP=16927 [S:17327/B:16926/G:16448] | SEHP=17059 | UltR=17.0m | ShredB=26%
    Items: Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Weighted Shots (T3), Scourge (T4), Spellbreaker (T4), Crushing Fists (T4)
    Buy Order (Curve=0.0620, AvgFloat=2300g): Crushing Fists (@44.0k, +5600, sell:Bullet Resist Shredder) -> Spellbreaker (@49.6k, +5600, sell:Stalker)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -2.6% end / +0.4% curve vs Blind in `spirit_skew`):** Score=0.448 (Spi=0.45/Gun=0.45) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/4000/0 | DPS=96 (TeamShred=-0) | 5s=580 | FEHP=2191 [S:2191/B:2191/G:2191] | SEHP=2082 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extra Stamina (T1), Sprint Boots (T1), Extended Magazine (T1), Enchanter's Emblem (T2)
    Buy Order (Curve=0.1474, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Enchanter's Emblem (@3.2k, +1600) -> Extra Stamina (@4.0k, +800) -> Sprint Boots (@4.8k, +800)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +7.5% end / +2.9% curve vs Blind in `spirit_skew`):** Score=1.314 (Spi=1.31/Gun=1.31) | Cost=13,600 | Sl=9 (Act=0) | W/V/S=2400/8000/3200 | DPS=214 (TeamShred=6) | 5s=1235 | FEHP=6374 [S:6374/B:6374/G:6374] | SEHP=5474 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extra Stamina (T1), Close Quarters (T1), Extended Magazine (T1), Rapid Rounds (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0929, AvgFloat=667g): Enduring Speed (@5.6k, +800, upg:Sprint Boots) -> Spirit Resilience (@8.8k, +3200) -> Spirit Strike* (@9.6k, +800) -> Spirit Snatch (@12.0k, +2400, upg:Spirit Strike) -> Close Quarters (@12.8k, +800) -> Rapid Rounds (@13.6k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], -1.5% end / +3.8% curve vs Blind in `spirit_skew`):** Score=1.920 (Spi=1.92/Gun=1.92) | Cost=21,600 (+400 loss) | Sl=10 (Act=0) | W/V/S=8000/8800/4800 | DPS=368 (TeamShred=9) | 5s=1926 | FEHP=8715 [S:8715/B:8715/G:8715] | SEHP=7855 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3)
    Buy Order (Curve=0.0847, AvgFloat=971g): Escalating Resilience (@16.0k, +2400, upg:Extended Magazine) -> Bullet Resist Shredder (@17.6k, +1600) -> Swift Striker (@18.4k, +800, upg:Rapid Rounds) -> Point Blank (@20.8k, +2400, upg:Close Quarters) -> Debuff Reducer (@22.0k, +1200, sell:Extra Stamina)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +5.7% end / +3.2% curve vs Blind in `spirit_skew`):** Score=3.050 (Spi=3.05/Gun=3.05) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=457 (TeamShred=12) | 5s=2335 | FEHP=16177 [S:16177/B:16177/G:16177] | SEHP=13871 | UltR=22.1m | ShredB=0%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Swift Striker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0784, AvgFloat=1450g): Scourge (@28.4k, +6400) -> Mystic Expansion* (@29.2k, +800) -> Bullet Resilience (@32.0k, +2800, sell:Extra Health) -> Spellbreaker (@36.8k, +4800, upg:Debuff Reducer) -> Greater Expansion (@38.4k, +1600, upg:Mystic Expansion, sell:Bullet Resist Shredder)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +8.1% end / +3.3% curve vs Blind in `spirit_skew`):** Score=4.012 (Spi=4.01/Gun=4.01) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/12800 | DPS=505 (TeamShred=21) | 5s=2652 | FEHP=23921 [S:23921/B:23921/G:23921] | SEHP=20615 | UltR=22.1m | ShredB=9%
    Items: Enchanter's Emblem (T2), Swift Striker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0770, AvgFloat=1400g): Hunter's Aura (@41.6k, +3200) -> Juggernaut (@46.4k, +4800, upg:Enduring Speed) -> Witchmail (@51.2k, +4800, sell:Escalating Resilience)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Unlock Blasted (500g) -> Blasted T1 (1 AP) -> Unlock Rising Ram (1,400g) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +3.3% end / +1.4% curve vs Blind in `gun_skew`):** Score=0.448 (Spi=0.45/Gun=0.45) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=2400/1600/0 | DPS=111 (TeamShred=1) | 5s=649 | FEHP=1835 [S:1835/B:1835/G:1835] | SEHP=1745 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extra Stamina (T1), Extended Magazine (T1), Stalker (T2)
    Buy Order (Curve=0.1379, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Extra Stamina (@2.4k, +800) -> Stalker (@4.0k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +12.2% end / +5.2% curve vs Blind in `gun_skew`):** Score=1.316 (Spi=1.32/Gun=1.32) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=4800/6400/2400 | DPS=223 (TeamShred=5) | 5s=1245 | FEHP=6263 [S:6263/B:6263/G:6263] | SEHP=5799 | UltR=12.0m | ShredB=13%
    Items: Spirit Strike (T1), Extra Health (T1), Extra Stamina (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0924, AvgFloat=733g): Bullet Resilience (@7.2k, +3200) -> Escalating Resilience (@9.6k, +2400, upg:Extended Magazine) -> Battle Vest (@11.2k, +1600) -> Bullet Resist Shredder (@12.8k, +1600) -> Spirit Strike (@13.6k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +14.8% end / +9.3% curve vs Blind in `gun_skew`):** Score=2.194 (Spi=2.19/Gun=2.19) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=8000/12800/4800 | DPS=341 (TeamShred=21) | 5s=1845 | FEHP=11896 [S:11896/B:11896/G:11896] | SEHP=11191 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Extra Stamina (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Buy Order (Curve=0.0876, AvgFloat=914g): Spirit Snatch (@16.0k, +2400, upg:Spirit Strike) -> Sprint Boots* (@16.8k, +800) -> Enduring Speed* (@17.6k, +800, upg:Sprint Boots) -> Hunter's Aura (@20.8k, +3200) -> Juggernaut (@25.6k, +4800, upg:Enduring Speed)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +0.9% end / +4.7% curve vs Blind in `gun_skew`):** Score=3.214 (Spi=3.21/Gun=3.21) | Cost=36,800 (+1,200 loss) | Sl=11 (Act=1) | W/V/S=6400/22400/8000 | DPS=372 (TeamShred=25) | 5s=1976 | FEHP=20376 [S:20376/B:20376/G:20376] | SEHP=18708 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4)
    Buy Order (Curve=0.0836, AvgFloat=1150g): Debuff Reducer (@27.2k, +1600) -> Spirit Resilience (@30.4k, +3200) -> Mystic Expansion* (@30.8k, +400, sell:Extra Stamina) -> Greater Expansion (@33.2k, +2400, upg:Mystic Expansion) -> Colossus (@38.0k, +4800, upg:Extra Health, sell:Stalker)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +7.3% end / +3.5% curve vs Blind in `gun_skew`):** Score=4.109 (Spi=4.11/Gun=4.11) | Cost=48,000 (+2,800 loss) | Sl=12 (Act=1) | W/V/S=16000/24000/8000 | DPS=512 (TeamShred=36) | 5s=2615 | FEHP=23939 [S:23939/B:23939/G:23939] | SEHP=21958 | UltR=22.1m | ShredB=26%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)
    Buy Order (Curve=0.0810, AvgFloat=1600g): Melee Charge* (@39.6k, +1600) -> Crushing Fists (@44.4k, +4800, upg:Melee Charge) -> Spellbreaker (@49.2k, +4800, upg:Debuff Reducer) -> Weighted Shots (@50.8k, +1600, sell:Spirit Resilience)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Cultist Sacrifice (+Monster Rounds) | +3.8% | binary | -5.5% | +4.3% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Cultist Sacrifice (+Extra Stamina) | +2.0% | Gun:+3.6% | -6.1% | +7.0% | +8.0k V | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Cultist Sacrifice (+Monster Rounds) | +1.5% | Sus:+3.1% | -4.7% | +0.4% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Cultist Sacrifice (+Monster Rounds) | -0.6% | binary | -4.7% | -3.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -10.8% | Gun:-4.5% | -19.4% | +5.4% | -4.8k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Warp Stone | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -8.0% | Gun:-4.8% | -13.0% | -3.0% | -4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Dispel Magic | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -5.6% | binary | -12.6% | -1.4% | -4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -6.3% | binary | -12.8% | -5.1% | -4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Spirit Snatch | -9.6% | Sus:-8.0% | -10.1% | -9.6% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -8.2% | binary | -12.3% | -9.9% | -4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Greater Expansion | T3 spi | Spirit Snatch | -8.6% | binary | -16.4% | -6.9% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Toxic Bullets | T3 wea | Spirit Snatch | -10.0% | Sus:-9.3% | -5.4% | -12.6% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Spirit Snatch | -10.8% | binary | -15.9% | -8.7% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Spirit Snatch | -12.0% | binary | -17.2% | -9.6% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Enchanter's Emblem + Bullet Resist Shredder | -11.2% | Spi:-12.5% | -12.8% | -9.7% | -4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 24,800g spent, 1,700g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Scourge | T4 spi | Bullet Resilience + Point Blank | -5.7% | Spi:+2.0% | +9.0% | -12.4% | -8.0k W, -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Bullet Resilience + Stalker | -9.9% | Spi:+0.2% | -7.5% | -2.9% | -8.0k W | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Warp Stone | T3 vit | Spirit Resilience | -7.6% | Gun:-0.3% | +0.2% | -12.9% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Debuff Reducer | T2 vit | Stalker | -0.5% | binary | -7.5% | +5.6% | -8.0k W | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Greater Expansion | T3 spi | Point Blank | -1.4% | binary | -10.7% | +1.5% | -8.0k W, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Point Blank | -2.4% | Sus:-1.5% | -3.2% | -0.9% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Plated Armor | T4 vit | Spirit Resilience + Point Blank | -12.5% | Gun:-1.9% | -14.7% | -6.3% | -8.0k W | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Healbane | T2 vit | Stalker | -3.3% | Sus:-2.4% | -6.7% | -0.4% | -8.0k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Point Blank | -2.6% | binary | -13.0% | +7.4% | -8.0k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Witchmail | T4 vit | Bullet Resilience + Stalker | -12.2% | Spi:-2.6% | -4.5% | -11.6% | -8.0k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Stalker | -3.5% | Gun:-2.7% | -9.2% | +2.4% | -8.0k W | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Point Blank | -3.7% | Sus:-3.3% | -3.6% | -3.1% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Point Blank | -3.6% | binary | -9.7% | +2.6% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Spirit Resilience | -12.6% | Gun:-3.7% | -6.6% | -8.0% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Stalker | -4.0% | binary | -7.8% | -1.1% | -8.0k W | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Point Blank | -4.6% | binary | -14.0% | +2.7% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Counterspell | T3 vit | Bullet Resilience | -10.2% | Spi:-4.8% | +1.0% | -18.4% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Inhibitor | T4 vit | Spirit Resilience + Point Blank | -10.6% | Gun:-5.1% | -10.8% | -9.7% | -8.0k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Stamina Mastery | T3 vit | Point Blank | -5.3% | binary | -13.7% | -1.6% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Focus Lens | T4 spi | Bullet Resilience + Stalker | -11.5% | Spi:-5.4% | +10.8% | -20.3% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Knockdown | T3 spi | Point Blank | -5.6% | binary | -11.6% | -0.8% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Unstoppable | T4 vit | Spirit Resilience + Stalker | -7.1% | binary | -5.0% | -9.2% | -8.0k W | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Crippling Headshot | T4 wea | Stalker + Point Blank | -8.9% | Sus:-8.4% | -8.0% | -1.3% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Bullet Resilience + Point Blank | -16.6% | Spi:-10.3% | -8.0% | -20.7% | +11.2k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Bullet Resilience + Spirit Resilience | -11.1% | binary | +1.5% | -22.1% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Spirit Resilience + Stalker | -11.2% | binary | -7.7% | -10.7% | -8.0k W | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Stalker + Point Blank | -11.4% | binary | -19.9% | -0.3% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Phantom Strike | T4 vit | Stalker + Point Blank | -12.7% | binary | -17.9% | -1.8% | -8.0k W, +16.0k V | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Stalker + Point Blank | -17.6% | binary | -23.9% | -3.8% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Stalker + Point Blank | -17.6% | binary | -23.9% | -3.8% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Stalker + Point Blank | -19.6% | binary | -28.0% | -3.8% | -8.0k W, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.7% | Spi:+5.4% | -0.2% | -1.1% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut + Debuff Reducer (+Enduring Speed) | -3.6% | Spi:+2.8% | +3.2% | -11.9% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Greater Expansion | T3 spi | Hunter's Aura | -0.2% | binary | -7.7% | -3.5% | -8.0k W | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Debuff Reducer | -1.9% | Sus:-1.1% | +1.8% | -5.4% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Plated Armor | T4 vit | Scourge | -9.2% | Gun:-2.2% | -19.4% | -0.1% | +22.4k V, -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Toxic Bullets | T3 wea | Hunter's Aura | -3.0% | Sus:-2.6% | +0.9% | -7.7% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Return Fire | T2 vit | Debuff Reducer | -4.0% | Gun:-2.7% | -0.8% | -3.2% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Focus Lens | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -6.4% | Spi:-3.3% | +16.3% | -20.9% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.6% | binary | +1.3% | -10.9% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Decay | T3 spi | Hunter's Aura | -4.6% | Sus:-3.7% | -1.1% | -6.2% | -8.0k W | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Dispel Magic | T3 vit | Hunter's Aura | -3.8% | binary | -8.1% | +1.0% | -8.0k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Hunter's Aura | -4.2% | binary | -6.9% | -2.8% | -8.0k W | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Inhibitor | T4 vit | Scourge | -6.4% | Gun:-4.3% | -15.8% | -2.0% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Counterspell | T3 vit | Hunter's Aura | -6.3% | Spi:-4.8% | -7.9% | -6.5% | -8.0k W | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Slowing Hex | T2 spi | Debuff Reducer | -5.1% | binary | -1.2% | -6.1% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Stamina Mastery | T3 vit | Hunter's Aura | -5.2% | binary | -8.4% | -6.3% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Hunter's Aura | -5.7% | binary | -8.6% | -2.6% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Indomitable | T4 vit | Juggernaut + Debuff Reducer (+Enduring Speed) | -5.7% | binary | -0.4% | -11.1% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Silencer | T4 wea | Juggernaut + Hunter's Aura (+Enduring Speed) | -12.2% | Spi:-6.1% | -3.7% | -22.3% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Crippling Headshot | T4 wea | Juggernaut + Debuff Reducer (+Enduring Speed) | -6.6% | Sus:-6.2% | +11.8% | -20.6% | +11.2k W, -16.0k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -6.8% | binary | +2.4% | -18.6% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Juggernaut + Debuff Reducer (+Enduring Speed) | -6.9% | binary | -0.2% | -13.7% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Knockdown | T3 spi | Hunter's Aura | -7.1% | binary | -8.6% | -6.1% | -8.0k W | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Warp Stone | T3 vit | Hunter's Aura | -6.3% | Gun:-7.2% | -8.6% | -1.1% | -8.0k W | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Hunter's Aura | -9.0% | Gun:-7.8% | -11.8% | +5.3% | -8.0k W | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Phantom Strike | T4 vit | Juggernaut + Debuff Reducer (+Enduring Speed) | -9.4% | binary | +6.4% | -20.8% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -13.8% | binary | -0.2% | -22.7% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -13.8% | binary | -0.2% | -22.7% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut + Debuff Reducer (+Enduring Speed) | -15.9% | binary | -5.4% | -22.7% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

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