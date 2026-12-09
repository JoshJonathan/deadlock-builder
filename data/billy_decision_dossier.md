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
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0852):** early_4.8k=0.1379 (Fl=133g) | mid_14.4k=0.0816 (Fl=938g) | late_25.6k=0.0751 (Fl=1586g) | end_38.4k=0.0705 (Fl=2084g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0872):** early_4.8k=0.1341 (Fl=267g) | mid_14.4k=0.0842 (Fl=667g) | late_25.6k=0.0800 (Fl=686g) | end_38.4k=0.0709 (Fl=800g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0923` (+8.3% vs Phantom_Cluster0_Bashdown, +5.8% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.469 (Spi=0.47/Gun=0.46) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/3200/800 | DPS=105 (TeamShred=0) | 5s=637 | FEHP=1981 [S:1979/B:1981/G:1983] | SEHP=1953 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Enduring Speed (T2)
    Buy Order (Curve=0.1483, AvgFloat=0g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Spirit Strike (@2.4k, +800) -> Melee Lifesteal (@3.2k, +800) -> Sprint Boots* (@4.0k, +800) -> Enduring Speed (@4.8k, +800, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.277 (Spi=1.27/Gun=1.28) | Cost=13,600 | Sl=8 (Act=1) | W/V/S=800/8000/4800 | DPS=218 (TeamShred=4) | 5s=1314 | FEHP=6000 [S:5961/B:6003/G:6041] | SEHP=5145 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Buy Order (Curve=0.0861, AvgFloat=800g): Enchanter's Emblem (@6.4k, +1600) -> Spirit Snatch (@8.8k, +2400, upg:Spirit Strike) -> Bullet Resilience (@12.0k, +3200) -> Cold Front (@13.6k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.972 (Spi=1.97/Gun=1.99) | Cost=23,200 (+400 loss) | Sl=10 (Act=1) | W/V/S=6400/12000/4800 | DPS=314 (TeamShred=16) | 5s=1687 | FEHP=10476 [S:10559/B:10478/G:10370] | SEHP=9512 | UltR=12.0m | ShredB=8%
    Items: Extra Health (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Buy Order (Curve=0.0812, AvgFloat=800g): Escalating Resilience (@16.0k, +2400, upg:Extended Magazine) -> Hunter's Aura (@19.2k, +3200) -> Spirit Resilience (@22.4k, +3200) -> Debuff Reducer (@23.6k, +1200, sell:Melee Lifesteal)
- **`late_25.6k` Traj #2:** Score=1.999 (Spi=1.99/Gun=2.02) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=8000/11200/4800 | DPS=363 (TeamShred=11) | 5s=1921 | FEHP=9640 [S:9535/B:9646/G:9757] | SEHP=8750 | UltR=12.0m | ShredB=11%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.239 (Spi=3.20/Gun=3.33) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=483 (TeamShred=30) | 5s=2455 | FEHP=15826 [S:15623/B:15833/G:16058] | SEHP=13655 | UltR=22.1m | ShredB=12%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0802, AvgFloat=1650g): Mystic Expansion* (@25.6k, +800) -> Stalker (@26.0k, +1600) -> Scourge (@32.0k, +6000, sell:Extra Health) -> Juggernaut (@36.8k, +4800, upg:Enduring Speed) -> Greater Expansion (@38.4k, +1600, upg:Mystic Expansion, sell:Cold Front)
- **`end_38.4k` Traj #2:** Score=3.044 (Spi=3.06/Gun=3.04) | Cost=33,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=8000/12800/12800 | DPS=500 (TeamShred=15) | 5s=2537 | FEHP=13285 [S:13644/B:13278/G:12868] | SEHP=11435 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=4.143 (Spi=4.13/Gun=4.20) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=12800/22400/12800 | DPS=569 (TeamShred=32) | 5s=2843 | FEHP=21527 [S:21651/B:21532/G:21368] | SEHP=19357 | UltR=22.1m | ShredB=6%
    Items: Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0815, AvgFloat=1000g): Close Quarters* (@39.2k, +800) -> Point Blank (@41.6k, +2400, upg:Close Quarters) -> Spellbreaker (@46.4k, +4800, upg:Debuff Reducer) -> Lifestrike (@48.8k, +2400, sell:Enchanter's Emblem) -> Berserker (@51.2k, +2400, sell:Stalker)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1163`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.485 (Spi=0.52/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/4000/0 | DPS=96 (TeamShred=-0) | 5s=583 | FEHP=2115 [S:2171/B:2114/G:2052] | SEHP=2018 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Enchanter's Emblem (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1548, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Sprint Boots* (@2.4k, +800) -> Enduring Speed (@3.2k, +800, upg:Sprint Boots) -> Enchanter's Emblem (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.458 (Spi=1.45/Gun=1.48) | Cost=12,800 | Sl=7 (Act=0) | W/V/S=800/8800/3200 | DPS=195 (TeamShred=5) | 5s=1156 | FEHP=6152 [S:6052/B:6155/G:6267] | SEHP=5008 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Buy Order (Curve=0.1008, AvgFloat=867g): Debuff Reducer (@6.4k, +1600) -> Bullet Resilience (@9.6k, +3200) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.743 (Spi=2.80/Gun=2.71) | Cost=23,200 | Sl=10 (Act=0) | W/V/S=4800/12000/6400 | DPS=322 (TeamShred=12) | 5s=1727 | FEHP=9649 [S:9932/B:9642/G:9320] | SEHP=8327 | UltR=22.1m | ShredB=6%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.1106, AvgFloat=800g): Spirit Resilience (@16.0k, +3200) -> Mystic Expansion* (@16.8k, +800) -> Escalating Resilience (@19.2k, +2400, upg:Extended Magazine) -> Stalker (@20.8k, +1600) -> Greater Expansion (@23.2k, +2400, upg:Mystic Expansion)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.797 (Spi=4.94/Gun=4.72) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=4800/24000/9600 | DPS=394 (TeamShred=16) | 5s=2044 | FEHP=18062 [S:18971/B:18025/G:17037] | SEHP=14755 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1201, AvgFloat=1100g): Colossus (@28.8k, +5600, upg:Extra Health) -> Battle Vest (@30.4k, +1600) -> Compress Cooldown* (@32.0k, +1600) -> Spellbreaker (@36.8k, +4800, upg:Debuff Reducer) -> Superior Cooldown (@38.4k, +1600, upg:Compress Cooldown)
- **`end_38.4k` Traj #2:** Score=4.757 (Spi=4.74/Gun=4.82) | Cost=37,600 (+800 loss) | Sl=12 (Act=0) | W/V/S=4800/23200/9600 | DPS=375 (TeamShred=16) | 5s=1936 | FEHP=18494 [S:18471/B:18500/G:18510] | SEHP=15624 | UltR=22.1m | ShredB=6%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.608 (Spi=6.62/Gun=6.65) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/33600/9600 | DPS=435 (TeamShred=35) | 5s=2301 | FEHP=26566 [S:26449/B:26616/G:26617] | SEHP=22167 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.1243, AvgFloat=1900g): Juggernaut (@43.2k, +4800, upg:Enduring Speed) -> Witchmail (@48.8k, +5600, sell:Enchanter's Emblem) -> Hunter's Aura (@51.2k, +2400, sell:Stalker)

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
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +1.1% end / +0.3% curve vs Blind in `spirit_skew`):** Score=0.479 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=104 (TeamShred=-0) | 5s=618 | FEHP=2178 [S:2178/B:2178/G:2178] | SEHP=2089 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Close Quarters (T1), Extended Magazine (T1), Enchanter's Emblem (T2)
    Buy Order (Curve=0.1510, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Close Quarters (@2.4k, +800) -> Enchanter's Emblem (@4.0k, +1600) -> Sprint Boots (@4.8k, +800)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +6.8% end / +0.9% curve vs Blind in `spirit_skew`):** Score=1.362 (Spi=1.36/Gun=1.36) | Cost=13,600 | Sl=8 (Act=1) | W/V/S=1600/7200/4800 | DPS=231 (TeamShred=6) | 5s=1358 | FEHP=6486 [S:6486/B:6486/G:6486] | SEHP=5516 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Close Quarters (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0908, AvgFloat=733g): Enduring Speed (@5.6k, +800, upg:Sprint Boots) -> Spirit Resilience (@8.8k, +3200) -> Spirit Strike* (@9.6k, +800) -> Spirit Snatch (@12.0k, +2400, upg:Spirit Strike) -> Cold Front (@13.6k, +1600)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +3.7% end / +5.7% curve vs Blind in `spirit_skew`):** Score=2.049 (Spi=2.05/Gun=2.05) | Cost=24,000 | Sl=10 (Act=1) | W/V/S=5600/13600/4800 | DPS=327 (TeamShred=11) | 5s=1747 | FEHP=11029 [S:11029/B:11029/G:11029] | SEHP=9642 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Close Quarters (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Spellbreaker (T4)
    Buy Order (Curve=0.0864, AvgFloat=914g): Escalating Resilience (@16.0k, +2400, upg:Extended Magazine) -> Stalker (@17.6k, +1600) -> Debuff Reducer* (@19.2k, +1600) -> Spellbreaker (@24.0k, +4800, upg:Debuff Reducer)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +7.3% end / +4.1% curve vs Blind in `spirit_skew`):** Score=3.409 (Spi=3.41/Gun=3.41) | Cost=37,600 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/16800/12800 | DPS=493 (TeamShred=18) | 5s=2495 | FEHP=17698 [S:17698/B:17698/G:17698] | SEHP=14449 | UltR=22.1m | ShredB=6%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Point Blank (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0837, AvgFloat=1200g): Bullet Resilience (@27.2k, +3200) -> Mystic Expansion* (@28.0k, +800) -> Scourge (@33.6k, +5600, sell:Cold Front) -> Greater Expansion (@36.0k, +2400, upg:Mystic Expansion) -> Point Blank (@38.4k, +2400, upg:Close Quarters)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +6.5% end / +4.2% curve vs Blind in `spirit_skew`):** Score=4.397 (Spi=4.40/Gun=4.40) | Cost=48,000 (+2,800 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/12800 | DPS=530 (TeamShred=22) | 5s=2751 | FEHP=25109 [S:25109/B:25109/G:25109] | SEHP=21445 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0847, AvgFloat=2050g): Witchmail (@44.4k, +6000, sell:Extra Health) -> Juggernaut (@49.2k, +4800, upg:Enduring Speed) -> Weighted Shots (@50.8k, +1600, sell:Point Blank)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], -6.7% end / -4.0% curve vs Blind in `gun_skew`):** Score=0.427 (Spi=0.43/Gun=0.43) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=2400/1600/0 | DPS=100 (TeamShred=-0) | 5s=608 | FEHP=1793 [S:1793/B:1793/G:1793] | SEHP=1725 | UltR=12.0m | ShredB=0%
    Items: Close Quarters (T1), Extended Magazine (T1), Monster Rounds (T1), Battle Vest (T2)
    Buy Order (Curve=0.1395, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Close Quarters (@1.6k, +800) -> Battle Vest (@3.2k, +1600) -> Monster Rounds (@4.0k, +800)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +3.8% end / +2.6% curve vs Blind in `gun_skew`):** Score=1.330 (Spi=1.33/Gun=1.33) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=4800/6400/2400 | DPS=215 (TeamShred=3) | 5s=1196 | FEHP=5969 [S:5969/B:5969/G:5969] | SEHP=5466 | UltR=12.0m | ShredB=7%
    Items: Spirit Strike (T1), Close Quarters (T1), Monster Rounds (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0907, AvgFloat=667g): Bullet Resilience (@7.2k, +3200) -> Escalating Resilience (@9.6k, +2400, upg:Extended Magazine) -> Sprint Boots* (@10.4k, +800) -> Enduring Speed (@11.2k, +800, upg:Sprint Boots) -> Bullet Resist Shredder (@12.8k, +1600) -> Spirit Strike (@13.6k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +9.4% end / +4.7% curve vs Blind in `gun_skew`):** Score=2.174 (Spi=2.17/Gun=2.17) | Cost=24,800 (+400 loss) | Sl=10 (Act=0) | W/V/S=5600/14400/4800 | DPS=330 (TeamShred=10) | 5s=1784 | FEHP=11881 [S:11881/B:11881/G:11881] | SEHP=11046 | UltR=12.0m | ShredB=11%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Juggernaut (T4)
    Buy Order (Curve=0.0883, AvgFloat=743g): Spirit Snatch (@16.0k, +2400, upg:Spirit Strike) -> Stalker (@17.6k, +1600) -> Debuff Reducer (@19.2k, +1600) -> Juggernaut (@24.0k, +4800, upg:Enduring Speed) -> Enchanter's Emblem (@25.2k, +1200, sell:Monster Rounds)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +3.3% end / +3.5% curve vs Blind in `gun_skew`):** Score=3.488 (Spi=3.49/Gun=3.49) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/14400/14400 | DPS=520 (TeamShred=41) | 5s=2650 | FEHP=16804 [S:16804/B:16804/G:16804] | SEHP=14810 | UltR=22.1m | ShredB=17%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0861, AvgFloat=1650g): Hunter's Aura (@28.4k, +3200) -> Mystic Expansion* (@29.2k, +800) -> Scourge (@35.2k, +6000, sell:Close Quarters) -> Greater Expansion (@37.6k, +2400, upg:Mystic Expansion)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +4.7% end / +3.3% curve vs Blind in `gun_skew`):** Score=4.417 (Spi=4.42/Gun=4.42) | Cost=48,000 (+2,400 loss) | Sl=12 (Act=2) | W/V/S=6400/24000/17600 | DPS=541 (TeamShred=42) | 5s=2787 | FEHP=25495 [S:25495/B:25495/G:25495] | SEHP=21906 | UltR=22.1m | ShredB=11%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0869, AvgFloat=1700g): Colossus (@43.2k, +5600, sell:Enchanter's Emblem) -> Spellbreaker (@48.0k, +4800, upg:Debuff Reducer) -> Superior Cooldown (@50.4k, +2400, sell:Stalker)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Melee Lifesteal + Extended Magazine | +0.9% | binary | -5.7% | +4.0% | OK | 800 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Melee Lifesteal + Extended Magazine | -1.0% | Sus:+0.8% | -4.3% | -0.1% | OK | 800 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Melee Lifesteal + Extended Magazine | -2.8% | Gun:-1.0% | -6.7% | +2.7% | OK | 800 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Cold Front | -4.5% | binary | -7.3% | -3.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Enduring Speed + Enchanter's Emblem | -12.2% | Gun:-4.7% | -8.4% | +2.4% | OK | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Warp Stone | T3 vit | Enchanter's Emblem + Cold Front | -11.5% | Gun:-5.6% | -14.0% | -6.5% | -4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Bullet Resilience | -13.5% | Spi:-6.8% | +1.7% | -19.9% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Decay | T3 spi | Enduring Speed + Cold Front | -8.6% | Sus:-7.0% | -0.7% | -5.1% | -8.0k V | 800 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Dispel Magic | T3 vit | Enduring Speed + Enchanter's Emblem | -7.1% | binary | -2.7% | -1.2% | OK | 800 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Greater Expansion | T3 spi | Enchanter's Emblem + Cold Front | -7.3% | binary | -5.9% | -9.3% | -8.0k V | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Enduring Speed + Enchanter's Emblem | -8.1% | binary | -1.0% | -10.3% | OK | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Enduring Speed + Cold Front | -8.3% | binary | -15.6% | +0.4% | -4.8k S | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Superior Duration | T3 spi | Enduring Speed + Cold Front | -10.2% | binary | -8.0% | -4.1% | -8.0k V | 800 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Enduring Speed + Cold Front | -11.3% | binary | -9.5% | -5.0% | -8.0k V | 800 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Toxic Bullets | T3 wea | Spirit Snatch (+Spirit Strike) | -12.5% | Sus:-11.6% | -12.4% | -12.5% | -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,600g spent, 2,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Warp Stone | T3 vit | Spirit Resilience | -8.7% | Gun:-1.7% | +0.3% | -12.3% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Healbane | T2 vit | Debuff Reducer | -2.7% | Sus:-1.8% | +1.3% | -5.8% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Spirit Resilience | -2.5% | binary | +5.0% | -15.1% | -11.2k V, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Toxic Bullets | T3 wea | Hunter's Aura | -3.7% | Sus:-3.2% | +1.2% | -8.3% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Return Fire | T2 vit | Debuff Reducer | -4.7% | Gun:-3.6% | -1.6% | -3.0% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Scourge | T4 spi | Spirit Resilience + Hunter's Aura | -4.0% | Spi:-4.4% | +12.3% | -11.2% | -4.8k W, -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Decay | T3 spi | Hunter's Aura | -5.6% | Sus:-4.6% | -2.4% | -6.4% | -4.8k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Spirit Resilience | -13.3% | Gun:-4.7% | -5.8% | -7.1% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Spellbreaker | T4 vit | Escalating Resilience + Hunter's Aura + upg:Debuff Reducer (+Extended Magazine) | -13.2% | Spi:-5.2% | -20.7% | +0.9% | -4.8k W, +16.0k V | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Dispel Magic | T3 vit | Spirit Resilience | -5.3% | binary | +1.2% | -9.2% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Hunter's Aura | -5.6% | binary | -9.9% | -2.6% | -4.8k W, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Slowing Hex | T2 spi | Debuff Reducer | -5.9% | binary | -0.1% | -8.5% | -11.2k V | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Stamina Mastery | T3 vit | Spirit Resilience | -7.0% | binary | +0.7% | -16.8% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Plated Armor | T4 vit | Spirit Resilience + Hunter's Aura | -14.3% | Gun:-7.1% | -16.0% | -9.5% | -4.8k W | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Majestic Leap | T3 vit | Spirit Resilience | -7.6% | binary | +0.3% | -13.4% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Witchmail | T4 vit | Spirit Resilience + Hunter's Aura | -9.5% | Spi:-8.0% | -8.7% | -12.5% | -4.8k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Counterspell | T3 vit | Hunter's Aura | -10.1% | Spi:-8.3% | -14.7% | -7.1% | -4.8k W | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Spirit Resilience | -9.3% | binary | +4.0% | -18.0% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Spirit Resilience + Hunter's Aura | -10.3% | Sus:-9.8% | +7.8% | -23.4% | +8.0k W, -11.2k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Inhibitor | T4 vit | Spirit Resilience + Hunter's Aura | -13.3% | Gun:-10.9% | -11.9% | -15.0% | -4.8k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Transcendent Cooldown | T4 spi | Spirit Resilience + Hunter's Aura | -12.3% | binary | -5.5% | -22.6% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Unstoppable | T4 vit | Escalating Resilience + Hunter's Aura + upg:Debuff Reducer (+Extended Magazine) | -13.0% | binary | -18.8% | -7.7% | -4.8k W, +16.0k V | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Indomitable | T4 vit | Spirit Resilience + Hunter's Aura | -13.2% | binary | -14.6% | -13.4% | -4.8k W | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Focus Lens | T4 spi | Spirit Resilience + Hunter's Aura | -12.6% | Spi:-14.4% | +4.6% | -23.1% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Divine Barrier | T4 vit | Spirit Resilience + Hunter's Aura | -15.0% | binary | -14.7% | -16.8% | -4.8k W | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Spirit Resilience + Hunter's Aura | -14.3% | Spi:-15.1% | -5.1% | -21.3% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Spirit Resilience + Hunter's Aura | -16.4% | binary | -5.1% | -23.8% | -4.8k W | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Spirit Resilience + Hunter's Aura | -20.2% | binary | -10.4% | -25.3% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spirit Resilience + Hunter's Aura | -20.2% | binary | -10.4% | -25.3% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spirit Resilience + Hunter's Aura | -22.1% | binary | -15.2% | -25.3% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.9% | Spi:+4.3% | -0.2% | -4.4% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut + Stalker (+Enduring Speed) | -3.6% | Spi:+3.5% | -1.4% | -9.4% | -8.0k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Healbane | T2 vit | Stalker | -1.3% | Sus:-0.4% | -3.5% | -0.1% | -8.0k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Plated Armor | T4 vit | Scourge | -9.2% | Gun:-2.4% | -21.1% | +3.5% | +22.4k V, -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Return Fire | T2 vit | Stalker | -3.6% | Gun:-2.6% | -6.3% | +2.6% | -8.0k W | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Focus Lens | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -7.1% | Spi:-3.3% | +9.2% | -18.1% | -8.0k W, -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -4.2% | binary | +1.4% | -11.9% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Toxic Bullets | T3 wea | Greater Expansion | -5.1% | Sus:-4.7% | +6.1% | -4.5% | +11.2k W, -11.2k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Juggernaut (+Enduring Speed) | -4.8% | binary | +4.0% | -14.0% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Decay | T3 spi | Greater Expansion | -5.6% | Sus:-4.8% | +6.5% | -2.8% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Slowing Hex | T2 spi | Stalker | -4.9% | binary | -6.7% | -1.1% | -8.0k W | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Counterspell | T3 vit | Juggernaut (+Enduring Speed) | -8.1% | Spi:-5.1% | +0.9% | -18.0% | -16.0k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Warp Stone | T3 vit | Greater Expansion | -7.7% | Gun:-5.1% | -2.8% | +2.6% | -11.2k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Crippling Headshot | T4 wea | Juggernaut + Stalker (+Enduring Speed) | -5.7% | Sus:-5.3% | +8.1% | -17.7% | +11.2k W, -16.0k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Stamina Mastery | T3 vit | Juggernaut (+Battle Vest) | -5.5% | binary | +1.1% | -12.8% | -16.0k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Dispel Magic | T3 vit | Greater Expansion | -5.5% | binary | -2.2% | +4.5% | -11.2k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Indomitable | T4 vit | Juggernaut + Stalker (+Enduring Speed) | -5.7% | binary | -6.2% | -7.3% | -8.0k W | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Silencer | T4 wea | Juggernaut + Stalker (+Enduring Speed) | -10.3% | Spi:-5.9% | -3.8% | -16.8% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Transcendent Cooldown | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -6.1% | binary | -2.4% | -15.7% | -8.0k W, -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Metal Skin | T3 vit | Greater Expansion | -10.9% | Gun:-6.4% | -6.6% | +9.3% | -11.2k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Juggernaut (+Battle Vest) | -6.8% | binary | +0.0% | -9.4% | -16.0k V | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Inhibitor | T4 vit | Scourge | -8.8% | Gun:-6.9% | -17.7% | -3.3% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Divine Barrier | T4 vit | Juggernaut + Stalker (+Enduring Speed) | -7.6% | binary | -6.0% | -10.9% | -8.0k W | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Knockdown | T3 spi | Greater Expansion | -7.8% | binary | -1.2% | -2.7% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Phantom Strike | T4 vit | Juggernaut + Stalker (+Enduring Speed) | -9.2% | binary | +1.1% | -17.7% | -8.0k W | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -13.9% | binary | -5.9% | -19.8% | -8.0k W, -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -13.9% | binary | -5.9% | -19.8% | -8.0k W, -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut + Stalker (+Enduring Speed) | -15.9% | binary | -10.8% | -19.8% | -8.0k W, -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -2.9% | Gun:+5.4% | -1.3% | -4.1% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -1.8% | Spi:+0.0% | +5.5% | -12.1% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Unstoppable | T4 vit | Spellbreaker | -1.5% | binary | +2.3% | -8.9% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Spirit Resilience | -7.5% | Gun:-1.9% | +0.9% | -10.3% | OK | 1600 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Scourge | T4 spi | Battle Vest + Colossus (+Extra Health) | -6.6% | Spi:-2.2% | +21.0% | -15.6% | -22.4k V, +16.0k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Battle Vest | -3.0% | Sus:-2.4% | +2.8% | -7.3% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Superior Duration | T3 spi | Superior Cooldown | -2.5% | binary | -0.1% | +3.0% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Inhibitor | T4 vit | Spirit Resilience + Spellbreaker (+Debuff Reducer) | -13.1% | Gun:-3.1% | +3.9% | -22.9% | OK | 1600 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Warp Stone | T3 vit | Superior Cooldown | -4.4% | Gun:-3.1% | -4.8% | +5.6% | -8.0k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Dispel Magic | T3 vit | Superior Cooldown | -3.2% | binary | -3.9% | +5.6% | -8.0k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Toxic Bullets | T3 wea | Superior Cooldown | -4.1% | Sus:-3.8% | +6.7% | -2.7% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Superior Cooldown | -4.8% | Sus:-4.1% | +6.1% | -1.2% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Stamina Mastery | T3 vit | Superior Cooldown | -4.3% | binary | -4.5% | -1.2% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Indomitable | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -4.4% | binary | -0.1% | -10.7% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Metal Skin | T3 vit | Superior Cooldown | -7.5% | Gun:-4.5% | -9.9% | +13.5% | -8.0k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Superior Cooldown | -5.2% | binary | -4.7% | +2.0% | -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Slowing Hex | T2 spi | Battle Vest | -5.6% | binary | +0.7% | -8.0% | +11.2k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Knockdown | T3 spi | Superior Cooldown | -5.7% | binary | -3.0% | -1.1% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Divine Barrier | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -6.0% | binary | +0.3% | -14.6% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Counterspell | T3 vit | Superior Cooldown | -6.3% | Spi:-6.2% | -3.8% | -1.7% | -8.0k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Transcendent Cooldown | T4 spi | Spellbreaker + upg:Superior Cooldown (+Debuff Reducer) | -6.8% | binary | +2.7% | -15.4% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Crippling Headshot | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -7.8% | Sus:-7.5% | +19.0% | -21.5% | +11.2k W, -22.4k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Debuff Reducer | T2 vit | Spellbreaker | -9.4% | binary | +0.0% | -17.5% | -22.4k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Phantom Strike | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -10.2% | binary | +8.4% | -20.8% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Focus Lens | T4 spi | Battle Vest + Colossus (+Extra Health) | -13.1% | Spi:-10.6% | +13.4% | -23.4% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Silencer | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -10.4% | Spi:-11.3% | +4.8% | -20.1% | +11.2k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -14.2% | binary | +2.4% | -23.1% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -14.2% | binary | +2.4% | -23.1% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -15.5% | binary | -3.0% | -23.1% | -22.4k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |