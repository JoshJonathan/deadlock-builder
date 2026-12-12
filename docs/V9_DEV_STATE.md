# Deadlock Builder (Billy, Patch 5044) — v9.0 Dev State & Roadmap

## 1. Hard Engineering Invariants (Never Violate)
- **Zero Data Leakage:** All calibration and validation stay strictly on Train (`v7_train_calibration.json`, `v9_timeline_calibration.json`, `n=5,048` matches). Never touch Vault.
- **Train OOF Gate Baseline:** `python src\eval_train_gate.py` must stay green (`mean_pcorr = +0.0462` | `15m=+0.0406`, `22m=+0.0418`, `30m=+0.0592`, `cross_14.4k=+0.0469`, `cross_25.6k=+0.0422`).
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

## 3. Repo Map
- `src/timeline.py` — Continuous-time `1..42m` evaluator, action-plan optimizer, and Stage 1 <-> Stage 2 bridge helpers.
- `src/solver.py` — Stage 1 beam search, 5-worker orchestration, Meta benchmarks, Section 5 swap matrix, dossier & build-editor exports.
- `src/heroes/billy.py` — 6v6 encounter physics (`BillyCombatModel.evaluate_build`).
- `src/items_v4.py` — Item parsing (`tooltip_sections`), stat aggregation, explicit passives (`103` modeled / `144` pool).
- `src/eval_train_gate.py` — Leak-free 5-fold Train OOF validation gate.

## 4. Ordered Roadmap & Open Issues

### Phase 1: Fast Feedback Loop & Honest Instrumentation (ACTIVE — Zero Physics Changes)
- [ ] **1A. Lossless compute speedups:** Hoist loop-invariant math & inline `_k1`/`_ds_keep` in `src/heroes/billy.py` (`<1e-12` parity verified against `HEAD`); add normalized `tuple[ShopVisit, ...]` plan memoization in `src/timeline.py`.
- [ ] **1B. Reporting & measurement parity (`src/solver.py`):** Stop running legacy `evaluate_path_continuous_curves` to re-sort Stage 2's chronological visit list (currently creates contradictory buy orders in console/dossier); update stale `v7.3` labels to `v9.0`; score `META_BENCHMARKS` directly through `ContinuousTimelineEvaluator` (`J`) for apples-to-apples comparison.
- [ ] **1C. Standalone invariant & discoverability harness (`scripts/audit_v9.py`):** Automates mutated-plan prefix parity, 0 rebuys, legal `8->12` slots, lane-float detector (`>=2,000g` float in `2..7m`), and synthetic buff discoverability suite across 4–5 item families (econ/`Cultist`, melee/`Point Blank`/`Crushing Fists`, spirit/CDR, active utility).

### Phase 2: Objective & Physics Fixes (Ablated Against Train Gate + `audit_v9.py`)
- [ ] **2A. Fix early-lane `2,400g–3,200g` floating exploit (`src/timeline.py`):** Currently breaks `spirit_skew` (`-28.8%` @ `4.8k`), `gun_skew` (`-35.3%` @ `4.8k`), and `chain_gang_initiator`. Model real 2v2 lane collapse / Guardian pressure when floating unspent gold in `2..8m` and keep draft branches sound through `4.8k`.
- [ ] **2B. Reconcile `Cultist Sacrifice`, PvE clear speed, and early DPS floor (`timeline.py`, `billy.py`, `solver.py`):**
  - Audit `close_range_duelist`'s `19m` `Cultist` purchase (`+1,396g`): refine late-game uncontested T3 camp uptime, model the **2x swing** of dropping unsecured souls to enemies + forced passive play, and align Stage 1's legacy dividend with Stage 2.
  - Generalize `pve_spm_mult` beyond `NonPlayerBonusWeaponPower` (so AoE wave/camp clear like `Cold Front`/`Tesla Bullets` is treated fairly), sensitivity-test `pve_k` & lane trooper-trading weights, and unify the sub-`4.8k` DPS floor between `billy.py` and `timeline.py`.
- [ ] **2C. Item coverage & first-principles sweep (`items_v4.py`, `billy.py`):** Audit the 5 `SHOWN` unreferenced non-innate items (`Counterspell`, `Heroic Aura`, `Fury Trance`, `Spirit Rend`, `Ethereal Shift`), scan the 41 unmodeled-passive pool items, and sweep `billy.py`/`items_v4.py` for other harmful deviations vs. benign approximations.

### Phase 3: Solver Architecture Upgrade
- [ ] **3A. Slim or replace forward-only Stage 1 beam search (`solver.py`, `timeline.py`):** Remove the `662s` CPU sink polishing discrete checkpoints Stage 2 overwrites; either shrink Stage 1 to a `<25s` multi-basin seeder or seed directly in continuous time (target `<60s` total wall time).
- [ ] **3B. Re-couple 36-level ability order to Stage 2:** Optimize Unlock + AP steps directly on Stage 2's `1..42m` timeline rather than freezing Stage 1's order. Check if `200g` soul-bucket rounding (`midpoint_err=0.004`) affects final rankings.

### Phase 4: Gameplay Audit & Final Export Polish
- [ ] **4A. Live Billy gameplay critique of `data/billy_ingame_builds.md`:** Audit lane buys, temporary items (e.g., `Cold Front` bought `14m` / sold `29m`), active slot ergonomics, and whether Section 5 swaps should be spot-checked on the continuous timeline.
