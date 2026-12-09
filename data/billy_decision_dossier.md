# Deadlock Patch 5044 Decision Dossier: Billy (Solver v7.2 — v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE)

## 1. v7.2 Physics Architecture (True 6v6 + CC-Lock + Shared-HP-Bar + Zero Vault Leakage)
- **True 6v6 Encounter Matrix & CC Physics:** Models `1v1 / 3v3 / 6v6` (5 allies / 6 enemies) with 6v6 CC-lock mitigated by Status Resistance, sub-linear LoS *Chain Gang* radius scaling, parsed `175s` ult cooldown, telegraphed-active baiting on `Colossus`/`Guardian Ward`, and realistic *Bashdown* charge ceilings.
- **Leak-Free Train-Only Calibration & 51.2k Horizon:** Calibrated strictly on Train (`v7_train_calibration.json`), with exact `heroes.json` `level_info` Boons/AP and a low-weight `51.2k` 12-slot horizon.

## 2. Phantom+ Meta Benchmarks Scored on Identical v7.2 Physics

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

## 3. Beam-Search Optimal Full-Game Trajectories by Archetype

### Archetype: `bashdown_tempo`
- **Optimal Ability Order (Exact 256-State AP DAG):** Rising Ram T1 (1 AP) -> Bashdown T1 (2 AP) -> Bashdown T2 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R1/CG1 @6AP]):** Score=0.474 (Spi=0.48/Gun=0.47) | Cost=4,800 | Sl=4 (Act=0) | W/V/S=1600/3200/0 | DPS=103 (TeamShred=-0) | 5s=562 | FEHP=2002 [S:1999/B:2002/G:2006] | SEHP=1950 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Enduring Speed (T2), Titanic Magazine (T2)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.259 (Spi=1.26/Gun=1.26) | Cost=13,600 (+800 loss) | Sl=8 (Act=1) | W/V/S=800/8000/4800 | DPS=212 (TeamShred=4) | 5s=1248 | FEHP=5992 [S:5956/B:5995/G:6028] | SEHP=5222 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Melee Lifesteal (T1), Close Quarters (T1), Cold Front (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.897 (Spi=1.89/Gun=1.91) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=1) | W/V/S=8000/11200/4800 | DPS=327 (TeamShred=15) | 5s=1711 | FEHP=9766 [S:9745/B:9772/G:9782] | SEHP=8585 | UltR=12.0m | ShredB=15%
    Items: Cold Front (T2), Battle Vest (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`late_25.6k` Traj #2:** Score=1.902 (Spi=1.91/Gun=1.90) | Cost=24,000 (+1,600 loss) | Sl=10 (Act=1) | W/V/S=6400/11200/6400 | DPS=320 (TeamShred=15) | 5s=1682 | FEHP=9913 [S:10004/B:9916/G:9798] | SEHP=8671 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.819 (Spi=2.77/Gun=2.92) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=8000/17600/11200 | DPS=446 (TeamShred=21) | 5s=2272 | FEHP=16158 [S:15655/B:16163/G:16750] | SEHP=14419 | UltR=12.0m | ShredB=15%
    Items: Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`end_38.4k` Traj #2:** Score=2.812 (Spi=2.78/Gun=2.88) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=8000/16000/12800 | DPS=466 (TeamShred=21) | 5s=2340 | FEHP=15418 [S:15109/B:15426/G:15774] | SEHP=13754 | UltR=12.0m | ShredB=15%
    Items: Bullet Resist Shredder (T2), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.793 (Spi=3.81/Gun=3.80) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=2) | W/V/S=6400/28800/12800 | DPS=439 (TeamShred=22) | 5s=2223 | FEHP=26323 [S:26865/B:26318/G:25681] | SEHP=22057 | UltR=22.1m | ShredB=9%
    Items: Battle Vest (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)

### Archetype: `chain_gang_initiator`
- **Optimal Ability Order (Exact 256-State AP DAG):** Bashdown T1 (1 AP) -> Bashdown T2 (3 AP) -> Rising Ram T1 (4 AP) -> Chain Gang T1 (5 AP) -> Bashdown T3 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Chain Gang T2 (15 AP) -> Chain Gang T3 (20 AP) -> Rising Ram T2 (22 AP) -> Rising Ram T3 (27 AP) -> Blasted T3 (32 AP)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R1/CG1 @6AP]):** Score=0.542 (Spi=0.55/Gun=0.54) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=800/2400/1600 | DPS=108 (TeamShred=0) | 5s=651 | FEHP=1968 [S:1981/B:1967/G:1952] | SEHP=1818 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Enduring Speed (T2)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R1/CG2 @17AP]):** Score=1.575 (Spi=1.61/Gun=1.56) | Cost=14,400 | Sl=8 (Act=1) | W/V/S=800/12000/1600 | DPS=159 (TeamShred=0) | 5s=878 | FEHP=7346 [S:7548/B:7340/G:7116] | SEHP=5744 | UltR=12.0m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Enduring Speed (T2), Bullet Resilience (T3), Spirit Resilience (T3)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R2/CG3 @24AP]):** Score=2.873 (Spi=2.89/Gun=2.88) | Cost=25,600 | Sl=10 (Act=1) | W/V/S=800/16800/8000 | DPS=271 (TeamShred=8) | 5s=1457 | FEHP=11260 [S:11302/B:11263/G:11205] | SEHP=9204 | UltR=22.1m | ShredB=0%
    Items: Extra Health (T1), Extended Magazine (T1), Cold Front (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Juggernaut (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl2/R3/CG3 @29AP]):** Score=4.659 (Spi=4.58/Gun=4.85) | Cost=38,400 | Sl=12 (Act=2) | W/V/S=3200/24000/11200 | DPS=345 (TeamShred=12) | 5s=1729 | FEHP=18461 [S:17763/B:18461/G:19300] | SEHP=15321 | UltR=22.1m | ShredB=0%
    Items: Cold Front (T2), Battle Vest (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Colossus (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=6.428 (Spi=6.50/Gun=6.42) | Cost=49,600 (+1,600 loss) | Sl=12 (Act=2) | W/V/S=6400/27200/16000 | DPS=488 (TeamShred=35) | 5s=2417 | FEHP=26106 [S:27034/B:26078/G:25043] | SEHP=21695 | UltR=22.1m | ShredB=6%
    Items: Enchanter's Emblem (T2), Greater Expansion (T3), Spirit Snatch (T3), Superior Cooldown (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Scourge (T4), Colossus (T4), Juggernaut (T4), Spellbreaker (T4)

### Archetype: `close_range_duelist`
- **Optimal Ability Order (Exact 256-State AP DAG):** Bashdown T1 (1 AP) -> Bashdown T2 (3 AP) -> Bashdown T3 (8 AP) -> Chain Gang T1 (9 AP) -> Rising Ram T1 (10 AP) -> Blasted T1 (11 AP) -> Blasted T2 (13 AP) -> Rising Ram T2 (15 AP) -> Rising Ram T3 (20 AP) -> Blasted T3 (25 AP) -> Chain Gang T2 (27 AP) -> Chain Gang T3 (32 AP)
- **`early_4.8k` Traj #1 (Skills[B2/Bl0/R0/CG0 @6AP]):** Score=0.437 (Spi=0.44/Gun=0.43) | Cost=4,800 | Sl=4 (Act=1) | W/V/S=1600/800/2400 | DPS=107 (TeamShred=1) | 5s=675 | FEHP=1737 [S:1754/B:1737/G:1718] | SEHP=1768 | UltR=12.0m | ShredB=6%
    Items: Spirit Strike (T1), Extra Health (T1), Cold Front (T2), Stalker (T2)
- **`mid_14.4k` Traj #1 (Skills[B3/Bl2/R2/CG1 @17AP]):** Score=1.141 (Spi=1.12/Gun=1.18) | Cost=14,400 | Sl=7 (Act=1) | W/V/S=4800/4800/4800 | DPS=245 (TeamShred=6) | 5s=1382 | FEHP=5509 [S:5193/B:5507/G:5892] | SEHP=5080 | UltR=12.0m | ShredB=18%
    Items: Extra Health (T1), Extra Stamina (T1), Cold Front (T2), Stalker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Hunter's Aura (T3)
- **`late_25.6k` Traj #1 (Skills[B3/Bl2/R3/CG1 @24AP]):** Score=1.746 (Spi=1.75/Gun=1.75) | Cost=25,600 | Sl=10 (Act=2) | W/V/S=6400/8000/11200 | DPS=362 (TeamShred=9) | 5s=1922 | FEHP=9718 [S:9951/B:9718/G:9440] | SEHP=8720 | UltR=12.0m | ShredB=18%
    Items: Extra Health (T1), Extra Stamina (T1), Cold Front (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Scourge (T4)
- **`end_38.4k` Traj #1 (Skills[B3/Bl3/R3/CG2 @29AP]):** Score=2.452 (Spi=2.42/Gun=2.52) | Cost=36,800 (+1,600 loss) | Sl=12 (Act=1) | W/V/S=9600/16000/11200 | DPS=445 (TeamShred=14) | 5s=2268 | FEHP=15291 [S:14757/B:15299/G:15919] | SEHP=14345 | UltR=12.0m | ShredB=24%
    Items: Bullet Resist Shredder (T2), Debuff Reducer (T2), Enchanter's Emblem (T2), Stalker (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Juggernaut (T4)
- **`ultra_51.2k` Traj #1 (Skills[B3/Bl3/R3/CG3 @32AP]):** Score=3.060 (Spi=3.01/Gun=3.15) | Cost=48,000 (+3,200 loss) | Sl=12 (Act=1) | W/V/S=11200/25600/11200 | DPS=477 (TeamShred=15) | 5s=2381 | FEHP=22816 [S:22199/B:22830/G:23531] | SEHP=23044 | UltR=17.0m | ShredB=20%
    Items: Bullet Resist Shredder (T2), Swift Striker (T2), Spirit Snatch (T3), Bullet Resilience (T3), Spirit Resilience (T3), Escalating Resilience (T3), Hunter's Aura (T3), Point Blank (T3), Scourge (T4), Inhibitor (T4), Juggernaut (T4), Spellbreaker (T4)

## 5. Pinned Dual-Column Binary Utility Opportunity-Cost Matrix

### Swap Costs into `bashdown_tempo` @ `mid_14.4k` (14,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Enchanter's Emblem | -2.2% | binary | +0.4% | -4.8% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Enchanter's Emblem | -4.2% | Sus:-2.6% | +1.8% | -8.5% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Slowing Hex | T2 spi | Cold Front | -4.5% | binary | -7.3% | -3.0% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Return Fire | T2 vit | Bullet Resilience (+Battle Vest) | -5.8% | Gun:-8.4% | +3.0% | -8.6% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Dispel Magic | T3 vit | Enchanter's Emblem + Cold Front | -7.1% | binary | -13.7% | -2.9% | BREAKS 4.8k S | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Greater Expansion | T3 spi | Enchanter's Emblem + Cold Front | -7.3% | binary | -6.1% | -9.3% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Decay | T3 spi | Enchanter's Emblem + Cold Front | -8.0% | Sus:-6.4% | +2.1% | -12.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Majestic Leap | T3 vit | Bullet Resilience + Cold Front (+Bullet Resist Shredder) | -8.3% | binary | +0.5% | -14.0% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Bullet Resilience + Cold Front (+Bullet Resist Shredder) | -9.1% | Gun:-11.5% | +0.3% | -10.8% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Stamina Mastery | T3 vit | Bullet Resilience + Enchanter's Emblem (+Battle Vest) | -9.8% | binary | +1.8% | -19.3% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Superior Duration | T3 spi | Bullet Resilience + Cold Front (+Battle Vest) | -9.9% | binary | -2.2% | -13.8% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Metal Skin | T3 vit | Bullet Resilience + Cold Front (+Bullet Resist Shredder) | -10.6% | Gun:-10.6% | -6.8% | -1.8% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Knockdown | T3 spi | Enchanter's Emblem + Cold Front | -10.8% | binary | -6.9% | -12.4% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Bullet Resilience + Enchanter's Emblem (+Battle Vest) | -11.8% | Spi:-10.6% | +2.4% | -19.2% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Toxic Bullets | T3 wea | Enchanter's Emblem + Cold Front | -12.4% | Sus:-11.6% | -5.7% | -15.2% | BREAKS 4.8k S | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |

### Swap Costs into `bashdown_tempo` @ `late_25.6k` (25,600 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| Debuff Reducer | T2 vit | Battle Vest | +0.0% | binary | -0.2% | -1.3% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| Healbane | T2 vit | Battle Vest | -2.4% | Sus:-1.5% | +1.5% | -6.6% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Hunter's Aura | -3.3% | binary | -5.9% | -5.6% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Return Fire | T2 vit | Battle Vest | -3.7% | Gun:-4.7% | -1.3% | -3.4% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Decay | T3 spi | Hunter's Aura | -4.4% | Sus:-3.5% | +2.6% | -7.5% | OK | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Superior Duration | T3 spi | Hunter's Aura | -4.5% | binary | -5.1% | -4.1% | OK | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Toxic Bullets | T3 wea | Hunter's Aura + Stalker (+Bullet Resist Shredder) | -4.7% | Sus:-4.2% | -0.9% | -7.4% | OK | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Scourge | T4 spi | Hunter's Aura + Spirit Resilience | -4.7% | Spi:-2.6% | +15.8% | -12.2% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Dispel Magic | T3 vit | Stalker + Spirit Resilience (+Swift Striker) | -5.0% | binary | +3.0% | -9.8% | OK | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Slowing Hex | T2 spi | Stalker | -5.0% | binary | -7.0% | -1.1% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Stamina Mastery | T3 vit | Hunter's Aura + Battle Vest (+Bullet Resist Shredder) | -6.7% | binary | -4.7% | -11.8% | OK | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Majestic Leap | T3 vit | Hunter's Aura + Battle Vest (+Bullet Resist Shredder) | -7.0% | binary | -4.9% | -8.0% | OK | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Hunter's Aura + Battle Vest (+Bullet Resist Shredder) | -7.1% | Gun:-8.9% | -4.9% | -5.5% | OK | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Spellbreaker | T4 vit | Hunter's Aura + Spirit Resilience | -7.8% | Spi:-3.5% | -8.3% | -2.9% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Knockdown | T3 spi | Hunter's Aura | -7.9% | binary | -6.6% | -7.5% | OK | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Hunter's Aura + Battle Vest (+Bullet Resist Shredder) | -8.2% | Spi:-5.1% | -3.9% | -11.9% | OK | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Witchmail | T4 vit | Hunter's Aura + Spirit Resilience | -9.7% | Spi:-5.7% | -3.6% | -13.7% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Metal Skin | T3 vit | Hunter's Aura + Battle Vest (+Bullet Resist Shredder) | -10.6% | Gun:-10.6% | -10.0% | +2.3% | OK | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Unstoppable | T4 vit | Hunter's Aura + Spirit Resilience | -11.0% | binary | -6.4% | -15.8% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Inhibitor | T4 vit | Hunter's Aura + Spirit Resilience | -12.0% | Gun:-7.4% | -6.4% | -14.7% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Focus Lens | T4 spi | Hunter's Aura + Spirit Resilience | -12.8% | Spi:-12.0% | +11.5% | -24.2% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Crippling Headshot | T4 wea | Hunter's Aura + Spirit Resilience | -13.2% | Sus:-10.5% | +7.3% | -24.4% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Plated Armor | T4 vit | Hunter's Aura + Spirit Resilience | -13.2% | Gun:-3.5% | -10.0% | -10.8% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Indomitable | T4 vit | Hunter's Aura + Spirit Resilience | -13.3% | binary | -8.8% | -14.6% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Transcendent Cooldown | T4 spi | Hunter's Aura + Spirit Resilience | -13.8% | binary | -0.6% | -23.7% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Hunter's Aura + Spirit Resilience | -15.1% | binary | -8.7% | -17.2% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Silencer | T4 wea | Hunter's Aura + Spirit Resilience | -16.2% | Spi:-14.7% | -4.6% | -22.4% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Phantom Strike | T4 vit | Hunter's Aura + Spirit Resilience | -16.7% | binary | -0.6% | -24.9% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Hunter's Aura + Spirit Resilience | -20.0% | binary | -5.1% | -26.4% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Hunter's Aura + Spirit Resilience | -20.0% | binary | -5.1% | -26.4% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Hunter's Aura + Spirit Resilience | -21.9% | binary | -10.2% | -26.4% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `bashdown_tempo` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Scourge** | T4 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Spellbreaker | T4 vit | Scourge + upg:Debuff Reducer (+Bullet Resist Shredder) | -1.9% | Spi:-1.0% | -16.2% | +10.0% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Healbane | T2 vit | Debuff Reducer | -2.1% | Sus:-1.2% | +2.2% | -5.8% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Greater Expansion | T3 spi | Point Blank + Debuff Reducer | -3.5% | binary | -9.7% | -5.2% | OK | 1600 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Unstoppable | T4 vit | Juggernaut + upg:Debuff Reducer (+Enduring Speed) | -3.7% | binary | +1.3% | -11.1% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Witchmail | T4 vit | Scourge | -4.1% | Spi:-2.6% | -17.4% | -0.3% | OK | 0 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Return Fire | T2 vit | Debuff Reducer | -4.3% | Gun:-2.9% | -0.7% | -3.5% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Inhibitor | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -4.8% | Gun:-9.4% | +2.0% | -11.8% | OK | 0 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Plated Armor | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -5.1% | Gun:-4.7% | -1.4% | -5.4% | OK | 0 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Slowing Hex | T2 spi | Debuff Reducer | -5.5% | binary | -1.2% | -6.6% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Toxic Bullets | T3 wea | Point Blank + Debuff Reducer | -5.5% | Sus:-5.1% | -0.7% | -9.0% | OK | 1600 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Dispel Magic | T3 vit | Point Blank + Debuff Reducer | -5.8% | binary | -9.8% | +0.5% | OK | 1600 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Indomitable | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -6.6% | binary | -0.4% | -12.2% | OK | 0 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Decay | T3 spi | Point Blank + Debuff Reducer | -6.8% | Sus:-5.8% | -2.1% | -7.4% | OK | 1600 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Focus Lens | T4 spi | Scourge | -7.1% | Spi:-8.1% | -3.6% | -12.7% | OK | 0 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Superior Duration | T3 spi | Point Blank + Debuff Reducer | -7.1% | binary | -8.8% | -4.4% | OK | 1600 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Stamina Mastery | T3 vit | Juggernaut + Cold Front (+Bullet Resist Shredder) | -7.4% | binary | +0.7% | -17.9% | OK | 1600 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Crippling Headshot | T4 wea | Debuff Reducer + Juggernaut (+Enduring Speed) | -7.4% | Sus:-6.8% | +12.2% | -21.8% | OK | 0 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Transcendent Cooldown | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -7.6% | binary | +2.4% | -19.3% | OK | 0 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Divine Barrier | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -7.9% | binary | -0.3% | -14.8% | OK | 0 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Majestic Leap | T3 vit | Point Blank + Debuff Reducer | -8.4% | binary | -10.4% | -4.1% | OK | 1600 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Juggernaut + Cold Front (+Enduring Speed) | -8.7% | Gun:-11.8% | -4.7% | -11.9% | OK | 800 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Counterspell | T3 vit | Point Blank + Debuff Reducer | -8.8% | Spi:-9.1% | -9.5% | -7.8% | OK | 1600 | -4.51% (12.2%) | Skill-check parry cleanse |
| Knockdown | T3 spi | Point Blank + Debuff Reducer | -9.8% | binary | -10.4% | -7.5% | OK | 1600 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Phantom Strike | T4 vit | Debuff Reducer + Juggernaut (+Enduring Speed) | -10.0% | binary | +6.3% | -21.8% | OK | 0 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Silencer | T4 wea | Debuff Reducer + Juggernaut (+Enduring Speed) | -11.2% | Spi:-7.0% | +0.5% | -20.7% | OK | 0 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Metal Skin | T3 vit | Point Blank + Debuff Reducer | -11.9% | Gun:-7.9% | -13.1% | +3.0% | OK | 1600 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Ethereal Shift | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -14.2% | binary | +0.1% | -23.6% | OK | 0 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -14.2% | binary | +0.1% | -23.6% | OK | 0 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Debuff Reducer + Juggernaut (+Enduring Speed) | -16.2% | binary | -5.2% | -23.6% | OK | 0 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |

### Swap Costs into `chain_gang_initiator` @ `end_38.4k` (38,400 base souls)
| Utility Item | T/Cat | Best Pinned Swap | Neutral Δ | Trigger Lobby Δ | DPS Δ | FocusEHP Δ | 4.8k BP | +Loss | CtrlWPA (Pick) | Matchup Role |
|---|---|---|---|---|---|---|---|---|---|---|
| **Debuff Reducer** | T2 vit | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | -0.73% (17.9%) | Cheap passive 25% status/CC resistance |
| **Greater Expansion** | T3 spi | *(already in core)* | 0.0% | CORE | 0.0% | 0.0% | OK | 0 | +1.89% (29.4%) | Global +30% range/radius across all abilities + 10% TechResist |
| Healbane | T2 vit | Battle Vest | -1.1% | Sus:-0.3% | +3.6% | -5.3% | OK | 0 | +0.58% (29.0%) | Cheap AoE -35% anti-heal + 170 HealOnKill in 6v6 brawls |
| Dispel Magic | T3 vit | Superior Cooldown + Battle Vest (+Stalker) | -1.8% | binary | +6.7% | +0.7% | +4.8k W | 0 | +1.57% (23.3%) | Cleanse silences/roots/anti-heal + 250 heal + 2m/s |
| Spellbreaker | T4 vit | Superior Cooldown + Battle Vest + upg:Debuff Reducer | -2.1% | Spi:+4.3% | -6.9% | +8.4% | OK | 0 | +0.41% (11.7%) | 18% Spirit Resist + 25% Status Resist + 65% burst nuke block (9s CD) |
| Superior Duration | T3 spi | Superior Cooldown + Battle Vest (+Stalker) | -2.3% | binary | +11.3% | -2.9% | +4.8k W | 0 | low-n (0.0%) | Global +28% ability/item duration + 8% Bullet Resist |
| Witchmail | T4 vit | Superior Cooldown + Colossus (+Stalker) | -2.4% | Spi:+0.8% | +10.1% | -10.4% | +4.8k W | 400 | +0.44% (5.2%) | 22% Spirit Resist + -4s ability CD per >=75 spirit hit |
| Scourge | T4 spi | Cold Front + Colossus | -2.4% | Spi:-1.5% | +19.9% | -11.1% | OK | 1200 | +1.72% (10.1%) | Active +40% Spirit Resist + 20% Status Resist + AoE % max-HP aura |
| Return Fire | T2 vit | Battle Vest | -3.0% | Gun:-4.1% | -0.2% | -2.9% | OK | 0 | -5.04% (2.8%) | 6.5s reflect 65% bullet / 25% spirit damage + 10% Bullet Resist |
| Toxic Bullets | T3 wea | Superior Cooldown | -3.0% | Sus:-2.7% | +10.2% | -2.8% | +4.8k W | 0 | low-n (0.0%) | -40% gun anti-heal + % max-HP bleed vs tanks |
| Decay | T3 spi | Superior Cooldown + Battle Vest (+Stalker) | -3.8% | Sus:-3.2% | +18.6% | -6.5% | +4.8k W | 0 | low-n (0.0%) | -55% targeted anti-heal + 1.95%/s current-HP bleed |
| Stamina Mastery | T3 vit | Superior Cooldown + Battle Vest (+Stalker) | -4.1% | binary | +6.0% | -6.6% | +4.8k W | 0 | low-n (0.0%) | +2 Stamina, +18% stamina CDR, extra air jump/dash + skillshot evasion |
| Unstoppable | T4 vit | Superior Cooldown + Battle Vest + upg:Debuff Reducer | -4.4% | binary | -4.9% | -2.3% | OK | 0 | -2.36% (7.9%) | 5.5s preemptive CC/silence immunity during Chain Gang engage |
| Slowing Hex | T2 spi | Battle Vest | -4.6% | binary | -1.0% | -6.2% | OK | 0 | -0.09% (39.3%) | Active dash/movement-ability mute to trap targets in Chain Gang |
| Majestic Leap | T3 vit | Superior Cooldown + Battle Vest (+Stalker) | -4.6% | binary | +5.8% | -3.5% | +4.8k W | 0 | low-n (0.0%) | Macro flank engage + high-ground LoS holding + barrier |
| Warp Stone | T3 vit | Superior Cooldown + Battle Vest (+Stalker) | -4.7% | Gun:-5.1% | +5.8% | -1.3% | +4.8k W | 0 | -1.73% (8.8%) | 11m blink + 30% Bullet Resist for 6s (-7.66% 22m JointAME!) |
| Knockdown | T3 spi | Superior Cooldown + Battle Vest (+Stalker) | -4.9% | binary | +8.0% | -6.4% | +4.8k W | 0 | low-n (0.0%) | Long-range stun & anti-air grounding (Vindicta/Talon/Lash/Seven) |
| Counterspell | T3 vit | Superior Cooldown + Battle Vest (+Stalker) | -5.4% | Spi:-4.0% | +7.1% | -6.9% | +4.8k W | 0 | -4.51% (12.2%) | Skill-check parry cleanse |
| Transcendent Cooldown | T4 spi | Cold Front + Escalating Resilience + upg:Superior Cooldown | -6.4% | binary | -10.2% | -5.6% | OK | 1200 | low-n (0.0%) | Global 25% ability CDR + 25% item CDR (Colossus/Scourge/Kevlar) |
| Metal Skin | T3 vit | Superior Cooldown + Battle Vest (+Stalker) | -6.6% | Gun:-4.5% | +3.2% | +5.0% | +4.8k W | 0 | -5.25% (6.1%) | 5s bullet immunity (with -1.5m/s move & -20% dash penalty) |
| Plated Armor | T4 vit | Escalating Resilience + Colossus (+Stalker) | -7.4% | Gun:-3.2% | -1.6% | -9.4% | OK | 800 | +0.77% (16.5%) | 30% bullet deflection + 50% on-hit proc block (cuts Toxic Bullets) |
| Indomitable | T4 vit | Superior Cooldown + Colossus (+Stalker) | -7.4% | binary | +4.0% | -10.4% | +4.8k W | 400 | -0.24% (2.3%) | Auto-cleanse next stun/silence/root + 325(+2*SP) barrier + 10% B/S res |
| Divine Barrier | T4 vit | Escalating Resilience + Colossus (+Stalker) | -9.1% | binary | -0.2% | -16.8% | OK | 800 | low-n (0.0%) | Cleanse + 600 combat barrier + 2.75m/s + 10% range |
| Inhibitor | T4 vit | Escalating Resilience + Colossus (+Stalker) | -9.4% | Gun:-11.2% | +2.2% | -16.6% | OK | 800 | low-n (0.0%) | -30% ALL outgoing enemy damage & -40% anti-heal |
| Crippling Headshot | T4 wea | Escalating Resilience + Colossus (+Stalker) | -10.3% | Sus:-9.8% | +22.6% | -24.0% | +4.8k W | 800 | +0.02% (6.4%) | -16% Bullet/Spirit shred + -40% anti-heal on headshot |
| Silencer | T4 wea | Escalating Resilience + Colossus (+Stalker) | -12.0% | Spi:-10.4% | +7.6% | -22.3% | +4.8k W | 800 | low-n (0.0%) | 4s on-hit bullet Silence vs caster hyper-carries |
| Focus Lens | T4 spi | Cold Front + Colossus | -12.5% | Spi:-14.1% | +8.7% | -22.7% | OK | 1200 | low-n (0.0%) | 4.5s Silence + 35% delayed dmg amp + -9% SRes + -30 enemy SP |
| Phantom Strike | T4 vit | Cold Front + Colossus | -13.0% | binary | -1.5% | -21.7% | OK | 1200 | -0.78% (5.8%) | 25m teleport + anti-air pull-down + 3s Disarm & 40% slow |
| Ethereal Shift | T4 spi | Cold Front + Colossus | -17.2% | binary | -7.0% | -24.3% | OK | 1200 | low-n (0.0%) | 4.0s invulnerable stall + 30% Spirit Resist / 3m/s exit buff |
| Refresher | T4 spi | Cold Front + Colossus | -17.2% | binary | -7.0% | -24.3% | OK | 1200 | low-n (0.0%) | Double Chain Gang + double Rising Ram/Bashdown full reset |
| Cursed Relic | T4 spi | Cold Front + Colossus | -18.5% | binary | -12.0% | -24.3% | OK | 1200 | low-n (0.0%) | 3.25s Interrupt + Silence + Disarm + Item Mute + -25% outgoing dmg |