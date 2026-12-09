# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.9 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.9 Physics & Continuous-Progression Architecture (True 6v6 + Component-Stepped Buy Curves)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Continuous Soul-Curve & Component-Stepping Optimization:** Evaluates every phase transition across exact intermediate soul grids (`800g..51.2k`) via precedence-DAG buy-order DP with automatic zero-sell-loss intermediate component stepping (`*`) and universal sawtooth cash-float accounting, eliminating 5-checkpoint teleportation blind spots.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and empirical match-reach phase weights.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.410 (Spi=0.41/Gun=0.41) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=105 (TeamShred=1) | 5s=683 | FEHP=1550 [S:1552/B:1550/G:1549] | SEHP=1632 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.422 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=100 (TeamShred=1) | 5s=666 | FEHP=1771 [S:1726/B:1771/G:1825] | SEHP=1856 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.174 (Spi=1.18/Gun=1.17) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=243 (TeamShred=6) | 5s=1350 | FEHP=4773 [S:4777/B:4776/G:4764] | SEHP=4338 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.195 (Spi=1.19/Gun=1.20) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=278 (TeamShred=7) | 5s=1535 | FEHP=4734 [S:4682/B:4737/G:4789] | SEHP=4213 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.761 (Spi=1.80/Gun=1.73) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=348 (TeamShred=12) | 5s=1868 | FEHP=7465 [S:7726/B:7459/G:7164] | SEHP=6788 | UltR=12.7m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.756 (Spi=1.79/Gun=1.73) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=361 (TeamShred=11) | 5s=1734 | FEHP=7515 [S:7705/B:7512/G:7291] | SEHP=6780 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.692 (Spi=2.69/Gun=2.70) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=406 (TeamShred=19) | 5s=2080 | FEHP=12078 [S:12046/B:12083/G:12108] | SEHP=10586 | UltR=21.8m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.716 (Spi=2.72/Gun=2.73) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=394 (TeamShred=15) | 5s=1854 | FEHP=14614 [S:14339/B:14620/G:14932] | SEHP=12225 | UltR=15.5m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0824):** early_4.8k=0.1348 (Fl=133g) | mid_14.4k=0.0796 (Fl=938g) | late_25.6k=0.0717 (Fl=1586g) | end_38.4k=0.0678 (Fl=1394g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0838):** early_4.8k=0.1313 (Fl=267g) | mid_14.4k=0.0822 (Fl=667g) | late_25.6k=0.0758 (Fl=686g) | end_38.4k=0.0663 (Fl=800g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Bashdown T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.0904` (+9.7% vs Phantom_Cluster0_Bashdown, +7.9% vs Phantom_Cluster1_Brawler)
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R0/CG1 @6AP]):** Score=0.459 (Spi=0.46/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=107 (TeamShred=1) | 5s=597 | FEHP=2020 [S:1969/B:2020/G:2082] | SEHP=1939 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1441, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.269 (Spi=1.27/Gun=1.27) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/6400/3200 | DPS=234 (TeamShred=6) | 5s=1299 | FEHP=5417 [S:5452/B:5419/G:5371] | SEHP=4903 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extra Stamina (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0861, AvgFloat=467g): Enchanter's Emblem (@6.4k, +1600) -> Sprint Boots* (@7.2k, +800) -> Enduring Speed (@8.0k, +800, upg:Sprint Boots) -> Spirit Strike* (@8.8k, +800) -> Spirit Snatch (@11.2k, +2400, upg:Spirit Strike) -> Escalating Resilience (@13.6k, +2400, upg:Extended Magazine) -> Extra Stamina (@14.4k, +800)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.999 (Spi=1.97/Gun=2.06) | Cost=24,800 (+400 loss) | Sl=10 (Act=1) | W/V/S=4800/10400/9600 | DPS=360 (TeamShred=9) | 5s=1882 | FEHP=9852 [S:9664/B:9857/G:10069] | SEHP=8454 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Scourge (T4)
    Buy Order (Curve=0.0772, AvgFloat=1657g): Debuff Reducer (@16.0k, +1600) -> Scourge (@22.4k, +6400) -> Bullet Resilience (@25.2k, +2800, sell:Extra Stamina)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.151 (Spi=3.11/Gun=3.25) | Cost=36,800 (+1,600 loss) | Sl=11 (Act=1) | W/V/S=8000/16000/12800 | DPS=453 (TeamShred=30) | 5s=2244 | FEHP=15826 [S:15623/B:15833/G:16058] | SEHP=13655 | UltR=22.1m | ShredB=12%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0809, AvgFloat=300g): Spirit Resilience (@28.4k, +3200) -> Mystic Expansion* (@29.2k, +800) -> Hunter's Aura (@32.0k, +2800, sell:Extra Health) -> Greater Expansion (@34.4k, +2400, upg:Mystic Expansion) -> Juggernaut (@38.4k, +4000, upg:Enduring Speed, sell:Battle Vest)
- **`end_38.4k` Traj #2:** Score=3.148 (Spi=3.10/Gun=3.26) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=4800/17600/14400 | DPS=439 (TeamShred=17) | 5s=2183 | FEHP=16413 [S:15918/B:16417/G:16999] | SEHP=14112 | UltR=22.1m | ShredB=11%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=4.078 (Spi=4.09/Gun=4.10) | Cost=48,000 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=8000/27200/12800 | DPS=485 (TeamShred=36) | 5s=2405 | FEHP=25316 [S:26169/B:25292/G:24334] | SEHP=21505 | UltR=22.1m | ShredB=12%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0790, AvgFloat=1800g): Extra Health* (@39.2k, +800) -> Colossus (@44.8k, +5600, upg:Extra Health) -> Spellbreaker (@49.6k, +4800, upg:Debuff Reducer)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Bashdown T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Chain Gang T2 (14 AP) -> Chain Gang T3 (19 AP) -> Rising Ram T1 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **Continuous 0-38.4k Weighted Curve (`*` = zero-loss intermediate component step):** `0.1136`
- **`early_4.8k` Traj #1 (Skills[B1/Bl2/R0/CG1 @6AP]):** Score=0.501 (Spi=0.51/Gun=0.49) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=800/2400/1600 | DPS=103 (TeamShred=-0) | 5s=588 | FEHP=1913 [S:1928/B:1913/G:1897] | SEHP=1828 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enduring Speed (T2)
    Buy Order (Curve=0.1524, AvgFloat=133g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Cold Front (@3.2k, +1600) -> Sprint Boots* (@4.0k, +800) -> Enduring Speed (@4.8k, +800, upg:Sprint Boots)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R0/CG2 @17AP]):** Score=1.555 (Spi=1.59/Gun=1.54) | Cost=14,400 | Sl=7 (Act=1) | W/V/S=800/8800/4800 | DPS=205 (TeamShred=5) | 5s=1166 | FEHP=6746 [S:6900/B:6744/G:6564] | SEHP=5553 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0975, AvgFloat=1000g): Bullet Resilience (@8.0k, +3200) -> Spirit Strike* (@8.8k, +800) -> Spirit Snatch (@11.2k, +2400, upg:Spirit Strike) -> Spirit Resilience (@14.4k, +3200)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.831 (Spi=2.79/Gun=2.93) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=800/16800/8000 | DPS=272 (TeamShred=8) | 5s=1462 | FEHP=11085 [S:10653/B:11085/G:11604] | SEHP=9045 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
    Buy Order (Curve=0.1085, AvgFloat=800g): Debuff Reducer (@16.0k, +1600) -> Battle Vest (@17.6k, +1600) -> Mystic Expansion* (@18.4k, +800) -> Greater Expansion (@20.8k, +2400, upg:Mystic Expansion) -> Juggernaut (@25.6k, +4800, upg:Enduring Speed)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.672 (Spi=4.73/Gun=4.65) | Cost=37,600 (+800 loss) | Sl=11 (Act=1) | W/V/S=800/28800/8000 | DPS=300 (TeamShred=12) | 5s=1493 | FEHP=20418 [S:20761/B:20416/G:20011] | SEHP=15721 | UltR=22.1m | ShredB=0%
    Items: Extended Magazine (T1), Compress Cooldown (T2), Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
    Buy Order (Curve=0.1166, AvgFloat=800g): Enchanter's Emblem (@27.2k, +1600) -> Spellbreaker (@32.0k, +4800, upg:Debuff Reducer) -> Compress Cooldown (@33.6k, +1600) -> Colossus (@38.4k, +4800, upg:Extra Health, sell:Cold Front)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.448 (Spi=6.45/Gun=6.50) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=6400/33600/9600 | DPS=398 (TeamShred=35) | 5s=2017 | FEHP=26566 [S:26449/B:26616/G:26617] | SEHP=22167 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.1225, AvgFloat=1000g): Escalating Resilience (@40.8k, +2400, upg:Extended Magazine) -> Hunter's Aura (@44.0k, +3200) -> Superior Cooldown (@45.6k, +1600, upg:Compress Cooldown) -> Witchmail (@51.2k, +5600, sell:Enchanter's Emblem)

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
- **Optimal Ability Order:** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Bashdown T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T2 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R0/CG1 @6AP], +4.0% end / +0.5% curve vs Blind in `spirit_skew`):** Score=0.467 (Spi=0.47/Gun=0.47) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=800/2400/1600 | DPS=101 (TeamShred=-0) | 5s=584 | FEHP=2186 [S:2186/B:2186/G:2186] | SEHP=2101 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2)
    Buy Order (Curve=0.1464, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Cold Front (@3.2k, +1600) -> Enchanter's Emblem (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +8.9% end / +3.7% curve vs Blind in `spirit_skew`):** Score=1.384 (Spi=1.38/Gun=1.38) | Cost=14,400 | Sl=9 (Act=1) | W/V/S=1600/8000/4800 | DPS=211 (TeamShred=6) | 5s=1235 | FEHP=6853 [S:6853/B:6853/G:6853] | SEHP=5798 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extra Stamina (T1), Extended Magazine (T1), Monster Rounds (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Buy Order (Curve=0.0907, AvgFloat=667g): Spirit Resilience (@8.0k, +3200) -> Spirit Strike* (@8.8k, +800) -> Spirit Snatch (@11.2k, +2400, upg:Spirit Strike) -> Extra Stamina (@12.0k, +800) -> Monster Rounds (@12.8k, +800) -> Debuff Reducer (@14.4k, +1600)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +2.2% end / +5.7% curve vs Blind in `spirit_skew`):** Score=1.999 (Spi=2.00/Gun=2.00) | Cost=25,600 (+300 CultistDiv) | Sl=10 (Act=2) | W/V/S=8000/12800/4800 | DPS=311 (TeamShred=11) | 5s=1603 | FEHP=11031 [S:11031/B:11031/G:11031] | SEHP=9639 | UltR=12.7m | ShredB=6%
    Items: Extra Health (T1), Extra Stamina (T1), Cold Front (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Spellbreaker (T4)
    Buy Order (Curve=0.0819, AvgFloat=1200g): Stalker (@16.0k, +1600) -> Escalating Resilience (@18.3k, +2400, upg:Extended Magazine) -> Cultist Sacrifice (@20.6k, +2400, upg:Monster Rounds) -> Spellbreaker (@25.3k, +4800, upg:Debuff Reducer)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +5.7% end / +0.6% curve vs Blind in `spirit_skew`):** Score=3.262 (Spi=3.26/Gun=3.26) | Cost=37,600 (+1,200 loss, +500 CultistDiv) | Sl=12 (Act=2) | W/V/S=8000/16800/12800 | DPS=439 (TeamShred=18) | 5s=2150 | FEHP=17637 [S:17637/B:17637/G:17637] | SEHP=14392 | UltR=23.2m | ShredB=6%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Scourge (T4), Spellbreaker (T4)
    Buy Order (Curve=0.0814, AvgFloat=825g): Bullet Resilience (@28.5k, +3200) -> Mystic Expansion* (@29.2k, +800) -> Scourge (@35.2k, +6000, sell:Extra Stamina) -> Greater Expansion (@37.5k, +2400, upg:Mystic Expansion) -> Sprint Boots* (@37.5k, +0, sell:Cold Front) -> Enduring Speed (@38.3k, +800, upg:Sprint Boots)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +3.8% end / +4.2% curve vs Blind in `spirit_skew`):** Score=4.271 (Spi=4.27/Gun=4.27) | Cost=48,000 (+3,200 loss, +600 CultistDiv) | Sl=12 (Act=1) | W/V/S=8000/27200/12800 | DPS=514 (TeamShred=32) | 5s=2565 | FEHP=24463 [S:24463/B:24463/G:24463] | SEHP=20905 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Spirit Rend (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Witchmail (T4)
    Buy Order (Curve=0.0814, AvgFloat=2062g): Witchmail (@44.3k, +6000, sell:Extra Health) -> Juggernaut (@49.0k, +4800, upg:Enduring Speed) -> Spirit Shredder* (@49.0k, +0, sell:Cultist Sacrifice) -> Spirit Rend (@50.6k, +1600, upg:Spirit Shredder)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=4 gun/melee carries / low spirit burst (76% Bullet / 24% Spirit)
- **Optimal Ability Order:** Blasted T1 (1 AP) -> Blasted T2 (3 AP) -> Rising Ram T1 (4 AP) -> Bashdown T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T2 (8 AP) -> Bashdown T3 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Branch (Skills[B1/Bl2/R1/CG1 @6AP], +1.6% end / +0.2% curve vs Blind in `gun_skew`):** Score=0.479 (Spi=0.48/Gun=0.48) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=108 (TeamShred=1) | 5s=630 | FEHP=2131 [S:2131/B:2131/G:2131] | SEHP=2045 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Battle Vest (T2), Stalker (T2)
    Buy Order (Curve=0.1413, AvgFloat=267g): Extended Magazine (@0.8k, +800) -> Extra Health (@1.6k, +800) -> Stalker (@3.2k, +1600) -> Battle Vest (@4.8k, +1600)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], +6.9% end / +1.9% curve vs Blind in `gun_skew`):** Score=1.356 (Spi=1.36/Gun=1.36) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=4800/8000/1600 | DPS=201 (TeamShred=5) | 5s=1066 | FEHP=6653 [S:6653/B:6653/G:6653] | SEHP=6057 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Extra Stamina (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Escalating Resilience (T3)
    Buy Order (Curve=0.0900, AvgFloat=667g): Bullet Resilience (@8.0k, +3200) -> Escalating Resilience (@10.4k, +2400, upg:Extended Magazine) -> Sprint Boots* (@11.2k, +800) -> Enduring Speed (@12.0k, +800, upg:Sprint Boots) -> Bullet Resist Shredder (@13.6k, +1600) -> Extra Stamina (@14.4k, +800)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +0.6% end / +5.0% curve vs Blind in `gun_skew`):** Score=2.104 (Spi=2.10/Gun=2.10) | Cost=24,800 (+400 loss) | Sl=10 (Act=0) | W/V/S=4800/15200/4800 | DPS=293 (TeamShred=10) | 5s=1546 | FEHP=12441 [S:12441/B:12441/G:12441] | SEHP=11532 | UltR=12.0m | ShredB=11%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Juggernaut (T4)
    Buy Order (Curve=0.0847, AvgFloat=857g): Spirit Strike* (@15.2k, +800) -> Spirit Snatch (@17.6k, +2400, upg:Spirit Strike) -> Debuff Reducer (@19.2k, +1600) -> Juggernaut (@24.0k, +4800, upg:Enduring Speed) -> Enchanter's Emblem (@25.2k, +1200, sell:Extra Stamina)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +3.0% end / +1.3% curve vs Blind in `gun_skew`):** Score=3.392 (Spi=3.39/Gun=3.39) | Cost=36,800 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/14400/14400 | DPS=488 (TeamShred=41) | 5s=2418 | FEHP=16804 [S:16804/B:16804/G:16804] | SEHP=14810 | UltR=22.1m | ShredB=17%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
    Buy Order (Curve=0.0849, AvgFloat=1000g): Hunter's Aura (@28.4k, +3200) -> Mystic Expansion* (@29.2k, +800) -> Scourge (@35.2k, +6000, sell:Extra Health) -> Greater Expansion (@37.6k, +2400, upg:Mystic Expansion)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +7.9% end / +3.0% curve vs Blind in `gun_skew`):** Score=4.408 (Spi=4.41/Gun=4.41) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=6400/28800/12800 | DPS=489 (TeamShred=37) | 5s=2376 | FEHP=28210 [S:28210/B:28210/G:28210] | SEHP=25345 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Diviner's Kevlar (T4), Juggernaut (T4), Plated Armor (T4)
    Buy Order (Curve=0.0840, AvgFloat=2000g): Plated Armor (@43.2k, +5600, sell:Bullet Resist Shredder) -> Spirit Resilience (@45.6k, +2400, sell:Enchanter's Emblem) -> Diviner's Kevlar (@51.2k, +5600, sell:Stalker)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Return Fire | T2 vit | Enchanter's Emblem + Spirit Snatch (+Bullet Resilience) | -12.5% | Gun:+2.3% | -20.8% | -2.6% | +8.0k V | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Debuff Reducer | T2 vit | Enduring Speed | -1.3% | binary | -0.3% | +3.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Enduring Speed | -3.9% | Sus:-2.4% | +0.2% | -1.1% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Enchanter's Emblem + Spirit Snatch (+Bullet Resist Shredder) | -13.6% | Gun:-3.6% | -12.2% | -9.9% | +8.0k V | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Slowing Hex | T2 spi | Enduring Speed | -4.2% | binary | +3.8% | -4.0% | +4.8k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Enchanter's Emblem + Enduring Speed | -12.4% | Gun:-4.4% | -9.1% | +3.5% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Dispel Magic | T3 vit | Escalating Resilience + Extra Stamina (+Extended Magazine) | -5.5% | binary | -10.1% | +3.2% | -4.8k W, +8.0k V | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Escalating Resilience + Extra Stamina (+Extended Magazine) | -7.2% | Sus:-5.7% | +4.4% | -8.0% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Escalating Resilience + Extra Stamina (+Extended Magazine) | -6.3% | binary | -10.9% | -0.4% | -4.8k W, +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Greater Expansion | T3 spi | Escalating Resilience + Extra Stamina (+Extended Magazine) | -6.6% | binary | -3.0% | -5.8% | -4.8k W, +4.8k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Counterspell | T3 vit | Escalating Resilience + Extra Stamina (+Extended Magazine) | -10.7% | Spi:-7.8% | -10.1% | -5.1% | -4.8k W, +8.0k V | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Superior Duration | T3 spi | Escalating Resilience + Extra Stamina (+Extended Magazine) | -7.9% | binary | -2.6% | -6.6% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Escalating Resilience + upg:Extra Stamina (+Extended Magazine) | -8.3% | binary | -10.6% | -5.3% | -4.8k W, +8.0k V | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Toxic Bullets | T3 wea | Escalating Resilience + Extra Stamina (+Extended Magazine) | -9.6% | Sus:-8.9% | +3.1% | -11.0% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Escalating Resilience + Extra Stamina (+Extended Magazine) | -9.7% | binary | -3.8% | -8.0% | -4.8k W, +4.8k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Witchmail | T4 vit | Scourge + Bullet Resilience (+Spirit Resilience) | -10.1% | Spi:+0.7% | -21.6% | -4.9% | +16.0k V, -8.0k S | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Focus Lens | T4 spi | Scourge + Bullet Resilience (+Spirit Resilience) | -8.6% | Spi:-1.2% | -5.6% | -15.6% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Healbane | T2 vit | Debuff Reducer | -2.1% | Sus:-1.3% | +1.7% | -5.3% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Spellbreaker | T4 vit | Escalating Resilience + Bullet Resilience + upg:Debuff Reducer | -12.1% | Spi:-1.5% | -9.3% | -11.5% | -4.8k W, +11.2k V | 1600 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Greater Expansion | T3 spi | Extra Health + Scourge (+Spirit Resilience) | -1.9% | binary | -20.2% | +3.4% | +11.2k V, -8.0k S | 400 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Extra Health + Scourge (+Spirit Resilience) | -3.1% | Sus:-2.1% | -12.6% | +0.8% | +11.2k V, -8.0k S | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Return Fire | T2 vit | Debuff Reducer | -4.3% | Gun:-3.3% | -1.0% | -3.0% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Counterspell | T3 vit | Bullet Resilience | -7.7% | Spi:-3.6% | +1.3% | -17.4% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Dispel Magic | T3 vit | Bullet Resilience + Debuff Reducer (+Bullet Resist Shredder) | -4.1% | binary | +5.8% | -11.8% | +11.2k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Debuff Reducer | -4.3% | binary | +0.5% | -6.0% | +11.2k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Stamina Mastery | T3 vit | Enduring Speed + Bullet Resilience (+Bullet Resist Shredder) | -4.4% | binary | +6.4% | -15.5% | +11.2k S | 400 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Extra Health + Scourge (+Spirit Resilience) | -4.8% | binary | -19.2% | +4.3% | +11.2k V, -8.0k S | 400 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Extra Health + Scourge (+Hunter's Aura) | -11.8% | Gun:-5.4% | -18.0% | -9.1% | +8.0k W, +11.2k V, -8.0k S | 400 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Toxic Bullets | T3 wea | Bullet Resilience | -5.8% | Sus:-5.5% | +10.3% | -20.3% | +8.0k W, -8.0k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Plated Armor | T4 vit | Scourge + Debuff Reducer (+Cold Front) | -11.8% | Gun:-5.5% | -19.9% | -3.5% | +11.2k V, -8.0k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Majestic Leap | T3 vit | Bullet Resilience + Debuff Reducer (+Bullet Resist Shredder) | -5.8% | binary | +4.9% | -15.1% | +11.2k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Extra Health + Scourge (+Spirit Resilience) | -6.7% | binary | -20.9% | +0.9% | +11.2k V, -8.0k S | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Unstoppable | T4 vit | Scourge + upg:Debuff Reducer (+Bullet Resist Shredder) | -6.9% | binary | -16.2% | -7.7% | +11.2k V, -8.0k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Silencer | T4 wea | Scourge + Bullet Resilience (+Spirit Resilience) | -16.2% | Spi:-8.1% | -21.8% | -14.9% | +11.2k W, -8.0k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Inhibitor | T4 vit | Scourge + Debuff Reducer (+Bullet Resist Shredder) | -11.9% | Gun:-8.6% | -17.0% | -8.8% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Metal Skin | T3 vit | Extra Health + Scourge (+Greater Expansion) | -13.2% | Gun:-8.9% | -24.8% | -4.3% | +11.2k V, -8.0k S | 400 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Crippling Headshot | T4 wea | Scourge + Debuff Reducer (+Cold Front) | -10.1% | Sus:-9.7% | -4.2% | -17.5% | +11.2k W, -8.0k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Scourge + Bullet Resilience (+Greater Expansion) | -9.9% | binary | -19.0% | -15.3% | +11.2k V, -8.0k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Scourge + Bullet Resilience (+Spirit Resilience) | -10.1% | binary | -16.3% | -14.7% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Scourge + Bullet Resilience (+Greater Expansion) | -10.9% | binary | -18.9% | -18.7% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Scourge + Bullet Resilience (+Greater Expansion) | -12.6% | binary | -11.1% | -25.5% | +11.2k V, -8.0k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge + Bullet Resilience (+Spirit Resilience) | -16.3% | binary | -19.5% | -17.7% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge + Bullet Resilience (+Spirit Resilience) | -16.3% | binary | -19.5% | -17.7% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge + Bullet Resilience (+Spirit Resilience) | -18.4% | binary | -23.9% | -17.7% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.8% | Spi:+4.3% | -0.2% | -4.4% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut + Hunter's Aura (+Enduring Speed) | -6.6% | Spi:+2.1% | -1.8% | -15.3% | -8.0k W | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Spirit Resilience (+Battle Vest) | -6.4% | Gun:+1.4% | +1.8% | -9.1% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Hunter's Aura (+Swift Striker) | -0.1% | Sus:+0.9% | +2.3% | -4.4% | -8.0k W | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Warp Stone | T3 vit | Enchanter's Emblem + Spirit Resilience (+Battle Vest) | -11.4% | Gun:-1.1% | +0.4% | -16.2% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Greater Expansion + Hunter's Aura (+Greater Expansion) | -2.4% | Sus:-1.4% | +2.3% | -4.8% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Hunter's Aura | -1.9% | Sus:-1.5% | +1.8% | -6.5% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Greater Expansion + Hunter's Aura (+Greater Expansion) | -1.8% | binary | -3.5% | -1.1% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Plated Armor | T4 vit | Spirit Resilience + Hunter's Aura | -9.0% | Gun:-2.1% | -7.8% | -7.7% | -8.0k W | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Metal Skin | T3 vit | Enchanter's Emblem + Spirit Resilience (+Battle Vest) | -14.4% | Gun:-2.7% | -3.4% | -12.6% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Dispel Magic | T3 vit | Hunter's Aura | -3.0% | binary | -7.1% | +2.0% | -8.0k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Hunter's Aura (+Bullet Resist Shredder) | -3.3% | binary | -2.5% | -2.9% | -8.0k W, +16.0k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Counterspell | T3 vit | Greater Expansion + Hunter's Aura (+Greater Expansion) | -5.0% | Spi:-3.7% | -6.6% | -5.3% | -8.0k W | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Battle Vest) | -3.8% | binary | +0.5% | -6.5% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Stamina Mastery | T3 vit | Hunter's Aura | -4.1% | binary | -7.5% | -5.0% | -8.0k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Focus Lens | T4 spi | Juggernaut + Hunter's Aura (+Enduring Speed) | -9.6% | Spi:-4.1% | +9.4% | -23.3% | -8.0k W, -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Majestic Leap | T3 vit | Hunter's Aura | -4.7% | binary | -7.6% | -1.3% | -8.0k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Greater Expansion + Hunter's Aura (+Greater Expansion) | -5.1% | binary | -5.9% | -4.7% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Greater Expansion + Hunter's Aura | -6.8% | Sus:-6.3% | +5.7% | -8.0% | +11.2k W, -11.2k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Juggernaut + Hunter's Aura (+Enduring Speed) | -13.0% | Spi:-6.8% | -3.9% | -22.2% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Transcendent Cooldown | T4 spi | Greater Expansion + Hunter's Aura | -6.8% | binary | -4.2% | -5.4% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Inhibitor | T4 vit | Spirit Resilience + Hunter's Aura | -9.0% | Gun:-6.8% | -4.8% | -13.7% | -8.0k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Indomitable | T4 vit | Greater Expansion + Hunter's Aura | -7.2% | binary | -9.7% | +4.7% | -8.0k W, +22.4k V, -11.2k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Greater Expansion + Hunter's Aura | -8.8% | binary | -9.7% | +0.5% | -8.0k W, +22.4k V, -11.2k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Juggernaut + Hunter's Aura (+Battle Vest) | -10.8% | binary | +0.4% | -18.1% | -8.0k W | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Greater Expansion + Hunter's Aura | -14.6% | binary | -7.5% | -10.2% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Greater Expansion + Hunter's Aura | -14.6% | binary | -7.5% | -10.2% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Greater Expansion + Hunter's Aura | -16.6% | binary | -12.5% | -10.2% | -8.0k W, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Spellbreaker + Enchanter's Emblem (+Debuff Reducer) | -7.5% | Gun:+6.7% | -1.0% | -10.5% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Colossus + Compress Cooldown (+Cold Front) | -3.8% | Spi:+1.3% | +8.8% | -8.5% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Warp Stone | T3 vit | Extended Magazine + Spellbreaker (+Escalating Resilience) | -9.3% | Gun:+0.5% | +2.1% | -15.4% | -28.8k V | 800 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Return Fire | T2 vit | Enchanter's Emblem + Compress Cooldown (+Bullet Resist Shredder) | -4.6% | Gun:+0.2% | +3.9% | -0.2% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Scourge | T4 spi | Extended Magazine + Colossus | -2.6% | Spi:-0.8% | +24.2% | -10.8% | -28.8k V, +11.2k S | 800 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Greater Expansion + Enchanter's Emblem (+Greater Expansion) | -2.0% | Sus:-1.1% | +4.1% | -5.8% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Inhibitor | T4 vit | Spellbreaker + Enchanter's Emblem (+Debuff Reducer) | -8.8% | Gun:-1.3% | +3.4% | -16.7% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Metal Skin | T3 vit | Extended Magazine + Spellbreaker (+Escalating Resilience) | -13.1% | Gun:-1.5% | -2.7% | -11.2% | -28.8k V | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Unstoppable | T4 vit | Spellbreaker | -2.9% | binary | +2.2% | -10.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Dispel Magic | T3 vit | Extended Magazine + Colossus (+Escalating Resilience) | -3.7% | binary | +0.1% | -8.6% | -28.8k V | 400 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Extended Magazine + Colossus (+Escalating Resilience) | -5.0% | Sus:-4.2% | +13.7% | -15.1% | -28.8k V, +11.2k S | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Extended Magazine + Colossus (+Escalating Resilience) | -5.1% | Sus:-4.8% | +17.4% | -16.6% | +4.8k W, -28.8k V | 400 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Slowing Hex | T2 spi | Compress Cooldown | -4.9% | binary | -1.1% | +0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Transcendent Cooldown | T4 spi | Spellbreaker + upg:Compress Cooldown (+Debuff Reducer) | -4.9% | binary | +6.6% | -14.7% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Superior Duration | T3 spi | Extended Magazine + Colossus (+Escalating Resilience) | -5.1% | binary | +5.6% | -12.0% | -28.8k V, +11.2k S | 400 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Indomitable | T4 vit | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -5.3% | binary | -1.5% | -5.9% | -8.0k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Debuff Reducer | T2 vit | Spellbreaker (+Hunter's Aura) | -5.3% | binary | +10.4% | -14.3% | -28.8k V | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Majestic Leap | T3 vit | Extended Magazine + Colossus (+Escalating Resilience) | -5.8% | binary | -0.7% | -11.9% | -28.8k V | 400 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Compress Cooldown | -6.3% | binary | -3.9% | -5.4% | -8.0k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Extended Magazine + Colossus (+Escalating Resilience) | -6.4% | binary | +1.7% | -15.0% | -28.8k V, +11.2k S | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Divine Barrier | T4 vit | Extended Magazine + Colossus | -7.0% | binary | -7.0% | -12.1% | OK | 800 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Crippling Headshot | T4 wea | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -7.6% | Sus:-7.2% | +22.7% | -17.1% | +4.8k W, -28.8k V, -8.0k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Counterspell | T3 vit | Extended Magazine + Colossus (+Dispel Magic) | -8.6% | Spi:-7.8% | -6.0% | -11.0% | OK | 800 | -4.51% (12.2%) | Skill-check parry cleanse |
| Phantom Strike | T4 vit | Extended Magazine + Colossus | -10.9% | binary | +2.6% | -19.1% | OK | 800 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Extended Magazine + Colossus | -11.9% | Spi:-10.9% | +2.8% | -18.6% | +4.8k W, -28.8k V | 800 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Focus Lens | T4 spi | Extended Magazine + Colossus | -11.3% | Spi:-11.4% | +9.5% | -20.8% | -28.8k V, +11.2k S | 800 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Ethereal Shift | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -15.1% | binary | +1.0% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -15.1% | binary | +1.0% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spellbreaker + Compress Cooldown (+Debuff Reducer) | -16.3% | binary | -4.3% | -18.8% | -28.8k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |