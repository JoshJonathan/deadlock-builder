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
- **Phantom_Cluster0_Bashdown (`bashdown_tempo`):** Score=2.337 (Spi=2.34/Gun=2.34) | Cost=38,400 (+1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=11200/17600/9600 | DPS=383 (TeamShred=23) | 5s=2086 | FEHP=10361 [S:10334/B:10367/G:10383] | SEHP=9773 | UltR=23.2m | ShredB=29%
    Items: Battle Vest (T2), Stalker (T2), Greater Expansion (T3), Rapid Recharge (T3), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Plated Armor (T4), Crushing Fists (T4)
- **Phantom_Cluster1_Brawler (`bashdown_tempo`):** Score=2.461 (Spi=2.45/Gun=2.48) | Cost=40,000 | Sl=10 (Act=2) | W/V/S=12800/24000/3200 | DPS=387 (TeamShred=19) | 5s=1904 | FEHP=12521 [S:12256/B:12529/G:12825] | SEHP=11261 | UltR=17.0m | ShredB=21%
    Items: Battle Vest (T2), Spirit Snatch (T3), Dispel Magic (T3), Lifestrike (T3), Spirit Resilience (T3), Berserker (T3), Point Blank (T3), Colossus (T4), Juggernaut (T4), Crushing Fists (T4)

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **`early_4.8k` Traj #1:** Score=0.454 (Spi=0.47/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=105 (TeamShred=1) | 5s=623 | FEHP=1933 [S:1987/B:1931/G:1870] | SEHP=1963 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enchanter's Emblem (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.245 (Spi=1.24/Gun=1.26) | Cost=14,400 (+400 loss, +500 CultistDiv) | Sl=7 (Act=1) | W/V/S=4800/6400/3200 | DPS=214 (TeamShred=5) | 5s=1205 | FEHP=5990 [S:5915/B:5994/G:6072] | SEHP=5297 | UltR=12.7m | ShredB=6%
    Items: Extra Health (T1), Extra Stamina (T1), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Cultist Sacrifice (T3)
- **`late_25.6k` Traj #1:** Score=1.820 (Spi=1.82/Gun=1.83) | Cost=24,000 (+1,200 loss, +900 CultistDiv) | Sl=10 (Act=2) | W/V/S=8000/11200/4800 | DPS=299 (TeamShred=18) | 5s=1584 | FEHP=9526 [S:9506/B:9531/G:9540] | SEHP=8657 | UltR=16.5m | ShredB=15%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3)
- **`end_38.4k` Traj #1:** Score=2.656 (Spi=2.62/Gun=2.74) | Cost=36,800 (+2,000 loss, +1,050 CultistDiv) | Sl=11 (Act=2) | W/V/S=8000/16000/12800 | DPS=397 (TeamShred=26) | 5s=2051 | FEHP=14366 [S:13936/B:14371/G:14871] | SEHP=13030 | UltR=23.2m | ShredB=15%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1:** Score=3.553 (Spi=3.48/Gun=3.71) | Cost=48,000 (+2,800 loss, +1,150 CultistDiv) | Sl=12 (Act=2) | W/V/S=12800/16000/19200 | DPS=601 (TeamShred=38) | 5s=3034 | FEHP=16467 [S:15746/B:16465/G:17335] | SEHP=15091 | UltR=23.2m | ShredB=29%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Mercurial Magnum (T4), Scourge (T4), Juggernaut (T4), Crushing Fists (T4)

### Archetype: `chain_gang_initiator`
- **`early_4.8k` Traj #1:** Score=0.514 (Spi=0.52/Gun=0.51) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/2400/0 | DPS=112 (TeamShred=1) | 5s=652 | FEHP=1775 [S:1773/B:1775/G:1777] | SEHP=1804 | UltR=12.0m | ShredB=6%
    Items: Extra Health (T1), Extended Magazine (T1), Enduring Speed (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.395 (Spi=1.38/Gun=1.43) | Cost=14,400 | Sl=7 (Act=0) | W/V/S=4800/8800/800 | DPS=159 (TeamShred=3) | 5s=857 | FEHP=6472 [S:6350/B:6473/G:6619] | SEHP=5223 | UltR=20.2m | ShredB=6%
    Items: Mystic Expansion (T1), Extra Health (T1), Enduring Speed (T2), Stalker (T2), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`late_25.6k` Traj #1:** Score=2.547 (Spi=2.59/Gun=2.52) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=4800/14400/6400 | DPS=267 (TeamShred=12) | 5s=1401 | FEHP=10174 [S:10455/B:10168/G:9849] | SEHP=9134 | UltR=22.1m | ShredB=6%
    Items: Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Fortitude (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`late_25.6k` Traj #2:** Score=2.552 (Spi=2.56/Gun=2.56) | Cost=25,600 | Sl=10 (Act=0) | W/V/S=4800/14400/6400 | DPS=264 (TeamShred=12) | 5s=1383 | FEHP=10512 [S:10591/B:10514/G:10415] | SEHP=9413 | UltR=22.1m | ShredB=6%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Fortitude (T3), Spirit Resilience (T3), Escalating Resilience (T3)
- **`end_38.4k` Traj #1:** Score=3.976 (Spi=3.95/Gun=4.06) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=4800/19200/14400 | DPS=393 (TeamShred=20) | 5s=1971 | FEHP=14898 [S:14848/B:14903/G:14947] | SEHP=13327 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Fortitude (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Juggernaut (T4)
- **`end_38.4k` Traj #2:** Score=3.968 (Spi=3.91/Gun=4.12) | Cost=38,400 | Sl=12 (Act=1) | W/V/S=4800/19200/14400 | DPS=390 (TeamShred=20) | 5s=1956 | FEHP=15341 [S:14996/B:15347/G:15746] | SEHP=13678 | UltR=22.1m | ShredB=6%
    Items: Compress Cooldown (T2), Battle Vest (T2), Enchanter's Emblem (T2), Stalker (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Fortitude (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1:** Score=5.490 (Spi=5.53/Gun=5.50) | Cost=49,600 (+800 loss) | Sl=12 (Act=1) | W/V/S=9600/24000/16000 | DPS=490 (TeamShred=38) | 5s=2470 | FEHP=20687 [S:21244/B:20675/G:20040] | SEHP=18307 | UltR=22.1m | ShredB=23%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Fortitude (T3), Spirit Resilience (T3), Escalating Resilience (T3), Scourge (T4), Juggernaut (T4), Spellbreaker (T4), Crushing Fists (T4)

### Archetype: `close_range_duelist`
- **`early_4.8k` Traj #1:** Score=0.451 (Spi=0.45/Gun=0.45) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=2400/800/1600 | DPS=117 (TeamShred=1) | 5s=688 | FEHP=1755 [S:1735/B:1755/G:1779] | SEHP=1785 | UltR=12.0m | ShredB=14%
    Items: Extra Health (T1), Extended Magazine (T1), Bullet Resist Shredder (T2), Stalker (T2)
- **`mid_14.4k` Traj #1:** Score=1.128 (Spi=1.13/Gun=1.13) | Cost=14,400 (+400 loss, +500 CultistDiv) | Sl=8 (Act=1) | W/V/S=4800/4800/4800 | DPS=248 (TeamShred=4) | 5s=1397 | FEHP=4843 [S:4796/B:4848/G:4891] | SEHP=4642 | UltR=12.7m | ShredB=13%
    Items: Extra Health (T1), Melee Lifesteal (T1), Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Cultist Sacrifice (T3)
- **`late_25.6k` Traj #1:** Score=1.652 (Spi=1.67/Gun=1.64) | Cost=24,000 (+1,200 loss, +900 CultistDiv) | Sl=10 (Act=1) | W/V/S=12800/6400/4800 | DPS=387 (TeamShred=11) | 5s=1946 | FEHP=7056 [S:7105/B:7060/G:6991] | SEHP=6741 | UltR=16.5m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1:** Score=2.450 (Spi=2.45/Gun=2.45) | Cost=36,800 (+1,200 loss, +1,050 CultistDiv) | Sl=12 (Act=1) | W/V/S=19200/6400/11200 | DPS=695 (TeamShred=17) | 5s=3391 | FEHP=7816 [S:7794/B:7821/G:7833] | SEHP=7878 | UltR=18.1m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Enduring Speed (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Cultist Sacrifice (T3), Hunter's Aura (T3), Point Blank (T3), Mercurial Magnum (T4), Frenzy (T4)
- **`ultra_51.2k` Traj #1:** Score=3.218 (Spi=3.20/Gun=3.26) | Cost=46,400 (+4,400 loss, +1,150 CultistDiv) | Sl=12 (Act=1) | W/V/S=24000/11200/11200 | DPS=830 (TeamShred=24) | 5s=3942 | FEHP=11800 [S:11557/B:11808/G:12078] | SEHP=11297 | UltR=17.0m | ShredB=37%
    Items: Bullet Resist Shredder (T2), Battle Vest (T2), Swift Striker (T2), Spirit Snatch (T3), Spirit Resilience (T3), Berserker (T3), Hunter's Aura (T3), Point Blank (T3), Mercurial Magnum (T4), Colossus (T4), Crushing Fists (T4), Frenzy (T4)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Bullet Resilience (+Battle Vest) | -3.7% | binary | +3.9% | -9.4% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Return Fire | T2 vit | Bullet Resilience (+Battle Vest) | -4.0% | Gun:-6.9% | +3.2% | -8.4% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Bullet Resilience (+Battle Vest) | -4.5% | binary | +9.0% | -13.5% | +4.8k S | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Healbane | T2 vit | Bullet Resilience (+Battle Vest) | -4.7% | Sus:-3.2% | +5.3% | -11.5% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Majestic Leap | T3 vit | Cultist Sacrifice + Extra Stamina | -7.2% | binary | -13.6% | -0.3% | BREAKS 4.8k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Greater Expansion | T3 spi | Cultist Sacrifice + Extra Stamina | -7.9% | binary | -6.8% | -5.1% | BREAKS 4.8k W, +4.8k S | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Dispel Magic | T3 vit | Cultist Sacrifice + Extra Stamina | -8.1% | binary | -14.0% | +1.1% | BREAKS 4.8k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Stamina Mastery | T3 vit | Cultist Sacrifice + upg:Extra Stamina | -8.3% | binary | -11.8% | -5.1% | BREAKS 4.8k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Decay | T3 spi | Cultist Sacrifice + Extra Stamina | -8.7% | Sus:-6.7% | +1.2% | -7.9% | BREAKS 4.8k W, +4.8k S | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Warp Stone | T3 vit | Bullet Resilience | -8.7% | Gun:-13.1% | +1.5% | -11.9% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Metal Skin | T3 vit | Bullet Resilience | -10.2% | Gun:-12.3% | -5.5% | -2.6% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Toxic Bullets | T3 wea | Cultist Sacrifice + Extra Stamina | -10.7% | Sus:-9.6% | +0.5% | -10.8% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Superior Duration | T3 spi | Cultist Sacrifice + Extra Stamina | -10.8% | binary | -6.4% | -7.0% | BREAKS 4.8k W, +4.8k S | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Cultist Sacrifice + Extra Stamina | -11.3% | binary | -7.6% | -7.9% | BREAKS 4.8k W, +4.8k S | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Cultist Sacrifice + Extra Stamina | -12.4% | Spi:-12.3% | -13.8% | -4.9% | BREAKS 4.8k W | 0 | -4.51% (12.2%) | Skill-check parry cleanse |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Battle Vest | -1.4% | binary | -0.3% | -4.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Stamina Mastery | T3 vit | Enduring Speed | -1.6% | binary | +0.1% | +0.8% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Healbane | T2 vit | Battle Vest | -2.3% | Sus:-1.3% | +1.6% | -6.4% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Hunter's Aura + Cold Front (+Bullet Resist Shredder) | -2.4% | binary | -7.2% | -3.7% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Hunter's Aura + Cold Front (+Bullet Resist Shredder) | -3.0% | Sus:-2.0% | +1.5% | -6.0% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Slowing Hex | T2 spi | Cold Front | -3.4% | binary | -4.6% | -2.5% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Return Fire | T2 vit | Battle Vest | -3.8% | Gun:-4.7% | -1.3% | -3.4% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Hunter's Aura + Cold Front (+Bullet Resist Shredder) | -4.6% | Sus:-4.1% | +1.0% | -8.4% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Hunter's Aura + Cold Front (+Bullet Resist Shredder) | -4.6% | binary | -9.4% | -0.8% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Hunter's Aura + Cold Front (+Bullet Resist Shredder) | -4.9% | binary | -10.1% | -1.3% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Scourge | T4 spi | Spirit Resilience + Hunter's Aura | -5.4% | Spi:-3.7% | +16.2% | -13.8% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Warp Stone | T3 vit | Hunter's Aura + Cold Front (+Bullet Resist Shredder) | -5.8% | Gun:-4.8% | -10.2% | +0.3% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Superior Duration | T3 spi | Hunter's Aura | -5.9% | binary | -6.6% | -5.9% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Knockdown | T3 spi | Hunter's Aura + Cold Front (+Bullet Resist Shredder) | -6.7% | binary | -8.0% | -6.1% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Battle Vest + Hunter's Aura (+Bullet Resist Shredder) | -7.7% | Spi:-4.9% | -5.0% | -10.1% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Spellbreaker | T4 vit | Spirit Resilience + Hunter's Aura | -8.8% | Spi:-4.9% | -9.7% | -3.8% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Metal Skin | T3 vit | Battle Vest + Enduring Speed | -10.4% | Gun:-8.8% | -9.2% | +6.2% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Witchmail | T4 vit | Spirit Resilience + Hunter's Aura | -10.6% | Spi:-7.8% | -7.0% | -13.1% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Inhibitor | T4 vit | Spirit Resilience + Hunter's Aura | -11.9% | Gun:-6.6% | -7.4% | -13.4% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Focus Lens | T4 spi | Spirit Resilience + Hunter's Aura | -13.2% | Spi:-12.9% | +10.9% | -24.6% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Plated Armor | T4 vit | Spirit Resilience + Hunter's Aura | -13.2% | Gun:-2.7% | -11.3% | -9.3% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Crippling Headshot | T4 wea | Spirit Resilience + Hunter's Aura | -13.3% | Sus:-10.6% | +8.9% | -25.6% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Indomitable | T4 vit | Spirit Resilience + Hunter's Aura | -14.8% | binary | -10.6% | -15.3% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Spirit Resilience + Hunter's Aura | -16.1% | binary | -4.3% | -25.6% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Spirit Resilience + Hunter's Aura | -16.2% | binary | -10.9% | -17.5% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Spirit Resilience + Hunter's Aura | -16.8% | Spi:-15.6% | -4.7% | -23.4% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Spirit Resilience + Hunter's Aura | -17.0% | binary | -3.9% | -23.2% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Unstoppable | T4 vit | Spirit Resilience + Hunter's Aura | -17.8% | binary | -9.7% | -20.2% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Cursed Relic | T4 spi | Spirit Resilience + Hunter's Aura | -20.0% | binary | -5.6% | -26.4% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Ethereal Shift | T4 spi | Spirit Resilience + Hunter's Aura | -20.3% | binary | -5.6% | -26.8% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Spirit Resilience + Hunter's Aura | -20.3% | binary | -5.6% | -26.8% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Debuff Reducer | T2 vit | Greater Expansion (+Bullet Resist Shredder) | -1.6% | binary | +3.8% | +1.6% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Greater Expansion (+Bullet Resist Shredder) | -2.0% | Sus:-1.1% | +6.1% | -0.6% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Toxic Bullets | T3 wea | Greater Expansion | -3.8% | Sus:-3.3% | +7.3% | -4.6% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Greater Expansion | -3.9% | Sus:-2.8% | +8.0% | -2.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Return Fire | T2 vit | Greater Expansion (+Bullet Resist Shredder) | -4.3% | Gun:-1.1% | +3.1% | +1.4% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Greater Expansion (+Bullet Resist Shredder) | -4.7% | binary | +3.8% | -1.2% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Superior Duration | T3 spi | Greater Expansion | -5.0% | binary | +1.0% | -1.6% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Dispel Magic | T3 vit | Greater Expansion | -5.0% | binary | -2.4% | +2.6% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Stamina Mastery | T3 vit | Greater Expansion | -5.1% | binary | -2.9% | -1.7% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Greater Expansion | -5.8% | binary | -3.1% | +2.2% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Spellbreaker | T4 vit | Scourge | -5.8% | Spi:-4.0% | -21.6% | +9.3% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Inhibitor | T4 vit | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -5.8% | Gun:-10.3% | -3.0% | -7.9% | OK | 1600 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Plated Armor | T4 vit | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -6.1% | Gun:-5.4% | -6.8% | -1.1% | OK | 1600 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Warp Stone | T3 vit | Greater Expansion | -6.5% | Gun:-3.9% | -3.1% | +3.3% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Greater Expansion | -6.5% | Spi:-7.1% | -2.3% | -2.0% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Witchmail | T4 vit | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -6.7% | Spi:-0.1% | -3.0% | -11.1% | OK | 1600 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Knockdown | T3 spi | Greater Expansion | -6.7% | binary | -0.7% | -2.6% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Crippling Headshot | T4 wea | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -7.2% | Sus:-6.3% | +12.4% | -19.5% | OK | 1600 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Focus Lens | T4 spi | Scourge | -7.2% | Spi:-8.4% | -4.9% | -11.0% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Indomitable | T4 vit | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -9.4% | binary | -6.3% | -11.0% | OK | 1600 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -9.5% | binary | -1.6% | -18.4% | OK | 1600 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Metal Skin | T3 vit | Juggernaut (+Swift Striker) | -9.6% | Gun:-12.2% | +0.8% | -7.8% | OK | 800 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Divine Barrier | T4 vit | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -10.5% | binary | -6.1% | -13.1% | OK | 1600 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Phantom Strike | T4 vit | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -11.4% | binary | -0.6% | -18.2% | OK | 1600 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -11.7% | Spi:-7.2% | -1.3% | -18.6% | OK | 1600 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Unstoppable | T4 vit | Cultist Sacrifice + Juggernaut (+Enduring Speed) | -12.5% | binary | -5.7% | -15.5% | OK | 1600 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Cursed Relic | T4 spi | Scourge | -14.3% | binary | -19.0% | -12.9% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Ethereal Shift | T4 spi | Scourge | -14.6% | binary | -19.0% | -13.4% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -14.6% | binary | -19.0% | -13.4% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Scourge + upg:Debuff Reducer (+Battle Vest) | -1.1% | Spi:-0.9% | -24.1% | +13.3% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Healbane | T2 vit | Compress Cooldown | -2.0% | Sus:-1.3% | +3.1% | +1.0% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Witchmail | T4 vit | Scourge | -2.9% | Spi:-1.1% | -21.7% | -2.0% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Compress Cooldown | -3.6% | Gun:-2.2% | -0.0% | +3.6% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Slowing Hex | T2 spi | Compress Cooldown | -4.9% | binary | -0.7% | +0.1% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Plated Armor | T4 vit | Juggernaut + Compress Cooldown (+Enduring Speed) | -5.1% | Gun:-4.6% | -1.2% | +1.6% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Stamina Mastery | T3 vit | Fortitude + Compress Cooldown | -5.1% | binary | -0.4% | -5.3% | OK | 1600 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Dispel Magic | T3 vit | Fortitude + Compress Cooldown | -5.2% | binary | -0.0% | -1.8% | OK | 1600 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Majestic Leap | T3 vit | Fortitude + Compress Cooldown | -5.5% | binary | -0.6% | -1.7% | OK | 1600 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Superior Duration | T3 spi | Fortitude + Compress Cooldown | -5.9% | binary | +4.3% | -5.1% | OK | 1600 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Warp Stone | T3 vit | Fortitude + Compress Cooldown | -5.9% | Gun:-3.9% | -0.6% | +0.2% | OK | 1600 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Decay | T3 spi | Fortitude + Compress Cooldown | -6.3% | Sus:-5.7% | +10.5% | -6.2% | OK | 1600 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Toxic Bullets | T3 wea | Fortitude + Compress Cooldown | -6.6% | Sus:-6.3% | +9.5% | -8.2% | OK | 1600 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Knockdown | T3 spi | Fortitude + Compress Cooldown | -7.2% | binary | +1.8% | -6.3% | OK | 1600 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Fortitude + Compress Cooldown | -7.2% | Spi:-7.7% | +0.4% | -5.7% | OK | 1600 | -4.51% (12.2%) | Skill-check parry cleanse |
| Transcendent Cooldown | T4 spi | Compress Cooldown + Scourge (+Guardian Ward) | -7.8% | binary | -20.3% | -9.4% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Scourge | -8.5% | binary | -24.6% | -6.3% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Inhibitor | T4 vit | Scourge | -8.9% | Gun:-6.2% | -21.8% | -4.3% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Scourge | -9.1% | Sus:-8.7% | -5.6% | -11.0% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Focus Lens | T4 spi | Scourge | -9.3% | Spi:-11.6% | -7.5% | -10.6% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Indomitable | T4 vit | Scourge | -9.4% | binary | -24.5% | -3.4% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Metal Skin | T3 vit | Fortitude + Compress Cooldown | -11.1% | Gun:-6.9% | -4.6% | +6.3% | OK | 1600 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Unstoppable | T4 vit | Scourge + upg:Debuff Reducer (+Battle Vest) | -11.3% | binary | -24.1% | -5.7% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Silencer | T4 wea | Scourge | -11.4% | Spi:-12.6% | -20.1% | -8.8% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Scourge | -11.9% | binary | -19.5% | -11.3% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Cursed Relic | T4 spi | Scourge | -14.1% | binary | -21.5% | -12.0% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |
| Ethereal Shift | T4 spi | Scourge | -14.4% | binary | -21.5% | -12.3% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Scourge | -14.4% | binary | -21.5% | -12.3% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |