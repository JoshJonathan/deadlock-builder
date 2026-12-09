# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.9 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.9 Physics & Continuous-Progression Architecture (True 6v6 + Component-Stepped Buy Curves)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Continuous Soul-Curve & Component-Stepping Optimization:** Evaluates every phase transition across exact intermediate soul grids (`800g..51.2k`) via precedence-DAG buy-order DP with automatic zero-sell-loss intermediate component stepping (`*`) and universal sawtooth cash-float accounting, eliminating 5-checkpoint teleportation blind spots.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and empirical match-reach phase weights.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.428 (Spi=0.43/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=109 (TeamShred=1) | 5s=722 | FEHP=1643 [S:1645/B:1643/G:1641] | SEHP=1632 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.427 (Spi=0.43/Gun=0.42) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=100 (TeamShred=1) | 5s=642 | FEHP=1877 [S:1829/B:1877/G:1934] | SEHP=1856 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.181 (Spi=1.19/Gun=1.18) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=264 (TeamShred=6) | 5s=1506 | FEHP=4574 [S:4579/B:4577/G:4564] | SEHP=4076 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.255 (Spi=1.25/Gun=1.26) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=303 (TeamShred=7) | 5s=1724 | FEHP=4775 [S:4724/B:4779/G:4830] | SEHP=4288 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.797 (Spi=1.84/Gun=1.77) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=390 (TeamShred=12) | 5s=2153 | FEHP=7137 [S:7387/B:7131/G:6847] | SEHP=6367 | UltR=12.7m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.834 (Spi=1.88/Gun=1.81) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=415 (TeamShred=11) | 5s=2060 | FEHP=7299 [S:7486/B:7297/G:7079] | SEHP=6522 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.797 (Spi=2.80/Gun=2.80) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=458 (TeamShred=19) | 5s=2429 | FEHP=11674 [S:11648/B:11679/G:11696] | SEHP=10032 | UltR=23.2m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.922 (Spi=2.92/Gun=2.94) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=464 (TeamShred=15) | 5s=2262 | FEHP=14450 [S:14186/B:14457/G:14755] | SEHP=11968 | UltR=17.0m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0850):** early_4.8k=0.1400 (Fl=133g) | mid_14.4k=0.0826 (Fl=938g) | late_25.6k=0.0734 (Fl=1586g) | end_38.4k=0.0696 (Fl=2084g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0871):** early_4.8k=0.1342 (Fl=267g) | mid_14.4k=0.0859 (Fl=667g) | late_25.6k=0.0786 (Fl=686g) | end_38.4k=0.0702 (Fl=800g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0929` (+9.2% vs Phantom_Cluster0_Bashdown, +6.6% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.466 (Spi=0.46/Gun=0.47) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/3200/800 | DPS=104 (TeamShred=0) | 5s=645 | FEHP=2055 [S:2001/B:2055/G:2119] | SEHP=1973 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Extra Stamina (T1), Extended Magazine (T1), Battle Vest (T2)
    Buy Order (Curve=0.1474, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Spirit Strike (@2.4k, +800) -> Battle Vest (@4.0k, +1600) -> Extra Stamina (@4.8k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.244 (Spi=1.26/Gun=1.24) | Cost=13,600 | Sl=9 (Act=0) | W/V/S=2400/6400/4800 | DPS=249 (TeamShred=7) | 5s=1473 | FEHP=5231 [S:5293/B:5233/G:5155] | SEHP=4433 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Extra Stamina (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3)
    Buy Order (Curve=0.0877, AvgFloat=467g): Enchanter's Emblem (@6.4k, +1600) -> Sprint Boots* (@7.2k, +800) -> Enduring Speed (@8.0k, +800, upg:Sprint Boots) -> Spirit Snatch (@10.4k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@12.0k, +1600) -> Stalker (@13.6k, +1600)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.936 (Spi=1.92/Gun=1.97) | Cost=22,400 (+800 loss) | Sl=10 (Act=0) | W/V/S=4800/12800/4800 | DPS=319 (TeamShred=11) | 5s=1725 | FEHP=10058 [S:9930/B:10064/G:10200] | SEHP=9085 | UltR=12.0m | ShredB=11%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0818, AvgFloat=971g): Escalating Resilience (@16.0k, +2400, upg:Extended Magazine) -> Spirit Resilience (@19.2k, +3200) -> Bullet Resilience (@22.0k, +2800, sell:Extra Health) -> Debuff Reducer (@23.2k, +1200, sell:Extra Stamina)
- **`late_25.6k` Traj #2:** Score=1.957 (Spi=1.98/Gun=1.94) | Cost=23,200 (+400 loss) | Sl=10 (Act=0) | W/V/S=4800/12000/6400 | DPS=304 (TeamShred=9) | 5s=1644 | FEHP=9908 [S:10211/B:9902/G:9554] | SEHP=9042 | UltR=15.6m | ShredB=6%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.236 (Spi=3.19/Gun=3.35) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=4800/17600/14400 | DPS=468 (TeamShred=17) | 5s=2391 | FEHP=16413 [S:15918/B:16417/G:16999] | SEHP=14112 | UltR=22.1m | ShredB=11%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0804, AvgFloat=1900g): Mystic Expansion* (@25.6k, +800) -> Scourge (@30.4k, +6400) -> Juggernaut (@35.2k, +4800, upg:Enduring Speed) -> Greater Expansion (@37.6k, +2400, upg:Mystic Expansion)
- **`end_38.4k` Traj #2:** Score=3.122 (Spi=3.15/Gun=3.11) | Cost=35,200 (+800 loss) | Sl=12 (Act=1) | W/V/S=11200/11200/12800 | DPS=533 (TeamShred=30) | 5s=2695 | FEHP=13183 [S:13640/B:13170/G:12657] | SEHP=11372 | UltR=22.1m | ShredB=12%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=4.061 (Spi=4.02/Gun=4.17) | Cost=46,400 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=6400/24000/16000 | DPS=497 (TeamShred=32) | 5s=2578 | FEHP=22618 [S:22471/B:22628/G:22778] | SEHP=20086 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0816, AvgFloat=1100g): Hunter's Aura (@40.0k, +2400, sell:Bullet Resist Shredder) -> Spellbreaker (@44.8k, +4800, upg:Debuff Reducer) -> Lifestrike (@47.2k, +2400, sell:Enchanter's Emblem) -> Superior Cooldown (@49.6k, +2400, sell:Stalker)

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
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +4.8% end / +1.2% curve vs Blind in `spirit_skew`):** Score=0.479 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=1600/3200/0 | DPS=104 (TeamShred=-0) | 5s=618 | FEHP=2178 [S:2178/B:2178/G:2178] | SEHP=2089 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Sprint Boots (T1), Close Quarters (T1), Extended Magazine (T1), Enchanter's Emblem (T2)
    Buy Order (Curve=0.1510, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Close Quarters (@2.4k, +800) -> Enchanter's Emblem (@4.0k, +1600) -> Sprint Boots (@4.8k, +800)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +10.8% end / +2.7% curve vs Blind in `spirit_skew`):** Score=1.402 (Spi=1.40/Gun=1.40) | Cost=14,400 | Sl=9 (Act=0) | W/V/S=1600/8000/4800 | DPS=235 (TeamShred=7) | 5s=1378 | FEHP=6696 [S:6696/B:6696/G:6696] | SEHP=5690 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Extra Stamina (T1), Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0917, AvgFloat=667g): Enduring Speed (@5.6k, +800, upg:Sprint Boots) -> Extra Stamina (@6.4k, +800) -> Spirit Resilience (@9.6k, +3200) -> Spirit Strike* (@10.4k, +800) -> Spirit Snatch (@12.8k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@14.4k, +1600)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +12.8% end / +2.2% curve vs Blind in `spirit_skew`):** Score=2.165 (Spi=2.17/Gun=2.17) | Cost=24,800 (+800 loss) | Sl=10 (Act=1) | W/V/S=4800/8800/11200 | DPS=421 (TeamShred=12) | 5s=2229 | FEHP=10091 [S:10091/B:10091/G:10091] | SEHP=8212 | UltR=12.0m | ShredB=11%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Point Blank (T3), Scourge (T4)
    Buy Order (Curve=0.0843, AvgFloat=1543g): Stalker (@16.0k, +1600) -> Point Blank (@18.4k, +2400, upg:Close Quarters) -> Debuff Reducer (@19.6k, +1200, sell:Extended Magazine) -> Scourge (@25.6k, +6000, sell:Extra Stamina)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +4.3% end / +5.9% curve vs Blind in `spirit_skew`):** Score=3.293 (Spi=3.29/Gun=3.29) | Cost=36,000 (+800 loss) | Sl=12 (Act=1) | W/V/S=4800/16800/14400 | DPS=481 (TeamShred=20) | 5s=2443 | FEHP=17200 [S:17200/B:17200/G:17200] | SEHP=13392 | UltR=22.1m | ShredB=11%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Point Blank (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0843, AvgFloat=1100g): Bullet Resilience (@28.8k, +3200) -> Mystic Expansion* (@29.6k, +800) -> Greater Expansion (@32.0k, +2400, upg:Mystic Expansion) -> Spellbreaker (@36.8k, +4800, upg:Debuff Reducer)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +10.5% end / +4.7% curve vs Blind in `spirit_skew`):** Score=4.414 (Spi=4.41/Gun=4.41) | Cost=48,000 (+2,800 loss) | Sl=12 (Act=1) | W/V/S=6400/28800/12800 | DPS=524 (TeamShred=20) | 5s=2734 | FEHP=26226 [S:26226/B:26226/G:26226] | SEHP=21475 | UltR=22.1m | ShredB=0%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Point Blank (T3), Weighted Shots (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0844, AvgFloat=2000g): Witchmail (@42.8k, +6000, sell:Extra Health) -> Juggernaut (@47.6k, +4800, upg:Enduring Speed) -> Battle Vest (@48.4k, +800, sell:Bullet Resist Shredder) -> Weighted Shots (@50.8k, +2400, sell:Stalker)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +2.9% end / -1.0% curve vs Blind in `gun_skew`):** Score=0.484 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=111 (TeamShred=1) | 5s=664 | FEHP=2131 [S:2131/B:2131/G:2131] | SEHP=2045 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1440, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +13.5% end / +4.0% curve vs Blind in `gun_skew`):** Score=1.391 (Spi=1.39/Gun=1.39) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=5600/7200/1600 | DPS=232 (TeamShred=5) | 5s=1263 | FEHP=6490 [S:6490/B:6490/G:6490] | SEHP=5916 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0919, AvgFloat=667g): Bullet Resilience (@8.0k, +3200) -> Escalating Resilience (@10.4k, +2400, upg:Extended Magazine) -> Sprint Boots* (@11.2k, +800) -> Enduring Speed (@12.0k, +800, upg:Sprint Boots) -> Bullet Resist Shredder (@13.6k, +1600) -> Close Quarters (@14.4k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +7.5% end / +3.3% curve vs Blind in `gun_skew`):** Score=2.129 (Spi=2.13/Gun=2.13) | Cost=24,000 | Sl=10 (Act=0) | W/V/S=5600/13600/4800 | DPS=327 (TeamShred=10) | 5s=1764 | FEHP=11588 [S:11588/B:11588/G:11588] | SEHP=10634 | UltR=12.0m | ShredB=11%
    Items: Extra Health (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Juggernaut (T4)
    Buy Order (Curve=0.0875, AvgFloat=1029g): Spirit Strike* (@15.2k, +800) -> Spirit Snatch (@17.6k, +2400, upg:Spirit Strike) -> Debuff Reducer (@19.2k, +1600) -> Juggernaut (@24.0k, +4800, upg:Enduring Speed)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +1.8% end / +4.6% curve vs Blind in `gun_skew`):** Score=3.471 (Spi=3.47/Gun=3.47) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=495 (TeamShred=37) | 5s=2522 | FEHP=17402 [S:17402/B:17402/G:17402] | SEHP=15558 | UltR=22.1m | ShredB=12%
    Items: Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0875, AvgFloat=1050g): Hunter's Aura (@27.2k, +3200) -> Mystic Expansion* (@28.0k, +800) -> Greater Expansion (@30.4k, +2400, upg:Mystic Expansion) -> Spirit Resilience (@33.2k, +2800, sell:Close Quarters) -> Scourge (@38.4k, +5200, sell:Extra Health+Bullet Resist Shredder)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +4.6% end / +1.7% curve vs Blind in `gun_skew`):** Score=4.412 (Spi=4.41/Gun=4.41) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=2) | W/V/S=8000/24000/16000 | DPS=556 (TeamShred=44) | 5s=2864 | FEHP=24580 [S:24580/B:24580/G:24580] | SEHP=21145 | UltR=22.1m | ShredB=12%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0867, AvgFloat=1500g): Extra Health* (@39.2k, +800) -> Colossus (@44.8k, +5600, upg:Extra Health) -> Spellbreaker (@49.6k, +4800, upg:Debuff Reducer) -> Superior Cooldown (@51.2k, +1600, sell:Spirit Resilience)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem | -4.2% | Gun:+0.6% | -0.2% | -5.3% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Stalker | +0.6% | binary | -9.2% | +6.1% | +8.0k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Stalker | -1.5% | Sus:+0.1% | -8.2% | +2.1% | +8.0k V | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Enchanter's Emblem + Stalker | -7.4% | Gun:-2.3% | -11.7% | -0.5% | +8.0k V | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Enchanter's Emblem + Stalker | -10.9% | Gun:-3.0% | -17.5% | +7.4% | +8.0k V | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Stalker | -3.8% | binary | -8.8% | -1.3% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Enchanter's Emblem + Stalker | -3.8% | binary | -10.7% | +1.9% | +8.0k V | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Bullet Resist Shredder + Stalker | -6.0% | Sus:-4.4% | -7.8% | -3.3% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Enduring Speed + Stalker | -4.7% | binary | -12.2% | +5.2% | +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Greater Expansion | T3 spi | Bullet Resist Shredder + Stalker | -5.5% | binary | -14.7% | -0.9% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Superior Duration | T3 spi | Bullet Resist Shredder + Stalker | -6.8% | binary | -14.2% | -1.8% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Bullet Resist Shredder + Stalker | -8.7% | binary | -15.6% | -3.2% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Toxic Bullets | T3 wea | Enchanter's Emblem + Bullet Resist Shredder | -9.9% | Sus:-9.2% | +2.8% | -15.3% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Counterspell | T3 vit | Bullet Resist Shredder + Stalker | -11.1% | Spi:-9.4% | -21.5% | -2.5% | +8.0k V, -4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Stamina Mastery | T3 vit | Enduring Speed + Stalker + upg:Extra Stamina | -9.4% | binary | -11.8% | -3.1% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,200g spent, 2,400g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Scourge | T4 spi | Bullet Resilience + Debuff Reducer | -2.7% | Spi:+4.2% | +25.4% | -13.8% | -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Bullet Resilience + upg:Debuff Reducer | -7.0% | Spi:+2.0% | +0.0% | -5.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Battle Vest + Bullet Resilience | -11.3% | Spi:-0.4% | +4.8% | -17.7% | OK | 800 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Warp Stone | T3 vit | Spirit Resilience | -8.4% | Gun:-1.1% | +0.4% | -14.4% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Healbane | T2 vit | Debuff Reducer | -3.0% | Sus:-2.0% | +1.0% | -6.2% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Spirit Resilience | -9.2% | Gun:-2.3% | +0.9% | -16.8% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Greater Expansion | T3 spi | Bullet Resilience | -2.9% | binary | +4.7% | -17.0% | -11.2k V, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Bullet Resilience | -4.2% | Sus:-3.4% | +13.1% | -18.6% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Slowing Hex | T2 spi | Debuff Reducer | -3.7% | binary | -0.2% | -6.8% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Plated Armor | T4 vit | Spirit Resilience + Debuff Reducer | -13.5% | Gun:-3.7% | -2.5% | -11.4% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Counterspell | T3 vit | Bullet Resilience | -8.2% | Spi:-3.7% | +1.2% | -17.4% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Dispel Magic | T3 vit | Bullet Resilience | -3.9% | binary | +1.4% | -10.7% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Focus Lens | T4 spi | Battle Vest + Bullet Resilience | -11.1% | Spi:-4.0% | +20.6% | -25.5% | -11.2k V, +11.2k S | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Superior Duration | T3 spi | Bullet Resilience | -4.7% | binary | +5.9% | -15.1% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Spirit Resilience | -13.3% | Gun:-4.8% | -6.0% | -10.2% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Bullet Resilience | -5.2% | binary | +0.5% | -13.6% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Toxic Bullets | T3 wea | Bullet Resilience | -5.7% | Sus:-5.3% | +12.5% | -20.4% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Unstoppable | T4 vit | Bullet Resilience + upg:Debuff Reducer | -5.4% | binary | +2.7% | -13.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Stamina Mastery | T3 vit | Bullet Resilience | -6.2% | binary | +0.8% | -17.1% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Inhibitor | T4 vit | Enchanter's Emblem + Spirit Resilience | -14.5% | Gun:-6.5% | +3.3% | -19.0% | OK | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Knockdown | T3 spi | Bullet Resilience | -7.3% | binary | +3.7% | -18.5% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Escalating Resilience + Debuff Reducer (+Extended Magazine) | -8.0% | Sus:-7.5% | +10.9% | -10.0% | +8.0k W | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Escalating Resilience + Bullet Resilience (+Extended Magazine) | -16.4% | Spi:-8.3% | +1.7% | -23.7% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Bullet Resilience + Debuff Reducer | -10.1% | binary | -0.7% | -12.8% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Bullet Resilience + Debuff Reducer | -10.1% | binary | -0.2% | -15.5% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Escalating Resilience + Debuff Reducer (+Extended Magazine) | -10.4% | binary | -3.5% | -9.1% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Phantom Strike | T4 vit | Escalating Resilience + Debuff Reducer (+Extended Magazine) | -12.4% | binary | -2.1% | -10.5% | -4.8k W, +16.0k V | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Escalating Resilience + Debuff Reducer (+Extended Magazine) | -16.9% | binary | -8.3% | -12.4% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Escalating Resilience + Debuff Reducer (+Extended Magazine) | -16.9% | binary | -8.3% | -12.4% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Escalating Resilience + Debuff Reducer (+Extended Magazine) | -18.9% | binary | -13.2% | -12.4% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -1.9% | Spi:+5.0% | -0.2% | -2.7% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Bullet Resilience + Juggernaut (+Enduring Speed) | -9.7% | Spi:+2.1% | +5.9% | -26.7% | OK | 1600 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Plated Armor | T4 vit | Scourge | -9.3% | Gun:-2.8% | -20.4% | +2.0% | +22.4k V, -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.5% | binary | +1.4% | -10.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Toxic Bullets | T3 wea | Greater Expansion | -4.1% | Sus:-3.7% | +8.7% | -4.5% | +8.0k W | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Return Fire | T2 vit | Spirit Resilience | -9.2% | Gun:-3.8% | +0.7% | -15.0% | OK | 1600 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Bullet Resilience | -5.0% | Sus:-4.1% | +3.4% | -16.6% | OK | 1600 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Greater Expansion | -4.7% | binary | -0.7% | +4.9% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Greater Expansion | -5.7% | Sus:-4.8% | +6.7% | -3.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Greater Expansion | -7.4% | Gun:-4.9% | -1.3% | +1.6% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Superior Duration | T3 spi | Greater Expansion | -5.2% | binary | +1.1% | +0.2% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Focus Lens | T4 spi | Bullet Resilience + Juggernaut (+Enduring Speed) | -13.9% | Spi:-5.6% | +17.9% | -34.8% | -16.0k V, +16.0k S | 1600 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Stamina Mastery | T3 vit | Greater Expansion | -6.1% | binary | -1.0% | -3.1% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Silencer | T4 wea | Escalating Resilience + Juggernaut (+Enduring Speed) | -11.9% | Spi:-6.2% | -0.6% | -20.9% | +8.0k W, -16.0k V | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Crippling Headshot | T4 wea | Scourge | -7.0% | Sus:-6.5% | -3.9% | -12.9% | +11.2k W, -11.2k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Metal Skin | T3 vit | Greater Expansion | -10.9% | Gun:-6.6% | -5.2% | +7.2% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Greater Expansion | -6.7% | binary | -1.3% | +0.8% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Inhibitor | T4 vit | Scourge | -8.6% | Gun:-6.8% | -16.9% | -3.8% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Counterspell | T3 vit | Greater Expansion | -7.2% | Spi:-7.8% | -0.4% | -3.4% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Greater Expansion | -7.9% | binary | -1.2% | -2.9% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Indomitable | T4 vit | Scourge | -8.0% | binary | -19.1% | -0.8% | +22.4k V, -11.2k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Slowing Hex | T2 spi | Escalating Resilience | -8.4% | binary | -8.7% | -5.9% | -4.8k W, +16.0k S | 1600 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Divine Barrier | T4 vit | Scourge | -8.6% | binary | -19.2% | -4.5% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Scourge | -9.0% | binary | -15.6% | -12.0% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Phantom Strike | T4 vit | Scourge | -10.0% | binary | -12.4% | -12.1% | +22.4k V, -11.2k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge | -15.1% | binary | -19.1% | -15.1% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -15.1% | binary | -19.1% | -15.1% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -17.1% | binary | -23.3% | -15.1% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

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