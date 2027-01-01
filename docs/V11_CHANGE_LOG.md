# Deadlock Builder (`v11`) -- Phase Change Log & Hypothesis Ledger

This file records every `v11` discovery, hygiene, modeling, solver, and UX phase on `exp/v11-dev`. Workers author one entry per phase using the standard template below. Empirical metrics are recorded strictly as neutral signed `Delta` (never PASS/FAIL or IMPROVED/REGRESSED).

---

## Standard Worker-Authored Entry Template

Copy this structure for every new phase entry:

```markdown
## Phase <ID>: <Short Title> (<YYYY-MM-DD> -- <STATUS: DONE | READ-ONLY | SPLIT>)

- **Branch / Commit:** `exp/v11-dev @ <hash>` (base: `<parent_hash>`)
- **Mode:** <Read-Only Discovery | Hygiene/Docs | Implementation/Ablation | Red-Team Audit>
- **Hypothesis Budget / Degrees of Freedom:** <count of tested mechanism variants & kept changes>
- **Requested vs. Actually Implemented:**
  - *Requested:* <bulleted summary of Launch Prompt deliverables>
  - *Actually Implemented:* <exact files edited/created and concrete scope delivered>
  - *Deferred / Out-of-Scope:* <anything intentionally parked or escalated>
- **Hard Invariants (PASS / FAIL):**
  - `py_compile -W error`: <PASS/FAIL> | BOM scan (`src/` + `scripts/`): <0 remaining>
  - Numerical parity (`fast/raw`, `prefix_resume`, or `--compare-baseline`): <exact diff>
  - Build/ability/slot/active legality & export checks: <PASS/FAIL/N/A>
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):**
  - *Baseline Reference:* `<baseline_file_or_commit>` (`mean_pcorr = ...`, draft-conditioned `pcorr = ...`, interaction lift = `...`)
  - *Isolated Mechanisms:* `<M1>: Delta = ... +/- ... (z=..., splits=X/5, folds=Y/5)`
  - *Cumulative Stack:* `Delta = ... +/- ... (z=..., splits=X/5, folds=Y/5)`
  - *3-Option Symmetric Diagnosis:* <(1) intended/bug, (2) proxy/execution gap, (3) unknown/inconclusive>
- **Material Movers (`>= 1.0%` up to top 10 + total count; or top 2-3 if none `>= 1.0%`):**
  - <list exact signed deltas or `N/A (zero physics changes)`>
- **Assumptions Added / Updated (`docs/ASSUMPTIONS_AND_RECALIBRATION.md`):**
  - <itemized `[ASSUMPTION]` entries or `None`>
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items:**
  - <itemized escalations to PM triage queue or `None`>
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `<N>` (incl. `<K>` retries) | Post-Report Review Turns = `<M>`
  - *Bugs & Retries (Nature & Quantity):* `<total count>` -- <exact description of each bug/error and fix>
  - *Quirks & Out-of-Scope User Escalations:* <any tooling quirks or user-raised topics escalated to PM>
```

---

## Phase 0A-1: Repo Hygiene, Vortex `v2` Schema & Patch-Boundary Audit (2026-12 -- DONE, Read-Only Discovery)

- **Branch / Commit:** `main @ 0513325` (`v10.0`, read-only -- zero files modified)
- **Mode:** Read-Only Discovery
- **Hypothesis Budget / Degrees of Freedom:** `0` (diagnostic audit only)
- **Requested vs. Actually Implemented:**
  - *Requested:* Audit repository hygiene, Vortex `v2` parquet/manifest schemas, pre-Broker patch boundaries, healing calibration integrity, and `v2` telemetry fields available for `v11`.
  - *Actually Implemented (Read-Only):*
    - Identified 7 `src/` Python files carrying leading UTF-8 BOM (`U+FEFF`): `src/audit_v7_stats.py`, `src/bias_audit.py`, `src/build_v9_time_curve.py`, `src/counter_potency.py`, `src/env_profiler.py`, `src/eval_train_gate.py`, `src/ingest.py`.
    - Confirmed a `1.85x-1.93x` healing double-count bug in `src/audit_v7_stats.py` (`player_healing + self_healing` overlap) inflating calibrated enemy HPS `[TELEMETRY]`.
    - Identified the `6883 -> 6889` Nov 28-29 minor patch boundary `[TELEMETRY]` (justifying trimming Nov 26-29 from `v11` Pure-Patch Train `2026-11-30Z .. 2026-12-10Z`).
    - Identified `6913 -> 6916` Street Brawl `items.upgrades` drift `[VDATA]`/`[TELEMETRY]` and scoped `v11` strictly pre-Broker with a dual holdout (`Dec 16 .. pre-Broker Dec 22` virgin + `Dec 10 .. pre-Broker Dec 22` `~11.6k` combined; exact Dec 22 UTC cutoff to be empirically validated in Phase 0B-2).
    - Audited `v2` Vortex telemetry fields available for `v11` (distance/falloff, `Parry Success/Miss`, `Stun/Immobile` accuracy, `stats.heal_lost`).
    - Captured user gameplay corrections and macro escalations: starting souls `600`, Wave 1 spawn `0:16 -> 0:30` lane arrival, median first buy `63s` `[TELEMETRY]`, map traversal/farming/buffs/objectives, escape-tool split-pushing, and low-priority ROI check on detailed first-order soul income.
- **Hard Invariants (PASS / FAIL):** `N/A` (read-only audit; `main @ 0513325` untouched).
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):** `N/A` (zero physics/code edits).
- **Material Movers:** `N/A` (read-only).
- **Assumptions Added / Updated:** Seeded into `docs/ASSUMPTIONS_AND_RECALIBRATION.md` during Phase 0B-1 (`v7_train_calibration.json` double-count bug, `6883 -> 6889` patch boundary, `6913 -> 6916` Street Brawl drift, starting souls `600` & Wave 1 `0:16 -> 0:30`).
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items:**
  - `stats.heal_lost` exact semantics in `v2` telemetry `[UNCERTAIN - ESCALATE]` (queued for Phase 0B-2 / Phase 1B).
  - Exact Dec 22 pre-Broker UTC cutoff timestamp `[UNCERTAIN - ESCALATE]` (queued for Phase 0B-2 empirical check).
- **Process Log, Bugs & Snags:**
  - Executed as a read-only discovery worker prior to establishing the `v11` Process Log schema (historical exact turn count not retroactively fabricated).

---

## Phase 0A-2: `v10.0` Solver, Flex Discovery & Export UX Defect Audit (2026-12 -- DONE, Read-Only Discovery)

- **Branch / Commit:** `main @ 0513325` (`v10.0`, read-only -- zero files modified)
- **Mode:** Read-Only Discovery
- **Hypothesis Budget / Degrees of Freedom:** `0` (diagnostic audit only)
- **Requested vs. Actually Implemented:**
  - *Requested:* Audit `v10.0` solver trajectories, automated Optional/Flex discovery, and `data/billy_ingame_builds.md` export UX to catalog concrete defects for `v11`.
  - *Actually Implemented (Read-Only):* Confirmed 8 concrete `v10.0` solver/Flex/export defects queued for Phase 6A & Phase 7A:
    1. `Stalker` sign flip in Flex/lane evaluation `[MODEL-MEASURED]`.
    2. Hardcoded `Melee Lifesteal` Flex injection `[MODEL-MEASURED]`.
    3. `_post_delta` pre-`m0` blind spot `[MODEL-MEASURED]`.
    4. `gun_skew` core / ability-order suboptimality `[MODEL-MEASURED]`.
    5. `vs Heavy Spirit` same-minute split & bucket misplacement `[MODEL-MEASURED]`.
    6. False lane headers in exported builds `[MODEL-MEASURED]`.
    7. Contradictory item/swap notes `[MODEL-MEASURED]`.
    8. Stale headers across dossier/exports `[MODEL-MEASURED]`.
- **Hard Invariants (PASS / FAIL):** `N/A` (read-only audit; `main @ 0513325` untouched).
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):** `N/A` (zero physics/code edits).
- **Material Movers:** `N/A` (read-only).
- **Assumptions Added / Updated:** Surfaced `Crushing Fists` `>100%` clip overflow question and export/Flex audit defects logged in `docs/V11_DEV_STATE.md` and `docs/ASSUMPTIONS_AND_RECALIBRATION.md`.
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items:**
  - `Crushing Fists` `>100%` clip overflow behavior `[UNCERTAIN - ESCALATE]` (in PM triage queue).
- **Process Log, Bugs & Snags:**
  - Key process snag identified: worker wasted turns guessing live `src/` API signatures and module paths -- directly resolved in Phase 0B-1 via `inspect`-extracted Core API Signatures in `docs/V11_DEV_STATE.md` Section 3 and `docs/PLAYBOOK.md` Section 6 Lesson #5. (Historical exact turn count not retroactively fabricated.)

---

## Phase 0B-1: Hygiene, Core API Signatures & `v11` Documentation Foundation (2026-12-31 -- DONE)

- **Branch / Commit:** `exp/v11-dev` (cut cleanly from `main @ 0513325`, tag `v10.0`; committed & pushed on `exp/v11-dev` after PM/user review)
- **Mode:** Hygiene & Documentation Foundation (zero physics, solver, timeline, calibration JSON, or data parquet edits)
- **Hypothesis Budget / Degrees of Freedom:** `0` (hygiene & documentation only)
- **Requested vs. Actually Implemented:**
  - *Requested (5 Deliverables):*
    1. Verify clean `main @ 0513325`, cut `exp/v11-dev`, strip UTF-8 BOMs from 7 `src/` files, verify `0` remaining BOMs across `src/` + `scripts/`, `python -W error -m py_compile` on all 7 files, and verify `eval_train_gate.py --compare-baseline data/v10_p3j_oof_baseline.npz` exact `0.000000` delta.
    2. Extract verified Core API Signatures from live `src/` via Python `inspect` (`items_v4.py`, `heroes/billy.py`, `counter_potency.py`, `timeline.py`, `solver.py`, `eval_train_gate.py`).
    3. Create `docs/PLAYBOOK.md`.
    4. Create `docs/V11_DEV_STATE.md`.
    5. Create `docs/V11_CHANGE_LOG.md` and `docs/ASSUMPTIONS_AND_RECALIBRATION.md`.
  - *Actually Implemented:*
    - Stripped leading 3-byte UTF-8 BOM (`U+FEFF`) from all 7 target files (`src/audit_v7_stats.py`, `src/bias_audit.py`, `src/build_v9_time_curve.py`, `src/counter_potency.py`, `src/env_profiler.py`, `src/eval_train_gate.py`, `src/ingest.py`); zero logic or formatting edits (`7 files changed, 7 insertions(+), 7 deletions(-)`).
    - Extracted exact Python `3.13.7` `inspect` signatures/fields/constants across all 6 core modules (confirming `src/__init__.py` and `src/heroes/__init__.py` do not exist).
    - Authored all 4 permanent `v11` docs (`docs/PLAYBOOK.md`, `docs/V11_DEV_STATE.md`, `docs/V11_CHANGE_LOG.md`, `docs/ASSUMPTIONS_AND_RECALIBRATION.md`) as pure-ASCII UTF-8 without BOM.
    - Left `data/phantom_billy_matches.parquet`, `docs/V9_DEV_STATE.md`, and `docs/V10_VAULT_REPORT.md` 100% untouched.
- **Hard Invariants (PASS / FAIL):**
  - BOM scan across `src/` and `scripts/` (`16` files): **PASS** (`0` remaining BOMs).
  - `python -W error -m py_compile` on all 7 edited files: **PASS** (`7/7`).
  - `eval_train_gate.py --compare-baseline data/v10_p3j_oof_baseline.npz` (`19.34s`): **PASS** (exact `0.000000` `mean_delta`, `0.000000` `paired_se`, `aligned = true`, `0.0` delta across all 5 splits).
  - All 4 new `docs/` files: `pure_ascii=True`, `bom=False` (verified on disk).
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):**
  - `mean_cv_pcorr = +0.0392` (`Delta = +0.0000 +/- 0.0000`, `z = +0.00`, `15m=0.0`, `22m=0.0`, `30m=0.0`, `cross_14.4k=0.0`, `cross_25.6k=0.0`).
- **Material Movers:** `N/A` (zero physics, solver, or calibration changes).
- **Assumptions Added / Updated:** Seeded initial `v11` baseline ledger in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` (19 entries across calibration artifacts, model priors, and `[UNCERTAIN - ESCALATE]` items).
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items:**
  - Carried forward `stats.heal_lost` semantics, exact Dec 22 pre-Broker UTC cutoff, and `Crushing Fists` `>100%` clip overflow into `docs/ASSUMPTIONS_AND_RECALIBRATION.md`.
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `6` (incl. `3` failed script retries) | Post-Report Review Turns = `1` (PM-directed `docs/PLAYBOOK.md` governance edits + commit/push).
  - *Bugs & Retries (Nature & Quantity):* `3` script-authoring bugs + `1` UX miss:
    1. *UX Miss (Turn 1):* Omitted a 1-line upfront ETA before a ~20s PS block (`eval_train_gate.py` took `19.34s`, below the `>5 min` warning rule).
    2. *Bug #1 (Turn 2 -- Markdown Fence Truncation):* Embedded literal triple-backticks inside a fenced PowerShell block, prematurely closing the chat code block and truncating the user's clipboard copy so PS 5.1 hung at `>>` until `Ctrl+C`. Fixed via `chr(96) * 3` placeholder substitution.
    3. *Bug #2 (Turn 3 -- Python Raw-String Delimiter Collision, Single Quotes):* Embedded literal `r'''...'''` inside an outer `r'''...'''` string on line 161, causing `SyntaxError: invalid syntax` (exit code 1). Fixed via `chr(39) * 3` placeholder substitution.
    4. *Bug #3 (Turn 5 -- Python Raw-String Delimiter Collision, Double Quotes):* While documenting Bug #2 inside `r"""..."""`, embedded literal `r"""..."""` on line 135, causing `SyntaxError: invalid syntax` (exit code 1). Fixed via `chr(34) * 3` placeholder substitution.
  - *Out-of-Scope User Escalations to PM:*
    1. User hesitance on whether workers should unilaterally add new standing rules (such as upfront 1-line ETAs) to `docs/PLAYBOOK.md` without PM pre-approval (currently marked *(worker-proposed addition pending PM review)* in `docs/PLAYBOOK.md`).
    2. User request that PM require **all workers** to explicitly report the **nature and quantity of bugs** experienced during execution.
  - *PM-Directed Pre-Commit Governance Adjustments (Post-Report Review Turn 1):*
    1. Kept the **1-line upfront ETA** rule in `docs/PLAYBOOK.md` (Sections 1 and 4 #9) as an approved standing rule and removed the provisional tag.
    2. Added **Section 2.6 (Strict `docs/PLAYBOOK.md` Change-Control Policy)** barring workers from unilaterally adding, modifying, or deleting standing rules in `docs/PLAYBOOK.md` (must log in `docs/V11_CHANGE_LOG.md` and propose in PM Handoff; only PM with user sign-off authorizes edits).
    3. Updated **Section 3.7 (Process Log & Snags)** to explicitly mandate reporting both the exact quantity and nature/category of every bug or retry (script/relay bugs, code/logic bugs, environment/API snags).
---

## Phase 0B-2: `v2` Vortex Pre-Broker + Sealed Vault Extraction (2027-01-01 -- DONE)

- **Branch / Commit:** `exp/v11-dev` (base: `e85a916`; committed & pushed on `exp/v11-dev` after PM/user review)
- **Mode:** Data Extraction, Empirical Patch-Boundary Validation & Ledger Update (zero physics, solver, timeline, calibration JSON, or legacy parquet edits)
- **Hypothesis Budget / Degrees of Freedom:** `0` (data pipeline & empirical metadata validation only)
- **Requested vs. Actually Implemented:**
  - *Requested (4 Deliverables):*
    1. Empirical UTC patch-boundary validation (metadata-only Dec 22 Broker cutoff via `6916 -> 6938` `69` added `item_id`s + Nov 28-30 `6883`/`6889`/`6894` UTC verification, zero timezone guessing).
    2. Standalone `v2` Vortex extractor (`src/extract_v2_prebroker.py`) with manifest-first zero-HTTP pruning, `g3`/`g4` handling, exact clean-match filters matching `src/env_profiler.py`, enriched `v11` schema, `--dry-run`, and 3 strictly isolated parquets (`v11_prebroker_train.parquet`, `v11_prebroker_vault_dec10_15.parquet`, `v11_prebroker_vault_virgin_dec16_22.parquet`).
    3. Partition integrity checks, cross-check vs frozen `data/phantom_billy_matches.parquet`, Train-only `stats_heal_lost` resolution, and repo gates (`py_compile -W error`, `0` BOMs, `eval_train_gate.py --compare-baseline` exact `0.000000`).
    4. Update `docs/V11_DEV_STATE.md`, `docs/V11_CHANGE_LOG.md`, and `docs/ASSUMPTIONS_AND_RECALIBRATION.md` + Drive mirror reminder.
  - *Actually Implemented:*
    - Verified `.gitignore` already ignores `data/*.parquet` (no `.gitignore` edit needed) and DuckDB `2.0.1` loads `vortex` natively from `core`.
    - Confirmed `v2/manifest.json` (`v370`, `2027-01-01T05:53:07Z`) has no separate `match_info` table (all match columns denormalized into `match_player`) and is uniformly `g4` (`166` cols, `0` `g3` files remaining). Built defensive `g3`/`g4` `custom_user_stats` extraction regardless.
    - Empirically proved `steam-info` timestamps are `PST (UTC-8)` `[TELEMETRY]`:
      - `6889` (`+25` base HP, `near_player_split_pct 25->40`): `2026-11-29T17:57:48` PST = `2026-11-30T01:57:48Z`; Billy `stats.max_health[1]` floor shifted `750 -> 775` cleanly at `02:00Z` (`n_le_750`: `5`, `6` in `00Z`/`01Z` -> `0` from `02Z` onward). User approved **Option A** locking Pure-Patch Train lower cutoff to **`2026-11-30T03:00:00Z`** (1h clean post-`6889` buffer). Logged `6894` (`rejuvinator_drop_duration 7.5->6.5`) at `2026-12-01T13:06:35` PST = `2026-12-01T21:06:35Z` for PM awareness.
      - `6938` (Broker launch, `+69` items vs `6916`): `2026-12-22T13:49:40` PST = `2026-12-22T21:49:40Z`; metadata-only hourly scan confirmed `0` Broker `item_id` matches across every hour through `20:59:59Z` (note: `corrupted_penalty_seed > 0` is present on 100% of Dec 21 matches and is NOT a Broker discriminator). Earliest Broker `item_id` match occurred at `2026-12-22T21:57:49Z` (all modes, `mid=159056133`, `StreetBrawl/Unranked`) and `2026-12-22T21:58:33Z` (Normal, `mid=159056163`, `Normal/Unranked`), giving a `57+ min` clean buffer before locked Virgin Vault upper cutoff **`< 2026-12-22T21:00:00Z`**.
    - Created `src/extract_v2_prebroker.py` (`33,477` bytes, pure ASCII, no BOM) selecting `365/2,539` Vortex files (`85.6%` zero-HTTP pruned: `274` `base` `part-146..159` + `39` `residual` + `52` `delta`), extracting `155` columns (`47` baseline + `47` `v2` extra + `61` flat snake_case `cus_*`).
    - Extracted and wrote 3 strictly disjoint Zstd parquets (`21,562` clean matches, `5,141.34s` wall time):
      1. `data/v11_prebroker_train.parquet`: **`9,882` matches** (`118,584` rows, `155` cols, `145.7 MB`, `2026-11-30T03:00:55Z .. 2026-12-09T23:57:03Z`).
      2. `data/v11_prebroker_vault_dec10_15.parquet`: **`5,550` matches** (`66,600` rows, `155` cols, `81.8 MB`, `2026-12-10T00:00:44Z .. 2026-12-16T02:02:52Z`, SEALED).
      3. `data/v11_prebroker_vault_virgin_dec16_22.parquet`: **`6,130` matches** (`73,560` rows, `155` cols, `90.1 MB`, `2026-12-16T02:03:33Z .. 2026-12-22T20:58:27Z`, 100% VIRGIN SEALED).
      - Combined Pre-Broker Holdout: **`11,680` matches** (`5,550 + 6,130`).
    - Cross-checked `match_id` overlap vs frozen `data/phantom_billy_matches.parquet` (`Nov 30 03Z..Dec 10Z`: `9,859` shared / `99.81%`, `+23` `v2`-only backfilled, `-19` legacy-only where all `19` legacy-only rows had `average_badge_team0 = 0, average_badge_team1 = 0` in `v1`; Dec 10-15 Vault ID-only overlap: `5,464` shared / `99.91%`, `+86` `v2`-only backfilled, `-5` legacy-only; `136` pre-`6889` Nov 30 `00Z..03Z` matches cleanly trimmed).
    - Resolved `stats_heal_lost` strictly on Train (`data/v11_prebroker_train.parquet`, `19,764` team-matches) `[TELEMETRY]`: cross-team `sum(Team A stats_heal_prevented)` vs `sum(Team B stats_heal_lost)` gives **`r = 0.999983`** (same-team control `r = 0.197647`), `sum(hl)/sum(hp) = 1.001442` (`46,091,057 / 46,024,693`), `75.14%` exact `0`-diff, `98.81%` within `5%`, `100.00%` enemy `hp == 0` when `hl == 0`. Bonus player-level verification on `118,584` Train rows: `stats_player_healing == stats_self_healing + stats_teammate_healing` holds identically on **`100.00%`** of rows (directly confirming the `src/audit_v7_stats.py` double-count bug).
    - Updated `docs/V11_DEV_STATE.md` (incl. exact 155-col schema reference & post-Broker event note), `docs/ASSUMPTIONS_AND_RECALIBRATION.md`, `docs/V11_CHANGE_LOG.md`, and applied the PM + User approved Remote I/O ETA rule to `docs/PLAYBOOK.md` (left all frozen `v10.0` code/data/docs untouched).
  - *Deferred / Out-of-Scope:* None (Drive mirror to `G:\My Drive\deadlock-builder-data\data\` is a user-executed local copy step provided at Stop 2).
- **Hard Invariants (PASS / FAIL):**
  - `python -W error -m py_compile src/extract_v2_prebroker.py`: **PASS**
  - BOM scan across `src/` & `scripts/`: **PASS** (`0` BOM files)
  - All 3 output parquets (`155` cols each): **PASS** (`0` duplicate `(match_id, player_slot)` pairs, `0` cross-file `match_id` overlaps, `0` matches `!= 12` rows / `!= 12` unique heroes / `!= 1` Billy / `> 0` abandon, `0` nulls across all 155 columns, `0` Broker `item_id` rows, `100%` UTC bounds compliance, identical schemas across all 3 files).
  - `eval_train_gate.py --compare-baseline data/v10_p3j_oof_baseline.npz` (`18.0s`): **PASS** (exact `0.000000` `mean_delta`, `0.000000` `paired_se`, `aligned = true`, `0.0` across all 5 splits).
  - `docs/` updates: `pure_ascii=True`, `bom=False` across all 3 modified docs.
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):**
  - *Baseline Reference:* `data/v10_p3j_oof_baseline.npz` (`mean_cv_pcorr = +0.0392`, `n_train = 13,908`).
  - *Cumulative Stack:* `Delta = +0.0000 +/- 0.0000` (`z = +0.00`, `5/5` splits exact `0.0`).
  - *3-Option Symmetric Diagnosis:* `N/A` (zero physics, solver, or evaluator edits).
- **Material Movers:** `N/A` (zero physics, solver, or calibration changes).
- **Assumptions Added / Updated (`docs/ASSUMPTIONS_AND_RECALIBRATION.md`):**
  - Updated `v7_train_calibration.json`, `6883 -> 6889`, and `6916 -> 6938` rows with empirically verified `[TELEMETRY]` timestamps and `player_healing == self_healing + teammate_healing` (`100.00%`) confirmation.
  - Added verified `v2` healing semantics row (`stats_heal_lost` = victim-side mirror of enemy `stats_heal_prevented`).
  - Resolved and removed `stats.heal_lost` and `Exact Dec 22 pre-Broker UTC cutoff` from Section 3 open `[UNCERTAIN - ESCALATE]` queue.
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items:**
  - `None` new (`2` prior queue items resolved in Phase 0B-2; `Crushing Fists >100% clip overflow` remains in PM triage queue).
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `7` (incl. `2` failed-script retries; plus `1` Stop 1 user approval gate between Turns 3-4 and `1` mid-run user ETA check during Turn 5) | Post-Report Review Turns = `1` (PM + User approved `docs/PLAYBOOK.md` Remote I/O ETA rule, `docs/V11_DEV_STATE.md` 155-col schema & post-Broker note, Drive mirror verification, commit & push).
  - *Bugs & Retries (Nature & Quantity):* `3` total issues (`1` script/schema-assumption bug, `1` environment/API syntax snag, `1` major runtime ETA estimation error):
    1. *Script / Schema-Assumption Bug (Turn 1):* Assumed a separate `match_info` table existed in `v2/manifest.json`, causing `CatalogException: Table with name mi_dec22 does not exist` at Step 8 when `v2` actually denormalizes all match metadata into `match_player`. Fixed in Turn 2 by querying `match_player` directly.
    2. *Environment / API Syntax Snag (Turn 2):* Used deprecated DuckDB single-arrow lambda syntax (`x -> ...`) inside `list_filter`, triggering `BinderException` on DuckDB `2.0.1`. Fixed in Turn 3 using `lambda x: ...`.
    3. *Major Runtime ETA Estimation Error (Turn 5 -- flagged by user for PM):* Estimated `~4-10 min` for the `365`-file Vortex extraction when actual wall time was **`5,141.34s` (`85.7 min`)** -- an `~8.6x-21x` underestimate. Root cause: assumed multi-file DuckDB parallelism would run faster than linear extrapolation from the 1-file `9.57s` smoke test (`44.0 min` linear), whereas wide remote Vortex HTTP range reads across `274` `base` files (`94.34 GB` raw) actually degraded to `~16.9s/file` (`4,624s` for `base` + `259.5s` `residual` + `255.0s` `delta`).
  - *PM-Directed Pre-Commit Adjustments (Post-Report Review Turn 1):*
    1. Added the PM + User approved **Remote I/O & Multi-File ETA Calibration Rule** to `docs/PLAYBOOK.md` (Section 1 + Section 4 #9 pointer).
    2. Added the exact 155-column schema reference (and corrected `46 -> 47` `DIRECT_EXTRA_COLS` doc count) plus the post-Broker event note to `docs/V11_DEV_STATE.md`.
    3. Confirmed Google Drive mirror of all 3 `data/v11_prebroker_*.parquet` files (`317.6 MB`) to `G:\My Drive\deadlock-builder-data\data\`.
  - *Quirks & Out-of-Scope User Escalations:*
    - User explicitly requested reporting the Turn 5 runtime ETA estimation error (`~4-10 min` vs `85.7 min`) to the PM.
    - Note for PM: `6894` (`rejuvinator_drop_duration 7.5->6.5`) landed at `2026-12-01T21:06:35Z` inside the `Nov 30 03Z..Dec 10Z` Train window (minor Rejuvenator drop-timer tweak; logged in `docs/V11_DEV_STATE.md` and `docs/ASSUMPTIONS_AND_RECALIBRATION.md`).
