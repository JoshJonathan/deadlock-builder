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

#### Iter 1 — KEPT [ckpt/20261208_1035_01_kept] (physics_model, delta=+0.0014, min_split=-0.0013) | mean_pcorr=+0.0364 | 15m=+0.0399 22m=+0.0291 30m=+0.0396 cross_14.4k=+0.0444 cross_25.6k=+0.0289 | 7.9s
- **Files:** `data/billy_decision_dossier.md, src/heroes/billy.py, src/items_v4.py`
- **Change:** Fixed silent .vdata key bug on Lifestrike (LifestrikeHeal -> LifestealHeal) that zeroed out 100% of its healing, added exact .vdata boon scaling for Lifestrike/Healbane/boon-scaled barriers, and bounded Lifestrike melee-lifesteal procs by its 4.0s/6.0s cooldown.
- **Rationale:** Auditing every property lookup and scale_function in src/items_v4.py against Patch 5044 items.json uncovered a silent dead-code bug on Lifestrike (76.5% pick rate on Phantom+ Billy, empirically doubling self-healing/min from 179 to 358 at 22m on Train): items_v4.py queried it.prop("LifestrikeHeal") instead of the true .vdata key "LifestealHeal" (120 + 1.75/boon), returning 0.0 and causing the entire `if stats["lifestrike_flat_heal"] > 0:` branch in src/heroes/billy.py to never execute â€” zeroing out both flat heal and (35% + 0.5%/boon) melee lifesteal as well as Healing Tempo activation. The same audit also found that scale_function_healing_boon_scale and ELevelUpBoons scaling on Lifestrike, Healbane (170 + 3.0/boon), Weapon/Spirit Shielding, and Majestic Leap were dropped, and that Lifestrike's percentage melee lifesteal in billy.py was not bounded by its 4.0s/6.0s cooldown proc budget. Fixing this single coherent .vdata healing/boon-scaling flaw improves Train 5-fold OOF mean_pcorr from +0.0350 to +0.0364, improves Q4-Q1 lift and z-score in all 5/5 Train windows, passes 100-build aggregator parity (<1e-12), and eliminates severe under-scoring of pro Lifestrike builds.

### Manual Salvage (from timed-out `20261208_1300_iter01_error.patch`, cleaned)
- **Result:** `mean_pcorr=+0.0388 (+0.0024) | 15m=+0.0408 22m=+0.0324 30m=+0.0415 cross_14.4k=+0.0454 cross_25.6k=+0.0338`
- **Change:** Wired Deadlock Debuff Resistance (`StatusResistancePercent`) into slow resistance, enemy resist-shred linger, and enemy anti-heal duration, plus active uptime modeling for `Unstoppable` (`AbilityDuration / AbilityCooldown`).
- **Constraint:** Kept `cc_resist_util = 0.25 * status_resist_pct` (tested `0.55`, which double-counted and reduced Q4-Q1 lift on 4/5 Train OOF splits — do NOT raise `cc_resist_util`).

### v7.4-clean Merge (Post-Mortem Assembly from `20261208_1448`)
- **Kept Physics (`02_kept` + `03_kept` + `05_kept` + `.vdata` bug fixes from `01_kept` + trimmed `04_kept`):**
  - `Crushing Fists` piecewise 0-stack ramp integration + symmetric 6v6 ally resist-shred diminishing stacking.
  - Conditional/imbue/toggle leak fixes (`Mercurial Magnum` exact Base Bullet Damage + 1-clip cap, `Frenzy` below-50%-HP separation, `Blood Tribute` encounter-bounded drain, `Kinetic Dash`, permanent-only `map_speed_bonus`).
  - Live Eternus Patch 5044 `Rising Ram` T3 progression (maxed before 25.6k) + exact `level_info` AP curve interpolation.
  - `Cursed Relic` self-damage penalty sign fix, `Phantom Strike` SP scaling, `Dispel Magic` anti-heal-exempt post-purge heal, and trimmed `Indomitable` (`CooldownReductionOnProc` + conservative `ind_trig`).
- **Rejected (`01_kept` unconditional control weights & `04_kept` `Indomitable` inflation):**
  - Assigning large unconditional neutral utility (`move_silence_lock`, `enemy_disarm_sources`, `enemy_silence_sources`, inflated `control_proc_util`) to reactive binary counters (`Slowing Hex`, `Focus Lens`, `Knockdown`, `Silencer`) severely overfit Train (`+0.0063` Train vs `-0.0076` Vault) and pushed 0%-pick `Focus Lens` into core. Do NOT re-add unconditional utility multipliers for draft-dependent binary counters.
- **Validation (`v7_4-clean`):** Train 5-split mean `pcorr=+0.0446` (`Q4-Q1=+5.13%`), Vault 5-split mean `pcorr=+0.0371` (`Q4-Q1=+4.13%`, up on 5/5 Vault Q4-Q1 splits vs `00_initial`).

### Run `20261208_1803` (branch `auto-audit/20261208_1803`, initial tag `ckpt/20261208_1803_00_initial`, focus=`high`)
- Baseline: `mean_pcorr=+0.0458 | 15m=+0.0411 22m=+0.0428 30m=+0.0575 cross_14.4k=+0.0467 cross_25.6k=+0.0411 | 8.8s`

#### Iter 1 — AGENT STOPPED (Discretion)
- **Summary:** Completed high-level systemic audit across combat survivability physics, phase-dependent calibration, macro/farm tempo, and solver trajectory search; stopping with no code changes because none of the tested macro-level modifications produced a meaningful improvement over baseline (+0.0458 Train 5-fold OOF mean_pcorr).
- **Rationale:** A comprehensive high-level systemic audit of the combat model, calibration pipeline, macro/farm tempo, and trajectory beam search found no remaining macro-level structural flaw whose fix yields a genuine, high-impact improvement over the current v7.4-clean architecture on Train 5-fold OOF generalization or solver optimality. Specifically, four distinct first-principles systemic hypotheses were evaluated on the Train split (n=5,048 matches, Vault untouched) against baseline (mean_pcorr=+0.0458): (1) Scaling Chain Gang T1 focus resist by exact ult_avail*ult_phase_w*dur/window plus symmetric fight-duration saturation on ehp_sustained/ehp_focus regressed mean_pcorr to +0.0451 (-0.0007, 15m -0.0034) because removing the mid-game T1 resist cushion pushed normal 10k-soul 15m builds below the 6v6 surv_factor cliff; (2) Pure symmetric survival saturation alone (0.38 exponent above comfort_fehp and encounter-scaled comfort_sehp) still regressed mean_pcorr to +0.0456 (-0.0002; 30m +0.0020 offset by 15m -0.0018 and cross_25.6k -0.0014), confirming that Billy's survivability scaling in mid-game is genuinely predictive rather than an artifact; (3) Dynamically shifting lobby bullet_dmg_share by Train enemy W/(W+S) spend (55.1%->39.5%) plus Train-calibrated enemy_antiheal_mult (0.99->0.55) and self-contained interval HPS yielded only +0.0004 noise (mean_pcorr=+0.0462) while degrading 30m Q4-Q1 lift by -2.04% (+6.80%->+4.76%) because raw W/(W+S) item spend undercounts boon-scaled late-game gun and melee damage (empirical enemy bullet+melee kill share remains 51.9% at 30m); (4) Replacing sprint/OOC-regen econ_tempo with unresisted PvE wave/camp/Walker clear-speed DPS improved non-outcome Train NW_22m-NW_14m correlation (+0.0647->+0.0935, n=4,882) but left OOF mean_pcorr flat at +0.0457 (-0.0001). Finally, unconstrained single-checkpoint solver optimization confirmed that beam_search_trajectory already reaches 96.7%-102.6% of unconstrained per-checkpoint optima across all 5 checkpoints, and heroes.json confirmed only 7/65 heroes have non-zero innate/boon resists (~0% lobby mean). All files have been left untouched at the clean baseline to avoid marginal churn or Vault degradation.

### Run `20261208_1833` (branch `auto-audit/20261208_1833`, initial tag `ckpt/20261208_1833_00_initial`, focus=`low`)
- Baseline: `mean_pcorr=+0.0458 | 15m=+0.0411 22m=+0.0428 30m=+0.0575 cross_14.4k=+0.0467 cross_25.6k=+0.0411 | 9.1s`
