# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.2 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.2 Physics Architecture (True 6v6 + CC-Lock + Shared-HP-Bar + Zero Vault Leakage)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and a low-weight `51.2k` 12-slot horizon.

## 2. Phantom+ Meta Benchmarks Scored on Identical v7.2 Physics

### Checkpoint: `early_4.8k` (Base Budget: 4,800 souls, max 9 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=0.405 (Spi=0.41/Gun=0.40) | Cost=4,800 | Sl=5 (Act=0) | W/V/S=3200/800/800 | DPS=105 (TeamShred=1) | 5s=685 | FEHP=1546 [S:1547/B:1546/G:1544] | SEHP=1627 | UltR=12.0m | ShredB=6%
    Items: Extra Charge (T1), Melee Lifesteal (T1), Close Quarters (T1), Monster Rounds (T1), Stalker (T2)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=0.424 (Spi=0.42/Gun=0.42) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=100 (TeamShred=1) | 5s=664 | FEHP=1779 [S:1734/B:1779/G:1833] | SEHP=1863 | UltR=12.0m | ShredB=6%
    Items: Melee Lifesteal (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2)

### Checkpoint: `mid_14.4k` (Base Budget: 14,400 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.149 (Spi=1.15/Gun=1.15) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=235 (TeamShred=5) | 5s=1305 | FEHP=4726 [S:4732/B:4729/G:4712] | SEHP=4365 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.173 (Spi=1.17/Gun=1.18) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=269 (TeamShred=7) | 5s=1489 | FEHP=4690 [S:4642/B:4694/G:4741] | SEHP=4243 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.703 (Spi=1.75/Gun=1.67) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=349 (TeamShred=16) | 5s=1936 | FEHP=6788 [S:7031/B:6783/G:6507] | SEHP=6392 | UltR=16.5m | ShredB=28%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.719 (Spi=1.76/Gun=1.69) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=370 (TeamShred=15) | 5s=1828 | FEHP=6831 [S:7010/B:6829/G:6620] | SEHP=6381 | UltR=14.9m | ShredB=25%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.371 (Spi=2.37/Gun=2.37) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=384 (TeamShred=24) | 5s=2091 | FEHP=10591 [S:10575/B:10597/G:10600] | SEHP=9980 | UltR=23.2m | ShredB=29%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.491 (Spi=2.48/Gun=2.51) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=387 (TeamShred=19) | 5s=1903 | FEHP=12826 [S:12565/B:12834/G:13126] | SEHP=11518 | UltR=17.0m | ShredB=21%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **`early_4.8k` Traj #1:** Score=0.454 (Spi=0.47/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=105 (TeamShred=1) | 5s=623 | FEHP=1933 [S:1987/B:1931/G:1870] | SEHP=1963 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enchanter's Emblem (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.250 (Spi=1.25/Gun=1.26) | Cost=14,400 | Sl=8 (Act=1) | W/V/S=2400/7200/4800 | DPS=223 (TeamShred=5) | 5s=1292 | FEHP=5812 [S:5778/B:5816/G:5847] | SEHP=5019 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3)
- **`late_25.6k` Traj #1:** Score=1.874 (Spi=1.87/Gun=1.89) | Cost=24,000 (+400 loss) | Sl=10 (Act=1) | W/V/S=8000/11200/4800 | DPS=298 (TeamShred=18) | 5s=1576 | FEHP=9831 [S:9877/B:9835/G:9769] | SEHP=9486 | UltR=14.9m | ShredB=15%
    Items: Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1:** Score=2.743 (Spi=2.73/Gun=2.78) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=16000/11200/9600 | DPS=501 (TeamShred=34) | 5s=2524 | FEHP=12320 [S:12335/B:12326/G:12293] | SEHP=11586 | UltR=17.0m | ShredB=33%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Crushing Fists (T4)
- **`end_38.4k` Traj #2:** Score=2.740 (Spi=2.71/Gun=2.82) | Cost=36,800 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=14400/12800/9600 | DPS=464 (TeamShred=34) | 5s=2381 | FEHP=13293 [S:13072/B:13300/G:13544] | SEHP=12508 | UltR=17.0m | ShredB=33%
    Items: Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Crushing Fists (T4)
- **`ultra_51.2k` Traj #1:** Score=3.730 (Spi=3.71/Gun=3.78) | Cost=48,000 (+2,000 loss) | Sl=12 (Act=1) | W/V/S=14400/20800/12800 | DPS=499 (TeamShred=39) | 5s=2519 | FEHP=21404 [S:21552/B:21411/G:21216] | SEHP=19941 | UltR=22.1m | ShredB=29%
    Items: Enchanter's Emblem (T2), Swift Striker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)

### Archetype: `chain_gang_initiator`
- **`early_4.8k` Traj #1:** Score=0.514 (Spi=0.52/Gun=0.51) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=112 (TeamShred=1) | 5s=652 | FEHP=1775 [S:1773/B:1775/G:1777] | SEHP=1804 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.395 (Spi=1.38/Gun=1.43) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=4800/8800/800 | DPS=159 (TeamShred=3) | 5s=857 | FEHP=6472 [S:6350/B:6473/G:6619] | SEHP=5223 | UltR=20.2m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Health (T1), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`late_25.6k` Traj #1:** Score=2.636 (Spi=2.60/Gun=2.73) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=4800/16800/4000 | DPS=247 (TeamShred=12) | 5s=1279 | FEHP=11668 [S:11313/B:11670/G:12090] | SEHP=10314 | UltR=20.4m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Health (T1), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Juggernaut (T4)
- **`late_25.6k` Traj #2:** Score=2.646 (Spi=2.67/Gun=2.63) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=4800/10400/10400 | DPS=342 (TeamShred=12) | 5s=1775 | FEHP=10253 [S:10530/B:10247/G:9931] | SEHP=8839 | UltR=20.4m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Health (T1), Debuff Reducer (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4)
- **`end_38.4k` Traj #1:** Score=4.133 (Spi=4.18/Gun=4.12) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=4800/21600/12000 | DPS=384 (TeamShred=20) | 5s=1927 | FEHP=17355 [S:18009/B:17335/G:16607] | SEHP=15177 | UltR=20.4m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Health (T1), Compress Cooldown (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4)
- **`end_38.4k` Traj #2:** Score=4.109 (Spi=4.06/Gun=4.24) | Cost=38,400 | Sl=10 (Act=2) | W/V/S=4800/20800/12800 | DPS=401 (TeamShred=20) | 5s=2030 | FEHP=16824 [S:16575/B:16831/G:17111] | SEHP=14178 | UltR=22.1m | ShredB=6%
    Items: Debuff Reducer (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Colossus (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1:** Score=5.813 (Spi=5.83/Gun=5.86) | Cost=49,600 (+1,200 loss) | Sl=12 (Act=1) | W/V/S=12800/20800/16000 | DPS=535 (TeamShred=63) | 5s=2692 | FEHP=22024 [S:22431/B:22019/G:21544] | SEHP=19333 | UltR=22.1m | ShredB=27%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)

### Archetype: `close_range_duelist`
- **`early_4.8k` Traj #1:** Score=0.451 (Spi=0.45/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/800/1600 | DPS=117 (TeamShred=1) | 5s=688 | FEHP=1755 [S:1735/B:1755/G:1779] | SEHP=1785 | UltR=12.0m | ShredB=14%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.128 (Spi=1.13/Gun=1.13) | Cost=14,400 (+400 loss, +500 CultistDiv) | Sl=8 (Act=1) | W/V/S=4800/4800/4800 | DPS=248 (TeamShred=4) | 5s=1397 | FEHP=4843 [S:4796/B:4848/G:4891] | SEHP=4642 | UltR=12.7m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Cultist Sacrifice (T3)
- **`late_25.6k` Traj #1:** Score=1.652 (Spi=1.67/Gun=1.64) | Cost=24,000 (+1,200 loss, +900 CultistDiv) | Sl=10 (Act=1) | W/V/S=12800/6400/4800 | DPS=387 (TeamShred=11) | 5s=1946 | FEHP=7056 [S:7105/B:7060/G:6991] | SEHP=6741 | UltR=16.5m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1:** Score=2.500 (Spi=2.50/Gun=2.50) | Cost=36,800 (+2,000 loss, +1,050 CultistDiv) | Sl=12 (Act=1) | W/V/S=19200/6400/11200 | DPS=707 (TeamShred=17) | 5s=3422 | FEHP=7994 [S:7994/B:7999/G:7984] | SEHP=8544 | UltR=18.1m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Bullet Lifesteal (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3), Mercurial Magnum (T4), Frenzy (T4)
- **`ultra_51.2k` Traj #1:** Score=3.260 (Spi=3.24/Gun=3.30) | Cost=46,400 (+5,200 loss, +1,150 CultistDiv) | Sl=12 (Act=1) | W/V/S=24000/11200/11200 | DPS=833 (TeamShred=24) | 5s=3951 | FEHP=12093 [S:11848/B:12101/G:12372] | SEHP=11573 | UltR=17.0m | ShredB=37%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Berserker (T3), Hunter's Aura (T3), Point Blank (T3), Mercurial Magnum (T4), Colossus (T4), Crushing Fists (T4), Frenzy (T4)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Enduring Speed | -1.0% | binary | -0.7% | +3.1% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Enduring Speed | -3.4% | Sus:-1.8% | +0.3% | -1.0% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Cold Front | -4.1% | Gun:-1.7% | -11.9% | +2.7% | BREAKS 4.8k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Cold Front | -4.2% | binary | -6.5% | -3.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Enduring Speed + Cold Front | -6.0% | binary | -14.2% | +2.7% | BREAKS 4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Dispel Magic | T3 vit | Enduring Speed + Cold Front | -6.1% | binary | -14.3% | +5.2% | BREAKS 4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Greater Expansion | T3 spi | Enduring Speed + Cold Front | -6.9% | binary | -7.7% | -2.3% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Stamina Mastery | T3 vit | Enduring Speed + Cold Front | -7.2% | binary | -12.3% | -2.2% | BREAKS 4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Enduring Speed + Cold Front | -7.8% | Sus:-6.1% | -0.1% | -5.1% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Bullet Resilience + Cold Front (+Battle Vest) | -8.3% | Gun:-9.9% | -9.9% | -5.2% | BREAKS 4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Superior Duration | T3 spi | Bullet Resilience + Cold Front (+Battle Vest) | -9.7% | binary | -1.8% | -13.9% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Enduring Speed + Cold Front | -10.1% | Sus:-9.3% | -1.5% | -8.1% | +4.8k W, BREAKS 4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Metal Skin | T3 vit | Enduring Speed + Cold Front | -10.1% | Gun:-4.9% | -19.3% | +12.9% | BREAKS 4.8k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Knockdown | T3 spi | Enduring Speed + Cold Front | -10.4% | binary | -8.5% | -5.0% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Enduring Speed + Cold Front | -11.4% | Spi:-11.7% | -14.4% | -2.0% | BREAKS 4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Greater Expansion | T3 spi | Cold Front + Escalating Resilience (+Battle Vest) | -0.7% | binary | -8.3% | +4.7% | OK | 1200 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Cold Front + Escalating Resilience (+Battle Vest) | -1.5% | Sus:-0.4% | +0.5% | +1.8% | OK | 1200 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Healbane | T2 vit | Stalker | -2.4% | Sus:-1.3% | -5.8% | +1.5% | OK | 800 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -2.9% | binary | -6.4% | +3.6% | OK | 1200 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Toxic Bullets | T3 wea | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -3.2% | Sus:-2.8% | +4.7% | -5.8% | OK | 1200 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Slowing Hex | T2 spi | Cold Front | -3.4% | binary | -4.6% | -2.6% | OK | 800 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Stamina Mastery | T3 vit | Enduring Speed + Escalating Resilience (+Bullet Resist Shredder) | -3.6% | binary | -1.0% | -2.2% | OK | 1200 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -3.8% | binary | -7.0% | +1.3% | OK | 1200 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Return Fire | T2 vit | Cold Front | -4.1% | Gun:-2.3% | -8.5% | +1.8% | BREAKS 4.8k S | 800 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Scourge | T4 spi | Spirit Resilience + Escalating Resilience | -4.2% | Spi:-2.1% | +19.8% | -10.9% | OK | 400 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Superior Duration | T3 spi | Escalating Resilience | -4.4% | binary | -2.9% | -3.1% | OK | 400 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Cold Front + Escalating Resilience (+Bullet Resist Shredder) | -4.5% | Gun:-3.7% | -7.1% | +3.7% | OK | 1200 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Knockdown | T3 spi | Cold Front + Escalating Resilience (+Battle Vest) | -5.3% | binary | -9.1% | +1.7% | OK | 1200 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Spellbreaker | T4 vit | Spirit Resilience + Escalating Resilience + upg:Debuff Reducer (+Bullet Resist Shredder) | -6.1% | Spi:-2.8% | -1.1% | -1.0% | OK | 400 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Counterspell | T3 vit | Escalating Resilience + Debuff Reducer (+Bullet Resist Shredder) | -6.5% | Spi:-5.5% | -1.6% | -6.3% | OK | 400 | -4.51% (12.2%) | Skill-check parry cleanse |
| Unstoppable | T4 vit | Cold Front + Escalating Resilience + upg:Debuff Reducer | -8.9% | binary | -15.0% | -1.3% | BREAKS 4.8k S | 1200 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Metal Skin | T3 vit | Enduring Speed + Escalating Resilience (+Bullet Resist Shredder) | -9.2% | Gun:-7.1% | -7.9% | +12.5% | OK | 1200 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Witchmail | T4 vit | Spirit Resilience + Escalating Resilience | -9.4% | Spi:-6.3% | -3.3% | -11.0% | OK | 400 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Inhibitor | T4 vit | Spirit Resilience + Escalating Resilience | -10.7% | Gun:-5.7% | -3.6% | -11.5% | OK | 400 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Hunter's Aura + Escalating Resilience | -11.1% | Sus:-8.2% | +1.3% | -13.6% | OK | 400 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Plated Armor | T4 vit | Hunter's Aura + Escalating Resilience | -11.8% | Gun:-9.1% | -21.9% | +7.6% | BREAKS 4.8k W | 400 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Focus Lens | T4 spi | Spirit Resilience + Escalating Resilience | -12.2% | Spi:-11.6% | +14.6% | -22.8% | OK | 400 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Indomitable | T4 vit | Spirit Resilience + Escalating Resilience | -13.5% | binary | -7.2% | -12.7% | OK | 400 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Spirit Resilience + Escalating Resilience | -15.1% | binary | -0.5% | -23.9% | OK | 400 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Spirit Resilience + Escalating Resilience | -15.2% | binary | -7.3% | -15.9% | OK | 400 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Spirit Resilience + Escalating Resilience | -15.5% | Spi:-14.0% | -0.5% | -21.6% | OK | 400 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Spirit Resilience + Escalating Resilience | -15.9% | binary | -0.0% | -21.6% | OK | 400 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Cursed Relic | T4 spi | Spirit Resilience + Escalating Resilience | -19.0% | binary | -1.9% | -24.7% | OK | 400 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Ethereal Shift | T4 spi | Spirit Resilience + Escalating Resilience | -19.3% | binary | -1.9% | -25.1% | OK | 400 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spirit Resilience + Escalating Resilience | -19.3% | binary | -1.9% | -25.1% | OK | 400 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Healbane | T2 vit | Swift Striker | -1.4% | Sus:-0.5% | -6.0% | +1.5% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Spellbreaker | T4 vit | Crushing Fists + upg:Debuff Reducer (+Battle Vest) | -1.4% | Spi:+1.2% | -16.2% | +25.7% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Unstoppable | T4 vit | Crushing Fists + upg:Debuff Reducer (+Bullet Resist Shredder) | -2.6% | binary | -11.1% | +9.7% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Return Fire | T2 vit | Swift Striker | -3.4% | Gun:-1.9% | -8.3% | +4.4% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Witchmail | T4 vit | Crushing Fists + Swift Striker (+Battle Vest) | -3.5% | Spi:-1.5% | -20.1% | +18.2% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Inhibitor | T4 vit | Crushing Fists + Swift Striker (+Battle Vest) | -3.8% | Gun:-2.5% | -19.9% | +20.8% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Greater Expansion | T3 spi | Escalating Resilience + Swift Striker | -4.1% | binary | -10.2% | -3.6% | OK | 1600 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Focus Lens | T4 spi | Crushing Fists + Swift Striker (+Battle Vest) | -4.8% | Spi:-5.2% | -5.8% | +7.3% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Slowing Hex | T2 spi | Swift Striker | -4.8% | binary | -7.8% | -0.7% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Plated Armor | T4 vit | Crushing Fists | -5.1% | Gun:-0.8% | -17.6% | +19.5% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Crippling Headshot | T4 wea | Crushing Fists + Swift Striker (+Battle Vest) | -5.4% | Sus:-4.9% | -8.6% | +5.8% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Crushing Fists + Swift Striker (+Battle Vest) | -7.1% | binary | -22.6% | +18.5% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Crushing Fists + Swift Striker (+Battle Vest) | -7.1% | binary | -18.7% | +7.6% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Decay | T3 spi | Escalating Resilience + Swift Striker | -7.4% | Sus:-6.5% | -4.1% | -5.5% | OK | 1600 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Superior Duration | T3 spi | Escalating Resilience + Swift Striker | -7.6% | binary | -9.7% | -4.0% | OK | 1600 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Dispel Magic | T3 vit | Escalating Resilience + Swift Striker | -7.8% | binary | -12.3% | +0.7% | OK | 1600 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Toxic Bullets | T3 wea | Escalating Resilience + Swift Striker | -7.9% | Sus:-7.4% | -5.7% | -7.7% | OK | 1600 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Stamina Mastery | T3 vit | Escalating Resilience + Swift Striker | -8.0% | binary | -12.6% | -4.7% | OK | 1600 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Warp Stone | T3 vit | Escalating Resilience + Swift Striker | -8.5% | Gun:-9.3% | -12.9% | +2.0% | OK | 1600 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Majestic Leap | T3 vit | Escalating Resilience + Swift Striker | -8.5% | binary | -12.8% | -0.9% | OK | 1600 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Divine Barrier | T4 vit | Crushing Fists + Swift Striker (+Battle Vest) | -8.6% | binary | -22.6% | +13.8% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Crushing Fists + Swift Striker (+Battle Vest) | -9.4% | Spi:-9.1% | -19.6% | +7.9% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Crushing Fists + Swift Striker (+Battle Vest) | -9.4% | binary | -18.2% | +7.5% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Counterspell | T3 vit | Escalating Resilience + Swift Striker | -9.5% | Spi:-7.7% | -12.3% | -5.0% | OK | 1600 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Escalating Resilience + Swift Striker | -9.9% | binary | -11.0% | -5.6% | OK | 1600 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Cursed Relic | T4 spi | Crushing Fists + Swift Striker (+Battle Vest) | -12.0% | binary | -19.5% | +4.8% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Metal Skin | T3 vit | Escalating Resilience + Swift Striker | -12.3% | Gun:-10.9% | -17.6% | +9.8% | OK | 1600 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Ethereal Shift | T4 spi | Crushing Fists + Swift Striker (+Battle Vest) | -12.3% | binary | -19.5% | +4.2% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Crushing Fists + Swift Striker (+Battle Vest) | -12.3% | binary | -19.5% | +4.2% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Spellbreaker** | T4 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Unstoppable | T4 vit | Spellbreaker | -1.1% | binary | +1.8% | -8.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Greater Expansion | T3 spi | Enchanter's Emblem + Compress Cooldown + upg:Mystic Expansion | -2.0% | binary | +0.7% | -2.3% | OK | 800 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Compress Cooldown | -2.4% | Sus:-1.7% | +1.7% | +0.9% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Compress Cooldown | -3.7% | Gun:-2.5% | -1.5% | +4.1% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Witchmail | T4 vit | Scourge | -4.7% | Spi:-2.1% | -23.2% | -3.6% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Slowing Hex | T2 spi | Compress Cooldown | -5.0% | binary | -0.7% | +0.1% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Plated Armor | T4 vit | Scourge | -6.6% | Gun:+1.7% | -26.5% | +5.7% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Transcendent Cooldown | T4 spi | Scourge | -6.8% | binary | -21.0% | -11.4% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Dispel Magic | T3 vit | Extra Health + Scourge (+Battle Vest) | -7.2% | binary | -24.7% | -2.0% | OK | 400 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Focus Lens | T4 spi | Scourge | -8.5% | Spi:-10.3% | -7.7% | -11.1% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Divine Barrier | T4 vit | Scourge | -8.6% | binary | -26.1% | -6.8% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Crippling Headshot | T4 wea | Scourge | -8.8% | Sus:-8.4% | -6.9% | -11.6% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Decay | T3 spi | Extra Health + Scourge (+Battle Vest) | -8.8% | Sus:-8.7% | -14.3% | -9.0% | OK | 400 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Superior Duration | T3 spi | Escalating Resilience + Compress Cooldown | -8.9% | binary | -5.0% | -3.2% | BREAKS 4.8k W | 1600 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Indomitable | T4 vit | Scourge | -9.1% | binary | -26.0% | -2.6% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Inhibitor | T4 vit | Scourge | -9.2% | Gun:-7.2% | -23.2% | -4.8% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Debuff Reducer | T2 vit | Spellbreaker | -9.2% | binary | +0.0% | -16.6% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Majestic Leap | T3 vit | Extra Health + Scourge (+Battle Vest) | -9.2% | binary | -25.4% | -4.6% | OK | 400 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Toxic Bullets | T3 wea | Escalating Resilience + Compress Cooldown | -9.4% | Sus:-9.1% | +2.7% | -7.2% | OK | 1600 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Warp Stone | T3 vit | Escalating Resilience + Compress Cooldown | -9.6% | Gun:-10.1% | -10.3% | +1.8% | BREAKS 4.8k W | 1600 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Escalating Resilience + Compress Cooldown | -9.8% | binary | -10.1% | -5.7% | BREAKS 4.8k W | 1600 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Extra Health + Scourge (+Bullet Resist Shredder) | -10.1% | binary | -18.3% | -12.2% | OK | 400 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Phantom Strike | T4 vit | Scourge | -11.5% | binary | -20.9% | -11.9% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Counterspell | T3 vit | Escalating Resilience + Compress Cooldown | -11.9% | Spi:-9.5% | -9.2% | -6.1% | BREAKS 4.8k W | 1600 | -4.51% (12.2%) | Skill-check parry cleanse |
| Silencer | T4 wea | Scourge | -11.9% | Spi:-12.5% | -21.5% | -10.0% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Metal Skin | T3 vit | Escalating Resilience + Compress Cooldown | -13.0% | Gun:-11.5% | -13.2% | +10.7% | BREAKS 4.8k W | 1600 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Cursed Relic | T4 spi | Scourge | -13.2% | binary | -21.7% | -12.4% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Ethereal Shift | T4 spi | Scourge | -13.5% | binary | -21.7% | -12.7% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -13.5% | binary | -21.7% | -12.7% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |