# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 1 unimodal core spine (`bashdown_tempo`) and 2 empirically calibrated draft pivots (`spirit_skew`, `gun_skew`), producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.423 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=110 (TeamShred=1) | 5s=634 | FEHP=1629 [S:1630/B:1629/G:1628] | SEHP=1665 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.444 (Spi=0.44/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=104 (TeamShred=1) | 5s=611 | FEHP=1837 [S:1793/B:1839/G:1884] | SEHP=1865 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.180 (Spi=1.19/Gun=1.18) | Cost=14,400 (+300 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=260 (TeamShred=5) | 5s=1444 | FEHP=4296 [S:4307/B:4296/G:4283] | SEHP=4285 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.214 (Spi=1.21/Gun=1.22) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=289 (TeamShred=6) | 5s=1638 | FEHP=4328 [S:4291/B:4331/G:4366] | SEHP=4419 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.930 (Spi=1.98/Gun=1.90) | Cost=25,600 (+700 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=404 (TeamShred=12) | 5s=2128 | FEHP=6873 [S:7115/B:6851/G:6621] | SEHP=7016 | UltR=12.7m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.870 (Spi=1.91/Gun=1.84) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=398 (TeamShred=11) | 5s=2009 | FEHP=7043 [S:7226/B:7027/G:6851] | SEHP=7070 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.941 (Spi=2.96/Gun=2.94) | Cost=38,400 (+850 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=476 (TeamShred=17) | 5s=2492 | FEHP=10833 [S:10845/B:10833/G:10819] | SEHP=11092 | UltR=23.2m | ShredB=21%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.898 (Spi=2.90/Gun=2.91) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=429 (TeamShred=13) | 5s=2158 | FEHP=13560 [S:13329/B:13576/G:13809] | SEHP=13051 | UltR=17.0m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0873):** early_4.8k=0.1440 (Fl=133g) | mid_14.4k=0.0808 (Fl=829g) | late_25.6k=0.0766 (Fl=1386g) | end_38.4k=0.0747 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0875):** early_4.8k=0.1392 (Fl=267g) | mid_14.4k=0.0845 (Fl=667g) | late_25.6k=0.0795 (Fl=686g) | end_38.4k=0.0689 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (3 AP) -> Blasted T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T2 (12 AP) -> Chain Gang T2 (14 AP) -> Rising Ram T1 (15 AP) -> Rising Ram T2 (17 AP) -> Rising Ram T3 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9611, J_42m=0.9617 (+8.5% J_32m / +8.8% J_42m vs Phantom_Cluster0_Bashdown; +8.5% J_32m / +9.2% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8859, J_42m=0.8843 | trips=17 (4, 6, 3, 4) | farm_loss=1515g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8856, J_42m=0.8804 | trips=16 (3, 6, 3, 4) | farm_loss=1481g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9527 (raw=0.9686, pres=-0.0159) | trips=20 (4, 6, 4, 6) | farm_loss=2002g | sell_loss=2400g (sells=4, rebuys=0) | cult_div=0g | 4.8k=(6531.0, 11879.0, 23802.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Close Quarters`
  - `V04 @  7m ( 4665g, sl= 4, +1600g): Enchanter's Emblem`
  - `V05 @  8m ( 5586g, sl= 5, +1600g): Battle Vest`
  - `V06 @  9m ( 6531g, sl= 6, + 800g): Melee Lifesteal`
  - `V07 @ 10m ( 7552g, sl= 7, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9637g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V09 @ 14m (11879g, sl= 8, +1600g): Bullet Resist Shredder`
  - `V10 @ 16m (14152g, sl= 8, +2400g): Lifestrike (UPG:Melee Lifesteal)`
  - `V11 @ 18m (16461g, sl= 8, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V12 @ 19m (17551g, sl= 9, +1600g): Melee Charge`
  - `V13 @ 22m (21291g, sl= 9, +2800g): Spirit Resilience (SELL:Close Quarters)`
  - `V14 @ 24m (23802g, sl=10, +3200g): Hunter's Aura`
  - `V15 @ 27m (27728g, sl=10, +3600g): Bullet Resilience + Debuff Reducer (SELL:Extra Health+Battle Vest)`
  - `V16 @ 29m (30319g, sl=11, +3200g): Greater Expansion`
  - `V17 @ 33m (35586g, sl=11, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V18 @ 34m (36830g, sl=12, +1600g): Stalker`
  - `V19 @ 38m (41926g, sl=12, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V20 @ 42m (47392g, sl=12, +5600g): Colossus (SELL:Enchanter's Emblem)`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R0/CG1 @6AP]):** Score=0.417 (Spi=0.43/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=87 (TeamShred=0) | 5s=522 | FEHP=1999 [S:2052/B:1994/G:1943] | SEHP=1977 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Enchanter's Emblem (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Enchanter's Emblem (@7m/4.7k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG2 @17AP]):** Score=1.237 (Spi=1.26/Gun=1.23) | Cost=13,600 | Sl=8 (Act=0) | W/V/S=800/7200/5600 | DPS=226 (TeamShred=5) | 5s=1322 | FEHP=5172 [S:5255/B:5166/G:5084] | SEHP=5139 | UltR=12.0m | ShredB=7%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Spirit Snatch (T3), Lifestrike (T3)
    Stage 2 Visits: Battle Vest (@8m/5.6k, +1600g) -> Melee Lifesteal (@9m/6.5k, +800g) -> Spirit Strike (@10m/7.6k, +800g) -> Spirit Snatch (@12m/9.6k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@14m/11.9k, +1600g) -> Lifestrike (@16m/14.2k, +2400g, upg:Melee Lifesteal)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.949 (Spi=2.00/Gun=1.92) | Cost=23,200 (+400 loss) | Sl=10 (Act=0) | W/V/S=4800/10400/8000 | DPS=341 (TeamShred=14) | 5s=1904 | FEHP=8440 [S:8716/B:8416/G:8154] | SEHP=8566 | UltR=12.0m | ShredB=15%
    Items: Extra Health (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Rapid Recharge (@18m/16.5k, +2400g, upg:Extra Charge) -> Melee Charge (@19m/17.6k, +1600g) -> Spirit Resilience (@22m/21.3k, +2800g, sell:Close Quarters) -> Hunter's Aura (@24m/23.8k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=2.037 (Spi=2.04/Gun=2.04) | Cost=24,000 (+1,600 loss) | Sl=9 (Act=0) | W/V/S=4800/11200/8000 | DPS=334 (TeamShred=14) | 5s=1855 | FEHP=9272 [S:9260/B:9274/G:9283] | SEHP=9458 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.089 (Spi=3.08/Gun=3.10) | Cost=35,200 (+1,600 loss) | Sl=12 (Act=0) | W/V/S=11200/12800/11200 | DPS=503 (TeamShred=28) | 5s=2645 | FEHP=11466 [S:11392/B:11471/G:11543] | SEHP=11887 | UltR=22.1m | ShredB=32%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Crushing Fists (T4)
    Stage 2 Visits: Bullet Resilience + Debuff Reducer (@27m/27.7k, +3600g, sell:Extra Health+Battle Vest) -> Greater Expansion (@29m/30.3k, +3200g) -> Crushing Fists (@33m/35.6k, +4800g, upg:Melee Charge) -> Stalker (@34m/36.8k, +1600g)
- **`end_38.4k` Stage-1 Alt:** Score=3.183 (Spi=3.18/Gun=3.19) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=0) | W/V/S=12800/12800/11200 | DPS=528 (TeamShred=26) | 5s=2748 | FEHP=11680 [S:11604/B:11686/G:11759] | SEHP=12130 | UltR=22.1m | ShredB=28%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Crushing Fists (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.990 (Spi=4.04/Gun=3.97) | Cost=44,800 (+2,400 loss) | Sl=12 (Act=1) | W/V/S=11200/22400/11200 | DPS=542 (TeamShred=33) | 5s=2847 | FEHP=17894 [S:18337/B:17856/G:17429] | SEHP=17643 | UltR=22.1m | ShredB=32%
    Items: Bullet Resist Shredder (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Colossus (T4), Spellbreaker (T4), Crushing Fists (T4)
    Stage 2 Visits: Spellbreaker (@38m/41.9k, +4800g, upg:Debuff Reducer) -> Colossus (@42m/47.4k, +5600g, sell:Enchanter's Emblem)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats (~29% Bullet / 71% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (3 AP) -> Blasted T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Blasted T2 (6 AP) -> Chain Gang T1 (7 AP) -> Bashdown T3 (12 AP) -> Rising Ram T1 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T2 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9406 (vs Blind in spirit_skew: +1.1% J_32m / +1.2% J_42m) | trips=19 (5, 4, 5, 5) | farm_loss=1830g | sell_loss=800g (sells=1, rebuys=0) | 4.8k=(6412.0, 15204.0, 19913.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Close Quarters`
  - `V02 @  3m ( 1795g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2427g, sl= 3, + 800g): Melee Lifesteal`
  - `V04 @  6m ( 3834g, sl= 4, + 800g): Spirit Strike`
  - `V05 @  7m ( 4647g, sl= 5, + 800g): Sprint Boots`
  - `V06 @  8m ( 5533g, sl= 5, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V07 @  9m ( 6412g, sl= 6, +1600g): Enchanter's Emblem`
  - `V08 @ 12m ( 9588g, sl= 7, +3200g): Spirit Resilience`
  - `V09 @ 15m (12935g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 17m (15204g, sl= 8, +3200g): Rapid Recharge`
  - `V11 @ 19m (17516g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V12 @ 21m (19913g, sl= 9, +1600g): Melee Charge`
  - `V13 @ 23m (22471g, sl=10, +3200g): Hunter's Aura`
  - `V14 @ 25m (24999g, sl=10, +2400g): Lifestrike (UPG:Melee Lifesteal)`
  - `V15 @ 29m (30274g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V16 @ 32m (34068g, sl=11, +3200g): Greater Expansion`
  - `V17 @ 34m (36704g, sl=12, +3200g): Bullet Resilience`
  - `V18 @ 38m (41837g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V19 @ 42m (47294g, sl=12, +5600g): Spellbreaker (SELL:Enchanter's Emblem)`
- **`early_4.8k` Branch (Skills[B2/Bl2/R0/CG0 @6AP], +12.5% end vs Blind in `spirit_skew`):** Score=0.469 (Spi=0.47/Gun=0.47) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/3200/800 | DPS=98 (TeamShred=1) | 5s=571 | FEHP=1902 [S:1900/B:1903/G:1905] | SEHP=1986 | UltR=12.0m | ShredB=0%
    Items: Spirit Strike (T1), Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Enduring Speed (T2)
    Stage 2 Visits: Close Quarters (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Melee Lifesteal (@4m/2.4k, +800g) -> Spirit Strike (@6m/3.8k, +800g) -> Sprint Boots (@7m/4.6k, +800g) -> Enduring Speed (@8m/5.5k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG1 @17AP], -4.6% end vs Blind in `spirit_skew`):** Score=1.205 (Spi=1.21/Gun=1.21) | Cost=12,000 | Sl=7 (Act=0) | W/V/S=800/8000/3200 | DPS=186 (TeamShred=5) | 5s=1110 | FEHP=5662 [S:5662/B:5662/G:5662] | SEHP=5471 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@9m/6.4k, +1600g) -> Spirit Resilience (@12m/9.6k, +3200g) -> Spirit Snatch (@15m/12.9k, +2400g, upg:Spirit Strike)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +4.0% end vs Blind in `spirit_skew`):** Score=2.088 (Spi=2.09/Gun=2.09) | Cost=24,800 | Sl=10 (Act=0) | W/V/S=8000/10400/6400 | DPS=370 (TeamShred=12) | 5s=2025 | FEHP=8415 [S:8415/B:8415/G:8415] | SEHP=8532 | UltR=12.0m | ShredB=9%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Rapid Recharge (@17m/15.2k, +3200g) -> Point Blank (@19m/17.5k, +2400g, upg:Close Quarters) -> Melee Charge (@21m/19.9k, +1600g) -> Hunter's Aura (@23m/22.5k, +3200g) -> Lifestrike (@25m/25.0k, +2400g, upg:Melee Lifesteal)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +3.6% end vs Blind in `spirit_skew`):** Score=3.197 (Spi=3.20/Gun=3.20) | Cost=36,800 | Sl=12 (Act=1) | W/V/S=8000/19200/9600 | DPS=452 (TeamShred=17) | 5s=2448 | FEHP=13513 [S:13513/B:13513/G:13513] | SEHP=13195 | UltR=22.1m | ShredB=9%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4)
    Stage 2 Visits: Colossus (@29m/30.3k, +5600g, upg:Extra Health) -> Greater Expansion (@32m/34.1k, +3200g) -> Bullet Resilience (@34m/36.7k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +1.3% end vs Blind in `spirit_skew`):** Score=4.111 (Spi=4.11/Gun=4.11) | Cost=46,400 (+800 loss) | Sl=12 (Act=1) | W/V/S=12800/24000/9600 | DPS=539 (TeamShred=25) | 5s=2800 | FEHP=18602 [S:18602/B:18602/G:18602] | SEHP=18133 | UltR=22.1m | ShredB=24%
    Items: Enduring Speed (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Spellbreaker (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists (@38m/41.8k, +4800g, upg:Melee Charge) -> Spellbreaker (@42m/47.3k, +5600g, sell:Enchanter's Emblem)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=3 gun/melee carries (~63% Bullet / 37% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Blasted T1 (2 AP) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Rising Ram T1 (11 AP) -> Rising Ram T2 (13 AP) -> Chain Gang T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T3 (25 AP) -> Blasted T2 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9412 (vs Blind in gun_skew: +4.0% J_32m / +4.0% J_42m) | trips=18 (4, 4, 4, 6) | farm_loss=1803g | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(6516.0, 15218.0, 19928.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Close Quarters`
  - `V04 @  7m ( 4665g, sl= 4, +1600g): Battle Vest`
  - `V05 @  8m ( 5583g, sl= 5, +1600g): Enduring Speed`
  - `V06 @  9m ( 6516g, sl= 6, + 800g): Melee Lifesteal`
  - `V07 @ 12m ( 9582g, sl= 7, +3200g): Bullet Resilience`
  - `V08 @ 15m (12935g, sl= 8, +3200g): Spirit Snatch`
  - `V09 @ 17m (15218g, sl= 8, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V10 @ 19m (17524g, sl= 8, +2400g): Point Blank (UPG:Close Quarters)`
  - `V11 @ 21m (19928g, sl= 9, +1600g): Melee Charge`
  - `V12 @ 23m (22458g, sl=10, +3200g): Hunter's Aura`
  - `V13 @ 27m (27657g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V14 @ 29m (30232g, sl=11, +3200g): Spirit Resilience`
  - `V15 @ 31m (32785g, sl=11, +2400g): Lifestrike (UPG:Melee Lifesteal)`
  - `V16 @ 34m (36740g, sl=12, +3200g): Greater Expansion`
  - `V17 @ 36m (39278g, sl=12, +2800g): Superior Cooldown (SELL:Extra Health)`
  - `V18 @ 40m (44351g, sl=12, +5600g): Colossus (SELL:Battle Vest)`
- **`early_4.8k` Branch (Skills[B2/Bl1/R0/CG1 @6AP], +2.1% end vs Blind in `gun_skew`):** Score=0.426 (Spi=0.43/Gun=0.42) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=89 (TeamShred=0) | 5s=536 | FEHP=1957 [S:1910/B:1959/G:2008] | SEHP=1935 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Battle Vest (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Battle Vest (@7m/4.7k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl1/R2/CG2 @17AP], -2.4% end vs Blind in `gun_skew`):** Score=1.193 (Spi=1.19/Gun=1.19) | Cost=12,800 | Sl=8 (Act=0) | W/V/S=800/8000/4000 | DPS=182 (TeamShred=2) | 5s=1092 | FEHP=5664 [S:5664/B:5664/G:5664] | SEHP=5339 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Enduring Speed (@8m/5.6k, +1600g) -> Melee Lifesteal (@9m/6.5k, +800g) -> Bullet Resilience (@12m/9.6k, +3200g) -> Spirit Snatch (@15m/12.9k, +3200g)
- **`late_25.6k` Branch (Skills[B3/Bl1/R3/CG2 @24AP], -0.5% end vs Blind in `gun_skew`):** Score=1.903 (Spi=1.90/Gun=1.90) | Cost=22,400 | Sl=10 (Act=0) | W/V/S=8000/8000/6400 | DPS=351 (TeamShred=14) | 5s=1956 | FEHP=7821 [S:7821/B:7821/G:7821] | SEHP=7609 | UltR=12.0m | ShredB=9%
    Items: Extra Health (T1), Melee Lifesteal (T1), Battle Vest (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Rapid Recharge (@17m/15.2k, +2400g, upg:Extra Charge) -> Point Blank (@19m/17.5k, +2400g, upg:Close Quarters) -> Melee Charge (@21m/19.9k, +1600g) -> Hunter's Aura (@23m/22.5k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +1.7% end vs Blind in `gun_skew`):** Score=3.164 (Spi=3.16/Gun=3.16) | Cost=36,000 | Sl=12 (Act=0) | W/V/S=8000/18400/9600 | DPS=423 (TeamShred=20) | 5s=2302 | FEHP=14030 [S:14030/B:14030/G:14030] | SEHP=14432 | UltR=22.1m | ShredB=9%
    Items: Extra Health (T1), Battle Vest (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@27m/27.7k, +4800g, upg:Enduring Speed) -> Spirit Resilience (@29m/30.2k, +3200g) -> Lifestrike (@31m/32.8k, +2400g, upg:Melee Lifesteal) -> Greater Expansion (@34m/36.7k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], -0.7% end vs Blind in `gun_skew`):** Score=3.940 (Spi=3.94/Gun=3.94) | Cost=43,200 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=8000/22400/12800 | DPS=486 (TeamShred=24) | 5s=2650 | FEHP=17551 [S:17551/B:17551/G:17551] | SEHP=17751 | UltR=22.1m | ShredB=9%
    Items: Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Superior Cooldown (@36m/39.3k, +2800g, sell:Extra Health) -> Colossus (@40m/44.4k, +5600g, sell:Battle Vest)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Bullet Resist Shredder | -1.8% | binary | -10.8% | +2.4% | +8.0k V, -4.8k S | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Metal Skin | T3 vit | Lifestrike | -6.5% | Gun:-3.4% | -8.9% | +9.1% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Healbane | T2 vit | Bullet Resist Shredder | -4.3% | Sus:-3.6% | -10.2% | -1.5% | +8.0k V, -4.8k S | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Bullet Resist Shredder | -3.7% | Gun:-3.7% | -12.1% | +2.0% | +8.0k V, -4.8k S | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Dispel Magic | T3 vit | Lifestrike | -4.4% | binary | -3.3% | +2.3% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -4.5% | binary | -6.9% | -4.2% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Lifestrike | -4.8% | binary | -3.3% | -1.5% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Lifestrike | -6.6% | Gun:-5.4% | -3.7% | +0.5% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Greater Expansion | T3 spi | Spirit Snatch | -6.8% | binary | -14.6% | -6.7% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Lifestrike | -7.7% | binary | -2.9% | -6.7% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Battle Vest + Bullet Resist Shredder | -8.0% | binary | -6.1% | -7.0% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Decay | T3 spi | Battle Vest + Bullet Resist Shredder | -9.5% | Sus:-8.8% | +0.8% | -12.7% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Counterspell | T3 vit | Battle Vest + Bullet Resist Shredder | -12.8% | Spi:-9.6% | -14.8% | -8.6% | +8.0k V, -4.8k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Battle Vest + Bullet Resist Shredder | -10.5% | binary | -6.9% | -12.5% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Toxic Bullets | T3 wea | Spirit Snatch | -12.7% | Sus:-12.4% | -13.9% | -12.6% | -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,600g spent, 2,000g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Greater Expansion | T3 spi | Spirit Resilience | -1.1% | binary | +6.6% | -14.4% | -8.0k V, +11.2k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Warp Stone | T3 vit | Spirit Resilience | -5.8% | Gun:-1.5% | +1.0% | -11.3% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Dispel Magic | T3 vit | Spirit Resilience | -2.0% | binary | +2.3% | -8.4% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Debuff Reducer | T2 vit | Melee Charge | -3.1% | binary | -12.5% | +5.3% | -4.8k W, +11.2k V | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Spirit Resilience | -7.0% | Gun:-3.2% | +0.8% | -14.5% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Decay | T3 spi | Spirit Resilience | -5.0% | Sus:-3.4% | +10.5% | -17.7% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Metal Skin | T3 vit | Spirit Resilience | -9.3% | Gun:-3.6% | -5.5% | -5.4% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Spellbreaker | T4 vit | Rapid Recharge + Spirit Resilience (+Extra Charge) | -4.1% | Spi:-4.2% | -8.4% | +8.0% | +11.2k V, -8.0k S | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Healbane | T2 vit | Melee Charge | -6.1% | Sus:-4.2% | -11.6% | -0.2% | -4.8k W, +11.2k V | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Toxic Bullets | T3 wea | Hunter's Aura | -5.1% | Sus:-4.3% | +1.1% | -10.1% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Plated Armor | T4 vit | Rapid Recharge + Spirit Resilience (+Extra Charge) | -10.8% | Gun:-4.6% | -10.9% | -1.3% | +11.2k V, -8.0k S | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Rapid Recharge + Hunter's Aura (+Extra Charge) | -9.9% | Spi:-4.7% | -17.2% | +2.6% | -4.8k W, +16.0k V, -8.0k S | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Majestic Leap | T3 vit | Spirit Resilience | -4.9% | binary | +1.1% | -12.8% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Superior Duration | T3 spi | Spirit Resilience | -5.3% | binary | +3.3% | -13.1% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Unstoppable | T4 vit | Rapid Recharge + Spirit Resilience (+Extra Charge) | -5.6% | binary | -5.6% | -7.0% | +11.2k V, -8.0k S | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Knockdown | T3 spi | Spirit Resilience | -6.5% | binary | +2.7% | -17.6% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Inhibitor | T4 vit | Rapid Recharge + Spirit Resilience (+Extra Charge) | -9.3% | Gun:-6.6% | -6.7% | -5.2% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Stamina Mastery | T3 vit | Spirit Resilience | -6.6% | binary | +1.2% | -16.4% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Counterspell | T3 vit | Hunter's Aura | -10.2% | Spi:-8.3% | -14.9% | -5.7% | -4.8k W, +11.2k V | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Slowing Hex | T2 spi | Lifestrike | -8.5% | binary | -4.4% | -8.5% | -8.0k V | 1600 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Crippling Headshot | T4 wea | Spirit Resilience + Hunter's Aura | -9.8% | Sus:-8.9% | +9.3% | -24.1% | +8.0k W, -8.0k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Rapid Recharge + Spirit Resilience (+Extra Charge) | -9.0% | binary | +1.1% | -18.4% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Scourge | T4 spi | Rapid Recharge + Hunter's Aura (+Extra Charge) | -11.7% | Spi:-9.1% | -11.8% | -1.4% | -4.8k W, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Indomitable | T4 vit | Rapid Recharge + Spirit Resilience (+Extra Charge) | -9.5% | binary | -9.0% | -4.8% | +11.2k V, -8.0k S | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Rapid Recharge + Spirit Resilience (+Extra Charge) | -9.6% | binary | -7.5% | -8.5% | +11.2k V, -8.0k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Rapid Recharge + Spirit Resilience (+Extra Charge) | -10.7% | binary | +0.7% | -15.6% | +11.2k V, -8.0k S | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Focus Lens | T4 spi | Rapid Recharge + Hunter's Aura (+Extra Charge) | -13.1% | Spi:-11.0% | -9.1% | -8.7% | -4.8k W, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Silencer | T4 wea | Rapid Recharge + Hunter's Aura (+Extra Charge) | -14.1% | Spi:-11.0% | -13.5% | -5.0% | +8.0k W, -8.0k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Rapid Recharge + Spirit Resilience (+Extra Charge) | -14.6% | binary | -8.2% | -11.7% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Rapid Recharge + Spirit Resilience (+Extra Charge) | -16.7% | binary | -5.6% | -19.8% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Rapid Recharge + Spirit Resilience (+Extra Charge) | -19.6% | binary | -11.7% | -19.9% | -8.0k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 36,800g spent, 1,600g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Spellbreaker | T4 vit | Crushing Fists + upg:Debuff Reducer (+Melee Charge) | -0.3% | Spi:+3.3% | -13.9% | +18.8% | -11.2k W, +16.0k V | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Crushing Fists + Stalker (+Melee Charge) | +0.2% | Spi:+3.3% | -12.5% | +10.5% | -11.2k W, +16.0k V | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Healbane | T2 vit | Stalker | -2.3% | Sus:-0.6% | -5.1% | -0.4% | -11.2k W | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Crushing Fists + upg:Debuff Reducer (+Melee Charge) | -1.0% | binary | -11.8% | +6.0% | -11.2k W, +16.0k V | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Plated Armor | T4 vit | Crushing Fists + Stalker (+Melee Charge) | -4.5% | Gun:-1.7% | -20.9% | +17.2% | -11.2k W, +16.0k V | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Return Fire | T2 vit | Stalker | -2.6% | Gun:-1.8% | -7.4% | +2.3% | -11.2k W | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Scourge | T4 spi | Crushing Fists + Stalker (+Melee Charge) | -4.3% | Spi:-2.7% | -11.9% | +7.0% | -11.2k W, +16.0k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Crippling Headshot | T4 wea | Crushing Fists + Stalker (+Melee Charge) | -4.0% | Sus:-3.0% | -5.2% | -1.0% | OK | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Dispel Magic | T3 vit | Greater Expansion | -3.1% | binary | -5.5% | +6.4% | +16.0k V, -11.2k S | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Decay | T3 spi | Greater Expansion | -5.5% | Sus:-3.8% | +1.7% | -3.6% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Slowing Hex | T2 spi | Stalker | -4.1% | binary | -7.7% | -1.2% | -11.2k W | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Warp Stone | T3 vit | Greater Expansion | -6.2% | Gun:-4.1% | -6.4% | +3.5% | +16.0k V, -11.2k S | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Focus Lens | T4 spi | Crushing Fists + Stalker (+Melee Charge) | -5.3% | Spi:-4.3% | -7.4% | -1.2% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Indomitable | T4 vit | Crushing Fists + Stalker (+Melee Charge) | -4.4% | binary | -19.2% | +11.1% | -11.2k W, +16.0k V | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Crushing Fists + Stalker (+Melee Charge) | -4.4% | binary | -13.6% | -1.5% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Inhibitor | T4 vit | Crushing Fists + Stalker (+Melee Charge) | -3.7% | Gun:-4.4% | -17.2% | +11.4% | -11.2k W, +16.0k V | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Toxic Bullets | T3 wea | Debuff Reducer + Stalker | -5.9% | Sus:-5.1% | -1.3% | -7.7% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Divine Barrier | T4 vit | Crushing Fists + Stalker (+Melee Charge) | -5.2% | binary | -18.6% | +6.8% | -11.2k W, +16.0k V | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Crushing Fists + Stalker (+Melee Charge) | -7.1% | Spi:-5.2% | -15.1% | +3.8% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Counterspell | T3 vit | Bullet Resilience | -9.9% | Spi:-5.8% | -0.3% | -16.7% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Majestic Leap | T3 vit | Greater Expansion | -5.9% | binary | -6.3% | +1.8% | +16.0k V, -11.2k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Phantom Strike | T4 vit | Crushing Fists + Stalker (+Melee Charge) | -5.9% | binary | -12.0% | -0.3% | -11.2k W, +16.0k V | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Superior Duration | T3 spi | Greater Expansion | -6.1% | binary | -4.3% | -0.1% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Greater Expansion | -9.7% | Gun:-6.2% | -12.3% | +10.0% | +16.0k V, -11.2k S | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Knockdown | T3 spi | Greater Expansion | -6.7% | binary | -4.6% | -3.5% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Greater Expansion | -7.3% | binary | -6.2% | -2.0% | +16.0k V, -11.2k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Ethereal Shift | T4 spi | Crushing Fists + Stalker (+Melee Charge) | -9.8% | binary | -21.2% | +5.4% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Crushing Fists + Stalker (+Melee Charge) | -11.4% | binary | -18.6% | -3.5% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Crushing Fists + Stalker (+Melee Charge) | -14.4% | binary | -23.9% | -3.6% | -11.2k W, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |