# Deadlock Builder (Billy, Patch 5044) — v9.0 Dev State & Roadmap

## 1. Hard Engineering Invariants (Never Violate)
- **Zero Data Leakage:** All calibration and validation stay strictly on Train (`v7_train_calibration.json`, `v9_train_time_curve.json`, `n=5,048` matches). Never touch Vault.
- **Train OOF Gate Baseline:** `python src\eval_train_gate.py` must stay green (`mean_pcorr = +0.0469` [up from `+0.0462` pre-Phase 2C] | `15m=+0.0407`, `22m=+0.0432`, `30m=+0.0604`, `cross_14.4k=+0.0470`, `cross_25.6k=+0.0432`).
- **Parity & Legality:**
  - Any pure performance refactor must pass `<1e-12` numerical parity against pre-edit outputs.
  - Slot legality: `8 -> 9 -> 10 -> 11 -> 12` flex unlocks (Stage 1 checkpoints fixed to `8/8/10/12/12`; Stage 2 enforces exact flex unlock minutes).
  - Zero rebuys, zero duplicate items in exported builds, no upstream+downstream component held simultaneously (branching sibling upgrades are legal).
  - Tooltips in `data/assets/items.json` are authoritative via `tooltip_sections` (`innate_keys`, `passive_keys`, `active_keys`); raw `.vdata` `properties` contain unused leftover keys (e.g., `BonusAbilityCharges` on `Cultist Sacrifice` is unused).
- **Evidence Discipline:** Only keep physics changes that are verified Patch 5044 data bugs or pass `eval_train_gate.py` + behavioral/discoverability ablations. Keep synthetic buff discoverability tests in the toolbelt to catch optimizer/objective blind spots.

## 2. Architecture & Current v9.0 Milestone Baseline
- **Two-Stage Engine (`src/solver.py` + `src/timeline.py`):**
  - **Stage 1:** 5-checkpoint forward-only beam search (`8/8/10/12/12` slots) solving 36-level Unlock+AP order and generating seeds (`stage1_best`, `stage1_alt`) across 5 parallel workers (`bashdown_tempo`, `chain_gang_initiator`, `close_range_duelist`, `bashdown_tempo@spirit_skew`, `bashdown_tempo@gun_skew`).
  - **Stage 2 (`src/timeline.py`):** Full-horizon continuous-time (`1..42m`) action-plan optimizer (`Bundle`, `Split`, `Move`, `Swap`, `ChainSwap`, `Append`) seeded with Stage 1 + `Monster Rounds -> Cultist Sacrifice` econ basin. Uses lossless `_prefix_for` resume (`v_exec_min[i-1]`), lossless `owned_mask` stat cache, and `200g` fractional-boon soul buckets (`exact_grid_err=0`, `midpoint_err=0.00403`).
- **Key Baseline Numbers (v9.0):**
  - **Full 5-worker wall time:** `181.65s` (Stage 1 CPU: `662s` [`restarts 272.3s`, `polish_local 348.8s`, `buy-order DP 40.8s`]; Stage 2 CPU: `109.3s` [`14.3–33.3s` per worker]).
  - **Hot-path profile (Stage 2, 1 round):** `BillyCombatModel.evaluate_build` = `76.5%` (`24.66s / 32.36s`), calling `_k1` `7.56M` times and `_ds_keep` `2.36M` times.
  - **`bashdown_tempo` (Balanced):** `J=0.9929` (`raw=1.0065`, `pres=-0.0136`), `18` trips `(5,5,3,5)`, `farm_loss=1706g`, `sell_loss=1600g` (`3` sells, `0` rebuys), `4.8k=(6791, 12429, 17094)`, `0-38.4k` curve `0.0910` (`+8.0%` vs `Phantom_Cluster0_Bashdown` `0.0842`, `+5.1%` vs `Phantom_Cluster1_Brawler` `0.0866`).
  - **Exports:** `data/billy_decision_dossier.md` (`54.9 KB`), `data/billy_ingame_builds.md` (`17.7 KB`, 0 duplicates).
- **Phase 1 Measured Baselines (`8821b99`, `d507da7`, `cee1ef0`, `dfb979a` — Zero Physics Changes):**
  - **Train OOF Gate (`src/eval_train_gate.py`):** `7.24s -> 5.4s` (`mean_pcorr=+0.0462` unchanged; `BillyCombatModel.evaluate_build` down to `2.46s` cumtime over `21,355` calls).
  - **1A Standalone `BillyCombatModel.evaluate_build` (32,000 evals):** `3.871s` (`8,266/s`) `-> 3.098s` (`10,329/s`, `1.25x`; `max_rel=4.194e-16` / 1 ULP, `0` detail mismatches).
  - **1A Standalone Stage 2 `optimize_action_plan` (3 rounds, 3 seeds, `386,342` unique evals):** `65.971s -> 46.067s` unprofiled (`1.43x`; exact `0.000e+00` parity & identical visit plan; total calls `43.05M -> 23.26M`). Full 5-worker `src/solver.py` wall time has not yet been re-measured post-Phase 1.
  - **1B Reporting & Shared-Baseline `J` Smoke Test:** Removed legacy `evaluate_path_continuous_curves` re-sorts when Stage 2 runs; added `slice_visit_log_by_checkpoints`, `format_phase_visits`, and `score_plans_shared_baseline` (`cultist_seed` `J_32m=0.9485 / J_42m=0.9518` vs `Phantom_Cluster0_Bashdown` `0.9037 / 0.8948` and `Phantom_Cluster1_Brawler` `0.9268 / 0.9166`); cleared stale `v7.3` & `v9_timeline_calibration.json` labels.
  - **1C Audit Harness (`python scripts/audit_v9.py --rounds 1`):** `45.1s` wall | `33/33` prefix-resume mutations `0.000e+00` | `4/4` builds legal (`0` rebuys) | `0` export dupes | `5/5` synthetic buff discoverability PASS (`Cultist Sacrifice @16m`, `Point Blank @14m`, `Transcendent Cooldown @23m`, `Dispel Magic @16m`, `Plated Armor @23m`).
- **Phase 2 Final Full-Solver Baseline (`ddf85df` ? Frozen Target for Phase 3):**
  - **Full 5-worker wall time:** `133.14s` | Stage 1 CPU: `529.30s` (`restarts 219.40s` + `polish_local 277.22s` + `buy-order DP 32.68s`, **88.5% of compute**) | Stage 2 CPU: `68.86s` (`bashdown_tempo 20.1s`, `chain_gang_initiator 9.4s`, `close_range_duelist 7.2s`, `spirit_skew 16.0s`, `gun_skew 16.2s`).
  - **Shared-Baseline `bashdown_tempo` vs Meta:** `J_32m=0.9392 / J_42m=0.9405` (`+14.8% / +15.6%` vs `Phantom_Cluster0_Bashdown` `0.8178 / 0.8137`; `+11.5% / +12.6%` vs `Phantom_Cluster1_Brawler` `0.8421 / 0.8352`).
  - **Per-worker Stage 2 runs (self-normalized `J` ? do NOT compare across changed seed sets; always use `score_plans_shared_baseline` against `ddf85df` visits):** `bashdown_tempo` `J=0.9748` (`18` trips, `4` sells), `chain_gang_initiator` `J=0.9618` (`19` trips, `0` sells), `close_range_duelist` `J=0.9686` (`18` trips, `4` sells, `0` Cultist), `spirit_skew` `J=0.9751` (`+0.2% J_32m / +0.6% J_42m` vs Blind), `gun_skew` `J=0.9882` (`+5.4% J_32m / +5.3% J_42m` vs Blind). All 5 workers spend `4,000g?4,800g` by `7?8m` (`0` lane floats).
  - **Gates on `ddf85df`:** `eval_train_gate.py` `mean_pcorr=+0.0469` (`0.046906`, `5.7s`); `audit_v9.py --strict-lane-float` `PASS` (`33/33` prefix parity `0.000e+00`, `0/4` lane-float flags, `5/5` discoverability, `0` export dupes, `49.3s`).
  - **Phase 4 Gameplay Note:** `gun_skew` bought `Cultist Sacrifice` at `29m` (`+141g` div, likely Boon combat buff); review during Phase 4A.

## 3. Repo Map
- `src/timeline.py` — Continuous-time `1..42m` evaluator, action-plan optimizer, and Stage 1 <-> Stage 2 bridge helpers.
- `src/solver.py` — Stage 1 beam search, 5-worker orchestration, Meta benchmarks, Section 5 swap matrix, dossier & build-editor exports.
- `src/heroes/billy.py` — 6v6 encounter physics (`BillyCombatModel.evaluate_build`).
- `src/items_v4.py` — Item parsing (`tooltip_sections`), stat aggregation, explicit passives (`105` modeled / `144` pool).
- `src/eval_train_gate.py` — Leak-free 5-fold Train OOF validation gate.
- `scripts/audit_v9.py` — Standalone v9.0 invariant (prefix parity, legality, export dupes, `2..7m` lane-float detector) & 5-family synthetic buff discoverability harness.

## 4. Ordered Roadmap & Open Issues

### Phase 1: Fast Feedback Loop & Honest Instrumentation (DONE — Zero Physics Changes)
- [x] **1A. Lossless compute speedups:** Hoist loop-invariant math & inline `_k1`/`_ds_keep` in `src/heroes/billy.py` (`<1e-12` parity verified against `HEAD`); add normalized `tuple[ShopVisit, ...]` plan memoization in `src/timeline.py`.
- [x] **1B. Reporting & measurement parity (`src/solver.py`):** Stop running legacy `evaluate_path_continuous_curves` to re-sort Stage 2's chronological visit list (currently creates contradictory buy orders in console/dossier); update stale `v7.3` labels to `v9.0`; score `META_BENCHMARKS` directly through `ContinuousTimelineEvaluator` (`J`) for apples-to-apples comparison.
- [x] **1C. Standalone invariant & discoverability harness (`scripts/audit_v9.py`):** Automates mutated-plan prefix parity, 0 rebuys, legal `8->12` slots, lane-float detector (`>=2,000g` float in `2..7m`), and synthetic buff discoverability suite across 4–5 item families (econ/`Cultist`, melee/`Point Blank`/`Crushing Fists`, spirit/CDR, active utility).

### Phase 2: Objective & Physics Fixes (DONE -- Ablated Against Train Gate + `audit_v9.py`)
- [x] **2A. Fix early-lane `2,400g-3,200g` floating exploit (`src/timeline.py`, `src/solver.py`, `scripts/audit_v9.py`):** Smooth `4.8k -> 11.2k` `_LobbyScopedModel` ramp + asymmetric downside lane-collapse SPM (`beta_down_lane=1.00` for `m<=8` tapering to `beta_down_late=0.35` by `m>=16`, `td_neg_floor=-0.50`, upside unchanged at `beta_tempo=0.20`). Validated against Train gate (`mean_pcorr=+0.0462`) and `audit_v9.py --strict-lane-float` with adversarial float seeds (`0/4` flags, `811g-822g` max float, `33/33` prefix parity `0.000e+00`, `5/5` discoverability PASS).
- [x] **2B. Reconcile `Cultist Sacrifice`, PvE clear speed, and early DPS floor (`timeline.py`, `billy.py`, `items_v4.py`, `solver.py`):**
  - Refined `cultist_rate_at_m` with decaying late uncontested T3 uptime (`0.78 -> 0.40 -> 0.16 -> 0.12`), explicit 2x unsecured-soul drop swing + 5% passive-play tax, and net clear-time saved; aligned Stage 1 `compute_analytical_cultist_dividend` (`+300/+700/+850/+950` early, `+250/+400/+500` late) and closed a `MOVE 4` `InsertUpg` blind spot when `c_low` is already owned (`close_range_duelist` drops late Cultist to `NONE`).
  - Generalized `pve_spm_mult` and `<=11m` wave-clear bonus via `.vdata`-derived `_item_pve_clear_equiv` (`Cold Front`, `Arctic Blast`, `Tesla Bullets`, `Capacitor`, `Torment Pulse`, `Alchemical Fire`, `Ricochet`), and unified the continuous sub-`4.8k` DPS floor (`100*(0.48+0.52*budget/4800)`, `^1.8`) inside `BillyCombatModel.evaluate_build`. Validated: Train gate `mean_pcorr=+0.0462` unchanged; `audit_v9.py --strict-lane-float` `PASS` (`33/33` parity `0.000e+00`, `0/4` lane-float flags, `5/5` discoverability).
- [x] **2C. Item coverage & first-principles sweep (`items_v4.py`, `timeline.py`):** Automated AST `.vdata` key audit (`0` silent mismatches) + 17-item one-at-a-time paired-bootstrap Train OOF ablation. Kept only the 5 verified Patch 5044 handlers that improved/held the Train gate (`Alchemical Fire` dwell=2.5s + `50%` NonHero PvE fix, `Fury Trance` active SRes+MS, `Ethereal Shift` stall+exit buffs, `Spirit Rend` 10% spirit lifesteal, `Opening Rounds` >50% HP bonus); lifted Train OOF `mean_pcorr` `+0.0462 -> +0.0469` (`boot_z=+1.43`, `5/5` splits, `4/5` folds) with `audit_v9.py --strict-lane-float` `PASS`.

### Phase 3: Solver Architecture Upgrade (ACTIVE ? Zero Physics Changes)
- [ ] **3A. Slim or replace forward-only Stage 1 beam search (`solver.py`, `timeline.py`):** Remove the `662s` CPU sink polishing discrete checkpoints Stage 2 overwrites; either shrink Stage 1 to a `<25s` multi-basin seeder or seed directly in continuous time (target `<60s` total wall time).
- [ ] **3B. Re-couple 36-level ability order to Stage 2:** Optimize Unlock + AP steps directly on Stage 2's `1..42m` timeline rather than freezing Stage 1's order. Check if `200g` soul-bucket rounding (`midpoint_err=0.004`) affects final rankings.

### Phase 4: Gameplay Audit & Final Export Polish
- [ ] **4A. Live Billy gameplay critique of `data/billy_ingame_builds.md`:** Audit lane buys, temporary items (e.g., `Cold Front` bought `14m` / sold `29m`), active slot ergonomics, and whether Section 5 swaps should be spot-checked on the continuous timeline.

## 5. Phase 1 Findings & Diagnostic Notes for Phase 2+
- **CPython Speedup Ceiling (Phase 1A):** After inlining piecewise EHP (removing `6.28M` `_shared_bar_ehp_piecewise` calls), skipping `details` rounding (`5.68M -> 1.02M` `round()` calls), adding plan memoization, and caching pending visits across waiting minutes (`1.29M -> 434k` calls), `evaluate_build` is now `76.4%` self-time (`38.84s / 39.83s` cumtime) in Stage 2. Further pure-Python micro-optimization has hit diminishing returns; reaching `<60s` total wall time requires Phase 3A (slimming Stage 1's `662s` CPU sink).
- **Phase 2A Lane-Float Root Cause (Read-Only Diagnostics — No Physics Changes Applied):**
  - The dossier's `2,400g–3,200g` float (`spirit_skew`, `gun_skew`, `chain_gang_initiator`) is a *mid-lane* float: buying `1,600g–2,400g` of items by `3–4m`, then holding cash through `4..7m` to rush a componentless `3,200g` T3 (`Spirit Resilience` / `Bullet Resilience`) at `7–8m`.
  - Three mechanisms enable it: (1) `_LobbyScopedModel` flips to 100% 6v6 skew at `>4,800g`, which triggers at minute 7 (`med_nw=4,816g`), giving a 7m T3 rush full late-lobby credit; (2) clamped symmetric `td` (`[-0.15, +0.15]`, `beta_tempo=0.20` -> max `-3%` SPM) loses less gold than skipping 1–2 lane shop trips, leaving floaters slightly *richer* at `6m` (`+30g`); (3) linear `rc_m` with `fight_stakes=0.55` in `2..7m` makes shifting the `3,200g` save window into `4..7m` beat saving in `8..15m` (`dJ = +0.0056` `gun_skew`, `+0.0083` `spirit_skew`).
  - **Phase 2A Resolution (Verified):** Orthogonal 6-variant ablation (`rounds=2`, adversarial dossier floater seeds) showed smooth lobby alone (`V1`: `3/4` flags) and concave `rc^1.8` utility alone (`V4`: `3/4` flags) failed, while smooth lobby + asymmetric downside SPM (`V3`: `beta_down_lane=1.00`, `beta_down_late=0.35`, `td_neg_floor=-0.50`) achieved `0/4` flags (`758g-1,545g` max float, `4,000g-4,800g` spent by `7m`, `0.00e+00` fast/full parity) with zero utility distortion. Adversarial float seeds are now permanent in `scripts/audit_v9.py` (`--strict-lane-float` `PASS`, `811g-822g`).

- **Phase 2B/2C Ablation Record (Verified):**
  - **2B (`d239c19`):** `Cultist Sacrifice` late-game buys on `chain_gang_initiator` (`@32m`) were driven by its Boon-scaling combat buff (`+5.03%`) rather than `econ_bonus` (`+0.11%`); decaying late T3 availability + 2x unsecured-soul swing dropped `close_range_duelist`'s `19m` Cultist buy to `NONE`, and adding zero-slot-cost `InsertUpg` to `MOVE 4` closed the already-owned `c_low` discoverability blind spot.
  - **2C Rejected Candidates (Regressed Train OOF `mean_pcorr` -- Do Not Re-Add Without New Evidence):** `Heroic Aura` (`-0.00024` / `-0.00031`), `Counterspell` (`-0.00029`, `1/5` splits), `Rebuttal` (`-0.00014`), `Suppressor` (`-0.00020`), `Disarming Hex` (`-0.00037`), `Burst Fire` (`-0.00048`), `Rusted Barrel` (`-0.00009`), `Headhunter` (`-0.00004`), `Intensifying Magazine` (`-0.00031`), `Healing Booster` (`-0.00003`), `Boundless Spirit` (`-0.00004`).
