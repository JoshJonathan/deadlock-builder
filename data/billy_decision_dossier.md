# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.9 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.9 Physics & Continuous-Progression Architecture (True 6v6 + Component-Stepped Buy Curves)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Continuous Soul-Curve & Component-Stepping Optimization:** Evaluates every phase transition across exact intermediate soul grids (`800g..51.2k`) via precedence-DAG buy-order DP with automatic zero-sell-loss intermediate component stepping (`*`) and universal sawtooth cash-float accounting, eliminating 5-checkpoint teleportation blind spots.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and empirical match-reach phase weights.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.407 (Spi=0.41/Gun=0.40) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=106 (TeamShred=1) | 5s=690 | FEHP=1546 [S:1547/B:1546/G:1544] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.425 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=101 (TeamShred=1) | 5s=669 | FEHP=1765 [S:1721/B:1765/G:1819] | SEHP=1850 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.162 (Spi=1.17/Gun=1.16) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=241 (TeamShred=5) | 5s=1340 | FEHP=4727 [S:4734/B:4730/G:4714] | SEHP=4368 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.184 (Spi=1.18/Gun=1.19) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=276 (TeamShred=6) | 5s=1526 | FEHP=4692 [S:4644/B:4695/G:4743] | SEHP=4246 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.726 (Spi=1.77/Gun=1.70) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=342 (TeamShred=10) | 5s=1843 | FEHP=7347 [S:7610/B:7341/G:7043] | SEHP=6858 | UltR=12.7m | ShredB=19%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.727 (Spi=1.76/Gun=1.70) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=356 (TeamShred=10) | 5s=1712 | FEHP=7408 [S:7602/B:7406/G:7180] | SEHP=6861 | UltR=12.0m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.474 (Spi=2.48/Gun=2.48) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=380 (TeamShred=14) | 5s=1987 | FEHP=11501 [S:11491/B:11507/G:11502] | SEHP=10692 | UltR=21.8m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.570 (Spi=2.57/Gun=2.58) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=375 (TeamShred=11) | 5s=1776 | FEHP=14161 [S:13878/B:14170/G:14486] | SEHP=12561 | UltR=15.5m | ShredB=13%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0811):** early_4.8k=0.1350 (Fl=133g) | mid_14.4k=0.0793 (Fl=938g) | late_25.6k=0.0705 (Fl=1586g) | end_38.4k=0.0639 (Fl=1394g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0828):** early_4.8k=0.1309 (Fl=267g) | mid_14.4k=0.0823 (Fl=667g) | late_25.6k=0.0748 (Fl=686g) | end_38.4k=0.0637 (Fl=800g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Bashdown T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0894` (+10.2% vs Phantom_Cluster0_Bashdown, +7.9% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R0/CG1 @6AP]):** Score=0.466 (Spi=0.46/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=107 (TeamShred=1) | 5s=601 | FEHP=2036 [S:1984/B:2036/G:2098] | SEHP=1933 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1444, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.256 (Spi=1.26/Gun=1.26) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/6400/3200 | DPS=232 (TeamShred=5) | 5s=1291 | FEHP=5367 [S:5404/B:5369/G:5318] | SEHP=4936 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extra Stamina (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0867, AvgFloat=467g): Enchanter's Emblem (@6.4k, +1600) -> Sprint Boots* (@7.2k, +800) -> Enduring Speed (@8.0k, +800, upg:Sprint Boots) -> Spirit Strike* (@8.8k, +800) -> Spirit Snatch (@11.2k, +2400, upg:Spirit Strike) -> Escalating Resilience (@13.6k, +2400, upg:Extended Magazine) -> Extra Stamina (@14.4k, +800)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.913 (Spi=1.89/Gun=1.96) | Cost=24,000 (+800 loss) | Sl=10 (Act=1) | W/V/S=8000/11200/4800 | DPS=314 (TeamShred=15) | 5s=1637 | FEHP=10112 [S:9950/B:10118/G:10295] | SEHP=9419 | UltR=12.0m | ShredB=15%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
    Buy Order (Curve=0.0780, AvgFloat=914g): Cold Front (@16.0k, +1600) -> Bullet Resilience (@19.2k, +3200) -> Spirit Resilience (@22.0k, +2800, sell:Extra Health) -> Hunter's Aura (@24.8k, +2800, sell:Extra Stamina)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=2.892 (Spi=2.83/Gun=3.04) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=418 (TeamShred=21) | 5s=2116 | FEHP=15609 [S:14956/B:15609/G:16393] | SEHP=14183 | UltR=22.1m | ShredB=15%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0738, AvgFloat=1000g): Mystic Expansion* (@25.6k, +800) -> Scourge (@32.0k, +6400) -> Greater Expansion (@34.4k, +2400, upg:Mystic Expansion) -> Juggernaut (@38.4k, +4000, upg:Enduring Speed, sell:Cold Front)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.835 (Spi=3.86/Gun=3.83) | Cost=48,000 (+2,400 loss) | Sl=12 (Act=1) | W/V/S=6400/28800/12800 | DPS=428 (TeamShred=22) | 5s=2193 | FEHP=25092 [S:25847/B:25076/G:24217] | SEHP=23383 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0741, AvgFloat=1400g): Debuff Reducer* (@40.0k, +1600) -> Spellbreaker (@44.8k, +4800, upg:Debuff Reducer) -> Witchmail (@50.4k, +5600, sell:Stalker)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1173`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG1 @6AP]):** Score=0.539 (Spi=0.54/Gun=0.54) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/3200/800 | DPS=106 (TeamShred=1) | 5s=628 | FEHP=1977 [S:1974/B:1977/G:1981] | SEHP=1829 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Extra Stamina (T1), Extended Magazine (T1), Enduring Speed (T2)
    Buy Order (Curve=0.1593, AvgFloat=0g): Extra Health (@0.8k, +800) -> Extended Magazine (@1.6k, +800) -> Extra Stamina (@2.4k, +800) -> Sprint Boots* (@3.2k, +800) -> Enduring Speed (@4.0k, +800, upg:Sprint Boots) -> Spirit Strike (@4.8k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.602 (Spi=1.59/Gun=1.62) | Cost=14,400 | Sl=9 (Act=1) | W/V/S=800/8000/5600 | DPS=222 (TeamShred=6) | 5s=1276 | FEHP=6256 [S:6199/B:6258/G:6320] | SEHP=4951 | UltR=14.4m | ShredB=0%
    Items: Mystic Expansion (T1), Extra Health (T1), Extra Stamina (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Buy Order (Curve=0.1070, AvgFloat=733g): Enchanter's Emblem (@6.4k, +1600) -> Bullet Resilience (@9.6k, +3200) -> Spirit Snatch (@12.0k, +2400, upg:Spirit Strike) -> Cold Front (@13.6k, +1600) -> Mystic Expansion (@14.4k, +800)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.841 (Spi=2.86/Gun=2.85) | Cost=24,800 (+800 loss) | Sl=9 (Act=1) | W/V/S=0/16800/8000 | DPS=261 (TeamShred=8) | 5s=1415 | FEHP=11260 [S:11302/B:11263/G:11205] | SEHP=9204 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
    Buy Order (Curve=0.1092, AvgFloat=971g): Spirit Resilience (@17.6k, +3200) -> Juggernaut (@22.4k, +4800, upg:Enduring Speed) -> Debuff Reducer (@23.6k, +1200, sell:Extended Magazine) -> Greater Expansion (@25.6k, +2000, upg:Mystic Expansion, sell:Extra Stamina)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.625 (Spi=4.68/Gun=4.61) | Cost=36,800 (+1,600 loss) | Sl=10 (Act=1) | W/V/S=0/28800/8000 | DPS=289 (TeamShred=12) | 5s=1448 | FEHP=20418 [S:20761/B:20416/G:20011] | SEHP=15721 | UltR=22.1m | ShredB=0%
    Items: Compress Cooldown (T2), Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1154, AvgFloat=800g): Battle Vest (@27.2k, +1600) -> Spellbreaker (@32.0k, +4800, upg:Debuff Reducer) -> Compress Cooldown (@33.6k, +1600) -> Colossus (@38.4k, +4800, upg:Extra Health, sell:Cold Front)
- **`end_38.4k` Traj #2:** Score=4.615 (Spi=4.52/Gun=4.83) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=4800/24000/8000 | DPS=356 (TeamShred=16) | 5s=1750 | FEHP=17680 [S:16913/B:17676/G:18608] | SEHP=14649 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.342 (Spi=6.34/Gun=6.41) | Cost=48,000 (+2,400 loss) | Sl=12 (Act=2) | W/V/S=6400/28800/12800 | DPS=473 (TeamShred=35) | 5s=2333 | FEHP=28004 [S:28426/B:28000/G:27502] | SEHP=23249 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1212, AvgFloat=1000g): Extended Magazine* (@39.2k, +800) -> Escalating Resilience (@41.6k, +2400, upg:Extended Magazine) -> Hunter's Aura (@44.8k, +3200) -> Scourge (@50.4k, +5600, sell:Compress Cooldown)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Bashdown T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Chain Gang T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0821`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R1/CG0 @6AP]):** Score=0.454 (Spi=0.45/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/800/1600 | DPS=125 (TeamShred=1) | 5s=724 | FEHP=1616 [S:1597/B:1616/G:1638] | SEHP=1702 | UltR=12.0m | ShredB=14%
    Items: Melee Lifesteal (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Stalker (T2)
    Buy Order (Curve=0.1460, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Stalker (@2.4k, +1600) -> Melee Lifesteal (@3.2k, +800) -> Bullet Resist Shredder (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.158 (Spi=1.16/Gun=1.16) | Cost=14,400 | Sl=10 (Act=0) | W/V/S=4800/4800/4800 | DPS=283 (TeamShred=4) | 5s=1548 | FEHP=4489 [S:4446/B:4494/G:4533] | SEHP=4173 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3)
    Buy Order (Curve=0.0789, AvgFloat=267g): Extra Health (@5.6k, +800) -> Spirit Strike* (@6.4k, +800) -> Spirit Snatch (@8.8k, +2400, upg:Spirit Strike) -> Sprint Boots* (@9.6k, +800) -> Enduring Speed (@10.4k, +800, upg:Sprint Boots) -> Battle Vest (@12.0k, +1600) -> Close Quarters (@12.8k, +800) -> Rapid Rounds* (@13.6k, +800) -> Swift Striker (@14.4k, +800, upg:Rapid Rounds)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.714 (Spi=1.73/Gun=1.71) | Cost=24,800 (+800 loss) | Sl=10 (Act=1) | W/V/S=7200/12800/4800 | DPS=341 (TeamShred=10) | 5s=1784 | FEHP=9294 [S:9407/B:9297/G:9152] | SEHP=8184 | UltR=12.0m | ShredB=24%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Hunter's Aura (T3), Colossus (T4)
    Buy Order (Curve=0.0692, AvgFloat=1600g): Hunter's Aura (@17.2k, +2800, sell:Extended Magazine) -> Spirit Resilience (@20.0k, +2800, sell:Melee Lifesteal) -> Colossus (@25.6k, +5600, upg:Extra Health)
- **`late_25.6k` Traj #2:** Score=1.728 (Spi=1.72/Gun=1.75) | Cost=24,800 (+800 loss) | Sl=10 (Act=1) | W/V/S=7200/6400/11200 | DPS=401 (TeamShred=10) | 5s=2121 | FEHP=7310 [S:7242/B:7317/G:7380] | SEHP=6755 | UltR=12.0m | ShredB=24%
    Items: Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Hunter's Aura (T3), Scourge (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.421 (Spi=2.41/Gun=2.44) | Cost=36,800 (+800 loss) | Sl=12 (Act=2) | W/V/S=12800/12800/11200 | DPS=495 (TeamShred=14) | 5s=2485 | FEHP=12983 [S:13149/B:12986/G:12776] | SEHP=12139 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Colossus (T4)
    Buy Order (Curve=0.0637, AvgFloat=1000g): Extended Magazine* (@26.4k, +800) -> Escalating Resilience (@28.8k, +2400, upg:Extended Magazine) -> Scourge (@35.2k, +6400) -> Point Blank (@37.6k, +2400, upg:Close Quarters)
- **`end_38.4k` Traj #2:** Score=2.415 (Spi=2.38/Gun=2.48) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=9600/16000/11200 | DPS=435 (TeamShred=14) | 5s=2252 | FEHP=14245 [S:13942/B:14255/G:14589] | SEHP=14504 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.034 (Spi=2.99/Gun=3.12) | Cost=48,000 (+2,400 loss) | Sl=12 (Act=2) | W/V/S=11200/25600/11200 | DPS=476 (TeamShred=15) | 5s=2389 | FEHP=24010 [S:23468/B:24026/G:24631] | SEHP=21745 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0595, AvgFloat=1600g): Juggernaut (@42.4k, +4800, upg:Enduring Speed) -> Debuff Reducer* (@43.2k, +800, sell:Battle Vest) -> Spellbreaker (@48.0k, +4800, upg:Debuff Reducer) -> Bullet Resilience (@50.4k, +2400, sell:Stalker)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Blasted T1 (2 AP) -> Blasted T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +1.0% end / -2.1% curve vs Blind in `spirit_skew`):** Score=0.460 (Spi=0.46/Gun=0.46) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=800/2400/1600 | DPS=111 (TeamShred=-0) | 5s=655 | FEHP=1789 [S:1789/B:1789/G:1789] | SEHP=1759 | UltR=12.0m | ShredB=0%
    Items: Melee Lifesteal (T1), Extended Magazine (T1), Cold Front (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1423, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Sprint Boots* (@1.6k, +800) -> Enduring Speed (@2.4k, +800, upg:Sprint Boots) -> Melee Lifesteal (@3.2k, +800) -> Cold Front (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +8.0% end / +2.9% curve vs Blind in `spirit_skew`):** Score=1.358 (Spi=1.36/Gun=1.36) | Cost=14,400 | Sl=9 (Act=1) | W/V/S=1600/8000/4800 | DPS=220 (TeamShred=6) | 5s=1272 | FEHP=6678 [S:6678/B:6678/G:6678] | SEHP=5821 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0906, AvgFloat=667g): Extra Health (@5.6k, +800) -> Enchanter's Emblem (@7.2k, +1600) -> Spirit Strike* (@8.0k, +800) -> Spirit Snatch (@10.4k, +2400, upg:Spirit Strike) -> Spirit Resilience (@13.6k, +3200) -> Close Quarters (@14.4k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +7.5% end / +0.8% curve vs Blind in `spirit_skew`):** Score=2.021 (Spi=2.02/Gun=2.02) | Cost=24,800 (+800 loss) | Sl=10 (Act=2) | W/V/S=4800/8800/11200 | DPS=358 (TeamShred=10) | 5s=1897 | FEHP=10241 [S:10241/B:10241/G:10241] | SEHP=9082 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4)
    Buy Order (Curve=0.0801, AvgFloat=1543g): Stalker (@16.0k, +1600) -> Escalating Resilience (@18.4k, +2400, upg:Extended Magazine) -> Debuff Reducer (@19.6k, +1200, sell:Close Quarters) -> Scourge (@25.6k, +6000, sell:Melee Lifesteal)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +4.4% end / +6.4% curve vs Blind in `spirit_skew`):** Score=2.900 (Spi=2.90/Gun=2.90) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=2) | W/V/S=6400/16000/14400 | DPS=416 (TeamShred=14) | 5s=2103 | FEHP=16679 [S:16679/B:16679/G:16679] | SEHP=14956 | UltR=15.6m | ShredB=6%
    Items: Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0771, AvgFloat=500g): Bullet Resilience (@28.8k, +3200) -> Rapid Rounds* (@29.6k, +800) -> Swift Striker (@30.4k, +800, upg:Rapid Rounds) -> Spellbreaker (@35.2k, +4800, upg:Debuff Reducer) -> Mystic Expansion* (@35.6k, +400, sell:Extra Health) -> Greater Expansion (@38.0k, +2400, upg:Mystic Expansion)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], -0.3% end / -0.0% curve vs Blind in `spirit_skew`):** Score=3.878 (Spi=3.88/Gun=3.88) | Cost=48,000 (+2,800 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/12800 | DPS=441 (TeamShred=22) | 5s=2264 | FEHP=24785 [S:24785/B:24785/G:24785] | SEHP=22119 | UltR=22.1m | ShredB=15%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0732, AvgFloat=1800g): Witchmail (@43.6k, +5600, sell:Cold Front) -> Hunter's Aura (@46.0k, +2400, sell:Swift Striker) -> Juggernaut (@50.8k, +4800, upg:Enduring Speed)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +1.6% end / +0.2% curve vs Blind in `gun_skew`):** Score=0.485 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=109 (TeamShred=1) | 5s=634 | FEHP=2147 [S:2147/B:2147/G:2147] | SEHP=2039 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1413, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +7.4% end / +1.3% curve vs Blind in `gun_skew`):** Score=1.349 (Spi=1.35/Gun=1.35) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=2400/7200/4800 | DPS=227 (TeamShred=6) | 5s=1320 | FEHP=6500 [S:6500/B:6500/G:6500] | SEHP=5633 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Buy Order (Curve=0.0901, AvgFloat=667g): Bullet Resilience (@8.0k, +3200) -> Spirit Strike* (@8.8k, +800) -> Spirit Snatch (@11.2k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@12.8k, +1600) -> Sprint Boots* (@13.6k, +800) -> Enduring Speed (@14.4k, +800, upg:Sprint Boots)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +5.7% end / +2.7% curve vs Blind in `gun_skew`):** Score=2.095 (Spi=2.10/Gun=2.10) | Cost=24,800 (+400 loss) | Sl=10 (Act=0) | W/V/S=4800/15200/4800 | DPS=299 (TeamShred=21) | 5s=1597 | FEHP=12652 [S:12652/B:12652/G:12652] | SEHP=11199 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Hunter's Aura (T3), Juggernaut (T4)
    Buy Order (Curve=0.0836, AvgFloat=971g): Hunter's Aura (@17.6k, +3200) -> Debuff Reducer (@19.2k, +1600) -> Juggernaut (@24.0k, +4800, upg:Enduring Speed) -> Enchanter's Emblem (@25.2k, +1200, sell:Extended Magazine)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +1.4% end / +5.8% curve vs Blind in `gun_skew`):** Score=3.160 (Spi=3.16/Gun=3.16) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/14400/14400 | DPS=449 (TeamShred=29) | 5s=2277 | FEHP=16687 [S:16687/B:16687/G:16687] | SEHP=15555 | UltR=22.1m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0812, AvgFloat=1000g): Extended Magazine* (@26.0k, +800) -> Escalating Resilience (@28.4k, +2400, upg:Extended Magazine) -> Mystic Expansion* (@29.2k, +800) -> Scourge (@35.2k, +6000, sell:Extra Health) -> Greater Expansion (@37.6k, +2400, upg:Mystic Expansion)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +6.5% end / +2.7% curve vs Blind in `gun_skew`):** Score=4.053 (Spi=4.05/Gun=4.05) | Cost=48,000 (+2,400 loss) | Sl=12 (Act=1) | W/V/S=6400/28800/12800 | DPS=412 (TeamShred=26) | 5s=2096 | FEHP=29728 [S:29728/B:29728/G:29728] | SEHP=28622 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Plated Armor (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0785, AvgFloat=1600g): Plated Armor (@43.2k, +5600, sell:Bullet Resist Shredder) -> Spellbreaker (@48.0k, +4800, upg:Debuff Reducer) -> Spirit Resilience (@50.4k, +2400, sell:Stalker)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Spirit Snatch + Enchanter's Emblem (+Bullet Resilience) | -12.7% | Gun:+2.2% | -20.6% | -3.0% | +8.0k V | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enduring Speed | -1.4% | binary | -0.4% | +2.8% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Enduring Speed | -3.9% | Sus:-2.4% | +0.2% | -1.2% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Spirit Snatch + Enchanter's Emblem (+Bullet Resist Shredder) | -13.7% | Gun:-3.8% | -11.9% | -10.3% | +8.0k V | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Slowing Hex | T2 spi | Enduring Speed | -4.2% | binary | +3.7% | -4.0% | +4.8k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Enchanter's Emblem + Enduring Speed | -12.5% | Gun:-4.6% | -9.2% | +3.6% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Dispel Magic | T3 vit | Escalating Resilience + Extra Stamina (+Extended Magazine) | -5.8% | binary | -10.3% | +3.0% | -4.8k W, +8.0k V | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Escalating Resilience + Extra Stamina (+Extended Magazine) | -7.3% | Sus:-5.8% | +4.2% | -8.1% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Escalating Resilience + Extra Stamina (+Extended Magazine) | -6.5% | binary | -11.0% | -0.5% | -4.8k W, +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Greater Expansion | T3 spi | Escalating Resilience + Extra Stamina (+Extended Magazine) | -6.9% | binary | -3.2% | -5.9% | -4.8k W, +4.8k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Counterspell | T3 vit | Escalating Resilience + Extra Stamina (+Extended Magazine) | -10.9% | Spi:-8.0% | -10.3% | -5.2% | -4.8k W, +8.0k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Superior Duration | T3 spi | Escalating Resilience + Extra Stamina (+Extended Magazine) | -8.1% | binary | -2.8% | -6.7% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Escalating Resilience + Enduring Speed + upg:Extra Stamina (+Bullet Resist Shredder) | -8.5% | binary | -2.6% | -5.0% | -4.8k W, +4.8k S | 400 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Toxic Bullets | T3 wea | Escalating Resilience + Extra Stamina (+Extended Magazine) | -9.7% | Sus:-9.0% | +3.2% | -11.1% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Escalating Resilience + Extra Stamina (+Extended Magazine) | -9.9% | binary | -4.0% | -8.1% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Scourge | T4 spi | Bullet Resilience + Hunter's Aura | -5.4% | Spi:+3.8% | +17.0% | -18.0% | -8.0k W, -11.2k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Bullet Resilience + Hunter's Aura | -9.1% | Spi:+2.2% | -8.3% | -10.5% | -8.0k W | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Debuff Reducer | T2 vit | Battle Vest | +1.2% | binary | -0.2% | -0.5% | OK | 800 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Enchanter's Emblem + Cold Front (+Bullet Resist Shredder) | -4.8% | Gun:+0.5% | -0.4% | -6.2% | OK | 800 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Witchmail | T4 vit | Bullet Resilience + Hunter's Aura | -11.0% | Spi:-0.2% | -3.7% | -18.9% | -8.0k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Healbane | T2 vit | Battle Vest | -1.3% | Sus:-0.3% | +1.7% | -6.2% | OK | 800 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Hunter's Aura + Battle Vest (+Debuff Reducer) | -0.7% | binary | -5.5% | -6.1% | -8.0k W, +8.0k S | 800 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Hunter's Aura + Cold Front (+Debuff Reducer) | -1.9% | Sus:-0.9% | -1.8% | -3.2% | -8.0k W | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Spirit Resilience + Cold Front (+Bullet Resist Shredder) | -9.6% | Gun:-0.9% | +0.5% | -15.2% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Bullet Resilience + Battle Vest (+Debuff Reducer) | -8.8% | Spi:-2.0% | +1.1% | -20.0% | OK | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Slowing Hex | T2 spi | Cold Front + Battle Vest (+Debuff Reducer) | -2.2% | binary | -4.8% | -3.0% | OK | 800 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Superior Duration | T3 spi | Hunter's Aura + Battle Vest (+Debuff Reducer) | -2.5% | binary | -4.5% | -4.4% | -8.0k W, +8.0k S | 800 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Hunter's Aura + Battle Vest (+Debuff Reducer) | -3.1% | Sus:-2.6% | +1.4% | -10.1% | OK | 800 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Bullet Resilience + Cold Front (+Bullet Resist Shredder) | -2.6% | binary | +1.7% | -8.3% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Focus Lens | T4 spi | Bullet Resilience + Hunter's Aura | -11.4% | Spi:-4.2% | +11.7% | -26.2% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Stamina Mastery | T3 vit | Enduring Speed + Hunter's Aura (+Debuff Reducer) | -4.3% | binary | -8.3% | -3.4% | -8.0k W | 400 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Bullet Resilience + Cold Front (+Bullet Resist Shredder) | -4.5% | binary | +0.6% | -11.9% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Metal Skin | T3 vit | Enduring Speed + Spirit Resilience (+Debuff Reducer) | -13.1% | Gun:-4.6% | -5.5% | -5.5% | OK | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Plated Armor | T4 vit | Spirit Resilience + Hunter's Aura | -12.8% | Gun:-5.6% | -10.0% | -11.8% | -8.0k W | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Knockdown | T3 spi | Hunter's Aura + Cold Front (+Debuff Reducer) | -5.7% | binary | -11.4% | -3.2% | -8.0k W | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Unstoppable | T4 vit | Bullet Resilience + Spirit Resilience | -8.3% | binary | +3.8% | -23.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Spirit Resilience + Hunter's Aura | -10.8% | Gun:-8.5% | -6.3% | -15.1% | -8.0k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Silencer | T4 wea | Bullet Resilience + Hunter's Aura | -16.4% | Spi:-8.5% | -4.4% | -25.8% | +11.2k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Bullet Resilience + Spirit Resilience | -10.4% | binary | +1.3% | -21.7% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Crippling Headshot | T4 wea | Spirit Resilience + Hunter's Aura | -11.3% | Sus:-10.8% | +7.7% | -24.7% | +11.2k W, -11.2k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Spirit Resilience + Hunter's Aura | -11.7% | binary | -0.9% | -24.0% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Bullet Resilience + Spirit Resilience | -12.1% | binary | +1.5% | -24.2% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Bullet Resilience + Spirit Resilience | -14.7% | binary | +10.1% | -31.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Spirit Resilience + Hunter's Aura | -18.8% | binary | -4.7% | -26.7% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spirit Resilience + Hunter's Aura | -18.8% | binary | -4.7% | -26.7% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spirit Resilience + Hunter's Aura | -20.8% | binary | -9.8% | -26.7% | -8.0k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Escalating Resilience + Juggernaut (+Enduring Speed) | -5.6% | Spi:+3.3% | -5.0% | -3.5% | -8.0k W | 1600 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Escalating Resilience + Juggernaut (+Enduring Speed) | -6.7% | Spi:+1.5% | -0.5% | -13.6% | -8.0k W | 1600 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Debuff Reducer | T2 vit | Greater Expansion (+Bullet Resist Shredder) | -0.4% | binary | +4.2% | +4.8% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Greater Expansion (+Debuff Reducer) | -1.5% | Sus:-0.6% | +2.0% | +2.7% | -11.2k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Greater Expansion (+Bullet Resist Shredder) | -4.6% | Gun:-1.4% | +3.5% | +0.9% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Decay | T3 spi | Greater Expansion | -4.4% | Sus:-3.4% | +7.9% | -3.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Greater Expansion | -4.0% | Sus:-3.6% | +7.1% | -4.6% | +11.2k W, -11.2k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Plated Armor | T4 vit | Scourge | -10.4% | Gun:-3.6% | -21.6% | +0.9% | +22.4k V, -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Dispel Magic | T3 vit | Greater Expansion | -3.9% | binary | -1.9% | +5.4% | -11.2k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Greater Expansion (+Debuff Reducer) | -4.3% | binary | +0.0% | +2.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Superior Duration | T3 spi | Greater Expansion | -4.5% | binary | +0.9% | +0.1% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Focus Lens | T4 spi | Escalating Resilience + Juggernaut (+Enduring Speed) | -9.5% | Spi:-4.5% | +11.0% | -22.0% | -8.0k W, -16.0k V, +16.0k S | 1600 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Warp Stone | T3 vit | Greater Expansion | -7.3% | Gun:-4.8% | -2.5% | +1.3% | -11.2k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Juggernaut (+Debuff Reducer) | -8.0% | Spi:-4.9% | -0.5% | -13.8% | -16.0k V | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Stamina Mastery | T3 vit | Juggernaut (+Debuff Reducer) | -5.1% | binary | +1.0% | -13.4% | -16.0k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Unstoppable | T4 vit | Scourge | -5.6% | binary | -19.1% | -0.9% | +22.4k V, -11.2k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Scourge | -7.5% | Gun:-5.6% | -18.0% | -1.3% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Metal Skin | T3 vit | Scourge (+Lifestrike) | -11.1% | Gun:-6.1% | -22.2% | +1.6% | +22.4k V, -11.2k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Majestic Leap | T3 vit | Greater Expansion | -6.4% | binary | -2.5% | +0.7% | -11.2k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Silencer | T4 wea | Escalating Resilience + Juggernaut (+Enduring Speed) | -12.4% | Spi:-6.8% | -1.4% | -20.7% | +11.2k W, -16.0k V | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Knockdown | T3 spi | Greater Expansion | -7.2% | binary | -1.0% | -2.9% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Escalating Resilience + Juggernaut (+Enduring Speed) | -8.2% | Sus:-7.7% | +10.4% | -21.6% | +11.2k W, -16.0k V | 1600 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Escalating Resilience + Juggernaut (+Enduring Speed) | -8.6% | binary | -5.1% | -12.2% | -8.0k W | 1600 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Scourge | -9.4% | binary | -20.5% | -4.7% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Escalating Resilience + Juggernaut (+Enduring Speed) | -9.5% | binary | -1.4% | -19.7% | -8.0k W, -16.0k V, +16.0k S | 1600 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Phantom Strike | T4 vit | Scourge | -11.1% | binary | -14.0% | -12.7% | +22.4k V, -11.2k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge | -15.5% | binary | -19.0% | -15.5% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -15.5% | binary | -19.0% | -15.5% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -17.4% | binary | -23.2% | -15.5% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Compress Cooldown + Spellbreaker (+Debuff Reducer) | -6.1% | Gun:+5.5% | -3.5% | -1.8% | -8.0k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Colossus + Compress Cooldown (+Cold Front) | -3.6% | Spi:+1.4% | +9.3% | -8.5% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Spellbreaker (+Escalating Resilience) | -9.3% | Gun:-0.2% | +6.7% | -17.8% | -28.8k V | 800 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Compress Cooldown | -2.1% | Sus:-1.1% | +1.8% | +0.8% | -8.0k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Enchanter's Emblem + Spellbreaker (+Hunter's Aura) | -13.4% | Gun:-1.6% | +9.7% | -22.2% | -28.8k V | 1600 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Scourge | T4 spi | Battle Vest + Spellbreaker (+Debuff Reducer) | -1.4% | Spi:-1.7% | +32.8% | -12.9% | -28.8k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Metal Skin | T3 vit | Spellbreaker (+Debuff Reducer) | -11.9% | Gun:-2.6% | -4.0% | -8.3% | -28.8k V | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Unstoppable | T4 vit | Spellbreaker | -2.9% | binary | +2.2% | -10.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Compress Cooldown + Spellbreaker (+Debuff Reducer) | -7.9% | Gun:-3.0% | +1.0% | -9.6% | -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Debuff Reducer | T2 vit | Spellbreaker (+Escalating Resilience) | -4.5% | binary | +7.8% | -14.3% | -28.8k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Transcendent Cooldown | T4 spi | Spellbreaker + upg:Compress Cooldown (+Debuff Reducer) | -4.8% | binary | +7.0% | -14.7% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Slowing Hex | T2 spi | Compress Cooldown | -4.9% | binary | -1.1% | +0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Indomitable | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -5.1% | binary | +0.2% | -11.8% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Superior Duration | T3 spi | Battle Vest + Compress Cooldown | -6.0% | binary | +1.7% | -4.9% | -28.8k V | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Dispel Magic | T3 vit | Battle Vest + Compress Cooldown | -6.0% | binary | -3.7% | -0.1% | -8.0k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Crippling Headshot | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -6.6% | Sus:-6.2% | +27.6% | -22.4% | +4.8k W, -28.8k V | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Counterspell | T3 vit | Battle Vest + Compress Cooldown | -8.6% | Spi:-6.3% | -3.1% | -6.8% | -8.0k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Toxic Bullets | T3 wea | Spellbreaker (+Debuff Reducer) | -6.9% | Sus:-6.6% | +15.1% | -18.9% | -28.8k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Spellbreaker (+Debuff Reducer) | -7.4% | Sus:-6.7% | +15.3% | -17.7% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Divine Barrier | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -6.9% | binary | +0.4% | -15.7% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Stamina Mastery | T3 vit | Battle Vest + Compress Cooldown | -6.9% | binary | -4.2% | -6.3% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Battle Vest + Compress Cooldown | -7.8% | binary | -4.4% | -3.3% | -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Colossus (+Stalker) | -8.7% | binary | +8.3% | -19.6% | -28.8k V, +11.2k S | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Silencer | T4 wea | Battle Vest + Spellbreaker (+Debuff Reducer) | -9.4% | Spi:-10.3% | +10.4% | -20.7% | +4.8k W, -28.8k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Battle Vest + Spellbreaker (+Debuff Reducer) | -10.6% | binary | +10.3% | -21.8% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Focus Lens | T4 spi | Colossus + Battle Vest (+Cold Front) | -14.7% | Spi:-11.9% | +21.7% | -28.0% | -28.8k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Ethereal Shift | T4 spi | Compress Cooldown + Spellbreaker (+Debuff Reducer) | -15.1% | binary | +1.1% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Compress Cooldown + Spellbreaker (+Debuff Reducer) | -15.1% | binary | +1.1% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Compress Cooldown + Spellbreaker (+Debuff Reducer) | -16.3% | binary | -4.3% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |