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
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0813):** early_4.8k=0.1363 (Fl=133g) | mid_14.4k=0.0793 (Fl=938g) | late_25.6k=0.0705 (Fl=1586g) | end_38.4k=0.0639 (Fl=1394g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0830):** early_4.8k=0.1322 (Fl=267g) | mid_14.4k=0.0823 (Fl=667g) | late_25.6k=0.0748 (Fl=686g) | end_38.4k=0.0637 (Fl=800g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0885` (+8.8% vs Phantom_Cluster0_Bashdown, +6.6% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R1/CG1 @6AP]):** Score=0.464 (Spi=0.47/Gun=0.46) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=800/2400/1600 | DPS=103 (TeamShred=1) | 5s=627 | FEHP=1950 [S:1922/B:1950/G:1983] | SEHP=1853 | UltR=12.0m | ShredB=8%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1450, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Bullet Resist Shredder (@3.2k, +1600) -> Sprint Boots* (@4.0k, +800) -> Enduring Speed (@4.8k, +800, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.279 (Spi=1.29/Gun=1.28) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=800/8800/4800 | DPS=198 (TeamShred=5) | 5s=1172 | FEHP=6618 [S:6654/B:6621/G:6568] | SEHP=5716 | UltR=12.0m | ShredB=7%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0838, AvgFloat=1000g): Spirit Strike* (@5.6k, +800) -> Spirit Snatch (@8.0k, +2400, upg:Spirit Strike) -> Bullet Resilience (@11.2k, +3200) -> Spirit Resilience (@14.4k, +3200)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.985 (Spi=1.98/Gun=2.00) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=5600/8800/11200 | DPS=369 (TeamShred=16) | 5s=1928 | FEHP=9976 [S:10112/B:9978/G:9810] | SEHP=8436 | UltR=12.0m | ShredB=20%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Scourge (T4)
    Buy Order (Curve=0.0765, AvgFloat=1600g): Stalker (@16.0k, +1600) -> Hunter's Aura (@19.2k, +3200) -> Scourge (@25.6k, +6400)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=2.953 (Spi=2.95/Gun=2.98) | Cost=38,400 | Sl=12 (Act=2) | W/V/S=8000/16000/14400 | DPS=445 (TeamShred=23) | 5s=2233 | FEHP=15533 [S:15854/B:15531/G:15152] | SEHP=13662 | UltR=22.1m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4)
    Buy Order (Curve=0.0757, AvgFloat=1000g): Mystic Expansion* (@26.4k, +800) -> Escalating Resilience (@28.8k, +2400, upg:Extended Magazine) -> Enchanter's Emblem (@30.4k, +1600) -> Greater Expansion (@32.8k, +2400, upg:Mystic Expansion) -> Colossus (@38.4k, +5600, upg:Extra Health)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.862 (Spi=3.86/Gun=3.88) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=6400/30400/12800 | DPS=422 (TeamShred=22) | 5s=2154 | FEHP=26611 [S:27328/B:26599/G:25771] | SEHP=24359 | UltR=22.1m | ShredB=9%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0735, AvgFloat=1800g): Debuff Reducer* (@39.2k, +800, sell:Bullet Resist Shredder) -> Juggernaut (@44.0k, +4800, upg:Enduring Speed) -> Spellbreaker (@48.8k, +4800, upg:Debuff Reducer) -> Melee Lifesteal* (@48.8k, +0, sell:Stalker) -> Lifestrike (@51.2k, +2400, upg:Melee Lifesteal)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Bashdown T1 (1 AP) -> Bashdown T2 (3 AP) -> Bashdown T3 (8 AP) -> Chain Gang T1 (9 AP) -> Blasted T1 (10 AP) -> Blasted T2 (12 AP) -> Chain Gang T2 (14 AP) -> Chain Gang T3 (19 AP) -> Rising Ram T1 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1165`
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R0/CG0 @6AP]):** Score=0.504 (Spi=0.51/Gun=0.50) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=1600/2400/800 | DPS=102 (TeamShred=2) | 5s=645 | FEHP=1777 [S:1774/B:1777/G:1780] | SEHP=1808 | UltR=12.0m | ShredB=6%
    Items: Spirit Strike (T1), Extra Health (T1), Enduring Speed (T2), Stalker (T2)
    Buy Order (Curve=0.1528, AvgFloat=133g): Extra Health (@0.8k, +800) -> Spirit Strike (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Sprint Boots* (@4.0k, +800) -> Enduring Speed (@4.8k, +800, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R0/CG2 @17AP]):** Score=1.607 (Spi=1.63/Gun=1.59) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=1600/8800/4000 | DPS=199 (TeamShred=8) | 5s=1101 | FEHP=6800 [S:6895/B:6800/G:6685] | SEHP=5360 | UltR=14.4m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Health (T1), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.1034, AvgFloat=1000g): Bullet Resilience (@8.0k, +3200) -> Spirit Snatch (@10.4k, +2400, upg:Spirit Strike) -> Spirit Resilience (@13.6k, +3200) -> Mystic Expansion (@14.4k, +800)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.877 (Spi=2.90/Gun=2.88) | Cost=25,600 | Sl=9 (Act=1) | W/V/S=1600/17600/6400 | DPS=283 (TeamShred=12) | 5s=1512 | FEHP=11013 [S:11080/B:11015/G:10929] | SEHP=8459 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4)
    Buy Order (Curve=0.1105, AvgFloat=1257g): Debuff Reducer (@16.0k, +1600) -> Battle Vest (@17.6k, +1600) -> Greater Expansion (@20.0k, +2400, upg:Mystic Expansion) -> Colossus (@25.6k, +5600, upg:Extra Health)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.810 (Spi=4.86/Gun=4.80) | Cost=38,400 | Sl=11 (Act=1) | W/V/S=1600/28800/8000 | DPS=321 (TeamShred=16) | 5s=1604 | FEHP=20615 [S:20962/B:20613/G:20204] | SEHP=15870 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1191, AvgFloat=800g): Enchanter's Emblem (@27.2k, +1600) -> Juggernaut (@32.0k, +4800, upg:Enduring Speed) -> Compress Cooldown (@33.6k, +1600) -> Spellbreaker (@38.4k, +4800, upg:Debuff Reducer)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.416 (Spi=6.68/Gun=6.27) | Cost=49,600 (+1,600 loss) | Sl=11 (Act=2) | W/V/S=0/33600/16000 | DPS=444 (TeamShred=14) | 5s=2238 | FEHP=26735 [S:27989/B:26730/G:25240] | SEHP=20837 | UltR=22.1m | ShredB=0%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.1228, AvgFloat=1200g): Scourge (@44.8k, +6400) -> Superior Cooldown (@46.4k, +1600, upg:Compress Cooldown) -> Witchmail (@51.2k, +4800, sell:Enchanter's Emblem+Stalker)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Bashdown T3 (9 AP) -> Blasted T1 (10 AP) -> Blasted T2 (12 AP) -> Chain Gang T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0833`
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R1/CG0 @6AP]):** Score=0.441 (Spi=0.44/Gun=0.44) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/1600/800 | DPS=116 (TeamShred=1) | 5s=677 | FEHP=1557 [S:1554/B:1557/G:1560] | SEHP=1589 | UltR=12.0m | ShredB=6%
    Items: Spirit Strike (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
    Buy Order (Curve=0.1472, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Stalker (@2.4k, +1600) -> Sprint Boots* (@3.2k, +800) -> Enduring Speed (@4.0k, +800, upg:Sprint Boots) -> Spirit Strike (@4.8k, +800)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.151 (Spi=1.15/Gun=1.16) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=4800/4800/4800 | DPS=252 (TeamShred=4) | 5s=1417 | FEHP=4908 [S:4901/B:4912/G:4909] | SEHP=4855 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0793, AvgFloat=600g): Spirit Snatch (@7.2k, +2400, upg:Spirit Strike) -> Bullet Resist Shredder (@8.8k, +1600) -> Battle Vest (@10.4k, +1600) -> Enchanter's Emblem (@12.0k, +1600) -> Escalating Resilience (@14.4k, +2400, upg:Extended Magazine)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.775 (Spi=1.76/Gun=1.81) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=9600/4800/11200 | DPS=405 (TeamShred=10) | 5s=2123 | FEHP=7911 [S:7863/B:7917/G:7957] | SEHP=7447 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4)
    Buy Order (Curve=0.0700, AvgFloat=1600g): Rapid Rounds* (@15.2k, +800) -> Swift Striker (@16.0k, +800, upg:Rapid Rounds) -> Hunter's Aura (@19.2k, +3200) -> Scourge (@25.6k, +6400)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.460 (Spi=2.43/Gun=2.52) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=11200/14400/11200 | DPS=459 (TeamShred=12) | 5s=2327 | FEHP=14291 [S:14013/B:14301/G:14606] | SEHP=14097 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0667, AvgFloat=1000g): Spirit Resilience (@28.8k, +3200) -> Close Quarters* (@29.6k, +800) -> Point Blank (@32.0k, +2400, upg:Close Quarters) -> Juggernaut (@36.8k, +4800, upg:Enduring Speed) -> Debuff Reducer (@37.6k, +800, sell:Stalker)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.060 (Spi=3.01/Gun=3.15) | Cost=48,000 (+2,400 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/11200 | DPS=477 (TeamShred=15) | 5s=2381 | FEHP=22816 [S:22199/B:22830/G:23531] | SEHP=23044 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0604, AvgFloat=1400g): Bullet Resilience (@40.0k, +2400, sell:Battle Vest) -> Spellbreaker (@44.8k, +4800, upg:Debuff Reducer) -> Inhibitor (@50.4k, +5600, sell:Enchanter's Emblem)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats / low gun scaling (24% Bullet / 76% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Branch (Skills[B2/Bl0/R1/CG1 @6AP], +4.3% end / +3.6% curve vs Blind in `spirit_skew`):** Score=0.481 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=1600/3200/0 | DPS=105 (TeamShred=-0) | 5s=567 | FEHP=1997 [S:1997/B:1997/G:1997] | SEHP=1945 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Enduring Speed (T2), Titanic Magazine (T2)
    Buy Order (Curve=0.1514, AvgFloat=0g): Extended Magazine* (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Titanic Magazine (@2.4k, +800, upg:Extended Magazine) -> Melee Lifesteal (@3.2k, +800) -> Sprint Boots* (@4.0k, +800) -> Enduring Speed (@4.8k, +800, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +3.6% end / +3.1% curve vs Blind in `spirit_skew`):** Score=1.343 (Spi=1.34/Gun=1.34) | Cost=13,600 (+800 loss) | Sl=8 (Act=1) | W/V/S=800/8000/4800 | DPS=214 (TeamShred=6) | 5s=1246 | FEHP=6678 [S:6678/B:6678/G:6678] | SEHP=5821 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0903, AvgFloat=533g): Enchanter's Emblem (@6.4k, +1600) -> Spirit Strike* (@7.2k, +800) -> Spirit Snatch (@9.6k, +2400, upg:Spirit Strike) -> Cold Front (@11.2k, +1600) -> Close Quarters (@12.0k, +800) -> Spirit Resilience (@14.4k, +2400, sell:Titanic Magazine)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], -1.1% end / +3.2% curve vs Blind in `spirit_skew`):** Score=1.967 (Spi=1.97/Gun=1.97) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=1) | W/V/S=4800/8000/11200 | DPS=375 (TeamShred=10) | 5s=1963 | FEHP=9442 [S:9442/B:9442/G:9442] | SEHP=7970 | UltR=12.0m | ShredB=12%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Point Blank (T3), Scourge (T4)
    Buy Order (Curve=0.0793, AvgFloat=1257g): Stalker (@16.0k, +1600) -> Bullet Resist Shredder (@17.6k, +1600) -> Point Blank (@20.0k, +2400, upg:Close Quarters) -> Scourge (@25.6k, +5600, sell:Cold Front)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], -2.7% end / +0.5% curve vs Blind in `spirit_skew`):** Score=2.876 (Spi=2.88/Gun=2.88) | Cost=36,000 (+2,000 loss) | Sl=12 (Act=1) | W/V/S=4800/16800/14400 | DPS=406 (TeamShred=14) | 5s=2051 | FEHP=16827 [S:16827/B:16827/G:16827] | SEHP=14375 | UltR=15.6m | ShredB=12%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Point Blank (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0758, AvgFloat=500g): Bullet Resilience (@28.8k, +3200) -> Debuff Reducer* (@30.4k, +1600) -> Spellbreaker (@35.2k, +4800, upg:Debuff Reducer) -> Mystic Expansion* (@35.6k, +400, sell:Melee Lifesteal) -> Greater Expansion (@38.0k, +2400, upg:Mystic Expansion)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], -0.3% end / -2.4% curve vs Blind in `spirit_skew`):** Score=3.871 (Spi=3.87/Gun=3.87) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=8000/27200/12800 | DPS=459 (TeamShred=22) | 5s=2349 | FEHP=24157 [S:24157/B:24157/G:24157] | SEHP=20813 | UltR=22.1m | ShredB=15%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0727, AvgFloat=1500g): Witchmail (@44.0k, +6000, sell:Extra Health) -> Hunter's Aura (@46.4k, +2400, sell:Bullet Resist Shredder) -> Juggernaut (@51.2k, +4800, upg:Enduring Speed)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Branch (Skills[B2/Bl0/R1/CG1 @6AP], +5.2% end / +0.0% curve vs Blind in `gun_skew`):** Score=0.481 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=104 (TeamShred=1) | 5s=619 | FEHP=2145 [S:2145/B:2145/G:2145] | SEHP=2035 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1416, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +5.6% end / +2.8% curve vs Blind in `gun_skew`):** Score=1.341 (Spi=1.34/Gun=1.34) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/8000/1600 | DPS=200 (TeamShred=5) | 5s=1062 | FEHP=6571 [S:6571/B:6571/G:6571] | SEHP=6071 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Extra Stamina (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0910, AvgFloat=667g): Bullet Resilience (@8.0k, +3200) -> Escalating Resilience (@10.4k, +2400, upg:Extended Magazine) -> Sprint Boots* (@11.2k, +800) -> Enduring Speed (@12.0k, +800, upg:Sprint Boots) -> Bullet Resist Shredder (@13.6k, +1600) -> Extra Stamina (@14.4k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG1 @24AP], +3.7% end / +7.2% curve vs Blind in `gun_skew`):** Score=2.067 (Spi=2.07/Gun=2.07) | Cost=24,800 (+400 loss) | Sl=10 (Act=1) | W/V/S=4800/13600/6400 | DPS=300 (TeamShred=8) | 5s=1619 | FEHP=11729 [S:11729/B:11729/G:11729] | SEHP=11077 | UltR=12.0m | ShredB=12%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Juggernaut (T4)
    Buy Order (Curve=0.0832, AvgFloat=857g): Spirit Strike* (@15.2k, +800) -> Spirit Snatch (@17.6k, +2400, upg:Spirit Strike) -> Cold Front (@19.2k, +1600) -> Juggernaut (@24.0k, +4800, upg:Enduring Speed) -> Debuff Reducer (@25.2k, +1200, sell:Extra Stamina)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +6.3% end / +5.2% curve vs Blind in `gun_skew`):** Score=3.165 (Spi=3.17/Gun=3.17) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=9600/16000/11200 | DPS=465 (TeamShred=29) | 5s=2358 | FEHP=18334 [S:18334/B:18334/G:18334] | SEHP=17617 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0814, AvgFloat=700g): Hunter's Aura (@28.4k, +3200) -> Spirit Resilience (@31.6k, +3200) -> Rapid Rounds* (@32.0k, +400, sell:Extra Health) -> Swift Striker (@32.8k, +800, upg:Rapid Rounds) -> Scourge (@38.4k, +5600, sell:Cold Front)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +4.6% end / +2.8% curve vs Blind in `gun_skew`):** Score=4.049 (Spi=4.05/Gun=4.05) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=6400/27200/14400 | DPS=427 (TeamShred=30) | 5s=2167 | FEHP=28967 [S:28967/B:28967/G:28967] | SEHP=27522 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Plated Armor (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0776, AvgFloat=1400g): Plated Armor (@44.0k, +5600, sell:Stalker) -> Mystic Expansion* (@44.0k, +0, sell:Swift Striker) -> Greater Expansion (@46.4k, +2400, upg:Mystic Expansion) -> Spellbreaker (@51.2k, +4800, upg:Debuff Reducer)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Spirit Resilience (+Battle Vest) | -6.2% | Gun:+5.2% | +3.4% | -12.1% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Warp Stone | T3 vit | Spirit Resilience | -8.9% | Gun:-0.0% | +1.3% | -14.2% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Debuff Reducer | T2 vit | Spirit Resilience (+Enchanter's Emblem) | -0.5% | binary | +3.4% | -6.2% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Spirit Resilience (+Enchanter's Emblem) | -2.6% | Sus:-0.9% | +4.6% | -9.8% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Metal Skin | T3 vit | Spirit Resilience | -12.5% | Gun:-1.4% | -5.7% | -8.7% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Spirit Resilience (+Enchanter's Emblem) | -4.4% | binary | +4.5% | -12.8% | -8.0k V | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Spirit Resilience | -4.8% | binary | +1.8% | -10.4% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Spirit Resilience | -6.3% | binary | +1.6% | -14.7% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Counterspell | T3 vit | Bullet Resilience | -13.2% | Spi:-6.6% | +1.7% | -20.6% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Decay | T3 spi | Spirit Resilience | -8.9% | Sus:-7.4% | +14.5% | -21.6% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Greater Expansion | T3 spi | Spirit Resilience | -7.5% | binary | +5.8% | -18.7% | -8.0k V, +8.0k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Spirit Resilience | -8.2% | binary | +2.0% | -18.9% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Spirit Resilience | -10.7% | binary | +6.3% | -21.2% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Spirit Resilience | -11.6% | Sus:-10.8% | +10.8% | -23.8% | -8.0k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Spirit Resilience | -11.5% | binary | +4.9% | -21.5% | -8.0k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Warp Stone | T3 vit | Extended Magazine + Scourge (+Escalating Resilience) | -6.9% | Gun:-0.3% | -17.2% | -2.2% | +8.0k W, +11.2k V, -11.2k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Debuff Reducer | T2 vit | Extended Magazine + Hunter's Aura (+Battle Vest) | -0.8% | binary | -9.8% | +6.4% | -4.8k W, +11.2k V | 400 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Spellbreaker | T4 vit | Hunter's Aura + Scourge (+Point Blank) | -6.3% | Spi:-1.3% | -18.1% | +2.3% | +11.2k V, -11.2k S | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Healbane | T2 vit | Extended Magazine + Hunter's Aura (+Battle Vest) | -2.7% | Sus:-1.9% | -7.9% | +0.8% | -4.8k W, +11.2k V | 400 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Plated Armor | T4 vit | Scourge | -10.0% | Gun:-2.6% | -22.7% | +2.9% | +11.2k V, -11.2k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Return Fire | T2 vit | Extended Magazine + Scourge (+Escalating Resilience) | -8.8% | Gun:-2.7% | -17.1% | -7.5% | +8.0k W, -11.2k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Greater Expansion | T3 spi | Extended Magazine + Scourge (+Point Blank) | -2.7% | binary | -8.9% | -8.7% | +8.0k W, -11.2k S | 400 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Dispel Magic | T3 vit | Extended Magazine + Scourge (+Escalating Resilience) | -3.0% | binary | -16.2% | +1.8% | +8.0k W, +11.2k V, -11.2k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Extended Magazine + Scourge (+Lifestrike) | -4.3% | Sus:-3.4% | -10.9% | -7.1% | +11.2k V, -11.2k S | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Extended Magazine + Scourge (+Escalating Resilience) | -11.9% | Gun:-3.7% | -22.8% | +3.6% | +8.0k W, +11.2k V, -11.2k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Toxic Bullets | T3 wea | Hunter's Aura | -4.2% | Sus:-3.8% | +2.2% | -9.8% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Witchmail | T4 vit | Hunter's Aura + Scourge (+Point Blank) | -8.8% | Spi:-4.4% | -14.8% | -8.5% | +11.2k V, -11.2k S | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Counterspell | T3 vit | Hunter's Aura + Stalker (+Enchanter's Emblem) | -8.5% | Spi:-4.4% | -15.6% | -1.1% | -4.8k W, +11.2k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Unstoppable | T4 vit | Scourge | -5.2% | binary | -19.2% | -3.4% | +11.2k V, -11.2k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Stamina Mastery | T3 vit | Hunter's Aura + Stalker (+Battle Vest) | -5.3% | binary | -15.4% | +0.1% | -4.8k W, +11.2k V | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Extended Magazine + Scourge (+Greater Expansion) | -5.5% | binary | -20.0% | -4.4% | +11.2k V, -11.2k S | 400 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Superior Duration | T3 spi | Extended Magazine + Scourge (+Point Blank) | -5.5% | binary | -8.0% | -8.3% | +8.0k W, -11.2k S | 400 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Inhibitor | T4 vit | Spirit Resilience + Scourge (+Battle Vest) | -15.7% | Gun:-5.9% | -17.6% | -17.1% | +11.2k V, -11.2k S | 1600 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Slowing Hex | T2 spi | Extended Magazine + Hunter's Aura (+Battle Vest) | -6.8% | binary | -10.8% | -2.3% | -4.8k W | 400 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Knockdown | T3 spi | Extended Magazine + Scourge (+Point Blank) | -7.4% | binary | -9.6% | -11.3% | +8.0k W, -11.2k S | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Focus Lens | T4 spi | Hunter's Aura + Scourge (+Point Blank) | -8.3% | Spi:-7.5% | -0.6% | -18.6% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Crippling Headshot | T4 wea | Scourge + Stalker (+Cold Front) | -9.4% | Sus:-8.9% | -10.8% | -11.8% | +8.0k W, -11.2k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Scourge | -9.4% | binary | -21.5% | -2.3% | +11.2k V, -11.2k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Scourge | -9.5% | binary | -21.1% | -5.5% | +11.2k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Transcendent Cooldown | T4 spi | Scourge | -9.5% | binary | -15.3% | -12.4% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Phantom Strike | T4 vit | Scourge | -11.4% | binary | -13.7% | -13.7% | +11.2k V, -11.2k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Hunter's Aura + Scourge (+Dispel Magic) | -14.3% | Spi:-11.6% | -23.5% | -9.1% | +8.0k W, +11.2k V, -11.2k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Scourge | -15.6% | binary | -18.5% | -15.4% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -15.6% | binary | -18.5% | -15.4% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -17.6% | binary | -22.7% | -15.4% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Plated Armor | T4 vit | Greater Expansion + Colossus (+Battle Vest) | -7.6% | Gun:+1.1% | -3.5% | -0.3% | OK | 400 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Spellbreaker | T4 vit | Colossus + Escalating Resilience (+Swift Striker) | -5.5% | Spi:+0.6% | -1.2% | -7.8% | -8.0k W | 800 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -0.3% | binary | +0.3% | -0.3% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Warp Stone | T3 vit | Greater Expansion + Enchanter's Emblem (+Battle Vest) | -6.9% | Gun:-0.4% | -0.3% | +2.1% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Witchmail | T4 vit | Colossus + Escalating Resilience (+Debuff Reducer) | -6.1% | Spi:-0.7% | -3.1% | -11.6% | -8.0k W | 800 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Enchanter's Emblem | -3.9% | Gun:-0.8% | -0.3% | -2.9% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Enchanter's Emblem | -1.9% | Sus:-1.0% | +2.5% | -5.7% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Toxic Bullets | T3 wea | Greater Expansion | -2.9% | Sus:-2.5% | +8.2% | -3.6% | +11.2k W | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Inhibitor | T4 vit | Greater Expansion + Colossus (+Battle Vest) | -6.2% | Gun:-2.7% | -0.1% | -5.6% | OK | 400 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Dispel Magic | T3 vit | Greater Expansion | -3.0% | binary | -0.3% | +5.4% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Metal Skin | T3 vit | Greater Expansion + Enchanter's Emblem (+Battle Vest) | -11.1% | Gun:-3.1% | -5.3% | +7.6% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Decay | T3 spi | Greater Expansion | -4.1% | Sus:-3.2% | +7.4% | -2.3% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Superior Duration | T3 spi | Greater Expansion | -3.6% | binary | +0.8% | +1.7% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Greater Expansion | -4.4% | binary | -0.8% | -2.1% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Unstoppable | T4 vit | Greater Expansion + Colossus (+Battle Vest) | -5.2% | binary | -1.0% | -5.4% | OK | 400 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Majestic Leap | T3 vit | Greater Expansion | -5.3% | binary | -0.9% | +1.1% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Slowing Hex | T2 spi | Enchanter's Emblem | -5.3% | binary | +0.6% | -8.0% | -16.0k V, +16.0k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Focus Lens | T4 spi | Colossus + Escalating Resilience (+Debuff Reducer) | -8.7% | Spi:-6.2% | +8.3% | -20.2% | -8.0k W, -16.0k V, +16.0k S | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Crippling Headshot | T4 wea | Colossus + Escalating Resilience (+Battle Vest) | -6.9% | Sus:-6.4% | +7.5% | -18.3% | +11.2k W, -16.0k V | 800 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Counterspell | T3 vit | Greater Expansion | -5.8% | Spi:-6.5% | -0.1% | -2.6% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Greater Expansion | -6.7% | binary | -0.9% | -2.2% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Indomitable | T4 vit | Colossus + Escalating Resilience (+Battle Vest) | -7.3% | binary | -7.2% | -8.5% | -8.0k W | 800 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Greater Expansion + Colossus (+Debuff Reducer) | -8.0% | binary | +0.1% | -14.8% | -16.0k V, +16.0k S | 400 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Greater Expansion + Colossus (+Battle Vest) | -8.6% | binary | -2.2% | -8.7% | OK | 400 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Colossus + Escalating Resilience (+Debuff Reducer) | -11.7% | Spi:-8.6% | -3.8% | -18.9% | +11.2k W, -16.0k V | 800 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Greater Expansion + Colossus (+Debuff Reducer) | -10.6% | binary | +4.0% | -17.1% | OK | 400 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Greater Expansion + Colossus (+Debuff Reducer) | -15.0% | binary | -2.4% | -19.1% | -16.0k V, +16.0k S | 400 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Greater Expansion + Colossus (+Debuff Reducer) | -15.0% | binary | -2.4% | -19.1% | -16.0k V, +16.0k S | 400 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Greater Expansion + Colossus (+Debuff Reducer) | -17.0% | binary | -7.5% | -19.1% | -16.0k V, +16.0k S | 400 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Enchanter's Emblem + Spellbreaker (+Debuff Reducer) | -7.6% | Gun:+6.7% | -0.9% | -10.5% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Juggernaut + Compress Cooldown (+Enduring Speed) | -6.5% | Spi:+3.5% | +4.9% | -10.5% | -8.0k S | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Scourge | T4 spi | Juggernaut + Compress Cooldown (+Enduring Speed) | -6.6% | Spi:+0.8% | +29.3% | -11.1% | -28.8k V, +11.2k S | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Return Fire | T2 vit | Spellbreaker (+Escalating Resilience) | -8.6% | Gun:+0.5% | +9.5% | -17.8% | +4.8k W, -28.8k V | 800 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Warp Stone | T3 vit | Enchanter's Emblem + Spellbreaker (+Escalating Resilience) | -13.0% | Gun:-1.2% | +7.9% | -22.5% | +4.8k W, -28.8k V | 800 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Healbane | T2 vit | Enchanter's Emblem | -2.1% | Sus:-1.2% | +3.8% | -5.8% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Inhibitor | T4 vit | Enchanter's Emblem + Spellbreaker (+Debuff Reducer) | -9.0% | Gun:-1.4% | +3.3% | -16.7% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Metal Skin | T3 vit | Spellbreaker (+Debuff Reducer) | -11.3% | Gun:-1.8% | -3.2% | -8.3% | -28.8k V | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Unstoppable | T4 vit | Greater Expansion + Spellbreaker (+Greater Expansion) | -3.1% | binary | +2.1% | -10.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Debuff Reducer | T2 vit | Spellbreaker (+Escalating Resilience) | -3.7% | binary | +10.7% | -14.2% | +4.8k W, -28.8k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Dispel Magic | T3 vit | Enchanter's Emblem + Compress Cooldown | -4.8% | binary | -3.2% | +1.6% | -8.0k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Compress Cooldown | -4.8% | binary | -1.0% | +0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Transcendent Cooldown | T4 spi | Spellbreaker + upg:Compress Cooldown (+Debuff Reducer) | -5.1% | binary | +6.2% | -14.7% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Indomitable | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -5.3% | binary | -1.4% | -5.9% | -8.0k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Toxic Bullets | T3 wea | Enchanter's Emblem + Compress Cooldown | -6.2% | Sus:-5.8% | +12.8% | -9.4% | +4.8k W, -28.8k V, -8.0k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Enchanter's Emblem + Compress Cooldown | -6.0% | binary | +1.6% | -4.5% | -28.8k V | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Compress Cooldown | -6.5% | binary | -3.7% | -5.4% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Enchanter's Emblem + Compress Cooldown | -7.5% | Sus:-6.7% | +9.5% | -8.0% | -28.8k V | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Enchanter's Emblem + Compress Cooldown | -7.2% | binary | -4.0% | -2.4% | -8.0k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Crippling Headshot | T4 wea | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -7.6% | Sus:-7.3% | +22.7% | -17.1% | +8.0k W, -28.8k V, -8.0k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -7.5% | binary | -1.7% | -9.9% | -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Counterspell | T3 vit | Juggernaut (+Enduring Speed) | -12.4% | Spi:-7.6% | +1.3% | -19.6% | -28.8k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Silencer | T4 wea | Juggernaut + Compress Cooldown (+Enduring Speed) | -13.9% | Spi:-7.7% | +7.0% | -18.0% | +8.0k W, -28.8k V, -8.0k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Focus Lens | T4 spi | Juggernaut + Compress Cooldown (+Enduring Speed) | -13.4% | Spi:-8.3% | +17.6% | -19.6% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Knockdown | T3 spi | Enchanter's Emblem + Compress Cooldown | -8.9% | binary | -1.8% | -7.9% | -28.8k V | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Phantom Strike | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -11.5% | binary | +7.2% | -16.5% | -8.0k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -15.1% | binary | +1.0% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -15.1% | binary | +1.0% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -16.4% | binary | -4.3% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |