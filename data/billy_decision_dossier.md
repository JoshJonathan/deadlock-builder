# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.2 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.2 Physics Architecture (True 6v6 + CC-Lock + Shared-HP-Bar + Zero Vault Leakage)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and a low-weight `51.2k` 12-slot horizon.

## 2. Phantom+ Meta Benchmarks Scored on Identical v7.2 Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.404 (Spi=0.41/Gun=0.40) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=106 (TeamShred=1) | 5s=690 | FEHP=1546 [S:1547/B:1546/G:1544] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.424 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=101 (TeamShred=1) | 5s=669 | FEHP=1779 [S:1734/B:1779/G:1833] | SEHP=1863 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.154 (Spi=1.16/Gun=1.15) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=241 (TeamShred=5) | 5s=1340 | FEHP=4727 [S:4734/B:4730/G:4714] | SEHP=4368 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.177 (Spi=1.17/Gun=1.19) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=276 (TeamShred=6) | 5s=1526 | FEHP=4692 [S:4644/B:4695/G:4743] | SEHP=4246 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.706 (Spi=1.75/Gun=1.68) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=344 (TeamShred=10) | 5s=1849 | FEHP=7343 [S:7606/B:7337/G:7039] | SEHP=6852 | UltR=12.7m | ShredB=19%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.719 (Spi=1.76/Gun=1.70) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=364 (TeamShred=10) | 5s=1745 | FEHP=7408 [S:7602/B:7406/G:7180] | SEHP=6861 | UltR=12.0m | ShredB=18%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.411 (Spi=2.41/Gun=2.41) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=380 (TeamShred=14) | 5s=2001 | FEHP=11636 [S:11619/B:11643/G:11646] | SEHP=10856 | UltR=21.8m | ShredB=20%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.518 (Spi=2.52/Gun=2.53) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=380 (TeamShred=11) | 5s=1798 | FEHP=14138 [S:13850/B:14147/G:14468] | SEHP=12581 | UltR=15.5m | ShredB=13%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **`early_4.8k` Traj #1:** Score=0.456 (Spi=0.46/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=108 (TeamShred=1) | 5s=628 | FEHP=1789 [S:1788/B:1790/G:1792] | SEHP=1819 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.245 (Spi=1.25/Gun=1.25) | Cost=14,400 | Sl=8 (Act=1) | W/V/S=2400/7200/4800 | DPS=219 (TeamShred=7) | 5s=1288 | FEHP=5974 [S:5953/B:5980/G:5988] | SEHP=5161 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Spirit Sap (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3)
- **`late_25.6k` Traj #1:** Score=2.010 (Spi=2.04/Gun=1.99) | Cost=24,800 (+800 loss) | Sl=9 (Act=1) | W/V/S=4800/10400/9600 | DPS=342 (TeamShred=8) | 5s=1796 | FEHP=10692 [S:11256/B:10671/G:10055] | SEHP=10084 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4)
- **`end_38.4k` Traj #1:** Score=2.977 (Spi=2.93/Gun=3.08) | Cost=37,600 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/16800/12800 | DPS=419 (TeamShred=21) | 5s=2141 | FEHP=17206 [S:16850/B:17215/G:17617] | SEHP=16223 | UltR=20.1m | ShredB=15%
    Items: Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1:** Score=3.780 (Spi=3.79/Gun=3.79) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=9600/27200/12800 | DPS=453 (TeamShred=22) | 5s=2297 | FEHP=25942 [S:26659/B:25929/G:25105] | SEHP=23301 | UltR=22.1m | ShredB=9%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Weighted Shots (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)

### Archetype: `chain_gang_initiator`
- **`early_4.8k` Traj #1:** Score=0.514 (Spi=0.52/Gun=0.51) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=114 (TeamShred=1) | 5s=659 | FEHP=1775 [S:1773/B:1775/G:1777] | SEHP=1804 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.419 (Spi=1.42/Gun=1.43) | Cost=14,400 | Sl=9 (Act=0) | W/V/S=2400/11200/800 | DPS=145 (TeamShred=2) | 5s=831 | FEHP=6690 [S:6651/B:6690/G:6736] | SEHP=5045 | UltR=17.5m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Health (T1), Extra Stamina (T1), Extended Magazine (T1), Debuff Reducer (T2), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Spirit Resilience (T3)
- **`late_25.6k` Traj #1:** Score=2.403 (Spi=2.39/Gun=2.43) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=4800/16800/4000 | DPS=251 (TeamShred=10) | 5s=1307 | FEHP=10266 [S:10244/B:10269/G:10286] | SEHP=8144 | UltR=20.4m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Stamina (T1), Debuff Reducer (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4)
- **`end_38.4k` Traj #1:** Score=4.181 (Spi=4.15/Gun=4.28) | Cost=38,400 | Sl=12 (Act=2) | W/V/S=4800/23200/10400 | DPS=427 (TeamShred=16) | 5s=2153 | FEHP=17402 [S:17277/B:17409/G:17540] | SEHP=14737 | UltR=20.4m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Stamina (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Colossus (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1:** Score=5.871 (Spi=5.93/Gun=5.87) | Cost=49,600 (+1,200 loss) | Sl=12 (Act=2) | W/V/S=6400/27200/16000 | DPS=489 (TeamShred=35) | 5s=2465 | FEHP=25380 [S:26232/B:25356/G:24401] | SEHP=21454 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)

### Archetype: `close_range_duelist`
- **`early_4.8k` Traj #1:** Score=0.451 (Spi=0.46/Gun=0.45) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=2400/800/1600 | DPS=117 (TeamShred=0) | 5s=690 | FEHP=1735 [S:1751/B:1735/G:1716] | SEHP=1765 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.129 (Spi=1.14/Gun=1.12) | Cost=14,400 | Sl=10 (Act=1) | W/V/S=4800/4800/4800 | DPS=275 (TeamShred=3) | 5s=1513 | FEHP=4401 [S:4443/B:4403/G:4345] | SEHP=4049 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extra Stamina (T1), Close Quarters (T1), Extended Magazine (T1), Cold Front (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3)
- **`late_25.6k` Traj #1:** Score=1.767 (Spi=1.76/Gun=1.78) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=0) | W/V/S=12800/6400/4800 | DPS=394 (TeamShred=10) | 5s=1977 | FEHP=8124 [S:8020/B:8131/G:8237] | SEHP=8152 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1:** Score=2.484 (Spi=2.44/Gun=2.57) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=12800/12800/11200 | DPS=494 (TeamShred=14) | 5s=2491 | FEHP=13705 [S:13171/B:13709/G:14339] | SEHP=13319 | UltR=15.5m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Debuff Reducer (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1:** Score=3.054 (Spi=3.02/Gun=3.12) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=2) | W/V/S=12800/19200/16000 | DPS=563 (TeamShred=17) | 5s=2838 | FEHP=19965 [S:19671/B:19995/G:20264] | SEHP=19055 | UltR=17.0m | ShredB=18%
    Items: Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Focus Lens (T4), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Spirit Sap | -1.2% | binary | -7.0% | +1.0% | BREAKS 4.8k S | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Spirit Sap | -3.2% | Sus:-1.4% | -5.8% | -2.8% | BREAKS 4.8k S | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Spirit Sap | -3.4% | Gun:-0.3% | -7.9% | -0.1% | BREAKS 4.8k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Spirit Sap | -3.5% | binary | -2.3% | -5.6% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Enchanter's Emblem + Spirit Sap | -4.7% | binary | -8.5% | -3.4% | BREAKS 4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Greater Expansion | T3 spi | Enchanter's Emblem + Spirit Sap | -6.4% | binary | -1.4% | -11.9% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Majestic Leap | T3 vit | Enchanter's Emblem + Spirit Sap | -6.5% | binary | -9.2% | -7.9% | BREAKS 4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Decay | T3 spi | Enchanter's Emblem + Spirit Sap | -7.4% | Sus:-5.8% | +6.6% | -14.9% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Bullet Resilience + Spirit Sap (+Battle Vest) | -7.6% | Gun:-8.6% | -5.8% | -7.7% | BREAKS 4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Enchanter's Emblem + Spirit Sap | -8.9% | binary | -8.9% | -12.3% | BREAKS 4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Bullet Resilience + Spirit Sap (+Battle Vest) | -9.0% | binary | +2.6% | -16.2% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Enchanter's Emblem + Spirit Sap | -9.6% | Sus:-8.8% | +5.6% | -17.5% | +4.8k W, BREAKS 4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Enchanter's Emblem + Spirit Sap | -10.0% | binary | -2.2% | -14.8% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Metal Skin | T3 vit | Bullet Resilience + Spirit Sap (+Battle Vest) | -10.4% | Gun:-8.6% | -12.1% | +1.0% | BREAKS 4.8k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Counterspell | T3 vit | Enchanter's Emblem + Spirit Sap | -10.9% | Spi:-13.4% | -8.4% | -12.1% | BREAKS 4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Debuff Reducer | T2 vit | Spirit Resilience (+Battle Vest) | -0.1% | binary | +3.2% | -2.7% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Greater Expansion | T3 spi | Spirit Resilience | -1.9% | binary | +4.0% | -14.2% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Spirit Resilience (+Battle Vest) | -2.1% | Sus:-1.3% | +5.1% | -7.6% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Spirit Resilience | -3.3% | binary | +1.3% | -6.2% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Return Fire | T2 vit | Spirit Resilience (+Battle Vest) | -4.3% | Gun:+3.6% | +2.3% | -5.3% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Stamina Mastery | T3 vit | Spirit Resilience | -4.6% | binary | +0.7% | -13.5% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Scourge (+Battle Vest) | -4.9% | Sus:-6.3% | -12.0% | -4.3% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Superior Duration | T3 spi | Spirit Resilience | -5.2% | binary | +5.0% | -13.6% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Slowing Hex | T2 spi | Spirit Resilience (+Battle Vest) | -5.2% | binary | +3.5% | -10.1% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Spirit Resilience | -5.5% | binary | +0.5% | -10.3% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Toxic Bullets | T3 wea | Spirit Resilience | -5.5% | Sus:-5.1% | +10.7% | -18.5% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Warp Stone | T3 vit | Spirit Resilience | -6.3% | Gun:-0.3% | +0.4% | -8.0% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Unstoppable | T4 vit | Scourge | -6.7% | binary | -24.5% | +1.3% | BREAKS 4.8k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Counterspell | T3 vit | Spirit Resilience | -6.7% | Spi:-10.5% | +1.3% | -13.8% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Focus Lens | T4 spi | Scourge | -7.0% | Spi:-8.9% | -6.0% | -11.2% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Spellbreaker | T4 vit | Scourge | -7.7% | Spi:-5.1% | -26.3% | +12.1% | BREAKS 4.8k S | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Knockdown | T3 spi | Spirit Resilience | -8.1% | binary | +3.2% | -16.5% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Witchmail | T4 vit | Scourge | -9.1% | Spi:-6.8% | -22.7% | +0.9% | BREAKS 4.8k S | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Transcendent Cooldown | T4 spi | Scourge | -9.8% | binary | -16.4% | -10.3% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Inhibitor | T4 vit | Scourge | -9.9% | Gun:-8.8% | -24.6% | +1.1% | BREAKS 4.8k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Plated Armor | T4 vit | Scourge | -10.6% | Gun:-4.8% | -27.9% | +8.9% | BREAKS 4.8k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Metal Skin | T3 vit | Spirit Resilience | -10.7% | Gun:-2.9% | -4.5% | -1.6% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Crippling Headshot | T4 wea | Scourge | -11.3% | Sus:-10.8% | -12.0% | -12.9% | BREAKS 4.8k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Scourge | -11.6% | binary | -26.4% | -2.1% | BREAKS 4.8k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Indomitable | T4 vit | Scourge | -11.7% | binary | -26.8% | +1.1% | BREAKS 4.8k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Phantom Strike | T4 vit | Scourge | -12.0% | binary | -19.1% | -10.2% | BREAKS 4.8k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge | -15.0% | binary | -19.9% | -13.9% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -15.0% | binary | -19.9% | -13.9% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Silencer | T4 wea | Scourge | -15.3% | Spi:-15.4% | -22.2% | -11.3% | BREAKS 4.8k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Cursed Relic | T4 spi | Scourge | -17.0% | binary | -24.2% | -13.9% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Debuff Reducer | -2.1% | Sus:-1.1% | +2.3% | -5.9% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Toxic Bullets | T3 wea | Hunter's Aura | -2.6% | Sus:-2.1% | +2.0% | -8.0% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Hunter's Aura | -2.7% | Sus:-1.7% | +2.8% | -6.2% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Superior Duration | T3 spi | Hunter's Aura | -2.8% | binary | -4.1% | -2.6% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Spellbreaker | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.1% | Spi:+4.4% | -0.2% | -4.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Dispel Magic | T3 vit | Hunter's Aura | -3.1% | binary | -7.8% | +1.8% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.9% | binary | +1.3% | -11.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Debuff Reducer | -4.2% | Gun:-2.9% | -0.7% | -3.3% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Witchmail | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -4.3% | Spi:+2.5% | +3.8% | -14.3% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Stamina Mastery | T3 vit | Hunter's Aura | -4.3% | binary | -8.1% | -5.2% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Inhibitor | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -5.1% | Gun:-9.7% | +1.9% | -12.8% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Majestic Leap | T3 vit | Hunter's Aura | -5.2% | binary | -8.2% | -2.1% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Hunter's Aura | -5.3% | Gun:-6.3% | -8.3% | +0.9% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Hunter's Aura | -5.5% | Spi:-3.9% | -7.3% | -5.6% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Plated Armor | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -5.5% | Gun:-5.1% | -1.7% | -5.9% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Knockdown | T3 spi | Hunter's Aura | -6.0% | binary | -6.1% | -6.2% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Slowing Hex | T2 spi | Debuff Reducer | -6.2% | binary | -1.2% | -8.4% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Indomitable | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -6.7% | binary | -0.5% | -13.0% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Focus Lens | T4 spi | Greater Expansion + Hunter's Aura | -6.8% | Spi:-5.1% | +8.5% | -8.7% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Transcendent Cooldown | T4 spi | Greater Expansion + Hunter's Aura | -7.2% | binary | -3.9% | -6.1% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Crippling Headshot | T4 wea | Greater Expansion + Hunter's Aura | -7.4% | Sus:-6.2% | +5.4% | -9.9% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Divine Barrier | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -8.2% | binary | -0.3% | -15.9% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Metal Skin | T3 vit | Hunter's Aura | -8.6% | Gun:-7.6% | -11.8% | +7.8% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Phantom Strike | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -9.7% | binary | +6.9% | -22.4% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Greater Expansion + Hunter's Aura | -11.1% | Spi:-8.7% | -6.9% | -8.0% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Ethereal Shift | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -14.1% | binary | +2.6% | -26.0% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -14.1% | binary | +2.6% | -26.0% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -16.1% | binary | -2.8% | -26.0% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Scourge + upg:Debuff Reducer (+Bullet Resist Shredder) | -1.3% | Spi:-0.3% | -21.2% | +7.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Greater Expansion | T3 spi | Stalker + Enchanter's Emblem + upg:Mystic Expansion | -1.8% | binary | -7.4% | -3.5% | BREAKS 4.8k W | 800 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -2.9% | binary | +1.8% | -10.4% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Healbane | T2 vit | Enchanter's Emblem | -3.0% | Sus:-2.4% | +2.9% | -6.0% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Witchmail | T4 vit | Scourge | -4.2% | Spi:-2.3% | -25.0% | -4.5% | BREAKS 4.8k S | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Enchanter's Emblem | -4.8% | Gun:-0.9% | +0.0% | -3.9% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Enchanter's Emblem | -5.6% | binary | +0.7% | -6.8% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Plated Armor | T4 vit | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -5.8% | Gun:-2.8% | -0.9% | -5.7% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Transcendent Cooldown | T4 spi | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -6.3% | binary | +6.0% | -19.0% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Indomitable | T4 vit | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -6.6% | binary | +0.4% | -11.9% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Dispel Magic | T3 vit | Scourge + Extra Stamina (+Bullet Resist Shredder) | -7.0% | binary | -20.3% | -2.4% | OK | 400 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Stamina Mastery | T3 vit | Stalker + Enchanter's Emblem + upg:Extra Stamina | -7.5% | binary | -10.8% | -7.2% | BREAKS 4.8k W | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Divine Barrier | T4 vit | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -8.1% | binary | +0.3% | -15.5% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Toxic Bullets | T3 wea | Escalating Resilience + Enchanter's Emblem | -8.2% | Sus:-7.9% | +4.0% | -12.3% | OK | 1600 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Escalating Resilience + Enchanter's Emblem | -8.4% | binary | -3.5% | -9.3% | BREAKS 4.8k W | 1600 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Decay | T3 spi | Escalating Resilience + Enchanter's Emblem | -8.8% | Sus:-8.2% | +2.8% | -10.6% | BREAKS 4.8k W | 1600 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Juggernaut + Extra Stamina (+Enduring Speed) | -9.0% | Gun:-12.7% | -0.2% | -10.7% | OK | 400 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Inhibitor | T4 vit | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -9.2% | Gun:-12.6% | +2.3% | -15.7% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Majestic Leap | T3 vit | Juggernaut + Extra Stamina (+Battle Vest) | -9.2% | binary | +0.2% | -9.1% | OK | 1200 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Focus Lens | T4 spi | Scourge | -9.4% | Spi:-11.1% | -8.0% | -12.3% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Knockdown | T3 spi | Escalating Resilience + Enchanter's Emblem | -9.8% | binary | -5.9% | -10.7% | BREAKS 4.8k W | 1600 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -10.2% | Sus:-9.8% | +17.8% | -21.5% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Counterspell | T3 vit | Escalating Resilience + Enchanter's Emblem | -10.7% | Spi:-10.5% | -7.8% | -11.4% | BREAKS 4.8k W | 1600 | -4.51% (12.2%) | Skill-check parry cleanse |
| Metal Skin | T3 vit | Escalating Resilience + Enchanter's Emblem | -11.6% | Gun:-7.6% | -10.3% | +0.6% | BREAKS 4.8k W | 1600 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Silencer | T4 wea | Scourge | -12.0% | Spi:-12.4% | -23.9% | -11.1% | BREAKS 4.8k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Juggernaut + Enchanter's Emblem (+Enduring Speed) | -12.9% | binary | +7.2% | -21.8% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Scourge | -14.3% | binary | -21.5% | -14.0% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -14.3% | binary | -21.5% | -14.0% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Scourge | -15.6% | binary | -25.7% | -14.0% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |