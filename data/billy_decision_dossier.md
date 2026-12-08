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
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.105 (Spi=1.11/Gun=1.10) | Cost=14,400 (+500 CultistDiv) | Sl=7 (Act=1) | W/V/S=5600/4800/4000 | DPS=235 (TeamShred=5) | 5s=1305 | FEHP=4547 [S:4552/B:4550/G:4536] | SEHP=4010 | UltR=12.7m | ShredB=6%
    Items: Extra Charge (T1), Close Quarters (T1), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Cultist Sacrifice (T3)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.124 (Spi=1.12/Gun=1.13) | Cost=14,400 | Sl=6 (Act=0) | W/V/S=4800/4800/4800 | DPS=269 (TeamShred=7) | 5s=1489 | FEHP=4501 [S:4454/B:4505/G:4552] | SEHP=3867 | UltR=12.0m | ShredB=13%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Point Blank (T3)

### Checkpoint: `late_25.6k` (Base Budget: 25,600 souls, max 10 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=1.655 (Spi=1.70/Gun=1.62) | Cost=25,600 (+900 CultistDiv) | Sl=8 (Act=1) | W/V/S=11200/8000/6400 | DPS=349 (TeamShred=16) | 5s=1936 | FEHP=6574 [S:6807/B:6568/G:6304] | SEHP=5946 | UltR=16.5m | ShredB=28%
    Items: Battle Vest (T2), Stalker (T2), Rapid Recharge (T3), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=1.668 (Spi=1.71/Gun=1.64) | Cost=25,600 | Sl=8 (Act=0) | W/V/S=14400/8000/3200 | DPS=370 (TeamShred=15) | 5s=1828 | FEHP=6609 [S:6780/B:6607/G:6408] | SEHP=5919 | UltR=14.9m | ShredB=25%
    Items: Battle Vest (T2), Stalker (T2), Spirit Snatch (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Crushing Fists (T4)

### Checkpoint: `end_38.4k` (Base Budget: 38,400 souls, max 12 slots)
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.280 (Spi=2.28/Gun=2.28) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=383 (TeamShred=23) | 5s=2086 | FEHP=10074 [S:10046/B:10080/G:10099] | SEHP=9169 | UltR=23.2m | ShredB=29%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.408 (Spi=2.40/Gun=2.43) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=387 (TeamShred=19) | 5s=1904 | FEHP=12211 [S:11951/B:12218/G:12512] | SEHP=10630 | UltR=17.0m | ShredB=21%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **`early_4.8k` Traj #1:** Score=0.454 (Spi=0.47/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=105 (TeamShred=1) | 5s=623 | FEHP=1933 [S:1987/B:1931/G:1870] | SEHP=1963 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enchanter's Emblem (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.250 (Spi=1.25/Gun=1.26) | Cost=14,400 | Sl=8 (Act=1) | W/V/S=2400/7200/4800 | DPS=223 (TeamShred=5) | 5s=1292 | FEHP=5812 [S:5778/B:5816/G:5847] | SEHP=5019 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3)
- **`late_25.6k` Traj #1:** Score=1.859 (Spi=1.86/Gun=1.86) | Cost=24,800 (+800 loss) | Sl=10 (Act=0) | W/V/S=8000/10400/6400 | DPS=284 (TeamShred=18) | 5s=1509 | FEHP=9704 [S:9800/B:9706/G:9583] | SEHP=9422 | UltR=19.4m | ShredB=15%
    Items: Extra Health (T1), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1:** Score=2.743 (Spi=2.68/Gun=2.88) | Cost=37,600 (+800 loss) | Sl=12 (Act=1) | W/V/S=8000/16800/12800 | DPS=395 (TeamShred=26) | 5s=2041 | FEHP=15460 [S:14792/B:15459/G:16264] | SEHP=14693 | UltR=22.1m | ShredB=15%
    Items: Extra Health (T1), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1:** Score=3.616 (Spi=3.57/Gun=3.71) | Cost=48,000 (+2,000 loss) | Sl=12 (Act=1) | W/V/S=12800/22400/12800 | DPS=472 (TeamShred=39) | 5s=2414 | FEHP=21238 [S:20958/B:21250/G:21554] | SEHP=19929 | UltR=22.1m | ShredB=29%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)

### Archetype: `chain_gang_initiator`
- **`early_4.8k` Traj #1:** Score=0.514 (Spi=0.52/Gun=0.51) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=112 (TeamShred=1) | 5s=652 | FEHP=1775 [S:1773/B:1775/G:1777] | SEHP=1804 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.395 (Spi=1.38/Gun=1.43) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=4800/8800/800 | DPS=159 (TeamShred=3) | 5s=857 | FEHP=6472 [S:6350/B:6473/G:6619] | SEHP=5223 | UltR=20.2m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Health (T1), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`late_25.6k` Traj #1:** Score=2.600 (Spi=2.61/Gun=2.60) | Cost=25,600 | Sl=8 (Act=1) | W/V/S=4800/14400/6400 | DPS=272 (TeamShred=12) | 5s=1415 | FEHP=10358 [S:10491/B:10358/G:10198] | SEHP=8851 | UltR=22.1m | ShredB=6%
    Items: Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4)
- **`end_38.4k` Traj #1:** Score=4.019 (Spi=4.00/Gun=4.09) | Cost=38,400 | Sl=10 (Act=2) | W/V/S=4800/20800/12800 | DPS=397 (TeamShred=20) | 5s=2004 | FEHP=16303 [S:16299/B:16308/G:16297] | SEHP=14142 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Colossus (T4), Juggernaut (T4)
- **`end_38.4k` Traj #2:** Score=4.007 (Spi=4.00/Gun=4.06) | Cost=38,400 | Sl=10 (Act=1) | W/V/S=4800/25600/8000 | DPS=306 (TeamShred=20) | 5s=1541 | FEHP=16776 [S:16829/B:16780/G:16705] | SEHP=14304 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)
- **`ultra_51.2k` Traj #1:** Score=5.746 (Spi=5.80/Gun=5.74) | Cost=51,200 | Sl=12 (Act=2) | W/V/S=11200/27200/12800 | DPS=515 (TeamShred=43) | 5s=2572 | FEHP=23095 [S:23764/B:23079/G:22320] | SEHP=19956 | UltR=22.1m | ShredB=26%
    Items: Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)

### Archetype: `close_range_duelist`
- **`early_4.8k` Traj #1:** Score=0.451 (Spi=0.45/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/800/1600 | DPS=117 (TeamShred=1) | 5s=688 | FEHP=1755 [S:1735/B:1755/G:1779] | SEHP=1785 | UltR=12.0m | ShredB=14%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.128 (Spi=1.13/Gun=1.13) | Cost=14,400 (+400 loss, +500 CultistDiv) | Sl=8 (Act=1) | W/V/S=4800/4800/4800 | DPS=248 (TeamShred=4) | 5s=1397 | FEHP=4843 [S:4796/B:4848/G:4891] | SEHP=4642 | UltR=12.7m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Cultist Sacrifice (T3)
- **`late_25.6k` Traj #1:** Score=1.652 (Spi=1.67/Gun=1.64) | Cost=24,000 (+1,200 loss, +900 CultistDiv) | Sl=10 (Act=1) | W/V/S=12800/6400/4800 | DPS=387 (TeamShred=11) | 5s=1946 | FEHP=7056 [S:7105/B:7060/G:6991] | SEHP=6741 | UltR=16.5m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1:** Score=2.450 (Spi=2.45/Gun=2.45) | Cost=36,800 (+1,200 loss, +1,050 CultistDiv) | Sl=12 (Act=1) | W/V/S=19200/6400/11200 | DPS=695 (TeamShred=17) | 5s=3391 | FEHP=7816 [S:7794/B:7821/G:7833] | SEHP=7878 | UltR=18.1m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3), Mercurial Magnum (T4), Frenzy (T4)
- **`ultra_51.2k` Traj #1:** Score=3.230 (Spi=3.21/Gun=3.27) | Cost=48,000 (+3,600 loss, +1,150 CultistDiv) | Sl=12 (Act=2) | W/V/S=27200/9600/11200 | DPS=814 (TeamShred=24) | 5s=3923 | FEHP=11736 [S:11571/B:11745/G:11920] | SEHP=11627 | UltR=18.1m | ShredB=37%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Mercurial Magnum (T4), Colossus (T4), Crushing Fists (T4), Frenzy (T4)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Enduring Speed | -2.4% | binary | -1.3% | +1.6% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Enduring Speed | -3.7% | Sus:-2.2% | +0.3% | -1.3% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Cold Front | -4.1% | Gun:-1.7% | -11.9% | +2.7% | BREAKS 4.8k S | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Cold Front | -4.2% | binary | -6.5% | -3.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Greater Expansion | T3 spi | Enduring Speed + Cold Front | -6.9% | binary | -7.7% | -2.3% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Dispel Magic | T3 vit | Enduring Speed + Cold Front | -7.0% | binary | -14.7% | +4.2% | BREAKS 4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Stamina Mastery | T3 vit | Enduring Speed + Cold Front | -7.2% | binary | -12.3% | -2.2% | BREAKS 4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Enduring Speed + Cold Front | -7.8% | Sus:-6.1% | -0.1% | -5.1% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Enduring Speed + Cold Front | -7.8% | binary | -14.2% | -0.7% | BREAKS 4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Cold Front + Bullet Resilience (+Battle Vest) | -8.3% | Gun:-9.9% | -9.9% | -5.2% | BREAKS 4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Superior Duration | T3 spi | Cold Front + Bullet Resilience (+Battle Vest) | -9.7% | binary | -1.8% | -13.9% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Enduring Speed + Cold Front | -10.1% | Sus:-9.3% | -1.5% | -8.1% | +4.8k W, BREAKS 4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Metal Skin | T3 vit | Enduring Speed + Cold Front | -10.1% | Gun:-4.9% | -19.3% | +12.9% | BREAKS 4.8k S | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Knockdown | T3 spi | Enduring Speed + Cold Front | -10.4% | binary | -8.5% | -5.0% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Enduring Speed + Cold Front | -11.4% | Spi:-11.7% | -14.4% | -2.0% | BREAKS 4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Greater Expansion | -1.1% | Sus:-0.0% | +9.2% | -2.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Scourge | T4 spi | Hunter's Aura + Greater Expansion | -1.5% | Spi:+3.7% | +13.0% | -0.1% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Dispel Magic | T3 vit | Greater Expansion | -3.4% | binary | -5.4% | +3.9% | BREAKS 4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Superior Duration | T3 spi | Greater Expansion | -4.1% | binary | +0.9% | -1.4% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Greater Expansion | -4.4% | Sus:-3.9% | +5.3% | -5.6% | BREAKS 4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Stamina Mastery | T3 vit | Greater Expansion | -4.7% | binary | -5.9% | -1.0% | BREAKS 4.8k S | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Knockdown | T3 spi | Greater Expansion | -4.7% | binary | -0.8% | -2.7% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Debuff Reducer | T2 vit | Escalating Resilience | -4.9% | binary | -6.2% | -1.8% | OK | 400 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Warp Stone | T3 vit | Greater Expansion | -4.9% | Gun:-2.2% | -6.1% | +5.2% | BREAKS 4.8k S | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Majestic Leap | T3 vit | Greater Expansion | -5.4% | binary | -6.1% | -0.4% | BREAKS 4.8k S | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Return Fire | T2 vit | Escalating Resilience | -5.6% | Gun:-6.6% | -7.1% | -1.1% | OK | 400 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Healbane | T2 vit | Escalating Resilience | -5.7% | Sus:-4.7% | -4.1% | -4.4% | OK | 400 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Greater Expansion | -6.0% | binary | -1.8% | -4.6% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Counterspell | T3 vit | Greater Expansion | -6.9% | Spi:-7.6% | -5.6% | -1.2% | BREAKS 4.8k S | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Spellbreaker | T4 vit | Spirit Resilience + Greater Expansion | -7.9% | Spi:-6.4% | -5.1% | +1.7% | BREAKS 4.8k S | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Focus Lens | T4 spi | Hunter's Aura + Greater Expansion | -8.5% | Spi:-5.1% | +6.2% | -10.0% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Metal Skin | T3 vit | Hunter's Aura | -9.5% | Gun:-8.0% | -16.6% | +9.3% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Witchmail | T4 vit | Spirit Resilience + Hunter's Aura | -9.9% | Spi:-7.0% | -7.1% | -11.7% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Inhibitor | T4 vit | Hunter's Aura + Greater Expansion | -10.5% | Gun:-9.3% | -14.3% | +2.1% | BREAKS 4.8k S | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Plated Armor | T4 vit | Hunter's Aura + Greater Expansion | -11.3% | Gun:-5.3% | -18.3% | +10.0% | BREAKS 4.8k S | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Crippling Headshot | T4 wea | Hunter's Aura + Greater Expansion | -11.5% | Sus:-8.7% | +1.6% | -11.9% | BREAKS 4.8k S | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Hunter's Aura + Greater Expansion | -12.8% | binary | -8.4% | -11.4% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Phantom Strike | T4 vit | Hunter's Aura + Greater Expansion | -13.6% | binary | -10.4% | -9.2% | BREAKS 4.8k S | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Divine Barrier | T4 vit | Hunter's Aura + Greater Expansion | -13.7% | binary | -17.5% | -3.1% | BREAKS 4.8k S | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Indomitable | T4 vit | Hunter's Aura + Greater Expansion | -14.0% | binary | -17.7% | -0.4% | BREAKS 4.8k S | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Unstoppable | T4 vit | Hunter's Aura + Greater Expansion | -15.4% | binary | -16.7% | -5.7% | BREAKS 4.8k S | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Cursed Relic | T4 spi | Hunter's Aura + Greater Expansion | -15.7% | binary | -9.7% | -12.2% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Ethereal Shift | T4 spi | Hunter's Aura + Greater Expansion | -16.0% | binary | -9.7% | -12.7% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Hunter's Aura + Greater Expansion | -16.0% | binary | -9.7% | -12.7% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Silencer | T4 wea | Hunter's Aura + Greater Expansion | -16.0% | Spi:-11.5% | -11.6% | -10.3% | BREAKS 4.8k S | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Debuff Reducer | T2 vit | Battle Vest | -0.5% | binary | -0.4% | -3.2% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Battle Vest | -1.1% | Sus:-0.0% | +2.0% | -5.6% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Battle Vest | -3.1% | Gun:-4.0% | -1.0% | -2.9% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Spellbreaker | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -4.0% | Spi:+4.7% | -0.9% | -7.5% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Inhibitor | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -4.1% | Gun:-11.1% | +1.6% | -12.4% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Plated Armor | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -4.5% | Gun:-6.3% | -2.1% | -5.5% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Witchmail | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -4.9% | Spi:+2.9% | +1.6% | -15.5% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Slowing Hex | T2 spi | Battle Vest | -5.0% | binary | -1.5% | -8.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Toxic Bullets | T3 wea | Escalating Resilience + Battle Vest | -6.0% | Sus:-5.5% | +3.3% | -13.5% | OK | 1600 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Focus Lens | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -6.3% | Spi:-1.5% | +19.2% | -23.5% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Decay | T3 spi | Escalating Resilience + Battle Vest | -6.3% | Sus:-5.3% | +3.5% | -11.7% | OK | 1600 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Crippling Headshot | T4 wea | Juggernaut + Battle Vest (+Enduring Speed) | -6.7% | Sus:-6.0% | +15.9% | -24.4% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Stamina Mastery | T3 vit | Extra Health + Juggernaut (+Swift Striker) | -7.2% | binary | +8.1% | -21.2% | OK | 1200 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Escalating Resilience + Battle Vest | -7.3% | binary | -3.5% | -10.5% | OK | 1600 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Dispel Magic | T3 vit | Escalating Resilience + Battle Vest | -7.6% | binary | -6.7% | -7.0% | OK | 1600 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Indomitable | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -7.7% | binary | -1.7% | -15.1% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Warp Stone | T3 vit | Escalating Resilience + Battle Vest | -8.4% | Gun:-11.2% | -7.3% | -4.9% | OK | 1600 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Transcendent Cooldown | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -8.4% | binary | +3.0% | -23.3% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Counterspell | T3 vit | Escalating Resilience + Battle Vest | -8.7% | Spi:-6.1% | -6.4% | -10.7% | OK | 1600 | -4.51% (12.2%) | Skill-check parry cleanse |
| Divine Barrier | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -8.9% | binary | -1.4% | -17.5% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Knockdown | T3 spi | Escalating Resilience + Battle Vest | -9.4% | binary | -5.3% | -11.8% | OK | 1600 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Majestic Leap | T3 vit | Escalating Resilience + Battle Vest | -9.5% | binary | -7.3% | -10.1% | OK | 1600 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Phantom Strike | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -9.7% | binary | +4.1% | -22.0% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Unstoppable | T4 vit | Juggernaut + Battle Vest (+Enduring Speed) | -10.7% | binary | -0.9% | -19.4% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Silencer | T4 wea | Juggernaut + Battle Vest (+Enduring Speed) | -11.1% | Spi:-5.6% | +1.9% | -23.5% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Metal Skin | T3 vit | Extra Health + Juggernaut (+Swift Striker) | -11.8% | Gun:-14.0% | +0.8% | -11.6% | OK | 1200 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Cursed Relic | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -13.3% | binary | +1.8% | -25.1% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Ethereal Shift | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -13.6% | binary | +1.8% | -25.6% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Juggernaut + Battle Vest (+Enduring Speed) | -13.6% | binary | +1.8% | -25.6% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Scourge | -0.5% | Spi:+1.8% | -24.2% | +9.3% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Debuff Reducer | T2 vit | Enchanter's Emblem | -1.0% | binary | +0.9% | -2.8% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Witchmail | T4 vit | Scourge | -2.2% | Spi:-0.2% | -22.2% | -2.4% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Healbane | T2 vit | Enchanter's Emblem | -3.0% | Sus:-2.3% | +3.0% | -5.6% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Return Fire | T2 vit | Enchanter's Emblem | -4.4% | Gun:-0.7% | -0.0% | -3.1% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Transcendent Cooldown | T4 spi | Scourge | -5.2% | binary | -20.0% | -9.4% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Plated Armor | T4 vit | Enchanter's Emblem + Juggernaut (+Enduring Speed) | -5.5% | Gun:-2.8% | -0.9% | -4.8% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Slowing Hex | T2 spi | Enchanter's Emblem | -5.7% | binary | -0.7% | -6.2% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Dispel Magic | T3 vit | Scourge (+Battle Vest) | -6.4% | binary | -23.9% | -0.3% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Stamina Mastery | T3 vit | Juggernaut (+Battle Vest) | -7.1% | binary | +0.8% | -11.7% | OK | 800 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Scourge (+Bullet Resist Shredder) | -7.3% | Sus:-7.3% | -9.8% | -8.2% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Superior Duration | T3 spi | Scourge (+Bullet Resist Shredder) | -7.4% | binary | -15.7% | -7.4% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Crippling Headshot | T4 wea | Scourge | -7.4% | Sus:-7.0% | -7.0% | -10.8% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Toxic Bullets | T3 wea | Scourge (+Bullet Resist Shredder) | -7.5% | Sus:-7.8% | -10.7% | -10.0% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Inhibitor | T4 vit | Scourge | -7.7% | Gun:-5.5% | -22.9% | -4.1% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Indomitable | T4 vit | Scourge | -8.1% | binary | -25.3% | -3.3% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Warp Stone | T3 vit | Juggernaut (+Enduring Speed) | -8.2% | Gun:-12.5% | -0.0% | -10.5% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Focus Lens | T4 spi | Scourge | -8.4% | Spi:-10.4% | -7.5% | -10.2% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Knockdown | T3 spi | Scourge (+Bullet Resist Shredder) | -8.6% | binary | -18.1% | -8.3% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Divine Barrier | T4 vit | Scourge | -8.8% | binary | -25.6% | -6.2% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Counterspell | T3 vit | Scourge (+Battle Vest) | -9.1% | Spi:-12.7% | -24.1% | -5.2% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Majestic Leap | T3 vit | Scourge (+Battle Vest) | -9.5% | binary | -25.0% | -4.6% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Silencer | T4 wea | Enchanter's Emblem + Scourge (+Enchanter's Emblem) | -10.1% | Spi:-10.8% | -21.3% | -8.9% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Unstoppable | T4 vit | Scourge | -10.8% | binary | -24.2% | -7.5% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Metal Skin | T3 vit | Juggernaut (+Battle Vest) | -11.2% | Gun:-11.3% | -4.6% | -0.8% | OK | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Phantom Strike | T4 vit | Scourge | -11.8% | binary | -20.7% | -11.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Cursed Relic | T4 spi | Scourge | -13.3% | binary | -21.5% | -11.5% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Ethereal Shift | T4 spi | Scourge | -13.5% | binary | -21.5% | -11.9% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -13.5% | binary | -21.5% | -11.9% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |