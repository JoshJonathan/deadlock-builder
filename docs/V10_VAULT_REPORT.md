# Deadlock Builder (Billy, Patch 5044 / Client 6913) -- v10.0 One-Shot Sealed Vault Evaluation Report

**Evaluation Date:** 2026-12-27
**Evaluation Script:** `scripts/eval_vault_v10.py --confirm-one-shot-vault` (elapsed `55.61s`, exit `0`)
**Frozen Candidates Compared Head-to-Head:**
- **Baseline (`v9.1`):** `main @ 31ae17c` (frozen v9.0 physics calibrated on `n_train = 13,908`; scored via temporary detached `git worktree` removed immediately after scoring)
- **Candidate (`v10.0`):** `exp/v10-physics @ 5a800a9` (100% frozen Phases 3A--3K; zero physics, item, ability, timeline, solver, or calibration edits before or after Vault execution)
- **Local Ignored Score Caches:** `data/v9_1_vault_eval.npz`, `data/v10_0_vault_eval.npz` (gitignored via `*.npz`)

---

## 1. Executive Verdict (Unvarnished)

On the one-shot sealed Dec 10--15 Vault (`n_vault = 5,469` matches, `1,785` unique Billy account clusters), **`v10.0` and frozen `v9.1` finished in a statistical dead heat**:

- **Primary Pre-Registered Metric (Train-Fitted Frozen Nuisance Controls):**
  - `v9.1`: `mean_pcorr = +0.028153`
  - `v10.0`: `mean_pcorr = +0.027870`
  - **Paired Delta (`v10.0 - v9.1`):** `dmean = -0.000283 +/- 0.005193` (`paired_z = -0.054`, 95% CI `[-0.011182, +0.009460]` @ 400 resamples; `+/- 0.005139`, `z = -0.055`, 95% CI `[-0.011145, +0.009206]` @ 2,000 resamples), improving **`3/5` splits** and **`2/5` account-modulo fold buckets**.
- **Secondary Diagnostic 1 (Vault-Native 5-Fold Account-Grouped OOF):**
  - `v9.1`: `mean_pcorr = +0.031983` | `v10.0`: `mean_pcorr = +0.031532`
  - **Paired Delta:** `dmean = -0.000451 +/- 0.005286` (`paired_z = -0.085`, 95% CI `[-0.012588, +0.008819]`), improving **`4/5` splits** (`15m`, `30m`, `cross_14.4k`, `cross_25.6k`) and **`3/5` folds**.
- **What Happened Scientifically:**
  1. **Out-of-sample validity holds for both models**, with positive `pcorr` across all 5 splits (`+0.0187` to `+0.0438` for `v10.0` Primary; `+0.0216` to `+0.0441` Vault-Native OOF).
  2. **`v10.0`'s `+0.004993` Train OOF lead did not transfer to the Vault point estimate:** `v10.0` shrank by `-0.007668` (`-19.6%`) from Train OOF (`+0.039200`) to Vault-Native OOF (`+0.031532`), compared to `-0.002224` (`-6.5%`) for `v9.1` (`+0.034207 -> +0.031983`). Iterative hill-climbing across Phases 3A--3J on the same 13,908-match Train gate almost certainly introduced winner's-curse optimism of a few thousandths.
  3. **Single-split drag:** On Vault-Native OOF, `v10.0` beat `v9.1` on `4/5` splits (`+0.00036` to `+0.00452`), but lost **`-0.01212`** on `22m` alone (`-0.01213` on Primary), wiping out the net mean gain.
  4. **Statistical Power Warning (Underpowered Vault):** At `n_vault = 5,469` (`1,785` clusters), the paired bootstrap SE (`+/- 0.00519`) exceeds the entire `+0.00499` Train OOF delta. This Vault has power to detect large regressions (`~0.010+`), confirming `v10.0` is non-inferior to `v9.1`, but is **statistically underpowered** to resolve `+0.003`--`+0.005` average-lobby `pcorr` deltas.
  5. **Release Decision (`v10.0` Shipped):** Shipped as `v10.0` because it holds statistical parity out-of-sample while delivering a strictly cleaner, complete engineering baseline (`156/156` shop item coverage, first-principles `.vdata` ability/clock/stamina/option-value physics, empirically grounded 3-worker/3-build hybrid, automated 156-item Optional/Flex discovery, and `4x16` Deadlock Build Editor export), and confirms that further gains require `v11` draft-conditioned / match-specific modeling rather than more average-lobby tuning.

---

## 2. Dataset Partition & Pre-Flight Parity Verification

- **Source Parquet:** `data/phantom_billy_matches.parquet` (`19,377` unique 12-player zero-abandon Phantom+ Billy matches, `232,524` rows, `0` timestamp mismatches, `0` null `account_id`s, `0` unseen heroes in Vault).
- **Train Split (`< 2026-12-10T00:00:00Z` UTC):** `13,908` matches (`2026-11-26 00:01:03Z` .. `2026-12-09 23:57:03Z`), `3,074` unique Billy accounts (`3,067` represented across valid eval splits).
- **Sealed Vault (`>= 2026-12-10T00:00:00Z` UTC):** `5,469` matches (`2026-12-10 00:00:44Z` .. `2026-12-16 02:02:52Z`), `1,787` unique Billy accounts (`1,785` represented across valid eval splits).
  - **Account Overlap (Metadata Only):** `1,154 / 1,787` (`64.58%`) of Vault Billy accounts also appeared in Train, accounting for `4,258 / 5,469` (`77.86%`) of Vault matches; `1,211 / 5,469` (`22.14%`) were played by `633` accounts unseen in Train.
- **Pre-Vault Dry-Run Train Sanity (`--dry-run-train-sanity`, `38.98s`, zero Vault rows touched):**
  - Frozen `v9.1` (`31ae17c` worktree) vs. `data/v9_1_oof_baseline.npz`: `max_sc_diff = 1.352e-13`, `max_win_diff = 1.332e-15`.
  - Frozen `v10.0` (`5a800a9` HEAD) vs. `data/v10_p3j_oof_baseline.npz`: `max_sc_diff = 0.000e+00`, `max_win_diff = 0.000e+00`.
  - Exact row/account/win/confounder alignment verified (`0` NaNs, `0` diffs) between `v9.1` and `v10.0` on all 5 splits before computing paired statistics.

---

## 3. Primary Pre-Registered Vault Results (Train-Fitted Frozen Nuisance Controls)

For each split, L2 logistic win regression (`l2_log = 15.0`) and L2 OLS score regression (`l2_ols = 5.0`) were fit strictly on Train (`< 2026-12-10Z`) over net worth / crossing time (linear + quadratic), build cost (linear + quadratic), team NW lead (raw + fractional), `avg_badge`, max enemy NW share, and Train hero-vocabulary ally/enemy draft indicators, then applied frozen to Vault (`>= 2026-12-10Z`).

| Split | `n_vault` | `v9.1` `pcorr` | `v9.1` `Q4-Q1 +/- SE (z)` | `v10.0` `pcorr` | `v10.0` `Q4-Q1 +/- SE (z)` | `d_pcorr` (`v10 - v9.1`) |
| :--- | ---: | ---: | :---: | ---: | :---: | ---: |
| `15m` | 5,444 | `+0.032770` | `+3.30% +/- 1.64% (+2.01)` | `+0.036431` | `+3.20% +/- 1.62% (+1.97)` | `+0.003661` |
| `22m` | 5,193 | `+0.030835` | `+3.08% +/- 1.63% (+1.89)` | `+0.018705` | `+1.77% +/- 1.62% (+1.10)` | `-0.012130` |
| `30m` | 2,790 | `+0.012632` | `-0.05% +/- 2.15% (-0.02)` | `+0.018662` | `+1.49% +/- 2.15% (+0.70)` | `+0.006031` |
| `cross_14.4k` | 5,384 | `+0.041562` | `+5.32% +/- 1.70% (+3.12)` | `+0.043753` | `+5.76% +/- 1.70% (+3.39)` | `+0.002191` |
| `cross_25.6k` | 4,123 | `+0.022966` | `+2.14% +/- 1.70% (+1.26)` | `+0.021800` | `+1.50% +/- 1.69% (+0.89)` | `-0.001166` |
| **Mean** | -- | **`+0.028153`** | -- | **`+0.027870`** | -- | **`-0.000283`** |

- **Paired Account-Clustered Bootstrap (`1,785` clusters, seed `7777`):**
  - `n_boot = 400`: `dmean = -0.000283 +/- 0.005193` (`z = -0.054`), 95% CI `[-0.011182, +0.009460]`, splits improved `3/5`, `acct % 5` buckets improved `2/5` (`[-0.003738, -0.009300, -0.000955, +0.005019, +0.005534]`).
  - `n_boot = 2000`: `dmean = -0.000283 +/- 0.005139` (`z = -0.055`), 95% CI `[-0.011145, +0.009206]`.

---

## 4. Generalization Gap & Secondary Pre-Registered Diagnostics

### 4.1 Train 5-Fold OOF vs. Primary Vault vs. Vault-Native 5-Fold OOF

