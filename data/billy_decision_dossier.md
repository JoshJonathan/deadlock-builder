# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.2 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.2 Physics Architecture (True 6v6 + CC-Lock + Shared-HP-Bar + Zero Vault Leakage)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and a low-weight `51.2k` 12-slot horizon.

## 2. Phantom+ Meta Benchmarks Scored on Identical v7.2 Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.404 (Spi=0.41/Gun=0.40) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=106 (TeamShred=1) | 5s=690 | FEHP=1546 [S:1547/B:1546/G:1544] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.422 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=101 (TeamShred=1) | 5s=669 | FEHP=1765 [S:1721/B:1765/G:1819] | SEHP=1850 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.154 (Spi=1.16/Gun=1.15) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=241 (TeamShred=5) | 5s=1340 | FEHP=4727 [S:4734/B:4730/G:4714] | SEHP=4368 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.177 (Spi=1.17/Gun=1.19) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=276 (TeamShred=6) | 5s=1526 | FEHP=4692 [S:4644/B:4695/G:4743] | SEHP=4246 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.703 (Spi=1.74/Gun=1.68) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=342 (TeamShred=10) | 5s=1843 | FEHP=7347 [S:7610/B:7341/G:7043] | SEHP=6858 | UltR=12.7m | ShredB=19%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.702 (Spi=1.74/Gun=1.68) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=356 (TeamShred=10) | 5s=1712 | FEHP=7408 [S:7602/B:7406/G:7180] | SEHP=6861 | UltR=12.0m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.359 (Spi=2.36/Gun=2.36) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=374 (TeamShred=14) | 5s=1970 | FEHP=11282 [S:11265/B:11288/G:11291] | SEHP=10546 | UltR=21.8m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.479 (Spi=2.48/Gun=2.49) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=371 (TeamShred=11) | 5s=1765 | FEHP=13950 [S:13666/B:13958/G:14275] | SEHP=12428 | UltR=15.5m | ShredB=13%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **`early_4.8k` Traj #1:** Score=0.454 (Spi=0.46/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=108 (TeamShred=1) | 5s=628 | FEHP=1777 [S:1775/B:1777/G:1779] | SEHP=1807 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.255 (Spi=1.25/Gun=1.26) | Cost=14,400 | Sl=8 (Act=1) | W/V/S=2400/7200/4800 | DPS=229 (TeamShred=5) | 5s=1325 | FEHP=5812 [S:5778/B:5816/G:5847] | SEHP=5019 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3)
- **`late_25.6k` Traj #1:** Score=1.964 (Spi=1.96/Gun=1.99) | Cost=24,000 (+400 loss) | Sl=10 (Act=1) | W/V/S=8000/11200/4800 | DPS=313 (TeamShred=15) | 5s=1635 | FEHP=10529 [S:10578/B:10534/G:10463] | SEHP=10104 | UltR=12.0m | ShredB=15%
    Items: Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1:** Score=2.826 (Spi=2.83/Gun=2.83) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=8000/17600/11200 | DPS=430 (TeamShred=23) | 5s=2189 | FEHP=16808 [S:17393/B:16794/G:16132] | SEHP=15543 | UltR=15.5m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1:** Score=3.660 (Spi=3.63/Gun=3.73) | Cost=48,000 (+2,800 loss) | Sl=12 (Act=2) | W/V/S=6400/28800/12800 | DPS=416 (TeamShred=22) | 5s=2132 | FEHP=26772 [S:26902/B:26781/G:26600] | SEHP=23946 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)

### Archetype: `chain_gang_initiator`
- **`early_4.8k` Traj #1:** Score=0.516 (Spi=0.52/Gun=0.51) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=1600/3200/0 | DPS=108 (TeamShred=0) | 5s=579 | FEHP=1789 [S:1786/B:1789/G:1792] | SEHP=1818 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extra Stamina (T1), Enduring Speed (T2), Titanic Magazine (T2)
- **`mid_14.4k` Traj #1:** Score=1.400 (Spi=1.41/Gun=1.40) | Cost=14,400 | Sl=8 (Act=1) | W/V/S=1600/11200/1600 | DPS=152 (TeamShred=0) | 5s=817 | FEHP=6683 [S:6696/B:6683/G:6668] | SEHP=5048 | UltR=14.6m | ShredB=0%
    Items: Extra Health (T1), Extra Stamina (T1), Cold Front (T2), Debuff Reducer (T2), Enduring Speed (T2), Titanic Magazine (T2), Bullet Resilience (T3), Spirit Resilience (T3)
- **`late_25.6k` Traj #1:** Score=2.251 (Spi=2.30/Gun=2.22) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=1) | W/V/S=4800/11200/8000 | DPS=282 (TeamShred=10) | 5s=1492 | FEHP=8952 [S:9247/B:8943/G:8612] | SEHP=7560 | UltR=22.1m | ShredB=6%
    Items: Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`late_25.6k` Traj #2:** Score=2.298 (Spi=2.29/Gun=2.32) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=4800/17600/3200 | DPS=233 (TeamShred=3) | 5s=1154 | FEHP=9769 [S:9682/B:9770/G:9874] | SEHP=7299 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enduring Speed (T2), Kinetic Dash (T2), Stalker (T2), Titanic Magazine (T2), Greater Expansion (T3), Bullet Resilience (T3), Spirit Resilience (T3), Colossus (T4)
- **`end_38.4k` Traj #1:** Score=4.023 (Spi=4.02/Gun=4.07) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=4800/22400/9600 | DPS=342 (TeamShred=16) | 5s=1726 | FEHP=16287 [S:16349/B:16291/G:16205] | SEHP=14625 | UltR=22.1m | ShredB=6%
    Items: Cold Front (T2), Compress Cooldown (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Juggernaut (T4), Spellbreaker (T4)
- **`end_38.4k` Traj #2:** Score=4.025 (Spi=4.03/Gun=4.06) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=4800/24000/8000 | DPS=350 (TeamShred=16) | 5s=1776 | FEHP=14967 [S:14996/B:14971/G:14925] | SEHP=12868 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Unstoppable (T4)
- **`ultra_51.2k` Traj #1:** Score=5.670 (Spi=5.72/Gun=5.67) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=2) | W/V/S=3200/28800/16000 | DPS=427 (TeamShred=14) | 5s=2168 | FEHP=25582 [S:26246/B:25568/G:24809] | SEHP=21595 | UltR=22.1m | ShredB=0%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)

### Archetype: `close_range_duelist`
- **`early_4.8k` Traj #1:** Score=0.450 (Spi=0.45/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/800/1600 | DPS=117 (TeamShred=1) | 5s=690 | FEHP=1755 [S:1735/B:1755/G:1779] | SEHP=1785 | UltR=12.0m | ShredB=14%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.145 (Spi=1.14/Gun=1.15) | Cost=14,400 | Sl=10 (Act=0) | W/V/S=4800/4800/4800 | DPS=283 (TeamShred=4) | 5s=1548 | FEHP=4489 [S:4446/B:4494/G:4533] | SEHP=4173 | UltR=12.0m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3)
- **`late_25.6k` Traj #1:** Score=1.746 (Spi=1.75/Gun=1.74) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=11200/8000/4800 | DPS=359 (TeamShred=9) | 5s=1830 | FEHP=8949 [S:9037/B:8953/G:8835] | SEHP=9050 | UltR=12.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1:** Score=2.435 (Spi=2.41/Gun=2.49) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=11200/14400/11200 | DPS=459 (TeamShred=12) | 5s=2327 | FEHP=14291 [S:14013/B:14301/G:14606] | SEHP=14097 | UltR=15.5m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1:** Score=2.987 (Spi=2.94/Gun=3.08) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/11200 | DPS=475 (TeamShred=15) | 5s=2374 | FEHP=22582 [S:21963/B:22596/G:23298] | SEHP=22891 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Cold Front | -1.9% | binary | -11.0% | +3.8% | BREAKS 4.8k S | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Cold Front | -3.9% | Sus:-2.2% | -9.8% | -0.1% | BREAKS 4.8k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Cold Front | -4.1% | Gun:-1.7% | -11.8% | +2.7% | BREAKS 4.8k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Cold Front | -4.2% | binary | -6.5% | -3.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Enchanter's Emblem + Cold Front | -5.4% | binary | -12.4% | -0.7% | BREAKS 4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Greater Expansion | T3 spi | Enchanter's Emblem + Cold Front | -7.0% | binary | -5.3% | -9.4% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Majestic Leap | T3 vit | Enchanter's Emblem + Cold Front | -7.2% | binary | -13.1% | -5.3% | BREAKS 4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Enchanter's Emblem + Cold Front | -8.0% | Sus:-6.4% | +2.3% | -12.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Bullet Resilience + Cold Front (+Battle Vest) | -8.3% | Gun:-9.9% | -9.9% | -5.2% | BREAKS 4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Cold Front | -9.6% | binary | -12.8% | -9.9% | BREAKS 4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Bullet Resilience + Cold Front (+Battle Vest) | -9.6% | binary | -1.5% | -13.9% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Enchanter's Emblem + Cold Front | -10.2% | Sus:-9.5% | +1.1% | -15.2% | +4.8k W, BREAKS 4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Enchanter's Emblem + Cold Front | -10.5% | binary | -6.1% | -12.4% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Metal Skin | T3 vit | Bullet Resilience + Cold Front (+Battle Vest) | -11.0% | Gun:-10.0% | -15.9% | +3.8% | BREAKS 4.8k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Counterspell | T3 vit | Enchanter's Emblem + Cold Front | -11.6% | Spi:-13.8% | -12.4% | -9.7% | BREAKS 4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Greater Expansion | T3 spi | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -0.7% | binary | -3.3% | -0.8% | OK | 1200 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -1.5% | Sus:-0.5% | +5.5% | -3.3% | OK | 1200 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Healbane | T2 vit | Stalker | -2.4% | Sus:-1.3% | -5.2% | -0.2% | OK | 800 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Superior Duration | T3 spi | Escalating Resilience | -2.9% | binary | -1.8% | -0.9% | OK | 400 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Dispel Magic | T3 vit | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -3.0% | binary | -6.6% | +3.5% | OK | 1200 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Toxic Bullets | T3 wea | Stalker + Escalating Resilience (+Bullet Resist Shredder) | -3.1% | Sus:-2.7% | +2.3% | -4.2% | OK | 1200 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Slowing Hex | T2 spi | Cold Front | -3.4% | binary | -4.6% | -2.6% | OK | 800 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Scourge | T4 spi | Spirit Resilience + Escalating Resilience | -3.6% | Spi:-1.3% | +19.5% | -9.8% | OK | 400 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Stamina Mastery | T3 vit | Enduring Speed + Escalating Resilience (+Bullet Resist Shredder) | -4.1% | binary | -0.9% | -3.8% | OK | 1200 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Return Fire | T2 vit | Debuff Reducer | -4.5% | Gun:-3.3% | -1.0% | -2.8% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Majestic Leap | T3 vit | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -4.6% | binary | -7.3% | -0.6% | OK | 1200 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Knockdown | T3 spi | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -5.1% | binary | -4.1% | -3.4% | OK | 1200 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Warp Stone | T3 vit | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -5.3% | Gun:-4.4% | -7.3% | +2.0% | OK | 1200 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Spellbreaker | T4 vit | Spirit Resilience + Escalating Resilience + upg:Debuff Reducer (+Bullet Resist Shredder) | -6.6% | Spi:-3.5% | -1.0% | -2.5% | OK | 400 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Counterspell | T3 vit | Escalating Resilience + Debuff Reducer (+Bullet Resist Shredder) | -7.0% | Spi:-6.1% | -1.4% | -7.8% | OK | 400 | -4.51% (12.2%) | Skill-check parry cleanse |
| Witchmail | T4 vit | Spirit Resilience + Escalating Resilience | -8.2% | Spi:-4.4% | -1.0% | -10.8% | OK | 400 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Unstoppable | T4 vit | Cold Front + Escalating Resilience + upg:Debuff Reducer | -9.4% | binary | -15.0% | -2.8% | BREAKS 4.8k S | 1200 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Metal Skin | T3 vit | Enduring Speed + Escalating Resilience (+Bullet Resist Shredder) | -9.4% | Gun:-7.2% | -7.7% | +10.8% | OK | 1200 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Crippling Headshot | T4 wea | Escalating Resilience + Hunter's Aura | -10.9% | Sus:-8.1% | +1.2% | -13.7% | OK | 400 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Inhibitor | T4 vit | Spirit Resilience + Escalating Resilience | -11.0% | Gun:-6.2% | -3.5% | -12.8% | OK | 400 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Focus Lens | T4 spi | Spirit Resilience + Escalating Resilience | -11.5% | Spi:-10.8% | +14.3% | -21.8% | OK | 400 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Plated Armor | T4 vit | Escalating Resilience + Hunter's Aura | -11.6% | Gun:-9.7% | -20.4% | +6.0% | BREAKS 4.8k W | 400 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Transcendent Cooldown | T4 spi | Spirit Resilience + Escalating Resilience | -12.3% | binary | +1.9% | -21.0% | OK | 400 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Indomitable | T4 vit | Spirit Resilience + Escalating Resilience | -12.7% | binary | -6.4% | -12.9% | OK | 400 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Spirit Resilience + Escalating Resilience | -14.6% | binary | -6.3% | -16.1% | OK | 400 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Spirit Resilience + Escalating Resilience | -14.9% | Spi:-13.5% | -1.3% | -20.3% | OK | 400 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Spirit Resilience + Escalating Resilience | -15.3% | binary | +2.8% | -22.9% | OK | 400 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Spirit Resilience + Escalating Resilience | -18.6% | binary | -2.1% | -24.2% | OK | 400 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spirit Resilience + Escalating Resilience | -18.6% | binary | -2.1% | -24.2% | OK | 400 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Spirit Resilience + Escalating Resilience | -20.5% | binary | -7.2% | -24.2% | OK | 400 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Bullet Resist Shredder | -1.9% | Sus:-0.9% | -2.0% | -3.1% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Battle Vest + Bullet Resist Shredder | -2.0% | binary | -4.7% | -9.3% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Unstoppable | T4 vit | Spellbreaker | -2.0% | binary | +1.5% | -9.6% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Battle Vest | -3.6% | Gun:-4.3% | -1.0% | -3.9% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Bullet Resist Shredder | -4.4% | binary | -3.9% | -3.7% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Superior Duration | T3 spi | Battle Vest + Bullet Resist Shredder | -4.7% | binary | -3.7% | -6.5% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Battle Vest + Bullet Resist Shredder | -4.8% | Sus:-4.4% | +2.5% | -12.2% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Battle Vest + Bullet Resist Shredder | -5.0% | Sus:-4.1% | +3.2% | -10.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Dispel Magic | T3 vit | Battle Vest + Bullet Resist Shredder | -5.9% | binary | -6.3% | -5.0% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Witchmail | T4 vit | Scourge | -6.2% | Spi:-4.2% | -18.0% | +0.0% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Stamina Mastery | T3 vit | Battle Vest + Bullet Resist Shredder | -6.2% | binary | -6.6% | -10.7% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Warp Stone | T3 vit | Battle Vest + Bullet Resist Shredder | -6.6% | Gun:-7.8% | -6.8% | -3.3% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Focus Lens | T4 spi | Scourge | -6.8% | Spi:-7.7% | -4.6% | -10.5% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Inhibitor | T4 vit | Scourge + Battle Vest (+Swift Striker) | -6.9% | Gun:-7.1% | -12.9% | -5.6% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Majestic Leap | T3 vit | Battle Vest + Bullet Resist Shredder | -7.2% | binary | -6.8% | -7.6% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Plated Armor | T4 vit | Scourge + Battle Vest (+Swift Striker) | -7.8% | Gun:-3.1% | -16.8% | +1.6% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Counterspell | T3 vit | Battle Vest + Bullet Resist Shredder | -7.9% | Spi:-5.2% | -6.0% | -11.1% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Battle Vest + Bullet Resist Shredder | -8.0% | binary | -5.4% | -10.6% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Debuff Reducer | T2 vit | Spellbreaker | -8.1% | binary | +0.0% | -17.5% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Crippling Headshot | T4 wea | Scourge + Battle Vest (+Swift Striker) | -9.0% | Sus:-8.4% | -1.9% | -17.1% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Scourge | -9.0% | binary | -16.2% | -9.5% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Scourge + Battle Vest (+Swift Striker) | -9.1% | binary | -15.6% | -9.3% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Indomitable | T4 vit | Spellbreaker + Battle Vest | -9.3% | binary | -2.0% | -17.4% | OK | 800 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Metal Skin | T3 vit | Battle Vest + Bullet Resist Shredder | -10.1% | Gun:-9.7% | -11.4% | +5.1% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Phantom Strike | T4 vit | Scourge + Battle Vest (+Swift Striker) | -10.1% | binary | -8.8% | -16.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Scourge + Battle Vest (+Swift Striker) | -12.5% | Spi:-11.1% | -11.9% | -15.9% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Scourge | -14.2% | binary | -18.5% | -13.0% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -14.2% | binary | -18.5% | -13.0% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -16.2% | binary | -22.7% | -13.0% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Healbane | T2 vit | Compress Cooldown | -1.6% | Sus:-0.8% | +3.5% | +1.2% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Unstoppable | T4 vit | Spellbreaker | -1.9% | binary | +2.6% | -9.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Battle Vest | -3.4% | Gun:-4.4% | -0.3% | -3.4% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Dispel Magic | T3 vit | Battle Vest + Compress Cooldown | -3.5% | binary | -0.9% | +1.9% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Plated Armor | T4 vit | Juggernaut + Compress Cooldown (+Enduring Speed) | -4.7% | Gun:-4.3% | -1.1% | +1.8% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Slowing Hex | T2 spi | Compress Cooldown | -5.0% | binary | -0.8% | +0.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Stamina Mastery | T3 vit | Battle Vest + Compress Cooldown | -5.5% | binary | -1.7% | -5.8% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Warp Stone | T3 vit | Battle Vest + Compress Cooldown | -5.8% | Gun:-6.3% | -2.0% | +0.6% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Majestic Leap | T3 vit | Battle Vest + Compress Cooldown | -5.9% | binary | -1.9% | -2.0% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Scourge | T4 spi | Juggernaut + Compress Cooldown (+Enduring Speed) | -6.0% | Spi:+1.7% | +27.8% | -9.7% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Witchmail | T4 vit | Juggernaut + Compress Cooldown (+Enduring Speed) | -6.2% | Spi:+3.8% | +4.3% | -10.6% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Superior Duration | T3 spi | Battle Vest + Compress Cooldown | -6.6% | binary | +3.0% | -6.8% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Battle Vest + Compress Cooldown | -6.8% | Sus:-6.4% | +10.5% | -10.1% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Battle Vest + Compress Cooldown | -6.8% | Sus:-6.2% | +10.6% | -8.2% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Indomitable | T4 vit | Juggernaut + Compress Cooldown (+Enduring Speed) | -7.0% | binary | +0.5% | -6.3% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Counterspell | T3 vit | Battle Vest + Compress Cooldown | -7.2% | Spi:-5.3% | -0.8% | -6.1% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Divine Barrier | T4 vit | Juggernaut + Compress Cooldown (+Enduring Speed) | -8.1% | binary | +0.5% | -9.4% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Knockdown | T3 spi | Battle Vest + Compress Cooldown | -8.2% | binary | -0.0% | -8.3% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Metal Skin | T3 vit | Battle Vest + Compress Cooldown | -9.0% | Gun:-7.2% | -5.3% | +8.0% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Inhibitor | T4 vit | Juggernaut + Compress Cooldown (+Enduring Speed) | -10.0% | Gun:-15.2% | +2.9% | -10.5% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Transcendent Cooldown | T4 spi | Juggernaut + Compress Cooldown (+Enduring Speed) | -10.6% | binary | +2.6% | -18.7% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Crippling Headshot | T4 wea | Juggernaut + Compress Cooldown (+Enduring Speed) | -12.0% | Sus:-11.5% | +19.3% | -18.2% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Debuff Reducer | T2 vit | Spellbreaker | -12.2% | binary | +0.0% | -19.7% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Phantom Strike | T4 vit | Juggernaut + Compress Cooldown (+Enduring Speed) | -13.4% | binary | +8.7% | -17.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Focus Lens | T4 spi | Juggernaut + Compress Cooldown (+Enduring Speed) | -13.9% | Spi:-8.4% | +18.0% | -18.6% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Silencer | T4 wea | Juggernaut + Compress Cooldown (+Enduring Speed) | -14.7% | Spi:-8.0% | +4.4% | -17.5% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Juggernaut + Compress Cooldown (+Enduring Speed) | -18.4% | binary | +0.8% | -20.0% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut + Compress Cooldown (+Enduring Speed) | -18.4% | binary | +0.8% | -20.0% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Juggernaut + Compress Cooldown (+Enduring Speed) | -19.7% | binary | -4.6% | -20.0% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |