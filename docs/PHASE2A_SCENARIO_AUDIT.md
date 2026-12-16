# Phase 2A: Scenario & Archetype Validity Audit (Billy, v9.1 -> v10 Target Architecture)

- **Branch / Base:** `docs/phase2a-scenario-audit` (branched from `main` @ `53256a4`)
- **Dataset Scope (Zero Vault Leakage):** Strictly Train `< 2026-12-10T00:00:00Z` (`n_train = 13,908` matches, `2026-11-26T00:01:03Z .. 2026-12-09T23:57:03Z`; `n = 13,601` matches reaching `>=22m`; `n = 13,597` with `>=4` Billy items at `22m`, `6,842` wins; `n = 9,609` repeat-Billy subset across `810` accounts with `>=5` Train games). Sealed Vault (`>= 2026-12-10T00:00:00Z`, `n = 5,469`) was never read.
- **Mode:** Strictly read-only on `src/`, `scripts/`, and `data/`.

---

## 1. Exact Provenance of the 5 Current Scenarios (Hand-Authored vs. Empirical)

**Finding: All 5 active solver scenarios and both `META_BENCHMARKS` are 100% hand-authored.** Neither `src/bias_audit.py` nor `data/billy_empirical_audit.json` contains any automated build clustering or lobby-regime extraction (`billy_empirical_audit.json` stores only per-item pick rate, median buy time, keep rate, and skill/NW-controlled WPA).

| Current Scenario (Worker) | Exported in `billy_ingame_builds.md`? | Provenance | Exact Code Definition |
| :--- | :---: | :--- | :--- |
| `bashdown_tempo` (Balanced) | Yes | Hand-authored | `src/heroes/billy.py` L140–185, L828–835: Encounter mix `25% 1v1 / 45% 3v3 / 30% 6v6`; exponents `(dps=0.36, burst=0.0, ehp=0.64, util=0.50, econ=0.55)` `<=15k` -> `(0.44, 0.0, 0.56, 0.48, 0.45)` `>15k`; `min_ehp_arch_mult=3.5`. Evaluated over hardcoded 3-lobby ensemble `PHANTOM_LOBBY_ENSEMBLE` (`30% spirit_heavy [34% Gun]`, `45% balanced [48% Gun]`, `25% gun_heavy [64% Gun]`) via `0.75 * E[s] + 0.25 * min(s)` (L1788–1793). |
| `chain_gang_initiator` | Yes | Hand-authored | `src/heroes/billy.py` L183, L458–468, L831, L835: Encounter mix `5% 1v1 / 25% 3v3 / 70% 6v6`; exponents `(dps=0.28, burst=0.0, ehp=0.72, util=0.85, econ=0.40)`; `min_ehp_arch_mult=3.85`; forces imbue Duration/Range/CDR onto `Chain Gang` from minute 0. |
| `close_range_duelist` | No (dossier-only) | Hand-authored | `src/heroes/billy.py` L184, L833: Encounter mix `55% 1v1 / 35% 3v3 / 10% 6v6`; exponents `(dps=0.40, burst=0.16, ehp=0.44, util=0.35, econ=0.40)`; `min_ehp_arch_mult=3.5`. |
| `bashdown_tempo@spirit_skew` | Yes (`vs 4+ Spirit`) | Hand-authored | `src/heroes/billy.py` L147 + `src/solver.py` L857, L867–929: Smooth `_LobbyScopedModel` ramp (`4.8k -> 11.2k`) into `bullet_dmg_share=0.24` (`76%` Spirit), `dBRes=-0.04`, `dSRes=+0.06`, `enemy_sp_mult=1.35`, `focus_dps_mult=1.08`. |
| `bashdown_tempo@gun_skew` | Yes (`vs 4+ Gun/Melee`) | Hand-authored | `src/heroes/billy.py` L148 + `src/solver.py` L858, L867–929: Smooth `_LobbyScopedModel` ramp (`4.8k -> 11.2k`) into `bullet_dmg_share=0.76` (`24%` Spirit), `dBRes=+0.06`, `dSRes=-0.06`, `enemy_sp_mult=0.70`, `focus_dps_mult=1.08`. |
| `META_BENCHMARKS` (`Cluster0_Bashdown`, `Cluster1_Brawler`) | Dossier only | Hand-authored | `src/solver.py` L227–240: Static hardcoded item snapshots across 4 checkpoints; not generated from Train clustering. |

---

## 2. Empirical Lobby & Draft Distribution Audit (Train-Only, `n = 13,601` >=22m)

### 2.1 Enemy Damage-Type Skew Distribution vs. Solver Definitions

Per-hero damage lean was measured empirically across all non-Billy Train appearances at `22m` via `Weapon/(Weapon+Spirit)` spend share (`W/(W+S)`) and `Gun+Melee` kill share (`composite = 0.5*W/(W+S) + 0.5*GunKill%`; `<=0.40 -> SPIRIT` [20 heroes], `>=0.60 -> GUN` [8 heroes: Venator, Rat King, Silver, Abrams, Haze, Vyper, Paradox, Drifter], else `HYBRID` [15 heroes]).

- **Enemy Lobby `W/(W+S)` Spend Share @22m:** `mean = 0.452`, `sd = 0.110` | `p01 = 0.196`, `p05 = 0.270`, `p10 = 0.311`, `p25 = 0.376`, `p50 = 0.452`, `p75 = 0.527`, `p90 = 0.595`, `p95 = 0.634`, `p99 = 0.701`.
- **Enemy Gun+Melee Kill Share @22m:** `mean = 0.538`, `sd = 0.147` | `p05 = 0.294`, `p50 = 0.538`, `p95 = 0.778`.
- **Enemy Hero-Prior Gun Share:** `mean = 0.479`, `sd = 0.075` | `p05 = 0.357`, `p50 = 0.478`, `p95 = 0.602`.

| Lobby Regime / Quantile | Empirical Train Match Share | Empirical `W/(W+S)` | Empirical `dBRes` / `dSRes` | Empirical `SP_mult` | Billy WR | Solver Setting (`billy.py`) | Diagnosis |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **Bottom 5% (Extreme Spirit)** | `5.0%` (`W/(W+S) <= 0.24`: **`2.69%`**) | `22.6%` | `-3.75% / +3.07%` | `1.19x` | **`48.16%`** | `spirit_skew`: `24%`, `-4% / +6%`, `1.35x` | **Far-tail (`2.7%`) & ~1.8x steeper `dSRes`/`SP_mult` than reality**; real `>=4` Spirit drafts are **`21.42%`** of matches (`38.2%` mean `W/(W+S)` at 4 Spirit; `32.9%` at 5 Spirit, WR `46.02%`). |
| **Bottom 30% (`spirit_heavy`)** | `30.0%` (`<= 0.34`: `15.82%`) | `32.4%` | `-2.08% / +1.46%` | `1.12x` | **`48.61%`** | `spirit_heavy`: `34%`, `-2% / +4%`, `1.22x` | `b_share` close; `dSRes` (`+4%` vs `+1.5%`) & `SP_mult` (`1.22x` vs `1.12x`) overstated. |
| **Middle 45% (`balanced`)** | `45.0%` | `45.9%` | `+0.17% / -0.11%` | `1.00x` | `50.21%` | `balanced`: `48%`, `0% / 0%`, `1.00x` | Well-centered (`~2%` more gun-leaning than `W/(W+S)` median). |
| **Top 25% (`gun_heavy`)** | `25.0%` (`>= 0.64`: `4.46%`) | `59.3%` | `+2.19% / -1.56%` | `0.87x` | `52.51%` | `gun_heavy`: `64%`, `+4% / -5%`, `0.80x` | **`gun_heavy` (`64%`) is actually `p95`, not Top-25% (`59.3%`)**; shifts ~2x too steep. |
| **Top 5% (Extreme Gun)** | `5.0%` (`W/(W+S) >= 0.76`: **`0.18%`**) | `67.6%` | `+3.11% / -2.09%` | `0.78x` | **`54.63%`** | `gun_skew`: `76%`, `+6% / -6%`, `0.70x` | **Beyond `p99` (`0.18%` of games)!** Only **`1.93%`** of Train drafts have `>=4` Gun heroes (`14.69%` have `>=3` Gun), and Billy already wins `54.6%–57.6%` there. |

### 2.2 Uncovered Draft Axes & Exogenous Draft-Pivot Test (NW-Controlled, Zero Outcome Confounding)

To avoid outcome confounding (winning enemies survive longer and heal more; e.g., raw realized 22m HPS showed a confounded `62.4% -> 36.6%` Billy WR drop), every axis below was tested using **strictly exogenous draft hero counts** with NW/team-diff/badge-residualized WPA (`n = 13,597`):

| Draft Axis (Exogenous Trigger) | Train Match Share | Biggest Pick-Rate Shifts (Lo -> Hi) | NW-Controlled Interaction WPA Lift (Hi - Lo) | Verdict / Modeling Status |
| :--- | :---: | :--- | :--- | :--- |
| **1. Heavy Spirit (`>=4` Spirit heroes)** | `18.3%` (`21.4%` all >=22m) | `Spirit Resilience` `+11.1%` (`66.1->77.3%`), `Spellbreaker` `+8.3%` (`8.7->17.1%`), `Witchmail` `+4.0%` | `Spellbreaker` **`+5.19% ± 3.20%`**, `Spirit Resilience` **`+3.42% ± 2.21%`**, `Bullet Res` `-5.04%` | **Validated Macro Pivot #1** (recalibrate target share from `24%` -> `~30%` Gun). |
| **2. Airborne / High-Mobility Kiters (`>=2` Air: Vindicta/Talon/Lash/Ivy/Mina)** | **`20.2%`** (`3+` broad kiters: `14.5%`) | `Phantom Strike` **`+10.3%`** (`2.4->12.7%`; `18.2%` vs `4+` kiters), `Slowing Hex` **`+7.7%`** (`31.5->39.2%`) | `Slowing Hex` **`+2.93% ± 2.14%`**, `Warp Stone` `+2.62% ± 3.79%` *(note: `Phantom Strike` `0`-Air `+19.7%` is T4 win-more selection)* | **Biggest Uncovered Counter Axis.** `Phantom Strike` has the **highest `ExogDraft R²` (`2.87%`)** of any Billy item yet is **absent** from `billy_ingame_builds.md` Flex swaps! Best modeled as a dedicated orthogonal Flex pivot. |
| **3. Heavy Gun (`>=3` Gun heroes)** | `14.7%` (`>=4` Gun: `1.93%`) | `Bullet Resilience` `+7.9%` (`6.7->14.6%`), `Plated Armor` `+6.9%`, `Battle Vest` `+7.1%`, `Spirit Res` `-13.1%` | `Bullet Resilience` **`+2.97% ± 3.50%`**, `Battle Vest` `+0.84%` *(Plated/Juggernaut flat/negative lift vs low-Gun)* | **Validated Secondary Macro Pivot #2** (recalibrate trigger to `>=3` Gun carries & target share from `76%` -> `~62–64%` Gun to stop over-pivoting). |
| **4. Heavy Hard-CC / Silence (`>=3` CC heroes; `>=2` CC items @22m)** | `23.9%` (`25.8%` items) | `Unstoppable` `+4.0%` (`6.3->10.3%`), `Counterspell` `+5.0%` (`-5.94%` WPA), `Dispel Magic` `-5.4%` *(unblockable CC needs Unstoppable, not cleanse)* | `Dispel Magic` `+1.16% ± 2.41%`, `Unstoppable` `-0.19% ± 4.07%` | **Binary Flex Split:** Separate cleansable silence/root (`Dispel Magic`, `ExogDraft R²=2.15%`) from unblockable CC (`Unstoppable`). Not a full-build archetype. |
| **5. Enemy Sustain (`>=2` Top-6 HPS heroes: Victor/Geist/Kelvin/Yamato/Harrow/Mo)** | `10.0%` | `Healbane` `+9.5%` (`25.0->34.5%`); `Toxic Bullets`/`Decay`/`Spirit Burn` all `<0.8%` pick | `Healbane` `-3.19% ± 2.70%` | **Flex Swap Only + Calibration Bug Found:** `_HighSustainScopedModel` uses `eff_hps = max(p75*1.45, 55.0)` as enemy *mean* HPS, which occurs in **`0.00%`** of Train lobbies (`MeanHPS p99 = 22.2`; `MaxHeroHPS >= 55` is `2.69%`). |
| **6. Ally Frontline Deficit (`0` other frontliners — `chain_gang_initiator` trigger)** | **`30.6%`** | `Greater Expansion` **`-1.2%`** (`30.1->28.9%`), `Colossus` `+1.2%`, `Warp Stone` `-1.0%`, `Superior/Transcendent CD` `<0.8%` | `Greater Expansion` **`-3.26% ± 2.47%`**, `Colossus` **`-4.46% ± 3.31%`** | **Falsified as an Archetype.** Sole-frontline Billy neither builds nor wins more with `chain_gang_initiator` items. |

### 2.3 Are Playstyle Archetypes Empirically Multimodal? (Unimodality & Variance Decomposition)

**Finding: Winning Billy builds (`n = 6,842`) form a single unimodal core spine, NOT distinct playstyle archetypes.**

1. **Category Spend Unimodality:** End-of-game and `22m` Weapon/Vitality/Spirit spend shares have Sarle bimodality coefficients `BC = 0.300–0.408` (normal distribution = `0.333`; bimodality threshold `> 0.555`).
2. **Weak Cluster Structure (PCA & K-Means on `d=49` items `>=3%` pick):**
   - End-of-game winning builds: `PC1` explains only `9.6%` (`SarleBC = 0.463`), `PC2` `7.5%` (`0.446`), `PC1–5` cumulative `32.6%`. K-means silhouettes are flat/diffuse: `k=2` `0.0876` Euc / `0.1606` Cos; `k=3` `0.0521` / `0.0831`; `k=4` `0.0511` / `0.0783` (`22m`: `k=2` `0.1213/0.1995`, `k=3` `0.1268/0.2116`).
   - *(Note: `PC3` has `SarleBC = 0.558` solely because it is a single binary mid-game slot choice between `Bullet Resist Shredder` [+0.69] and `Slowing Hex` [-0.57].)*
3. **Player Habit vs. Draft Variance Decomposition (`n = 9,609` games across `810` repeat Billy accounts):**
   - The `k=2` split (`Cultist Sacrifice + Rapid Recharge + Lifestrike` [62.8%] vs. `Point Blank + Berserker + Spirit Shielding + Colossus` [37.2%] — visually echoing `META_BENCHMARKS`'s `Cluster0` vs. `Cluster1`) is **player guide inertia, not match-conditioned adaptation**:
     - `PC1 (Top Build Axis)`: **`Player ICC = 63.46%`** vs. **`ExogDraft R² = 0.15%`** (both `k=2` clusters face identical `45.5%` vs. `45.5%` enemy `W/(W+S)`).
     - `Cultist Sacrifice`: **`Player ICC = 67.33%`** vs. **`ExogDraft R² = 0.05%`**.
     - `Greater Expansion` / `Colossus`: `Player ICC = 30.64% / 22.27%` vs. `ExogDraft R² = 0.46% / 0.09%`.
   - By contrast, the items with the **lowest player habit (`8%–22%` ICC) and highest exogenous draft sensitivity (`1.7%–2.9%` R²)** are all reactive counters: `Phantom Strike` (`ICC 8.08%`, `Draft R² 2.87%`), `Spellbreaker` (`8.28%`, `2.65%`), `Plated Armor` (`8.29%`, `2.55%`), `Spirit Resilience` (`22.27%`, `2.86%`), `Dispel Magic` (`21.71%`, `2.28%`), `Slowing Hex` (`33.60%`, `1.91%`), `Bullet Resilience` (`19.65%`, `1.70%`).
4. **Empirical Imbue Targets:** `Mystic Expansion` (`n=2,628`) is imbued on `Bashdown` `63.9%` vs. `Chain Gang` `33.3%`; `Compress Cooldown` (`n=126`) on `Rising Ram` `47.6%` vs. `Chain Gang` `42.1%`.

---

## 3. Cross-Scenario Overlap, Ability Divergence & Continuous-Time Regret (`v9.1`)

Evaluated read-only via `score_plans_shared_baseline(..., soul_bucket_g=0)` on all 5 parsed `v9.1` `data/billy_decision_dossier.md` timelines:

### 3.1 Item & Ability-Order Overlap vs. `bashdown_tempo` (Balanced)

| Scenario | `early_4.8k` Shared | `mid_14.4k` Shared | `late_25.6k` Shared | `end_38.4k` Shared | `ultra_51.2k` Shared (Jaccard) | Full-Buy Jaccard | Ability Order Diffs (vs. Balanced) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `bashdown_tempo` | `5/5` (100%) | `8/8` (100%) | `9/9` (100%) | `11/11` (100%) | `12/12` (100%) | `100.0%` | Baseline (16 clicks) |
| `spirit_skew` | `3/4` (50%) | `6/7` (67%) | `7/9` (64%) | `7/11` (47%) | `10/12` (`71.4%`) | **`80.0%`** | `2/16` (click #5–6 swap: `Ram T1` <-> `Blasted T2`) |
| `gun_skew` | `3/4` (50%) | `5/7` (50%) | `7/10` (58%) | `8/12` (53%) | `9/12` (`60.0%`) | `65.2%` | `5/16` (`Ram T1` @2 AP; `CG T2/T3` before `Blasted T3`) |
| `chain_gang_initiator` | `3/4` (50%) | `4/8` (33%) | `4/10` (27%) | `6/11` (38%) | `9/12` (`60.0%`) | `60.9%` | `5/16` (first diff click #12: `CG T2/T3` @15/20 AP) |
| `close_range_duelist` | `3/5` (43%) | `5/8` (45%) | `4/9` (29%) | `7/11` (47%) | `9/12` (`60.0%`) | `52.0%` | **`0/16` (IDENTICAL)** |

### 3.2 Exact 5x5 Cross-Scenario `J_42m` Regret Matrix (`% Delta` vs. Column-Optimal Plan)

| Plan Executed \ True Scenario Objective | `bashdown_tempo` | `chain_gang_init` | `close_range_duel` | `spirit_skew` (24% Gun) | `gun_skew` (76% Gun) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`bashdown_tempo` (Balanced)** | **`+0.00%`** | **`-5.93%`** | **`-4.57%`** | **`-5.48%`** | **`-7.82%`** |
| `chain_gang_initiator` | `-5.13%` | `+0.00%` | `-16.07%` | `-10.70%` | `-11.13%` |
| `close_range_duelist` | `-7.39%` | `-23.80%` | `+0.00%` | `-11.64%` | `-14.34%` |
| `spirit_skew` | **`-2.66%`** | `-7.48%` | `-10.26%` | `+0.00%` | `-16.32%` |
| `gun_skew` | `-5.39%` | `-11.92%` | `-9.00%` | `-16.36%` | `+0.00%` |

*(Parity check: `J_32m` regret matches within `0.1%–0.8%` across all cells; `bashdown_tempo` is the unique minimax-regret plan across all 5 synthetic objectives.)*

### 3.3 Realistic Empirical Train Lobby Quantile Stress Test (Over-Pivot Risk)

Scoring the existing `v9.1` plans under `bashdown_tempo` on actual Train `22m` empirical lobby quantiles (`0g` exact shared baseline, `% J_42m` delta vs. `Balanced`):

| Empirical Train Lobby Quantile | `Balanced` `J_42m` | `spirit_skew` `dJ_42m` | `gun_skew` `dJ_42m` | `chain_gang_init` `dJ_42m` | Takeaway |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `emp_spirit_p05` (`27%` Gun, `-3.8%/+3.1%`, `1.19x` SP) | `0.8923` | **`+5.59%`** | `-10.77%` | `-6.05%` | **High value:** Spirit pivot pays off strongly in true Spirit-heavy games. |
| `emp_spirit_p15` (`34%` Gun, Bottom 30% mean) | `0.9048` | **`+3.14%`** | `-8.52%` | `-5.95%` | **Broad value:** Even at Bottom-30% (`~1/3` of games), Spirit pivot gains `+3.14%`. |
| `emp_balanced` (`46%` Gun, Middle 45% mean) | `0.9187` | **`-0.73%`** | **`-4.05%`** | `-5.30%` | **Asymmetry exposed:** `spirit_skew` is nearly regret-free (`-0.73%`), whereas `gun_skew` bleeds `-4.05%` due to extreme `76%` over-pivoting (`4` sells, `36m` `Spirit Res`). |
| `emp_gun_p85` (`59%` Gun, Top 25% mean) | `0.9175` | `-3.90%` | **`+0.82%`** | `-4.87%` | **Over-pivot penalty:** `gun_skew` barely beats Balanced (`+0.82%`) in real top-25% Gun lobbies. |
| `emp_gun_p95` (`64%` Gun, Top 5% boundary) | `0.9148` | `-5.38%` | **`+2.68%`** | `-4.79%` | Modest gain even at `p95`; recalibrating `gun_skew` to `62–64%` Gun will cut balanced bleed and lift `p85–p95` return. |
| `high_sustain` (`HPS >= 55` stress test) | `0.9206` | `-1.75%` | `-4.28%` | `-5.35%` | Balanced dominates all skewed/initiator builds when sustain is the primary axis. |

---

## 4. Target `v10` Architectural Verdict & Recommendation

### Direct Verdict: **Replace Playstyle Archetypes with a Single Unimodal Core Spine + 2 Empirically Calibrated Draft-Conditioned Macro Pivots + Orthogonal Continuous-Time Flex/Pivot Tree (3 Workers / 3 In-Game Builds)**

Retire `chain_gang_initiator` and `close_range_duelist` as standalone solver archetypes. Replace the 5-worker layout with **3 empirically grounded workers** built on one unified Billy combat objective (`bashdown_tempo`), paired with an upgraded orthogonal Flex-swap layer for non-damage-type draft axes:

1. **Build 1 — `Balanced` (Core Unimodal Spine, ~65% of lobbies):**
   - Solved over an empirically recalibrated 3-point `PHANTOM_LOBBY_ENSEMBLE` (`30% spirit_heavy [32% Gun, -2.1%/+1.5%, 1.12x SP]`, `45% balanced [46% Gun, 0%/0%, 1.00x SP]`, `25% gun_heavy [59% Gun, +2.2%/-1.6%, 0.87x SP]`, subject to `eval_train_gate.py` validation in Phase 3).
   - Serves as the default Quickbuy spine with lowest minimax regret across all lobbies.
2. **Build 2 — `vs Heavy Spirit` (Macro Pivot @ `4.8k`, ~20–25% of lobbies):**
   - **In-game trigger:** `>=4` empirical Spirit-primary enemies (or `>=3` heavy Spirit carries + Spirit-skewed enemy itemization at `6–8m`).
   - **Recommended Phase 3 calibration target:** `bullet_dmg_share = 0.28–0.30` (`p05–p10` empirical tail, instead of `0.24`), `dBRes = -0.03`, `dSRes = +0.025`, `enemy_sp_mult = 1.16`. Captures `+3.1%` to `+5.6% J_42m` where Billy's WR drops most (`46.0%–48.6%`) with `<1%` balanced regret.
3. **Build 3 — `vs Heavy Gun/Melee` (Macro Pivot @ `4.8k`, ~12–15% of lobbies):**
   - **In-game trigger:** `>=3` empirical Gun/Melee-primary enemies (replacing the `1.9%`-frequency `>=4` Gun label).
   - **Recommended Phase 3 calibration target:** `bullet_dmg_share = 0.62–0.64` (`p90–p95` empirical tail, instead of `p99.8` `0.76`), `dBRes = +0.028`, `dSRes = -0.018`, `enemy_sp_mult = 0.80`. Eliminates `v9.1`'s `76%` over-pivot (`-4.05%` balanced bleed, `4` sells) while retaining bullet-armor/shred sequencing where it actually fires.
4. **Orthogonal Continuous-Time Flex/Pivot Tree (Attached to All 3 Builds — Not Separate Workers):**
   - **Airborne / High-Mobility Kiters (`>=2` Air/Kite heroes, `20.2%` of games):** Add **`Phantom Strike`** (highest `ExogDraft R² = 2.87%` of any Billy item, currently missing from `billy_ingame_builds.md`) alongside `Slowing Hex` (`+2.93%` WPA lift) and `Knockdown`.
   - **Heavy CC Split (`~24%` of games):** Explicitly split **Unblockable CC** (`Mo & Krill / Dynamo / Lash / Holliday` -> `Unstoppable`) from **Cleansable Silence/Root/Debuff** (`Warden / Pocket / Wraith / Paradox` -> `Dispel Magic`, `ExogDraft R² = 2.15%`).
   - **High Sustain (`>=2` Top-6 Sustain heroes, `10.0%` of games):** Keep `Healbane` / `Decay` as Flex swaps, and fix `_HighSustainScopedModel` in Phase 3 (current `MeanHPS >= 55` occurs in `0.00%` of lobbies; recalibrate to realistic enemy carry HPS `~35–45` or team-mean `~16–20`).
   - **Sole-Frontline / Engage Note (Replaces `chain_gang_initiator`):** Fold into a single conditional Late/Mid Flex annotation on `Balanced` (*"If team lacks engage: pull `Greater Expansion` earlier and take `Chain Gang T2/T3` at `15 AP`"*).

### Trade-Off Comparison (Why Hybrid Beats Pure Alternatives)

| Architecture Option | Solver Accuracy & Speed | Deadlock Build Editor Usability | Decision |
| :--- | :--- | :--- | :--- |
| **A. Keep 5 Playstyle Archetypes (`v9.1`)** | Wastes 40% of wall time (`2/5` workers) on falsified archetypes (`close_range_duelist` has `0/16` AP diffs; `chain_gang_initiator` fails sole-frontline test); `gun_skew=0.76` over-pivots (`-4.05%` balanced bleed). | 4 saved builds with confusing overlap (`Initiator` vs `Balanced`) and inaccurate `4+ Gun` (`1.9%`) trigger. | **Reject** |
| **B. Single Spine + Flex Swaps Only** | Fastest (`1` worker, `~15–20s`), **but** leaves `+3.1%–+5.6% J_42m` on the table in Heavy Spirit games (`21%` of matches) because multi-item mid-game defensive sequencing (`Spirit Res @12m` + `Debuff Red -> Spellbreaker` + `Witchmail`) cannot be executed cleanly via 1-for-1 Flex swaps without breaking Quickbuy or overflowing 12 slots. | Simplest (1 build), but forces error-prone multi-slot manual reordering in the toughest lobbies (`46–48.6%` WR). | **Reject** |
| **C. Single Core Spine + 2 Recalibrated Draft Pivots + Orthogonal Flex Tree (Recommended)** | **`~40%` faster solver (`3` workers, `~35–40s` wall)**; matches real Train damage-type distribution (`p05–p10` / `p90–p95`), preserves `+3–6%` macro gains where Billy loses most, and avoids combinatorial explosion (`3 x 2 x 2 x 2 = 24` builds) by handling Kite/CC/Sustain orthogonally. | **Optimal:** Exactly 3 clean zipline-swappable saved builds (`Balanced`, `vs Heavy Spirit`, `vs Heavy Gun/Melee`) with zero duplicate items, realistic hero-count triggers (`>=4` Spirit / `>=3` Gun), and `Phantom Strike` restored to Late/Endgame Flex. | **ADOPT FOR `v10`** |

### Concrete Handoff Items for Phase 3 (Do Not Edit `src/` in Phase 2A)
1. Remove `close_range_duelist` and `chain_gang_initiator` workers from `src/solver.py` / `src/heroes/billy.py` (fold `Chain Gang T2/T3 @15 AP` + early `Greater Expansion` into a `Balanced` Flex note).
2. Recalibrate `PHANTOM_LOBBY_ENSEMBLE` and `SKEWED_TRIGGER_LOBBIES` (`spirit_skew ~0.28–0.30`, `gun_skew ~0.62–0.64`) and validate via `eval_train_gate.py` + `audit_v9.py --strict-lane-float`.
3. Fix `_HighSustainScopedModel` HPS threshold (`0.00%` empirical match rate -> realistic single-carry/team sustain) and add `Phantom Strike` to `export_ingame_builds` Flex requests for Airborne/Kite drafts.