| Split | Train OOF `v9.1` | Train OOF `v10.0` | Train `d` | Vault Frozen `v9.1` | Vault Frozen `v10.0` | Vault Native `v9.1` | Vault Native `v10.0` | Native `d` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `15m` | `+0.034786` | `+0.035133` | `+0.000347` | `+0.032770` | `+0.036431` | `+0.037727` | `+0.040481` | `+0.002754` |
| `22m` | `+0.031794` | `+0.038048` | `+0.006255` | `+0.030835` | `+0.018705` | `+0.033732` | `+0.021613` | `-0.012119` |
| `30m` | `+0.033112` | `+0.039127` | `+0.006015` | `+0.012632` | `+0.018662` | `+0.017791` | `+0.022307` | `+0.004516` |
| `cross_14.4k` | `+0.033464` | `+0.036651` | `+0.003188` | `+0.041562` | `+0.043753` | `+0.041896` | `+0.044131` | `+0.002235` |
| `cross_25.6k` | `+0.037879` | `+0.047040` | `+0.009161` | `+0.022966` | `+0.021800` | `+0.028771` | `+0.029130` | `+0.000359` |
| **Mean** | **`+0.034207`** | **`+0.039200`** | **`+0.004993`** | **`+0.028153`** | **`+0.027870`** | **`+0.031983`** | **`+0.031532`** | **`-0.000451`** |

- **Vault-Native OOF Q4-Q1 Details:**
  - `v9.1`: `15m +3.58% +/- 1.65% (+2.17)`, `22m +2.58% +/- 1.62% (+1.59)`, `30m +1.58% +/- 2.20% (+0.72)`, `cross_14.4k +5.40% +/- 1.68% (+3.21)`, `cross_25.6k +2.89% +/- 1.70% (+1.71)`.
  - `v10.0`: `15m +3.46% +/- 1.65% (+2.10)`, `22m +1.32% +/- 1.62% (+0.82)`, `30m +2.46% +/- 2.23% (+1.10)`, `cross_14.4k +5.28% +/- 1.67% (+3.16)`, `cross_25.6k +2.53% +/- 1.72% (+1.47)`.
  - Paired Bootstrap (400): `dmean = -0.000451 +/- 0.005286` (`z = -0.085`), 95% CI `[-0.012588, +0.008819]`, splits `4/5`, folds `3/5` (`[-0.010630, -0.007592, +0.003393, +0.005595, +0.004644]`).
- **Covariate Drift vs. Physics Generalization:** Re-fitting the nuisance controls via 5-fold OOF inside the Vault lifts both models identically by `+0.00383` (`v9.1`) and `+0.00366` (`v10.0`), showing a modest Dec 10--15 nuisance covariate shift that affected both models equally.

### 4.2 Unseen-Account vs. Seen-Account Vault Subsets (Frozen Nuisance)

| Subset | Clusters | `n` (`15m/22m/30m/14.4k/25.6k`) | `v9.1` `mean_pcorr` | `v10.0` `mean_pcorr` | `dmean +/- SE (z)` | Splits Improved |
| :--- | ---: | :---: | ---: | ---: | :---: | :---: |
| **Unseen Accts (22.1%)** | 633 | `1211/1148/662/1190/916` | `+0.064383` | `+0.054963` | `-0.009419 +/- 0.010860 (-0.867)` | `2/5` (`15m`, `14.4k`) |
| **Seen Accts (77.9%)** | 1,152 | `4233/4045/2128/4194/3207` | `+0.017045` | `+0.019175` | `+0.002130 +/- 0.005356 (+0.398)` | `4/5` (all except `22m`) |

- **Unseen-Account Split Deltas (`v10 - v9.1`):** `15m +0.001584`, `22m -0.022150`, `30m -0.006055`, `cross_14.4k +0.002728`, `cross_25.6k -0.023203` (95% CI `[-0.031118, +0.009940]`).
- **Seen-Account Split Deltas (`v10 - v9.1`):** `15m +0.003853`, `22m -0.009406`, `30m +0.009944`, `cross_14.4k +0.001512`, `cross_25.6k +0.004747` (95% CI `[-0.007938, +0.011933]`).
- **Selection-Bias Caveat:** Accounts absent during the 14-day Train window who appear in the 6-day Vault are disproportionately low-volume / infrequent Billy players with much wider build-quality variance (explaining why both models reach `+0.055`--`+0.064` `pcorr` on unseen accounts vs. `+0.017`--`+0.019` on repeat Billy mains whose builds cluster tightly). Neither subset delta is statistically distinguishable from zero.

---

## 5. Complete `v10.0` Lineage (`main @ 31ae17c` -> `exp/v10-physics @ 5a800a9`)

| Phase | Milestone Summary | Train 5-Fold OOF `mean_pcorr` | Delta vs. `v9.1` |
| :--- | :--- | ---: | ---: |
| `v9.1` (`31ae17c`) | Frozen v9.0 physics on expanded Nov 26--Dec 9 Train (`n = 13,908`) | `+0.034207` | `0.000000` |
| Phase 3A (`9f4160a`) | `P3.1` Scourge uptime/dwell + `P3.2` Escalating Resilience entry-lock | `+0.034964` | `+0.000755` |
| Phase 3B (`02126bf`) | `P3.4` Bashdown multi-skirmish banking + `P3.5a` Crushing Fists/Melee Charge + `P3.5b-2` early DPS floor | `+0.036412` | `+0.002205` |
| Phase 3C (`89e419c`) | `P3.3` PvE `econ_bonus` double-count removal + `P3.6` atomic paired buy/sell cleanup (`MOVE 0b`) | `+0.036988` | `+0.002780` |
| Phase 3D (`f5257dd`) | 3-worker / 3-build hybrid (`Balanced`, `vs Heavy Spirit`, `vs Heavy Gun/Melee`) + Train-quantile lobby & sustain recalibration | `+0.037286` | `+0.003079` |
| Phase 3E (`9810492`) | `105 -> 156/156` full live shop item coverage & unified subsystems (`S0..S6`) | `+0.037436` | `+0.003228` |
| Phase 3F (`7aab5f7`) | Coupled ability-item basin audit + exact `0g` 1-vs-1 finalist adjudication (zero combat-physics changes) | `+0.037436` | `+0.003228` |
| Phase 3G (`f0d1804`) | Full 4-ability & 12-upgrade `.vdata` physics audit (incl. honest `Chain Gang T1` resist gating) | `+0.036632` | `+0.002428` |
| Phase 3H (`0ac854a`) | Legacy 105-item `.vdata` depth audit (gun buildup, `Heroic Aura`, `Cursed Relic`, `Unstoppable` + `Chain Gang` overlap) | `+0.037550` | `+0.003342` |
| Phase 3I (`88a7cad`) | Unified 5s/12s fight clock, shared 12s stamina pool, arbitrary clamp removal, 15m `min_ehp_floor` cliff removal | `+0.038284` | `+0.004076` |
| Phase 3J (`914fb61`) | Clamp/CD cleanup, single-CD option-value actives, rotation-CD collision, `src/counter_potency.py` + `Slowing Hex` | `+0.039200` | `+0.004993` |
| Phase 3K (`5a800a9`) | Automated 156-item Optional/Flex discovery + `4x16` Build Editor export (zero physics changes) | `+0.039200` | `+0.004993` |
| **Phase 4 (`v10.0`)** | **One-shot sealed Dec 10--15 Vault evaluation (`n = 5,469`) & `v10.0` release freeze** | **Vault `+0.027870` (Frozen) / `+0.031532` (Native)** | **`-0.000283` / `-0.000451`** |

---

## 6. Statistical Caveats & Implications for `v11`

1. **Holdout Sizing for `v11`:** A `~5.5k`-match Vault yields `paired_se ~= 0.0052`, which can only reliably distinguish `~0.010+` `pcorr` deltas. Future `v11` sealed holdouts should target **`>= 15,000`--`25,000` clean matches** (or pair holdout `pcorr` with higher-signal draft-conditioned lift evaluations) and restrict Train-gate iteration count / track cumulative ablation degrees of freedom to limit winner's-curse optimism.
2. **Average-Lobby `pcorr` Ceiling:** `eval_train_gate.py` grades every historical match against a static average lobby. Moving from average-lobby scoring to **per-match enemy draft & counter-potency ingestion** (using `src/counter_potency.py` factorized as `mechanical_reliability * score_draft_potency(enemy_6)`) is the primary lever capable of producing a larger, verifiable out-of-sample jump in `v11`.
3. **Carry-Forward `v11` Architecture Queue (Confirmed Unchanged):**
   - Per-match enemy draft ingestion & counter-potency factorization (resolving `AIRBORNE_DRAFT_PREVALENCE` / `CTRL_TARGET_MATCH_EFF` dilution and `W3_POT_DEF` double-discounting).
   - Shared parry/stagger state, HMC parry-baiting, and immobilized hit/headshot vulnerability.
   - Adaptive enemy counterbuilding (`Rebuttal` response net of enemy soul/slot opportunity cost).
   - Combat-only enemy HPS estimation (separating fountain, Healing Bats, and Medic Troopers from in-fight sustain so `Healbane`/`Decay` cross `Delta > 0` organically).
   - Laning orb-secure / reload timing, `stickiness_mult` + 3D range `P(d, z)` audit, melee lunge traversal/reliability, ranged wave clear, and `timeline.py` search-noise / `beta_down_lane` revisit.
