# Deadlock Patch 5044 Decision Dossier: Billy (Solver v9.0 -- v9.0 CONTINUOUS-TIME 6v6 + FLEX-SLOT + ZERO-LEAK ENGINE)

## 1. v9.0 Two-Stage Continuous-Time Architecture (1..42m Action-Plan Engine + True 6v6 Physics)
- **Stage 1 (Global Multi-Phase Seeding):** 5-checkpoint (`8/8/10/12/12` legal slots) joint ability+item beam search across 1 unimodal core spine (`bashdown_tempo`) and 2 empirically calibrated draft pivots (`spirit_skew`, `gun_skew`), producing diverse basin seeds alongside a `Monster Rounds -> Cultist Sacrifice` econ seed.
- **Stage 2 (Continuous-Time Action-Plan Optimizer, `src/timeline.py`):** Simulates exact minute-by-minute matches (`1..42m`) with empirical SPM (`v9_train_time_curve.json`), real `8 -> 9 -> 10 -> 11 -> 12` flex-slot unlock schedule, non-double-counted shop-trip detour time (`farm_loss` + `presence_loss`), PvE wave-clear & trooper-trading coupling, first-principles `Cultist Sacrifice` economics (rising T3 bounty + clear time saved - unsecured-soul death risk), and zero-rebuy legality.
- **Leak-Free Train-Only Physics:** Calibrated strictly on Train (`v7_train_calibration.json` + `v9_train_time_curve.json`) with exact `heroes.json` `level_info` Boons/AP and match-stakes x `P(reach)` weighting.

## 2. Phantom+ Meta Benchmarks Scored on Identical Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.422 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=112 (TeamShred=1) | 5s=665 | FEHP=1657 [S:1659/B:1657/G:1655] | SEHP=1630 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.447 (Spi=0.44/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=109 (TeamShred=1) | 5s=660 | FEHP=1881 [S:1836/B:1883/G:1930] | SEHP=1838 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 8 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.157 (Spi=1.17/Gun=1.15) | Cost=14,400 (+300 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=262 (TeamShred=5) | 5s=1486 | FEHP=4510 [S:4524/B:4509/G:4494] | SEHP=4099 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.224 (Spi=1.22/Gun=1.23) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=297 (TeamShred=6) | 5s=1706 | FEHP=4719 [S:4682/B:4722/G:4758] | SEHP=4278 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.847 (Spi=1.90/Gun=1.82) | Cost=25,600 (+700 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=408 (TeamShred=12) | 5s=2145 | FEHP=7058 [S:7307/B:7036/G:6799] | SEHP=6556 | UltR=12.7m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.801 (Spi=1.84/Gun=1.78) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=407 (TeamShred=11) | 5s=2050 | FEHP=7230 [S:7419/B:7214/G:7031] | SEHP=6606 | UltR=12.0m | ShredB=17%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.669 (Spi=2.68/Gun=2.67) | Cost=38,400 (+850 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=455 (TeamShred=17) | 5s=2343 | FEHP=11104 [S:11112/B:11104/G:11094] | SEHP=10225 | UltR=23.2m | ShredB=21%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.721 (Spi=2.73/Gun=2.74) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=436 (TeamShred=13) | 5s=2171 | FEHP=13923 [S:13685/B:13940/G:14181] | SEHP=12202 | UltR=17.0m | ShredB=12%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

### Continuous Progression Curves (`0 -> 38.4k`, Component-Stepped Buy Order, Optimal AP)
- **Phantom_Cluster0_Bashdown Continuous Curve (0-38.4k Weighted=0.0853):** early_4.8k=0.1432 (Fl=133g) | mid_14.4k=0.0816 (Fl=829g) | late_25.6k=0.0743 (Fl=1386g) | end_38.4k=0.0686 (Fl=1984g)
- **Phantom_Cluster1_Brawler Continuous Curve (0-38.4k Weighted=0.0865):** early_4.8k=0.1412 (Fl=267g) | mid_14.4k=0.0854 (Fl=667g) | late_25.6k=0.0774 (Fl=686g) | end_38.4k=0.0650 (Fl=2100g)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 36-Level Unlock+AP DAG):** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Blasted T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T3 (11 AP) -> Blasted T2 (13 AP) -> Blasted T3 (18 AP) -> Rising Ram T2 (20 AP) -> Rising Ram T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **Apples-to-Apples Continuous `J` vs Phantom+ Meta (Shared Baseline):** `J_32m=0.9668, J_42m=0.9669 (+9.7% J_32m / +10.1% J_42m vs Phantom_Cluster0_Bashdown; +11.0% J_32m / +11.6% J_42m vs Phantom_Cluster1_Brawler)`
  - `Phantom_Cluster0_Bashdown: J_32m=0.8816, J_42m=0.8780 | trips=17 (4, 5, 4, 4) | farm_loss=1510g | sell_loss=400g (sells=1, rebuys=0)`
  - `Phantom_Cluster1_Brawler: J_32m=0.8714, J_42m=0.8667 | trips=16 (3, 6, 3, 4) | farm_loss=1503g | sell_loss=1600g (sells=2, rebuys=0)`
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9532 (raw=0.9669, pres=-0.0136) | trips=18 (4, 6, 3, 5) | farm_loss=1681g | sell_loss=800g (sells=1, rebuys=0) | cult_div=476g | 4.8k=(6644.0, 14513.0, 16865.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  7m ( 4758g, sl= 4, +1600g): Enchanter's Emblem`
  - `V05 @  8m ( 5687g, sl= 5, +1600g): Battle Vest`
  - `V06 @  9m ( 6644g, sl= 6, + 800g): Sprint Boots`
  - `V07 @ 10m ( 7679g, sl= 6, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V08 @ 11m ( 8769g, sl= 7, +1600g): Stalker`
  - `V09 @ 14m (12191g, sl= 8, +3200g): Spirit Snatch`
  - `V10 @ 16m (14513g, sl= 8, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V11 @ 18m (16865g, sl= 8, +2400g): Cultist Sacrifice (UPG:Monster Rounds)`
  - `V12 @ 21m (20657g, sl= 9, +3200g): Bullet Resilience`
  - `V13 @ 23m (23279g, sl=10, +3200g): Spirit Resilience`
  - `V14 @ 27m (28659g, sl=10, +5600g): Colossus (UPG:Extra Health)`
  - `V15 @ 30m (32672g, sl=11, +3200g): Hunter's Aura`
  - `V16 @ 33m (36649g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V17 @ 36m (40646g, sl=12, +3200g): Weighted Shots`
  - `V18 @ 40m (45812g, sl=12, +5600g): Witchmail (SELL:Battle Vest)`
- **`early_4.8k` Traj #1 (Skills[B2/Bl1/R1/CG1 @6AP]):** Score=0.399 (Spi=0.42/Gun=0.39) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=85 (TeamShred=0) | 5s=571 | FEHP=2017 [S:2071/B:2012/G:1960] | SEHP=1919 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Monster Rounds (T1), Enchanter's Emblem (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Enchanter's Emblem (@7m/4.8k, +1600g)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG1 @17AP]):** Score=1.207 (Spi=1.23/Gun=1.19) | Cost=14,400 | Sl=8 (Act=0) | W/V/S=2400/5600/6400 | DPS=249 (TeamShred=5) | 5s=1502 | FEHP=4902 [S:5026/B:4891/G:4771] | SEHP=4310 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Monster Rounds (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3)
    Stage 2 Visits: Battle Vest (@8m/5.7k, +1600g) -> Sprint Boots (@9m/6.6k, +800g) -> Enduring Speed (@10m/7.7k, +800g, upg:Sprint Boots) -> Stalker (@11m/8.8k, +1600g) -> Spirit Snatch (@14m/12.2k, +3200g) -> Rapid Recharge (@16m/14.5k, +2400g, upg:Extra Charge)
- **`late_25.6k` Traj #1 (Skills[B3/Bl3/R2/CG1 @24AP]):** Score=1.813 (Spi=1.84/Gun=1.80) | Cost=23,200 (+274 CultistDiv) | Sl=10 (Act=1) | W/V/S=4800/12000/6400 | DPS=304 (TeamShred=8) | 5s=1735 | FEHP=8850 [S:8967/B:8842/G:8725] | SEHP=8245 | UltR=12.7m | ShredB=6%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3)
    Stage 2 Visits: Cultist Sacrifice (@18m/16.9k, +2400g, upg:Monster Rounds) -> Bullet Resilience (@21m/20.7k, +3200g) -> Spirit Resilience (@23m/23.3k, +3200g)
- **`late_25.6k` Stage-1 Alt:** Score=1.938 (Spi=2.00/Gun=1.90) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=6400/11200/6400 | DPS=361 (TeamShred=15) | 5s=2022 | FEHP=8704 [S:9090/B:8667/G:8306] | SEHP=8059 | UltR=12.0m | ShredB=15%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.767 (Spi=2.72/Gun=2.87) | Cost=36,800 (+405 CultistDiv) | Sl=11 (Act=2) | W/V/S=8000/22400/6400 | DPS=390 (TeamShred=21) | 5s=2105 | FEHP=15812 [S:14935/B:15849/G:16798] | SEHP=14175 | UltR=12.7m | ShredB=15%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Colossus (T4), Juggernaut (T4)
    Stage 2 Visits: Colossus (@27m/28.7k, +5600g, upg:Extra Health) -> Hunter's Aura (@30m/32.7k, +3200g) -> Juggernaut (@33m/36.6k, +4800g, upg:Enduring Speed)
- **`end_38.4k` Stage-1 Alt:** Score=2.836 (Spi=2.84/Gun=2.85) | Cost=35,200 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=4800/19200/11200 | DPS=424 (TeamShred=20) | 5s=2292 | FEHP=14496 [S:14413/B:14503/G:14584] | SEHP=13233 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Lifestrike (T3), Spirit Resilience (T3), Hunter's Aura (T3), Colossus (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.519 (Spi=3.53/Gun=3.53) | Cost=44,800 (+800 loss, +476 CultistDiv) | Sl=12 (Act=2) | W/V/S=11200/27200/6400 | DPS=475 (TeamShred=25) | 5s=2553 | FEHP=18831 [S:18633/B:18842/G:19050] | SEHP=16637 | UltR=18.1m | ShredB=15%
    Items: Enchanter's Emblem (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Weighted Shots (T3), Colossus (T4), Juggernaut (T4), Witchmail (T4)
    Stage 2 Visits: Weighted Shots (@36m/40.6k, +3200g) -> Witchmail (@40m/45.8k, +5600g, sell:Battle Vest)

## 4. Draft-Aware Conditional Trajectories (0:00 Enemy Draft Adaptation)
- Deadlock reveals all 6 enemy heroes at `0:00` and live builds before `mid_14.4k`. Rather than double-hedging both `Bullet Resilience` and `Spirit Resilience` in a blind trajectory, branch directly into the lobby-optimal path below when enemy damage is skewed:

### Draft Branch: `bashdown_tempo` @ `spirit_skew`
- **Trigger:** Enemy draft >=4 heavy spirit threats (~29% Bullet / 71% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Blasted T1 (2 AP) -> Unlock Rising Ram (1,400g) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Rising Ram T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T3 (11 AP) -> Blasted T2 (13 AP) -> Blasted T3 (18 AP) -> Rising Ram T2 (20 AP) -> Rising Ram T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9551 (vs Blind in spirit_skew: +2.3% J_32m / +2.4% J_42m) | trips=20 (4, 6, 5, 5) | farm_loss=1926g | sell_loss=1200g (sells=2, rebuys=0) | 4.8k=(6526.0, 13012.0, 20012.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Close Quarters`
  - `V04 @  7m ( 4660g, sl= 4, +1600g): Restorative Locket`
  - `V05 @  8m ( 5581g, sl= 5, +1600g): Enchanter's Emblem`
  - `V06 @  9m ( 6526g, sl= 6, + 800g): Sprint Boots`
  - `V07 @ 10m ( 7547g, sl= 6, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V08 @ 11m ( 8615g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 13m (10754g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 15m (13012g, sl= 7, +2400g): Rapid Recharge (UPG:Extra Charge)`
  - `V11 @ 18m (16497g, sl= 8, +3200g): Spirit Resilience`
  - `V12 @ 19m (17590g, sl= 9, +1600g): Melee Charge`
  - `V13 @ 21m (20012g, sl= 9, +2400g): Point Blank (UPG:Close Quarters)`
  - `V14 @ 23m (22572g, sl=10, +1600g): Debuff Reducer`
  - `V15 @ 25m (25112g, sl=10, +2800g): Bullet Resilience (SELL:Extra Health)`
  - `V16 @ 28m (29047g, sl=10, +4800g): Spellbreaker (UPG:Debuff Reducer)`
  - `V17 @ 31m (32943g, sl=11, +3200g): Hunter's Aura`
  - `V18 @ 35m (38287g, sl=11, +5600g): Witchmail (SELL:Restorative Locket)`
  - `V19 @ 36m (39464g, sl=12, +1600g): Bullet Resist Shredder`
  - `V20 @ 40m (44569g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
- **`early_4.8k` Branch (Skills[B2/Bl1/R1/CG1 @6AP], +11.4% end vs Blind in `spirit_skew`):** Score=0.444 (Spi=0.46/Gun=0.44) | Cost=4,000 | Sl=4 (Act=1) | W/V/S=800/2400/800 | DPS=92 (TeamShred=0) | 5s=601 | FEHP=2067 [S:2102/B:2065/G:2031] | SEHP=2020 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Close Quarters (T1), Restorative Locket (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Close Quarters (@4m/2.4k, +800g) -> Restorative Locket (@7m/4.7k, +1600g)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R1/CG1 @17AP], -2.2% end vs Blind in `spirit_skew`):** Score=1.213 (Spi=1.21/Gun=1.21) | Cost=12,800 | Sl=7 (Act=1) | W/V/S=800/5600/6400 | DPS=232 (TeamShred=5) | 5s=1402 | FEHP=5160 [S:5160/B:5160/G:5160] | SEHP=4590 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Close Quarters (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Restorative Locket (T2), Rapid Recharge (T3), Spirit Snatch (T3)
    Stage 2 Visits: Enchanter's Emblem (@8m/5.6k, +1600g) -> Sprint Boots (@9m/6.5k, +800g) -> Enduring Speed (@10m/7.5k, +800g, upg:Sprint Boots) -> Spirit Strike (@11m/8.6k, +800g) -> Spirit Snatch (@13m/10.8k, +2400g, upg:Spirit Strike) -> Rapid Recharge (@15m/13.0k, +2400g, upg:Extra Charge)
- **`late_25.6k` Branch (Skills[B3/Bl3/R2/CG1 @24AP], +7.9% end vs Blind in `spirit_skew`):** Score=1.992 (Spi=1.99/Gun=1.99) | Cost=24,000 (+400 loss) | Sl=10 (Act=1) | W/V/S=4800/12800/6400 | DPS=327 (TeamShred=8) | 5s=1849 | FEHP=9532 [S:9532/B:9532/G:9532] | SEHP=8961 | UltR=12.0m | ShredB=0%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Restorative Locket (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Point Blank (T3)
    Stage 2 Visits: Spirit Resilience (@18m/16.5k, +3200g) -> Melee Charge (@19m/17.6k, +1600g) -> Point Blank (@21m/20.0k, +2400g, upg:Close Quarters) -> Debuff Reducer (@23m/22.6k, +1600g) -> Bullet Resilience (@25m/25.1k, +2800g, sell:Extra Health)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +10.2% end vs Blind in `spirit_skew`):** Score=2.986 (Spi=2.99/Gun=2.99) | Cost=36,800 (+1,200 loss) | Sl=11 (Act=0) | W/V/S=8000/22400/6400 | DPS=426 (TeamShred=17) | 5s=2320 | FEHP=16362 [S:16362/B:16362/G:16362] | SEHP=14630 | UltR=12.0m | ShredB=9%
    Items: Enchanter's Emblem (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Spellbreaker (T4), Witchmail (T4)
    Stage 2 Visits: Spellbreaker (@28m/29.0k, +4800g, upg:Debuff Reducer) -> Hunter's Aura (@31m/32.9k, +3200g) -> Witchmail (@35m/38.3k, +5600g, sell:Restorative Locket)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +2.2% end vs Blind in `spirit_skew`):** Score=3.612 (Spi=3.61/Gun=3.61) | Cost=43,200 (+1,200 loss) | Sl=12 (Act=0) | W/V/S=12800/22400/8000 | DPS=537 (TeamShred=27) | 5s=2823 | FEHP=18001 [S:18001/B:18001/G:18001] | SEHP=16005 | UltR=17.0m | ShredB=30%
    Items: Bullet Resist Shredder (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Spellbreaker (T4), Witchmail (T4), Crushing Fists (T4)
    Stage 2 Visits: Bullet Resist Shredder (@36m/39.5k, +1600g) -> Crushing Fists (@40m/44.6k, +4800g, upg:Melee Charge)

### Draft Branch: `bashdown_tempo` @ `gun_skew`
- **Trigger:** Enemy draft >=3 gun/melee carries (~63% Bullet / 37% Spirit)
- **Optimal Ability Order:** Unlock Bashdown (0g) -> Bashdown T1 (1 AP) -> Unlock Blasted (500g) -> Unlock Rising Ram (1,400g) -> Rising Ram T1 (2 AP) -> Bashdown T2 (4 AP) -> Unlock Chain Gang (3,200g) -> Blasted T1 (5 AP) -> Chain Gang T1 (6 AP) -> Bashdown T3 (11 AP) -> Blasted T2 (13 AP) -> Blasted T3 (18 AP) -> Rising Ram T2 (20 AP) -> Rising Ram T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **v9.0 Continuous Timeline (`1..42m`):** `J=0.9555 (vs Blind in gun_skew: +3.1% J_32m / +3.0% J_42m) | trips=20 (5, 5, 5, 5) | farm_loss=1984g | sell_loss=1600g (sells=3, rebuys=0) | 4.8k=(8755.0, 14436.0, 19084.0)`
  - `V01 @  2m ( 1186g, sl= 1, + 800g): Extra Charge`
  - `V02 @  3m ( 1800g, sl= 2, + 800g): Extra Health`
  - `V03 @  4m ( 2438g, sl= 3, + 800g): Monster Rounds`
  - `V04 @  6m ( 3908g, sl= 4, + 800g): Sprint Boots`
  - `V05 @  7m ( 4764g, sl= 4, + 800g): Enduring Speed (UPG:Sprint Boots)`
  - `V06 @  8m ( 5725g, sl= 5, +1600g): Battle Vest`
  - `V07 @ 11m ( 8755g, sl= 6, +3200g): Bullet Resilience`
  - `V08 @ 12m ( 9858g, sl= 7, + 800g): Spirit Strike`
  - `V09 @ 14m (12124g, sl= 7, +2400g): Spirit Snatch (UPG:Spirit Strike)`
  - `V10 @ 16m (14436g, sl= 6, +2000g): Rapid Recharge (UPG:Extra Charge, SELL:Monster Rounds)`
  - `V11 @ 17m (15527g, sl= 7, +1600g): Melee Charge`
  - `V12 @ 20m (19084g, sl= 8, +3200g): Hunter's Aura`
  - `V13 @ 22m (21580g, sl= 9, +1600g): Debuff Reducer`
  - `V14 @ 23m (22786g, sl=10, +1600g): Bullet Resist Shredder`
  - `V15 @ 25m (25333g, sl=10, +2800g): Spirit Resilience (SELL:Extra Health)`
  - `V16 @ 28m (29259g, sl=11, +3200g): Superior Cooldown`
  - `V17 @ 31m (33185g, sl=11, +4800g): Juggernaut (UPG:Enduring Speed)`
  - `V18 @ 34m (37193g, sl=12, +3200g): Point Blank`
  - `V19 @ 37m (41046g, sl=12, +4800g): Crushing Fists (UPG:Melee Charge)`
  - `V20 @ 41m (46337g, sl=12, +5600g): Colossus (SELL:Battle Vest)`
- **`early_4.8k` Branch (Skills[B2/Bl1/R1/CG1 @6AP], +3.3% end vs Blind in `gun_skew`):** Score=0.412 (Spi=0.42/Gun=0.41) | Cost=4,000 | Sl=4 (Act=0) | W/V/S=800/2400/800 | DPS=88 (TeamShred=0) | 5s=573 | FEHP=1857 [S:1855/B:1857/G:1859] | SEHP=1769 | UltR=12.0m | ShredB=0%
    Items: Extra Charge (T1), Extra Health (T1), Monster Rounds (T1), Enduring Speed (T2)
    Stage 2 Visits: Extra Charge (@2m/1.2k, +800g) -> Extra Health (@3m/1.8k, +800g) -> Monster Rounds (@4m/2.4k, +800g) -> Sprint Boots (@6m/3.9k, +800g) -> Enduring Speed (@7m/4.8k, +800g, upg:Sprint Boots)
- **`mid_14.4k` Branch (Skills[B3/Bl2/R1/CG1 @17AP], +5.0% end vs Blind in `gun_skew`):** Score=1.247 (Spi=1.25/Gun=1.25) | Cost=13,600 (+400 loss) | Sl=6 (Act=0) | W/V/S=0/7200/6400 | DPS=208 (TeamShred=2) | 5s=1296 | FEHP=5790 [S:5790/B:5790/G:5790] | SEHP=5106 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Battle Vest (T2), Enduring Speed (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3)
    Stage 2 Visits: Battle Vest (@8m/5.7k, +1600g) -> Bullet Resilience (@11m/8.8k, +3200g) -> Spirit Strike (@12m/9.9k, +800g) -> Spirit Snatch (@14m/12.1k, +2400g, upg:Spirit Strike) -> Rapid Recharge (@16m/14.4k, +2000g, upg:Extra Charge, sell:Monster Rounds)
- **`late_25.6k` Branch (Skills[B3/Bl3/R2/CG1 @24AP], +12.0% end vs Blind in `gun_skew`):** Score=2.012 (Spi=2.01/Gun=2.01) | Cost=24,000 (+800 loss) | Sl=10 (Act=0) | W/V/S=4800/11200/8000 | DPS=334 (TeamShred=16) | 5s=1915 | FEHP=9698 [S:9698/B:9698/G:9698] | SEHP=9110 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enduring Speed (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3)
    Stage 2 Visits: Melee Charge (@17m/15.5k, +1600g) -> Hunter's Aura (@20m/19.1k, +3200g) -> Debuff Reducer (@22m/21.6k, +1600g) -> Bullet Resist Shredder (@23m/22.8k, +1600g) -> Spirit Resilience (@25m/25.3k, +2800g, sell:Extra Health)
- **`end_38.4k` Branch (Skills[B3/Bl3/R3/CG2 @29AP], +1.2% end vs Blind in `gun_skew`):** Score=2.934 (Spi=2.93/Gun=2.93) | Cost=35,200 (+800 loss) | Sl=12 (Act=0) | W/V/S=8000/16000/11200 | DPS=449 (TeamShred=23) | 5s=2430 | FEHP=14533 [S:14533/B:14533/G:14533] | SEHP=13520 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Melee Charge (T2), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Juggernaut (T4)
    Stage 2 Visits: Superior Cooldown (@28m/29.3k, +3200g) -> Juggernaut (@31m/33.2k, +4800g, upg:Enduring Speed) -> Point Blank (@34m/37.2k, +3200g)
- **`ultra_51.2k` Branch (Skills[B3/Bl3/R3/CG3 @32AP], +5.8% end vs Blind in `gun_skew`):** Score=3.738 (Spi=3.74/Gun=3.74) | Cost=44,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=12800/20800/11200 | DPS=559 (TeamShred=38) | 5s=2879 | FEHP=18079 [S:18079/B:18079/G:18079] | SEHP=15879 | UltR=17.0m | ShredB=30%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Rapid Recharge (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)
    Stage 2 Visits: Crushing Fists (@37m/41.0k, +4800g, upg:Melee Charge) -> Colossus (@41m/46.3k, +5600g, sell:Battle Vest)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Stalker | +0.3% | binary | -9.4% | +6.0% | OK | 0 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Stalker | -1.3% | Gun:-0.6% | -10.4% | +5.4% | OK | 0 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Stalker | -1.8% | Sus:-1.1% | -8.4% | +2.1% | OK | 0 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Metal Skin | T3 vit | Enduring Speed + Stalker | -5.7% | Gun:-3.1% | -17.3% | +17.6% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Slowing Hex | T2 spi | Stalker | -3.7% | binary | -8.5% | -1.3% | +8.0k S | 0 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Enduring Speed + Stalker | -4.8% | binary | -12.9% | +9.1% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Enduring Speed + Stalker | -5.0% | binary | -12.9% | +5.2% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Enduring Speed + Stalker | -6.5% | Gun:-5.6% | -13.2% | +7.9% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Stalker + Rapid Recharge (+Extra Charge) | -8.2% | Sus:-7.5% | -10.8% | -0.6% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Counterspell | T3 vit | Battle Vest + Stalker | -10.0% | Spi:-7.6% | -12.5% | -5.1% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Greater Expansion | T3 spi | Stalker + Rapid Recharge (+Extra Charge) | -7.7% | binary | -17.7% | +2.0% | OK | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Enduring Speed + Stalker | -7.8% | binary | -12.6% | -0.2% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Stalker + Rapid Recharge (+Extra Charge) | -9.3% | binary | -17.3% | +0.7% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Stalker + Rapid Recharge (+Extra Charge) | -9.6% | binary | -18.3% | -0.6% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Toxic Bullets | T3 wea | Spirit Snatch | -12.0% | Sus:-11.7% | -10.1% | -13.0% | +4.8k W, -4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls; 23,200g spent, 2,674g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Warp Stone | T3 vit | Spirit Resilience | -7.2% | Gun:-2.8% | +0.7% | -13.2% | OK | 0 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Debuff Reducer | T2 vit | Cultist Sacrifice | -2.9% | binary | -12.1% | +4.6% | -4.8k W | 400 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Dispel Magic | T3 vit | Spirit Resilience | -3.0% | binary | +2.0% | -8.8% | OK | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Healbane | T2 vit | Cultist Sacrifice | -5.1% | Sus:-3.1% | -10.5% | -1.1% | -4.8k W | 400 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Decay | T3 spi | Spirit Resilience | -5.2% | Sus:-3.4% | +11.8% | -18.1% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Spellbreaker | T4 vit | Bullet Resilience + Spirit Resilience | -7.3% | Spi:-3.4% | +2.4% | -14.0% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Cultist Sacrifice + Bullet Resilience | -10.3% | Spi:-4.1% | -5.1% | -12.7% | -4.8k W | 400 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Greater Expansion | T3 spi | Spirit Resilience | -4.3% | binary | +3.1% | -15.1% | -11.2k V, +8.0k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Return Fire | T2 vit | Cultist Sacrifice | -5.7% | Gun:-4.9% | -13.4% | +1.5% | -4.8k W | 400 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Spirit Resilience | -6.0% | Sus:-5.2% | +13.0% | -20.1% | +8.0k W, -11.2k V | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Majestic Leap | T3 vit | Spirit Resilience | -5.8% | binary | +0.8% | -13.5% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Counterspell | T3 vit | Bullet Resilience | -10.1% | Spi:-5.9% | +0.0% | -17.2% | OK | 0 | -4.84% (12.1%) | Skill-check parry cleanse |
| Slowing Hex | T2 spi | Cultist Sacrifice | -6.0% | binary | -11.9% | -1.7% | -4.8k W, +8.0k S | 400 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Metal Skin | T3 vit | Spirit Resilience | -11.8% | Gun:-6.3% | -5.8% | -8.7% | OK | 0 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Scourge | T4 spi | Cultist Sacrifice + Bullet Resilience | -11.3% | Spi:-6.7% | +0.3% | -14.5% | -4.8k W, -11.2k V, +11.2k S | 400 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Plated Armor | T4 vit | Cultist Sacrifice + Spirit Resilience | -13.3% | Gun:-6.8% | -14.1% | -6.5% | -4.8k W | 400 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Crippling Headshot | T4 wea | Cultist Sacrifice + Spirit Resilience | -8.2% | Sus:-7.3% | +12.0% | -19.5% | +8.0k W, -11.2k V | 400 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Unstoppable | T4 vit | Battle Vest + Spirit Resilience | -7.3% | binary | +2.9% | -14.3% | OK | 800 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Knockdown | T3 spi | Spirit Resilience | -7.7% | binary | +2.2% | -18.3% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Stamina Mastery | T3 vit | Spirit Resilience | -7.7% | binary | +0.9% | -17.2% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Inhibitor | T4 vit | Cultist Sacrifice + Spirit Resilience | -11.1% | Gun:-7.9% | -9.7% | -9.5% | -4.8k W | 400 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Superior Duration | T3 spi | Spirit Resilience | -8.0% | binary | +3.5% | -17.8% | -11.2k V, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Focus Lens | T4 spi | Cultist Sacrifice + Bullet Resilience | -12.3% | Spi:-8.1% | +3.8% | -20.5% | -4.8k W, -11.2k V, +11.2k S | 400 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Silencer | T4 wea | Cultist Sacrifice + Bullet Resilience | -13.7% | Spi:-8.7% | -0.6% | -18.0% | +8.0k W, -11.2k V | 400 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Indomitable | T4 vit | Battle Vest + Spirit Resilience | -10.8% | binary | -0.2% | -12.7% | OK | 800 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Cultist Sacrifice + Spirit Resilience | -11.2% | binary | -4.6% | -19.4% | -4.8k W, -11.2k V, +11.2k S | 400 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Battle Vest + Spirit Resilience | -11.4% | binary | +0.2% | -15.5% | OK | 800 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Battle Vest + Spirit Resilience | -11.6% | binary | +10.1% | -22.1% | OK | 800 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Cultist Sacrifice + Spirit Resilience | -15.2% | binary | -12.0% | -12.8% | -4.8k W, -11.2k V, +11.2k S | 400 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Cultist Sacrifice + Spirit Resilience | -17.3% | binary | -8.7% | -21.2% | -4.8k W, -11.2k V, +11.2k S | 400 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Cultist Sacrifice + Spirit Resilience | -20.3% | binary | -15.4% | -21.2% | -4.8k W, -11.2k V, +11.2k S | 400 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls; 36,800g spent, 2,005g banked for next T4)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | BP Tier Δ | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Spellbreaker | T4 vit | Juggernaut (+Enduring Speed) | +2.5% | Spi:+7.3% | +1.7% | +10.0% | OK | 0 | +1.13% (11.5%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Witchmail | T4 vit | Juggernaut (+Enduring Speed) | +2.2% | Spi:+6.5% | +8.1% | -2.8% | OK | 0 | -0.38% (5.1%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Unstoppable | T4 vit | Juggernaut (+Enduring Speed) | +0.4% | binary | +4.0% | -1.7% | OK | 0 | -1.70% (8.1%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Scourge | T4 spi | Juggernaut (+Enduring Speed) | -2.8% | Spi:-0.2% | +12.7% | -7.2% | -22.4k V, +11.2k S | 0 | +0.12% (9.9%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Greater Expansion | T3 spi | Hunter's Aura | -0.4% | binary | -8.0% | -2.0% | -8.0k W, +8.0k S | 0 | +2.14% (29.2%) | Global +30% range/radius across all abilities + 10% TechResist |
| Debuff Reducer | T2 vit | Cultist Sacrifice | -0.5% | binary | -6.5% | +5.5% | -8.0k W | 1600 | -0.98% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Cultist Sacrifice | -2.8% | Sus:-0.6% | -4.7% | -0.9% | -8.0k W | 1600 | +0.15% (29.4%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Focus Lens | T4 spi | Juggernaut (+Enduring Speed) | -3.2% | Spi:-1.0% | +19.2% | -14.1% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Decay | T3 spi | Hunter's Aura | -3.5% | Sus:-1.2% | +0.2% | -5.0% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Transcendent Cooldown | T4 spi | Juggernaut (+Enduring Speed) | -1.5% | binary | +8.6% | -11.5% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Toxic Bullets | T3 wea | Hunter's Aura | -2.7% | Sus:-1.6% | +0.8% | -6.7% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Indomitable | T4 vit | Juggernaut (+Enduring Speed) | -2.9% | binary | +1.4% | -3.8% | OK | 0 | +0.82% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Crippling Headshot | T4 wea | Juggernaut (+Enduring Speed) | -4.0% | Sus:-2.9% | +14.6% | -14.9% | +11.2k W, -22.4k V | 0 | -0.86% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Dispel Magic | T3 vit | Hunter's Aura | -3.3% | binary | -9.4% | +3.5% | -8.0k W | 0 | +1.24% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Plated Armor | T4 vit | Juggernaut (+Enduring Speed) | -3.4% | Gun:-3.3% | -0.4% | +0.7% | OK | 0 | -0.09% (16.7%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Inhibitor | T4 vit | Colossus (+Extra Health) | -3.7% | Gun:-3.3% | -1.2% | -5.0% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Superior Duration | T3 spi | Hunter's Aura | -4.0% | binary | -7.1% | -2.1% | -8.0k W, +8.0k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Silencer | T4 wea | Juggernaut (+Enduring Speed) | -6.7% | Spi:-4.0% | +2.5% | -10.5% | +11.2k W, -22.4k V | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Return Fire | T2 vit | Cultist Sacrifice | -5.3% | Gun:-4.5% | -7.7% | +0.8% | -8.0k W | 1600 | -5.20% (2.6%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Counterspell | T3 vit | Juggernaut (+Debuff Reducer) | -6.8% | Spi:-4.7% | -1.0% | -10.3% | -22.4k V | 800 | -4.84% (12.1%) | Skill-check parry cleanse |
| Divine Barrier | T4 vit | Juggernaut (+Enduring Speed) | -4.7% | binary | +1.5% | -7.0% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Stamina Mastery | T3 vit | Juggernaut (+Debuff Reducer) | -5.3% | binary | +1.1% | -11.6% | -22.4k V | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Phantom Strike | T4 vit | Juggernaut (+Enduring Speed) | -5.3% | binary | +9.2% | -13.3% | OK | 0 | -0.31% (6.0%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Slowing Hex | T2 spi | Cultist Sacrifice | -5.4% | binary | -6.8% | -1.4% | -8.0k W, +8.0k S | 1600 | -0.17% (38.8%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Warp Stone | T3 vit | Colossus (+Debuff Reducer) | -6.9% | Gun:-5.7% | -3.4% | -11.6% | -22.4k V | 400 | -2.79% (9.3%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Majestic Leap | T3 vit | Juggernaut (+Debuff Reducer) | -5.7% | binary | +0.8% | -8.7% | -22.4k V | 800 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Colossus (+Debuff Reducer) | -5.9% | binary | -1.9% | -14.6% | -22.4k V, +8.0k S | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Ethereal Shift | T4 spi | Juggernaut (+Enduring Speed) | -8.5% | binary | +0.5% | -8.5% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Metal Skin | T3 vit | Colossus (+Melee Charge) | -11.6% | Gun:-9.0% | -3.4% | -13.0% | -22.4k V | 400 | -3.61% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Refresher | T4 spi | Juggernaut (+Enduring Speed) | -9.9% | binary | +4.0% | -16.3% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut (+Enduring Speed) | -12.9% | binary | -2.8% | -16.3% | -22.4k V, +11.2k S | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |