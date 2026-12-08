# Deadlock-Builder Experiment Log (Billy Patch 5044)

## Baseline: v7.3 Frozen Engine
### Already Implemented & Verified (Do NOT Redo)
- True 6v6 Encounter x Lobby matrix (`1v1 / 3v3 / 6v6`, 5 allies / 6 enemies) with AoE cleave scaling on Bashdown, Rising Ram, Chain Gang, Lifestrike, Blasted HP, and Healbane (`HealOnKill: 170`) while keeping Biquette single-target.
- Exact `.vdata` parsing from `heroes.json` (`level_info` deterministic soul-to-boon/AP curve, Chain Gang 175s base / -40s T2 CD, exact Bashdown/Blasted/Rising Ram stats).
- Shared-HP-bar piecewise integration for below-threshold Resilience + r0-only Combat Barrier math + FocusEHP saturation above 2.15x burst floor.
- 6v6 CC-lock physics mitigated by diminishing-stacked Status Resistance (`Debuff Reducer`, `Dispel Magic`, `Scourge`, `Spellbreaker`).
- Telegraphed-active baiting discounts on `Colossus` (0.40/0.24) and `Guardian Ward` (0.34 barrier).
- Live Eternus calibration: `Bashdown`-first skill order (87% Top-2% meta), 22% headshot share, tighter raw manual melee uptime, sub-linear LoS Chain Gang radius (`r**1.15`, single-counted).
- 6v6 teammate debuff & anti-heal overlap (`Bullet Resist Shredder`, `Mystic Vulnerability`, marginal anti-heal above baseline ally anti-heal), realistic `Decay` current-HP bleed (`4.2x`) and `Toxic Bullets` buildup (`4.2x`).
- 10-slot Walker constraint at `late_25.6k`, `ultra_51.2k` slot-liquidity horizon (weight 0.14), and 3-worker parallel VND solver (~48s wall time) with precompiled per-item stat delta cache (`_MAX_STAT_KEYS` / `_OVERRIDE_STAT_KEYS` must stay synced if new non-additive stats are added).

### Known Rules & Closed Traps
- NEVER touch or inspect the chronological Vault split (`validate_v7.py`). All empirical diagnostics must strictly slice `sorted_mids[:int(len(sorted_mids) * 0.60)]`.
- Do NOT tune Cobb-Douglas weights or minor constants to chase `<0.001` noise on Train; focus only on real game/statistical discrepancies that meaningfully improve builds against professional/Eternus players.
- Known trap items confirmed empirically on Train Joint-Multi-Item WPA: `Warp Stone` (-7.66%), `Fleetfoot` (-8.50%), `Slowing Bullets` (-5.30%), `Heroic Aura` (-4.04%), `Rapid Recharge` at 30m (-2.74%).

---
## Autonomous Audit Iterations

### Run `20261208_1035` (branch `auto-audit/20261208_1035`, initial tag `ckpt/20261208_1035_00_initial`)
- Baseline: `mean_pcorr=+0.0350 | 15m=+0.0412 22m=+0.0270 30m=+0.0394 cross_14.4k=+0.0403 cross_25.6k=+0.0271 | 8.1s`
