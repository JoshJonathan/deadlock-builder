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
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0925` (+8.2% vs Phantom_Cluster0_Bashdown, +5.9% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.476 (Spi=0.48/Gun=0.47) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=107 (TeamShred=-0) | 5s=630 | FEHP=1993 [S:1991/B:1993/G:1995] | SEHP=1964 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Enduring Speed (T2)
    Buy Order (Curve=0.1489, AvgFloat=0g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Close Quarters (@2.4k, +800) -> Melee Lifesteal (@3.2k, +800) -> Sprint Boots* (@4.0k, +800) -> Enduring Speed (@4.8k, +800, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.275 (Spi=1.29/Gun=1.27) | Cost=14,400 | Sl=10 (Act=0) | W/V/S=3200/6400/4800 | DPS=268 (TeamShred=7) | 5s=1567 | FEHP=5307 [S:5374/B:5309/G:5226] | SEHP=4539 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3)
    Buy Order (Curve=0.0874, AvgFloat=467g): Battle Vest (@6.4k, +1600) -> Enchanter's Emblem (@8.0k, +1600) -> Spirit Strike* (@8.8k, +800) -> Spirit Snatch (@11.2k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@12.8k, +1600) -> Stalker (@14.4k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.876 (Spi=1.86/Gun=1.90) | Cost=21,600 (+800 loss) | Sl=10 (Act=0) | W/V/S=5600/11200/4800 | DPS=325 (TeamShred=11) | 5s=1746 | FEHP=9416 [S:9313/B:9421/G:9528] | SEHP=8550 | UltR=12.0m | ShredB=11%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0792, AvgFloat=1543g): Escalating Resilience (@16.8k, +2400, upg:Extended Magazine) -> Spirit Resilience (@19.6k, +2800, sell:Extra Health) -> Bullet Resilience (@22.4k, +2800, sell:Melee Lifesteal)
- **`late_25.6k` Traj #2:** Score=1.876 (Spi=1.86/Gun=1.90) | Cost=21,600 (+800 loss) | Sl=10 (Act=0) | W/V/S=4800/12000/4800 | DPS=311 (TeamShred=11) | 5s=1679 | FEHP=9857 [S:9750/B:9863/G:9975] | SEHP=8931 | UltR=12.0m | ShredB=11%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.203 (Spi=3.17/Gun=3.29) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=493 (TeamShred=15) | 5s=2502 | FEHP=15231 [S:14902/B:15237/G:15613] | SEHP=13153 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0823, AvgFloat=200g): Scourge (@28.8k, +6400) -> Mystic Expansion* (@29.6k, +800) -> Point Blank (@32.0k, +2400, upg:Close Quarters) -> Greater Expansion (@34.4k, +2400, upg:Mystic Expansion) -> Juggernaut (@38.4k, +4000, upg:Enduring Speed, sell:Bullet Resist Shredder)
- **`end_38.4k` Traj #2:** Score=3.236 (Spi=3.19/Gun=3.35) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=4800/17600/14400 | DPS=468 (TeamShred=17) | 5s=2391 | FEHP=16413 [S:15918/B:16417/G:16999] | SEHP=14112 | UltR=22.1m | ShredB=11%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=4.091 (Spi=4.07/Gun=4.16) | Cost=46,400 (+4,800 loss) | Sl=12 (Act=1) | W/V/S=11200/22400/12800 | DPS=560 (TeamShred=36) | 5s=2802 | FEHP=21254 [S:21377/B:21259/G:21099] | SEHP=19104 | UltR=22.1m | ShredB=12%
    Items: Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0813, AvgFloat=600g): Debuff Reducer* (@40.0k, +1600) -> Spellbreaker (@44.8k, +4800, upg:Debuff Reducer) -> Hunter's Aura (@47.2k, +2400, sell:Battle Vest) -> Berserker (@49.6k, +2400, sell:Enchanter's Emblem) -> Melee Lifesteal* (@49.6k, +0, sell:Point Blank) -> Lifestrike (@51.2k, +2400, upg:Melee Lifesteal)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1158`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.485 (Spi=0.52/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=96 (TeamShred=-0) | 5s=583 | FEHP=2115 [S:2171/B:2114/G:2052] | SEHP=2018 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Enchanter's Emblem (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1548, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Enchanter's Emblem (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.583 (Spi=1.58/Gun=1.60) | Cost=14,400 | Sl=8 (Act=1) | W/V/S=800/8800/4800 | DPS=227 (TeamShred=5) | 5s=1341 | FEHP=6391 [S:6337/B:6394/G:6451] | SEHP=5232 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Buy Order (Curve=0.1015, AvgFloat=733g): Debuff Reducer (@6.4k, +1600) -> Bullet Resilience (@9.6k, +3200) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike) -> Cold Front (@14.4k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.710 (Spi=2.78/Gun=2.66) | Cost=23,200 | Sl=10 (Act=1) | W/V/S=3200/12000/8000 | DPS=297 (TeamShred=8) | 5s=1615 | FEHP=9773 [S:10126/B:9763/G:9367] | SEHP=8477 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.1093, AvgFloat=1029g): Spirit Resilience (@17.6k, +3200) -> Mystic Expansion* (@18.4k, +800) -> Escalating Resilience (@20.8k, +2400, upg:Extended Magazine) -> Greater Expansion (@23.2k, +2400, upg:Mystic Expansion)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.706 (Spi=4.81/Gun=4.66) | Cost=38,400 | Sl=12 (Act=2) | W/V/S=6400/24000/8000 | DPS=405 (TeamShred=29) | 5s=2075 | FEHP=18983 [S:19806/B:18954/G:18049] | SEHP=15596 | UltR=22.1m | ShredB=6%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1187, AvgFloat=400g): Colossus (@28.8k, +5600, upg:Extra Health) -> Hunter's Aura (@32.0k, +3200) -> Battle Vest (@33.6k, +1600) -> Spellbreaker (@38.4k, +4800, upg:Debuff Reducer)
- **`end_38.4k` Traj #2:** Score=4.627 (Spi=4.65/Gun=4.64) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=6400/22400/8000 | DPS=389 (TeamShred=29) | 5s=1973 | FEHP=17471 [S:17804/B:17467/G:17079] | SEHP=14102 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Battle Vest (T2), Enduring Speed (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.608 (Spi=6.62/Gun=6.65) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/33600/9600 | DPS=435 (TeamShred=35) | 5s=2301 | FEHP=26566 [S:26449/B:26616/G:26617] | SEHP=22167 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.1239, AvgFloat=1400g): Compress Cooldown* (@39.2k, +800, sell:Cold Front) -> Juggernaut (@44.0k, +4800, upg:Enduring Speed) -> Superior Cooldown (@45.6k, +1600, upg:Compress Cooldown) -> Witchmail (@51.2k, +5600, sell:Enchanter's Emblem)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0863`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.464 (Spi=0.46/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=117 (TeamShred=0) | 5s=697 | FEHP=1851 [S:1805/B:1851/G:1908] | SEHP=1855 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1492, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Stalker (@2.4k, +1600) -> Melee Lifesteal (@3.2k, +800) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.208 (Spi=1.21/Gun=1.21) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/4800/4800 | DPS=302 (TeamShred=4) | 5s=1704 | FEHP=4431 [S:4399/B:4435/G:4461] | SEHP=4342 | UltR=12.0m | ShredB=13%
    Items: Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3)
    Buy Order (Curve=0.0805, AvgFloat=467g): Close Quarters (@5.6k, +800) -> Lifestrike (@8.0k, +2400, upg:Melee Lifesteal) -> Rapid Rounds* (@8.8k, +800) -> Swift Striker (@9.6k, +800, upg:Rapid Rounds) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@14.4k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.880 (Spi=1.87/Gun=1.89) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=12800/8000/4800 | DPS=420 (TeamShred=10) | 5s=2235 | FEHP=8350 [S:8264/B:8357/G:8440] | SEHP=8539 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Buy Order (Curve=0.0753, AvgFloat=800g): Hunter's Aura (@17.6k, +3200) -> Spirit Resilience (@20.8k, +3200) -> Escalating Resilience (@23.2k, +2400, upg:Extended Magazine) -> Point Blank (@25.6k, +2400, upg:Close Quarters)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.618 (Spi=2.57/Gun=2.71) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=12800/14400/11200 | DPS=526 (TeamShred=14) | 5s=2751 | FEHP=13304 [S:12774/B:13308/G:13932] | SEHP=13515 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0688, AvgFloat=1200g): Scourge (@32.0k, +6400) -> Sprint Boots* (@32.8k, +800) -> Enduring Speed* (@33.6k, +800, upg:Sprint Boots) -> Juggernaut (@38.4k, +4800, upg:Enduring Speed)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.230 (Spi=3.19/Gun=3.32) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/11200 | DPS=520 (TeamShred=15) | 5s=2682 | FEHP=22816 [S:22199/B:22830/G:23531] | SEHP=23044 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0633, AvgFloat=1200g): Debuff Reducer* (@39.2k, +800, sell:Battle Vest) -> Spellbreaker (@44.0k, +4800, upg:Debuff Reducer) -> Bullet Resilience (@46.4k, +2400, sell:Stalker) -> Inhibitor (@51.2k, +4800, sell:Lifestrike)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -0.1% end / -0.2% curve vs Blind in `spirit_skew`):** Score=0.479 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=104 (TeamShred=-0) | 5s=618 | FEHP=2178 [S:2178/B:2178/G:2178] | SEHP=2089 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Close Quarters (T1), Extended Magazine (T1), Enchanter's Emblem (T2)
    Buy Order (Curve=0.1510, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Close Quarters (@2.4k, +800) -> Enchanter's Emblem (@4.0k, +1600) -> Sprint Boots (@4.8k, +800)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +4.8% end / +0.4% curve vs Blind in `spirit_skew`):** Score=1.362 (Spi=1.36/Gun=1.36) | Cost=13,600 | Sl=8 (Act=1) | W/V/S=1600/7200/4800 | DPS=231 (TeamShred=6) | 5s=1358 | FEHP=6486 [S:6486/B:6486/G:6486] | SEHP=5516 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Close Quarters (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0908, AvgFloat=733g): Enduring Speed (@5.6k, +800, upg:Sprint Boots) -> Spirit Resilience (@8.8k, +3200) -> Spirit Strike* (@9.6k, +800) -> Spirit Snatch (@12.0k, +2400, upg:Spirit Strike) -> Cold Front (@13.6k, +1600)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +5.4% end / +7.0% curve vs Blind in `spirit_skew`):** Score=1.958 (Spi=1.96/Gun=1.96) | Cost=21,600 | Sl=10 (Act=1) | W/V/S=8000/8800/4800 | DPS=363 (TeamShred=11) | 5s=1922 | FEHP=8918 [S:8918/B:8918/G:8918] | SEHP=7921 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3)
    Buy Order (Curve=0.0861, AvgFloat=1257g): Escalating Resilience (@16.0k, +2400, upg:Extended Magazine) -> Stalker (@17.6k, +1600) -> Debuff Reducer (@19.2k, +1600) -> Point Blank (@21.6k, +2400, upg:Close Quarters)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +8.3% end / +3.7% curve vs Blind in `spirit_skew`):** Score=3.409 (Spi=3.41/Gun=3.41) | Cost=37,600 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/16800/12800 | DPS=493 (TeamShred=18) | 5s=2495 | FEHP=17698 [S:17698/B:17698/G:17698] | SEHP=14449 | UltR=22.1m | ShredB=6%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0853, AvgFloat=600g): Mystic Expansion* (@25.6k, +800) -> Scourge (@28.8k, +6400) -> Bullet Resilience (@31.2k, +2400, sell:Cold Front) -> Greater Expansion (@33.6k, +2400, upg:Mystic Expansion) -> Spellbreaker (@38.4k, +4800, upg:Debuff Reducer)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +8.2% end / +3.9% curve vs Blind in `spirit_skew`):** Score=4.397 (Spi=4.40/Gun=4.40) | Cost=48,000 (+2,800 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/12800 | DPS=530 (TeamShred=22) | 5s=2751 | FEHP=25109 [S:25109/B:25109/G:25109] | SEHP=21445 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0847, AvgFloat=1900g): Witchmail (@44.4k, +6000, sell:Extra Health) -> Juggernaut (@49.2k, +4800, upg:Enduring Speed) -> Slowing Bullets* (@49.2k, +0, sell:Point Blank) -> Weighted Shots (@50.8k, +1600, upg:Slowing Bullets)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +0.4% end / -3.6% curve vs Blind in `gun_skew`):** Score=0.468 (Spi=0.47/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=1600/3200/0 | DPS=103 (TeamShred=-0) | 5s=620 | FEHP=1965 [S:1965/B:1965/G:1965] | SEHP=1893 | UltR=12.0m | ShredB=0%
    Items: Close Quarters (T1), Extended Magazine (T1), Battle Vest (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1409, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Close Quarters (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +6.0% end / +2.3% curve vs Blind in `gun_skew`):** Score=1.330 (Spi=1.33/Gun=1.33) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=4800/6400/2400 | DPS=215 (TeamShred=3) | 5s=1196 | FEHP=5969 [S:5969/B:5969/G:5969] | SEHP=5466 | UltR=12.0m | ShredB=7%
    Items: Spirit Strike (T1), Close Quarters (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0902, AvgFloat=733g): Bullet Resilience (@8.0k, +3200) -> Escalating Resilience (@10.4k, +2400, upg:Extended Magazine) -> Monster Rounds (@11.2k, +800) -> Bullet Resist Shredder (@12.8k, +1600) -> Spirit Strike (@13.6k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +13.6% end / +8.7% curve vs Blind in `gun_skew`):** Score=2.174 (Spi=2.17/Gun=2.17) | Cost=24,800 (+400 loss) | Sl=10 (Act=0) | W/V/S=5600/14400/4800 | DPS=330 (TeamShred=10) | 5s=1784 | FEHP=11881 [S:11881/B:11881/G:11881] | SEHP=11046 | UltR=12.0m | ShredB=11%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Juggernaut (T4)
    Buy Order (Curve=0.0883, AvgFloat=743g): Spirit Snatch (@16.0k, +2400, upg:Spirit Strike) -> Stalker (@17.6k, +1600) -> Debuff Reducer (@19.2k, +1600) -> Juggernaut (@24.0k, +4800, upg:Enduring Speed) -> Enchanter's Emblem (@25.2k, +1200, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +4.8% end / +4.8% curve vs Blind in `gun_skew`):** Score=3.488 (Spi=3.49/Gun=3.49) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/14400/14400 | DPS=520 (TeamShred=41) | 5s=2650 | FEHP=16804 [S:16804/B:16804/G:16804] | SEHP=14810 | UltR=22.1m | ShredB=17%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0876, AvgFloat=1000g): Hunter's Aura (@28.4k, +3200) -> Mystic Expansion* (@29.2k, +800) -> Scourge (@35.2k, +6000, sell:Close Quarters) -> Greater Expansion (@37.6k, +2400, upg:Mystic Expansion)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +6.6% end / +3.7% curve vs Blind in `gun_skew`):** Score=4.463 (Spi=4.46/Gun=4.46) | Cost=48,000 (+2,400 loss) | Sl=12 (Act=1) | W/V/S=8000/24000/16000 | DPS=535 (TeamShred=44) | 5s=2743 | FEHP=26037 [S:26037/B:26037/G:26037] | SEHP=22743 | UltR=22.1m | ShredB=12%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Plated Armor (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0866, AvgFloat=1600g): Plated Armor (@43.2k, +5600, sell:Bullet Resist Shredder) -> Spellbreaker (@48.0k, +4800, upg:Debuff Reducer) -> Compress Cooldown* (@48.8k, +800, sell:Enchanter's Emblem) -> Superior Cooldown (@50.4k, +1600, upg:Compress Cooldown)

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

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 22,400g spent, 3,200g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Spirit Resilience + Close Quarters (+Debuff Reducer) | -6.2% | Gun:+1.2% | -1.1% | -11.1% | OK | 400 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Spellbreaker | T4 vit | Spirit Resilience + Bullet Resilience | -5.0% | Spi:-0.4% | +2.6% | -11.8% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Warp Stone | T3 vit | Spirit Resilience + Close Quarters (+Extra Health) | -8.1% | Gun:-0.8% | -3.7% | -9.9% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Debuff Reducer | T2 vit | Bullet Resilience + Close Quarters (+Swift Striker) | -2.3% | binary | +8.3% | -13.9% | -11.2k V | 400 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Scourge | T4 spi | Spirit Resilience + Bullet Resilience | -4.3% | Spi:-2.4% | +27.5% | -23.7% | -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Bullet Resilience + Close Quarters (+Debuff Reducer) | -3.6% | Sus:-2.7% | +1.6% | -12.0% | OK | 400 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Bullet Resilience + Close Quarters (+Extra Health) | -2.7% | binary | +0.1% | -12.7% | -11.2k V, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Dispel Magic | T3 vit | Bullet Resilience + Close Quarters (+Extra Health) | -3.0% | binary | -2.4% | -5.5% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Bullet Resilience + Close Quarters (+Extra Health) | -4.1% | Sus:-3.2% | +8.3% | -14.3% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Counterspell | T3 vit | Bullet Resilience + Close Quarters (+Extra Health) | -8.2% | Spi:-3.6% | -3.2% | -13.1% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Metal Skin | T3 vit | Spirit Resilience + Close Quarters (+Extra Health) | -13.1% | Gun:-4.5% | -10.0% | -5.6% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Witchmail | T4 vit | Spirit Resilience + Bullet Resilience | -8.5% | Spi:-4.5% | +6.4% | -21.2% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Superior Duration | T3 spi | Bullet Resilience + Close Quarters (+Extra Health) | -4.6% | binary | +1.3% | -10.7% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Escalating Resilience + Close Quarters | -5.4% | Sus:-4.9% | -1.2% | -6.9% | OK | 800 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Majestic Leap | T3 vit | Bullet Resilience + Close Quarters (+Extra Health) | -5.0% | binary | -3.7% | -9.2% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Slowing Hex | T2 spi | Bullet Resilience + Close Quarters (+Debuff Reducer) | -5.7% | binary | +0.1% | -14.7% | -11.2k V | 400 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Stamina Mastery | T3 vit | Bullet Resilience + Close Quarters (+Extra Health) | -5.7% | binary | -3.3% | -12.8% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Unstoppable | T4 vit | Spirit Resilience + Bullet Resilience | -6.0% | binary | +5.5% | -22.4% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Plated Armor | T4 vit | Spirit Resilience + Bullet Resilience | -11.2% | Gun:-6.2% | +0.0% | -16.9% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Knockdown | T3 spi | Bullet Resilience + Close Quarters (+Extra Health) | -7.2% | binary | -0.9% | -14.2% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Indomitable | T4 vit | Spirit Resilience + Bullet Resilience | -10.1% | binary | +1.9% | -21.0% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Spirit Resilience + Bullet Resilience | -10.2% | binary | +2.4% | -23.6% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Inhibitor | T4 vit | Spirit Resilience + Bullet Resilience | -11.1% | Gun:-11.6% | +4.2% | -22.7% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Focus Lens | T4 spi | Spirit Resilience + Bullet Resilience | -11.9% | Spi:-11.9% | +22.7% | -33.8% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Crippling Headshot | T4 wea | Spirit Resilience + Bullet Resilience | -13.0% | Sus:-12.6% | +19.7% | -33.8% | +11.2k W, -11.2k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Phantom Strike | T4 vit | Spirit Resilience + Bullet Resilience | -13.4% | binary | +11.3% | -30.8% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Transcendent Cooldown | T4 spi | Spirit Resilience + Bullet Resilience | -13.4% | binary | +9.2% | -33.2% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Silencer | T4 wea | Spirit Resilience + Bullet Resilience | -16.7% | Spi:-15.6% | +7.3% | -32.4% | +11.2k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Spirit Resilience + Bullet Resilience | -19.8% | binary | +5.0% | -35.6% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spirit Resilience + Bullet Resilience | -19.8% | binary | +5.0% | -35.6% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spirit Resilience + Bullet Resilience | -21.7% | binary | -0.6% | -35.6% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Escalating Resilience + Juggernaut (+Enduring Speed) | -6.4% | Spi:+2.8% | -4.8% | -4.7% | -8.0k W | 1600 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Point Blank + Juggernaut (+Debuff Reducer) | -5.0% | Spi:+1.8% | -5.5% | -6.2% | -8.0k W | 1200 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Debuff Reducer | T2 vit | Point Blank (+Bullet Resist Shredder) | +1.0% | binary | -5.2% | +7.8% | -8.0k W | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Point Blank (+Bullet Resist Shredder) | -0.8% | Sus:+0.2% | -3.3% | +1.5% | -8.0k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Point Blank (+Bullet Resist Shredder) | -3.2% | Gun:-0.7% | -6.0% | +3.7% | -8.0k W | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Warp Stone | T3 vit | Scourge (+Hunter's Aura) | -8.1% | Gun:-2.5% | -12.7% | -4.9% | +11.2k W, -11.2k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Plated Armor | T4 vit | Enchanter's Emblem + Scourge (+Bullet Resist Shredder) | -12.2% | Gun:-2.8% | -15.9% | -8.1% | -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Slowing Hex | T2 spi | Point Blank (+Bullet Resist Shredder) | -3.5% | binary | -4.9% | +0.7% | -8.0k W, +16.0k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Toxic Bullets | T3 wea | Stalker + Point Blank (+Close Quarters) | -4.1% | Sus:-3.7% | -5.0% | -3.1% | -8.0k W | 800 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Scourge (+Weighted Shots) | -4.6% | Sus:-3.7% | -3.1% | -9.9% | +11.2k W, -11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Scourge (+Hunter's Aura) | -11.1% | Gun:-3.9% | -16.6% | -0.2% | +11.2k W, -11.2k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Dispel Magic | T3 vit | Battle Vest + Point Blank (+Close Quarters) | -3.9% | binary | -7.6% | +0.4% | -8.0k W | 800 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Counterspell | T3 vit | Juggernaut (+Debuff Reducer) | -7.3% | Spi:-4.0% | +0.6% | -13.9% | -16.0k V | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Superior Duration | T3 spi | Juggernaut (+Debuff Reducer) | -4.1% | binary | +3.6% | -9.9% | -16.0k V, +16.0k S | 800 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Unstoppable | T4 vit | Scourge | -4.6% | binary | -17.3% | +0.3% | +22.4k V, -11.2k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Focus Lens | T4 spi | Escalating Resilience + Juggernaut (+Enduring Speed) | -10.5% | Spi:-5.0% | +11.0% | -22.9% | -8.0k W, -16.0k V, +16.0k S | 1600 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Stamina Mastery | T3 vit | Juggernaut (+Debuff Reducer) | -5.0% | binary | +1.4% | -13.4% | -16.0k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Crippling Headshot | T4 wea | Point Blank + Juggernaut (+Debuff Reducer) | -6.5% | Sus:-6.1% | +5.4% | -14.9% | +11.2k W, -16.0k V | 1200 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Majestic Leap | T3 vit | Juggernaut (+Debuff Reducer) | -6.1% | binary | +0.8% | -10.1% | -16.0k V | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Inhibitor | T4 vit | Enchanter's Emblem + Scourge (+Bullet Resist Shredder) | -11.3% | Gun:-6.5% | -12.6% | -12.4% | -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Silencer | T4 wea | Escalating Resilience + Juggernaut (+Enduring Speed) | -13.0% | Spi:-6.7% | -1.3% | -21.3% | +11.2k W, -16.0k V | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Knockdown | T3 spi | Scourge (+Weighted Shots) | -7.0% | binary | -10.3% | -9.8% | +11.2k W, -11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Indomitable | T4 vit | Point Blank + Juggernaut (+Debuff Reducer) | -7.2% | binary | -10.2% | -4.2% | -8.0k W | 1200 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Point Blank + Juggernaut (+Debuff Reducer) | -7.5% | binary | -6.4% | -12.8% | -8.0k W, -16.0k V, +16.0k S | 1200 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Scourge | -8.5% | binary | -19.4% | -3.8% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Point Blank + Juggernaut (+Debuff Reducer) | -9.8% | binary | -2.0% | -14.9% | -8.0k W | 1200 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge | -14.9% | binary | -18.3% | -14.9% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -14.9% | binary | -18.3% | -14.9% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -16.9% | binary | -22.7% | -14.9% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -3.4% | Gun:+5.1% | -1.3% | -4.5% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Battle Vest + Colossus (+Extra Health) | -5.4% | Spi:+1.4% | +0.8% | -14.7% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Debuff Reducer | T2 vit | Enduring Speed + Spellbreaker (+Juggernaut) | +0.6% | binary | +0.2% | -0.2% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Spirit Resilience + Spellbreaker (+Unstoppable) | -12.3% | Gun:-0.6% | +3.2% | -22.2% | OK | 1600 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Warp Stone | T3 vit | Spellbreaker + Cold Front (+Superior Cooldown) | -8.5% | Gun:-1.3% | -2.7% | -17.8% | -22.4k V | 1600 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Unstoppable | T4 vit | Spellbreaker | -1.5% | binary | +2.3% | -9.0% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Scourge | T4 spi | Colossus + Cold Front (+Extra Health) | -2.9% | Spi:-1.6% | +14.8% | -8.7% | -22.4k V, +11.2k S | 800 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Hunter's Aura + Cold Front (+Stalker) | -3.0% | Sus:-2.2% | -3.9% | -6.6% | -8.0k S | 800 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Metal Skin | T3 vit | Spellbreaker + Cold Front (+Superior Cooldown) | -11.9% | Gun:-2.8% | -8.1% | -13.1% | -22.4k V | 1600 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Inhibitor | T4 vit | Spirit Resilience + Spellbreaker (+Debuff Reducer) | -13.3% | Gun:-3.2% | +3.9% | -23.0% | OK | 1600 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Superior Duration | T3 spi | Hunter's Aura | -3.3% | binary | -9.6% | -1.0% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Hunter's Aura | -3.7% | Sus:-3.4% | +0.9% | -6.6% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Counterspell | T3 vit | Hunter's Aura + Battle Vest (+Stalker) | -7.7% | Spi:-3.7% | -1.9% | -12.5% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Indomitable | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -4.0% | binary | +0.4% | -10.8% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Dispel Magic | T3 vit | Hunter's Aura | -4.3% | binary | -13.6% | +1.3% | -4.8k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Hunter's Aura | -5.5% | Sus:-4.8% | -3.6% | -5.1% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Transcendent Cooldown | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -4.9% | binary | +4.6% | -19.4% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Stamina Mastery | T3 vit | Hunter's Aura | -5.3% | binary | -14.1% | -5.1% | -4.8k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Slowing Hex | T2 spi | Hunter's Aura + Cold Front (+Stalker) | -5.5% | binary | -5.9% | -7.3% | OK | 800 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Divine Barrier | T4 vit | Colossus + Cold Front (+Extra Health) | -5.8% | binary | -9.3% | -9.9% | -8.0k S | 800 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Majestic Leap | T3 vit | Hunter's Aura | -6.2% | binary | -14.3% | -2.0% | -4.8k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Hunter's Aura | -6.6% | binary | -12.6% | -5.0% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -8.3% | Sus:-8.0% | +16.4% | -21.5% | +11.2k W, -22.4k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Phantom Strike | T4 vit | Colossus + Cold Front (+Extra Health) | -9.9% | binary | -1.5% | -16.9% | -8.0k S | 800 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Focus Lens | T4 spi | Colossus + Cold Front (+Extra Health) | -10.0% | Spi:-10.7% | +6.8% | -18.1% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Silencer | T4 wea | Battle Vest + Colossus (+Extra Health) | -14.7% | Spi:-11.3% | -1.9% | -22.1% | +11.2k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Colossus + Cold Front (+Extra Health) | -14.7% | binary | -8.0% | -19.5% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Colossus + Cold Front (+Extra Health) | -14.7% | binary | -8.0% | -19.5% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Colossus + Cold Front (+Extra Health) | -15.9% | binary | -12.7% | -19.5% | -22.4k V, +11.2k S | 800 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |