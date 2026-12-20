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
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9613, J_42m=0.9621 (+8.0% J_32m / +8.4% J_42m vs Phantom_Cluster0_Bashdown; +7.0% J_32m / +7.8% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8900, J_42m=0.8878 | trips=17 (4, 5, 4, 4) | farm_loss=1516g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8987, J_42m=0.8927 | trips=16 (3, 5, 4, 4) | farm_loss=1482g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9500 (raw=0.9649, pres=-0.0149) | trips=20 (5, 7, 3, 5) | farm_loss=1817g | sell_loss=1600g (sells=3, rebuys=0) | cult_div=0g | 4.8k=(6602.0, 10980.0, 17809.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3887g, sl= 4, + 800g): Melee Lifesteal`
  - `V05 @  7m ( 4708g, sl= 5, + 800g): Sprint Boots`
  - `V06 @  8m ( 5653g, sl= 6, +1600g): Enchanter's Emblem`
  - `V07 @  9m ( 6602g, sl= 6, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V08 @ 10m ( 7645g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 12m ( 9862g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 13m (10980g, sl= 7, +1200g): Bullet Resist Shredder (SELL:Monster Rounds)`
  - `V11 @ 15m (13239g, sl= 8, +1600g): Melee Charge`
  - `V12 @ 16m (14336g, sl= 7, +2000g): Lifestrike (UPG:Melee Lifesteal, SELL:Extra Health)`
  - `V13 @ 19m (17809g, sl= 8, +3200g): Hunter's Aura`
  - `V14 @ 22m (21535g, sl= 9, +4000g): Debuff Reducer + Rapid Recharge (UPG:Extra Charge)`
  - `V15 @ 25m (25400g, sl=10, +3200g): Bullet Resilience`
  - `V16 @ 27m (27946g, sl=10, +2400g): Spirit Resilience (SELL:Enduring Speed)`
  - `V17 @ 29m (30538g, sl=11, +3200g): Greater Expansion`
  - `V18 @ 34m (37203g, sl=12, +6400g): Colossus`
  - `V19 @ 38m (42350g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V20 @ 41m (46342g, sl=12, +4800g): Spellbreaker (UPG:Debuff Reducer)`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R0/CG1 @6AP]):** Score=0.358 (Spi=0.37/Gun=0.35) | Cost=4,000 | Sl=5 (Act=0) | W/V/S=800/2400/800 | DPS=80 (TeamShred=0) | 5s=484 | FEHP=1855 [S:1856/B:1855/G:1854] | SEHP=1884 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Melee Lifesteal (T1), Sprint Boots (T1), Monster Rounds (T1)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Melee Lifesteal (@6m/3.9k, +800g) -> Sprint Boots (@7m/4.7k, +800g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG2 @17AP]):** Score=1.218 (Spi=1.25/Gun=1.20) | Cost=13,600 (+800 loss) | Sl=7 (Act=0) | W/V/S=1600/6400/5600 | DPS=231 (TeamShred=5) | 5s=1344 | FEHP=4659 [S:4802/B:4647/G:4510] | SEHP=4702 | UltR=12.0m | ShredB=7%
    Items: Extra Charge (T1), Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Spirit Snatch (T3), Lifestrike (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.7k, +1600g) -> Enduring Speed (@9m/6.6k, +800g, upg:Sprint Boots) -> Spirit Strike (@10m/7.6k, +800g) -> Spirit Snatch (@12m/9.9k, +2400g, upg:Spirit Strike) -> Bullet Resist Shredder (@13m/11.0k, +1200g, sell:Monster Rounds) -> Melee Charge (@15m/13.2k, +1600g) -> Lifestrike (@16m/14.3k, +2000g, upg:Melee Lifesteal, sell:Extra Health)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG2 @24AP]):** Score=1.998 (Spi=1.96/Gun=2.06) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=4800/11200/8000 | DPS=347 (TeamShred=14) | 5s=1935 | FEHP=8122 [S:7720/B:8140/G:8570] | SEHP=8273 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Hunter's Aura (T3)
    Stage 2 Visits: Hunter's Aura (@19m/17.8k, +3200g) -> Debuff Reducer + Rapid Recharge (@22m/21.5k, +4000g, upg:Extra Charge) -> Bullet Resilience (@25m/25.4k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=2.036 (Spi=2.09/Gun=2.01) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=4800/11200/8000 | DPS=350 (TeamShred=14) | 5s=1958 | FEHP=8746 [S:9038/B:8720/G:8443] | SEHP=8921 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=3.132 (Spi=3.15/Gun=3.13) | Cost=35,200 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=4800/19200/11200 | DPS=426 (TeamShred=20) | 5s=2328 | FEHP=14069 [S:14132/B:14065/G:14001] | SEHP=13767 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Colossus (T4)
    Stage 2 Visits: Spirit Resilience (@27m/27.9k, +2400g, sell:Enduring Speed) -> Greater Expansion (@29m/30.5k, +3200g) -> Colossus (@34m/37.2k, +6400g)
- **`end_38.4k` Stage-1 Alt:** Score=3.098 (Spi=3.08/Gun=3.14) | Cost=35,200 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=4800/19200/11200 | DPS=426 (TeamShred=20) | 5s=2341 | FEHP=12865 [S:12618/B:12881/G:13132] | SEHP=13288 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Unstoppable (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.969 (Spi=4.06/Gun=3.92) | Cost=44,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=9600/24000/11200 | DPS=505 (TeamShred=31) | 5s=2656 | FEHP=18982 [S:19798/B:18905/G:18143] | SEHP=18818 | UltR=22.1m | ShredB=28%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Colossus (T4), Spellbreaker (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists (@38m/42.4k, +4800g, upg:Melee Charge) -> Spellbreaker (@41m/46.3k, +4800g, upg:Debuff Reducer)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats (~29% Bullet / 71% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (3 AP) -> Blasted T1 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Blasted T2 (7 AP) -> Bashdown T3 (12 AP) -> Chain Gang T2 (14 AP) -> Rising Ram T1 (15 AP) -> Rising Ram T2 (17 AP) -> Rising Ram T3 (22 AP) -> Chain Gang T3 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9379 (vs Blind in spirit_skew: +1.8% J_32m / +1.7% J_42m) | trips=18 (4, 5, 4, 5) | farm_loss=1699g | sell_loss=0g (sells=0, rebuys=0) | 4.8k=(6383.0, 16401.0, 19915.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extended Magazine`
  - `V02 @  3m ( 1797g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2436g, sl= 3, + 800g): Sprint Boots`
  - `V04 @  6m ( 3798g, sl= 3, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V05 @  8m ( 5487g, sl= 4, +1600g): Restorative Locket`
  - `V06 @  9m ( 6383g, sl= 5, +1600g): Enchanter's Emblem`
  - `V07 @ 10m ( 7399g, sl= 6, + 800g): Spirit Strike`
  - `V08 @ 12m ( 9568g, sl= 6, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V09 @ 15m (12929g, sl= 7, +3200g): Spirit Resilience`
  - `V10 @ 18m (16401g, sl= 8, +3200g): Rapid Recharge`
  - `V11 @ 19m (17488g, sl= 9, +1600g): Melee Charge`
  - `V12 @ 21m (19915g, sl= 9, +2400g): Escalating Resilience (UPG:Extended Magazine)`
  - `V13 @ 24m (23784g, sl=10, +3200g): Greater Expansion`
  - `V14 @ 28m (29011g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V15 @ 30m (31552g, sl=11, +1600g): Debuff Reducer`
  - `V16 @ 34m (36760g, sl=12, +6400g): Witchmail`
  - `V17 @ 38m (41877g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V18 @ 42m (47362g, sl=12, +4800g): Juggernaut (UPG:Enduring Speed)`
- **`early_4.8k` Branch (Skills[B2/Bl1/R0/CG1 @6AP], +15.4% end vs Blind in `spirit_skew`):** Score=0.413 (Spi=0.43/Gun=0.40) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=800/4000/0 | DPS=82 (TeamShred=0) | 5s=468 | FEHP=2123 [S:2154/B:2121/G:2091] | SEHP=2144 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Restorative Locket (T2)
    Stage 2 Visits: Extended Magazine (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Sprint Boots (@4m/2.4k, +800g) -> Enduring Speed (@6m/3.8k, +800g, upg:Sprint Boots) -> Restorative Locket (@8m/5.5k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R2/CG2 @17AP], +0.2% end vs Blind in `spirit_skew`):** Score=1.262 (Spi=1.26/Gun=1.26) | Cost=12,800 | Sl=7 (Act=1) | W/V/S=800/8800/3200 | DPS=179 (TeamShred=5) | 5s=1058 | FEHP=6233 [S:6233/B:6233/G:6233] | SEHP=5884 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Restorative Locket (T2), Spirit Snatch (T3), Spirit Resilience (T3)
    Stage 2 Visits: Enchanter's Emblem (@9m/6.4k, +1600g) -> Spirit Strike (@10m/7.4k, +800g) -> Spirit Snatch (@12m/9.6k, +2400g, upg:Spirit Strike) -> Spirit Resilience (@15m/12.9k, +3200g)
- **`late_25.6k` Branch (Skills[B3/Bl2/R3/CG2 @24AP], +2.2% end vs Blind in `spirit_skew`):** Score=2.000 (Spi=2.00/Gun=2.00) | Cost=23,200 | Sl=10 (Act=1) | W/V/S=4800/8800/9600 | DPS=321 (TeamShred=8) | 5s=1784 | FEHP=8164 [S:8164/B:8164/G:8164] | SEHP=8665 | UltR=15.6m | ShredB=0%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Restorative Locket (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3)
    Stage 2 Visits: Rapid Recharge (@18m/16.4k, +3200g) -> Melee Charge (@19m/17.5k, +1600g) -> Escalating Resilience (@21m/19.9k, +2400g, upg:Extended Magazine) -> Greater Expansion (@24m/23.8k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +0.1% end vs Blind in `spirit_skew`):** Score=3.167 (Spi=3.17/Gun=3.17) | Cost=36,800 | Sl=12 (Act=2) | W/V/S=4800/22400/9600 | DPS=421 (TeamShred=11) | 5s=2358 | FEHP=13234 [S:13234/B:13234/G:13234] | SEHP=13471 | UltR=22.1m | ShredB=0%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Restorative Locket (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Witchmail (T4)
    Stage 2 Visits: Colossus (@28m/29.0k, +5600g, upg:Extra Health) -> Debuff Reducer (@30m/31.6k, +1600g) -> Witchmail (@34m/36.8k, +6400g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], -0.8% end vs Blind in `spirit_skew`):** Score=4.058 (Spi=4.06/Gun=4.06) | Cost=46,400 | Sl=12 (Act=2) | W/V/S=9600/27200/9600 | DPS=507 (TeamShred=19) | 5s=2722 | FEHP=17596 [S:17596/B:17596/G:17596] | SEHP=18503 | UltR=22.1m | ShredB=18%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Restorative Locket (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4), Witchmail (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists (@38m/41.9k, +4800g, upg:Melee Charge) -> Juggernaut (@42m/47.4k, +4800g, upg:Enduring Speed)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=3 gun/melee carries (~63% Bullet / 37% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Blasted T1 (2 AP) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Rising Ram T1 (11 AP) -> Rising Ram T2 (13 AP) -> Chain Gang T2 (15 AP) -> Rising Ram T3 (20 AP) -> Chain Gang T3 (25 AP) -> Blasted T2 (27 AP) -> Blasted T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9386 (vs Blind in gun_skew: +3.8% J_32m / +3.9% J_42m) | trips=18 (4, 4, 4, 6) | farm_loss=1855g | sell_loss=1600g (sells=3, rebuys=0) | 4.8k=(6501.0, 15200.0, 21244.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2431g, sl= 3, + 800g): Close Quarters`
  - `V04 @  6m ( 3855g, sl= 4, + 800g): Melee Lifesteal`
  - `V05 @  8m ( 5596g, sl= 5, +1600g): Battle Vest`
  - `V06 @  9m ( 6501g, sl= 6, +1600g): Enduring Speed`
  - `V07 @ 12m ( 9574g, sl= 7, +3200g): Bullet Resilience`
  - `V08 @ 15m (12917g, sl= 8, +3200g): Spirit Snatch`
  - `V09 @ 17m (15200g, sl= 8, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V10 @ 20m (18725g, sl= 9, +3200g): Hunter's Aura`
  - `V11 @ 22m (21244g, sl= 9, +2400g): Point Blank (UPG:Close Quarters)`
  - `V12 @ 25m (25079g, sl=10, +3200g): Greater Expansion`
  - `V13 @ 28m (28960g, sl=10, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V14 @ 30m (31520g, sl=11, +2800g): Enchanter's Emblem + Melee Charge (SELL:Melee Lifesteal)`
  - `V15 @ 33m (35412g, sl=11, +2800g): Spirit Resilience (SELL:Extra Health)`
  - `V16 @ 34m (36655g, sl=12, +1600g): Bullet Resist Shredder`
  - `V17 @ 38m (41758g, sl=12, +5600g): Colossus (SELL:Battle Vest)`
  - `V18 @ 42m (47252g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B2/Bl1/R0/CG1 @6AP], +28.4% end vs Blind in `gun_skew`):** Score=0.460 (Spi=0.46/Gun=0.46) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=800/3200/800 | DPS=91 (TeamShred=0) | 5s=550 | FEHP=2104 [S:2053/B:2107/G:2159] | SEHP=2134 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Melee Lifesteal (@6m/3.9k, +800g) -> Battle Vest (@8m/5.6k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl1/R2/CG2 @17AP], +0.2% end vs Blind in `gun_skew`):** Score=1.193 (Spi=1.19/Gun=1.19) | Cost=12,800 | Sl=8 (Act=0) | W/V/S=800/8000/4000 | DPS=182 (TeamShred=2) | 5s=1092 | FEHP=5664 [S:5664/B:5664/G:5664] | SEHP=5339 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Enduring Speed (@9m/6.5k, +1600g) -> Bullet Resilience (@12m/9.6k, +3200g) -> Spirit Snatch (@15m/12.9k, +3200g)
- **`late_25.6k` Branch (Skills[B3/Bl1/R3/CG2 @24AP], -5.8% end vs Blind in `gun_skew`):** Score=1.963 (Spi=1.96/Gun=1.96) | Cost=24,000 | Sl=10 (Act=0) | W/V/S=6400/8000/9600 | DPS=340 (TeamShred=14) | 5s=1916 | FEHP=8066 [S:8066/B:8066/G:8066] | SEHP=7867 | UltR=15.6m | ShredB=9%
    Items: Extra Health (T1), Melee Lifesteal (T1), Battle Vest (T2), Enduring Speed (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
    Stage 2 Visits: Rapid Recharge (@17m/15.2k, +2400g, upg:Extra Charge) -> Hunter's Aura (@20m/18.7k, +3200g) -> Point Blank (@22m/21.2k, +2400g, upg:Close Quarters) -> Greater Expansion (@25m/25.1k, +3200g)
- **`end_38.4k` Branch (Skills[B3/Bl2/R3/CG3 @29AP], +2.7% end vs Blind in `gun_skew`):** Score=3.219 (Spi=3.22/Gun=3.22) | Cost=35,200 (+800 loss) | Sl=12 (Act=0) | W/V/S=8000/16000/11200 | DPS=448 (TeamShred=23) | 5s=2427 | FEHP=14168 [S:14168/B:14168/G:14168] | SEHP=14145 | UltR=22.1m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Melee Charge (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4)
    Stage 2 Visits: Juggernaut (@28m/29.0k, +4800g, upg:Enduring Speed) -> Enchanter's Emblem + Melee Charge (@30m/31.5k, +2800g, sell:Melee Lifesteal) -> Spirit Resilience (@33m/35.4k, +2800g, sell:Extra Health) -> Bullet Resist Shredder (@34m/36.7k, +1600g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +4.1% end vs Blind in `gun_skew`):** Score=4.072 (Spi=4.07/Gun=4.07) | Cost=44,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=12800/20800/11200 | DPS=547 (TeamShred=37) | 5s=2834 | FEHP=18063 [S:18063/B:18063/G:18063] | SEHP=17867 | UltR=22.1m | ShredB=28%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)
    Stage 2 Visits: Colossus (@38m/41.8k, +5600g, sell:Battle Vest) -> Crushing Fists (@42m/47.3k, +4800g, upg:Melee Charge)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Melee Charge | -0.9% | binary | -9.1% | +4.2% | +8.0k V | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Enchanter's Emblem | -3.7% | Gun:-1.2% | -0.3% | -5.4% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Melee Charge | -3.2% | Sus:-2.5% | -8.0% | +0.2% | +8.0k V | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -5.3% | binary | -7.5% | -4.5% | OK | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Enchanter's Emblem + Melee Charge | -5.3% | binary | -10.8% | -0.0% | +8.0k V | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Greater Expansion | T3 spi | Bullet Resist Shredder + Melee Charge | -5.4% | binary | -12.0% | -2.7% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Warp Stone | T3 vit | Enchanter's Emblem + Melee Charge | -7.9% | Gun:-5.5% | -11.7% | -1.8% | +8.0k V | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Enchanter's Emblem + Melee Charge | -10.6% | Gun:-6.3% | -17.0% | +6.7% | +8.0k V | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Superior Duration | T3 spi | Bullet Resist Shredder + Melee Charge | -6.5% | binary | -14.1% | +0.6% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Majestic Leap | T3 vit | Enchanter's Emblem + Melee Charge | -6.7% | binary | -11.6% | -4.1% | +8.0k V | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Bullet Resist Shredder + Melee Charge | -7.5% | Sus:-6.8% | -7.1% | -5.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Spirit Snatch | -9.1% | Sus:-8.8% | -3.6% | -12.3% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Bullet Resist Shredder + Melee Charge | -9.0% | binary | -14.9% | -5.3% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Melee Charge | -9.8% | binary | -11.6% | -8.8% | +8.0k V | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Counterspell | T3 vit | Bullet Resist Shredder + Melee Charge | -12.4% | Spi:-10.5% | -22.4% | -3.1% | +8.0k V, -4.8k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Greater Expansion | T3 spi | Bullet Resilience | -0.6% | binary | +6.8% | -13.2% | -11.2k V, +11.2k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Debuff Reducer | -2.9% | Sus:-1.3% | +0.9% | -5.2% | OK | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Witchmail | T4 vit | Hunter's Aura + Bullet Resilience | -8.4% | Spi:-1.3% | -5.1% | -14.0% | -4.8k W | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Toxic Bullets | T3 wea | Hunter's Aura | -2.8% | Sus:-2.1% | +2.9% | -8.0% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Bullet Resilience | -4.2% | Sus:-2.6% | +10.4% | -16.4% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Dispel Magic | T3 vit | Bullet Resilience | -2.7% | binary | +1.2% | -7.8% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Return Fire | T2 vit | Debuff Reducer | -3.5% | Gun:-2.7% | -1.6% | -3.2% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Spellbreaker | T4 vit | Rapid Recharge + Bullet Resilience + upg:Debuff Reducer (+Extra Charge) | -8.9% | Spi:-2.8% | -11.2% | -0.1% | -8.0k S | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Counterspell | T3 vit | Bullet Resilience | -7.0% | Spi:-4.0% | -0.0% | -13.7% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Superior Duration | T3 spi | Bullet Resilience | -4.2% | binary | +3.1% | -11.2% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Majestic Leap | T3 vit | Bullet Resilience | -4.8% | binary | +0.1% | -11.5% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Slowing Hex | T2 spi | Debuff Reducer | -5.7% | binary | -2.2% | -8.1% | -11.2k V | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Knockdown | T3 spi | Bullet Resilience | -5.9% | binary | +2.6% | -16.3% | -11.2k V, +11.2k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Bullet Resilience | -6.6% | binary | +0.1% | -15.1% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Scourge | T4 spi | Hunter's Aura + Bullet Resilience | -12.3% | Spi:-6.9% | -4.2% | -16.9% | -4.8k W, -11.2k V, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Silencer | T4 wea | Hunter's Aura + Bullet Resilience | -12.9% | Spi:-7.0% | -2.5% | -19.6% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Metal Skin | T3 vit | Bullet Resilience | -6.6% | Gun:-7.9% | -3.7% | -1.8% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Warp Stone | T3 vit | Bullet Resilience | -5.0% | Gun:-8.0% | +0.1% | -9.0% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Unstoppable | T4 vit | Rapid Recharge + Bullet Resilience + upg:Debuff Reducer (+Extra Charge) | -8.0% | binary | -7.7% | -12.8% | -8.0k S | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Focus Lens | T4 spi | Hunter's Aura + Bullet Resilience | -13.2% | Spi:-8.4% | -0.2% | -22.9% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Crippling Headshot | T4 wea | Hunter's Aura + Bullet Resilience | -12.0% | Sus:-11.6% | +2.9% | -23.3% | +8.0k W, -11.2k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Hunter's Aura + Bullet Resilience | -12.2% | binary | -13.5% | -13.1% | -4.8k W | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Hunter's Aura + Bullet Resilience | -12.7% | binary | -6.5% | -24.0% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Hunter's Aura + Bullet Resilience | -13.2% | binary | -12.7% | -16.8% | -4.8k W | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Plated Armor | T4 vit | Hunter's Aura + Bullet Resilience | -11.6% | Gun:-14.0% | -15.3% | -7.8% | -4.8k W | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Phantom Strike | T4 vit | Hunter's Aura + Bullet Resilience | -14.3% | binary | -4.6% | -23.0% | -4.8k W | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Hunter's Aura + Bullet Resilience | -18.1% | binary | -15.4% | -18.5% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Hunter's Aura + Bullet Resilience | -19.7% | binary | -12.4% | -25.6% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Hunter's Aura + Bullet Resilience | -21.0% | binary | -18.3% | -24.6% | -4.8k W, -11.2k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Inhibitor | T4 vit | Hunter's Aura + Bullet Resilience | -16.1% | Gun:-21.1% | -12.1% | -21.3% | -4.8k W | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 36,800g spent, 1,600g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Witchmail | T4 vit | Colossus | -0.8% | Spi:+1.1% | +3.3% | -10.0% | OK | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Spellbreaker | T4 vit | Greater Expansion + upg:Debuff Reducer | -3.6% | Spi:-1.5% | -7.0% | +17.2% | +22.4k V, -11.2k S | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Plated Armor | T4 vit | Colossus | -5.5% | Gun:-2.1% | -6.6% | -4.5% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Healbane | T2 vit | Lifestrike | -4.1% | Sus:-2.2% | -1.0% | -4.9% | OK | 1600 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Toxic Bullets | T3 wea | Greater Expansion | -3.9% | Sus:-3.1% | +6.1% | -4.8% | +8.0k W, -11.2k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Greater Expansion | -5.9% | Sus:-4.0% | +3.0% | -3.4% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Spirit Resilience | -8.3% | Gun:-4.2% | +0.4% | -12.4% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Unstoppable | T4 vit | Greater Expansion + upg:Debuff Reducer | -4.3% | binary | -2.7% | +4.1% | +22.4k V, -11.2k S | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Dispel Magic | T3 vit | Greater Expansion | -4.7% | binary | -5.8% | +7.0% | +22.4k V, -11.2k S | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Scourge | T4 spi | Colossus | -5.3% | Spi:-4.8% | +4.0% | -12.8% | -16.0k V, +16.0k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Return Fire | T2 vit | Lifestrike | -5.9% | Gun:-5.2% | -3.8% | -2.2% | OK | 1600 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Indomitable | T4 vit | Colossus | -5.3% | binary | -4.6% | -9.4% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Colossus | -5.3% | binary | +2.0% | -19.7% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Superior Duration | T3 spi | Greater Expansion | -5.6% | binary | -4.2% | +0.2% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Focus Lens | T4 spi | Colossus | -5.8% | Spi:-5.8% | +9.3% | -18.6% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Divine Barrier | T4 vit | Colossus | -6.1% | binary | -3.9% | -13.0% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Metal Skin | T3 vit | Spirit Resilience | -11.6% | Gun:-6.4% | -5.7% | -7.6% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Stamina Mastery | T3 vit | Greater Expansion | -6.6% | binary | -6.4% | -0.9% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Phantom Strike | T4 vit | Colossus | -6.8% | binary | +3.9% | -18.7% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Crippling Headshot | T4 wea | Colossus | -7.4% | Sus:-6.9% | +5.6% | -19.4% | +11.2k W, -16.0k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Majestic Leap | T3 vit | Greater Expansion | -7.0% | binary | -6.5% | +2.2% | +22.4k V, -11.2k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Slowing Hex | T2 spi | Lifestrike | -7.2% | binary | -3.9% | -5.6% | OK | 1600 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Silencer | T4 wea | Colossus | -8.1% | Spi:-7.2% | +0.2% | -15.4% | +11.2k W, -16.0k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Knockdown | T3 spi | Greater Expansion | -7.6% | binary | -4.6% | -3.3% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Greater Expansion | -7.3% | Spi:-7.7% | -7.1% | +0.5% | +22.4k V, -11.2k S | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Inhibitor | T4 vit | Colossus | -8.8% | Gun:-8.9% | -3.4% | -17.4% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Ethereal Shift | T4 spi | Colossus | -10.7% | binary | -6.9% | -14.1% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Colossus | -12.3% | binary | -3.9% | -21.4% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Colossus | -14.0% | binary | -10.2% | -20.4% | -16.0k V, +16.0k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |