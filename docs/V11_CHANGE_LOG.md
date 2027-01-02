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
---

## Phase 1B: Combat-Only Enemy HPS Estimation & Pure-Patch Train Calibration (2027-01-01 -- DONE)

- **Branch / Commit:** `exp/v11-dev` (base: `6375e1d`; finalized & pushed on `exp/v11-dev` with `data/v11_p0_oof_baseline.npz` force-added as tracked baseline after PM Review Turns 1-2)
- **Mode:** Implementation, Calibration & Isolated Neutral-`Delta` Ablation
- **Hypothesis Budget / Degrees of Freedom:** `1` approved estimator family (`Option 2-v2`, `1` explicit physical prior `V11_K_NONLETHAL = 1.5` applied strictly to non-lethal damage; `0` OOF hill-climbing or parameter sweeps)
- **Requested vs. Actually Implemented:**
  - *Requested:* Inspect live healing/calibration/eval paths; profile clean vs. double-counted healing, non-combat floor, `stats_heal_lost` anti-heal anchor, active combat duty cycle, and read-only enemy barriers on `data/v11_prebroker_train.parquet` (`n=9,882`); present Stop 1 Design Gate with 2-3 candidate active-fight HPS estimators; implement opt-in `v11` calibration/eval flags (`audit_v7_stats.py`, `solver.py`, `eval_train_gate.py`, plus `env_profiler.py` L447 check); snapshot `data/v11_p0_oof_baseline.npz`; run isolated (`A`, `B`, `C`) + cumulative (`A+C`) neutral-`Delta` OOF ablations and Materiality-Scaled Movers; check `HIGH_SUSTAIN_P75_MULT`; pass all hard gates and update `V11_DEV_STATE.md` (incl. Phase 5 `Crushing Fists` escalation), `ASSUMPTIONS_AND_RECALIBRATION.md`, and `V11_CHANGE_LOG.md`.
  - *Actually Implemented:*
    - Audited and resolved 4 compounding legacy calibration distortions `[TELEMETRY]`: (1) `player_healing + self_healing` double-count (`~1.9x`), (2) erroneous enemy `stats_heal_prevented` added instead of victim `stats_heal_lost`, (3) hardcoded `/ 300.0` denominator (`early` `360s` overstated `1.20x`, `mid` `180s` understated `0.60x`), and (4) hidden `* 3.2` multiplier in `src/solver.py` L124.
    - Verified `[TELEMETRY]` on zero-kit-heal heroes (`n=18,815` at `early_4.8k`) that base HP regen, spawn fountain, Healing Bats, Medic Troopers, and standard OOC regen items are NOT recorded in `stats_player_healing` (`p50=0.00, p90=0.00`), whereas **`Fortitude`** (`+6.64/+4.91/+3.85 HP/s` hero-FE OLS; independently confirmed by `stats_heal_lost` anti-heal dilution `0.0460 -> 0.0257` at `late`) and **`Healing Rite`** ARE recorded.
    - Extended `src/audit_v7_stats.py` with opt-in `--v11` / `--parquet` / `--out` / `--skip-confounder` implementing Option 2-v2 (`data/v11_train_calibration.json`, `n=9,882`: `early 7.16/11.01`, `mid 12.91/18.32`, `late 27.84/36.51`, `end 40.00/51.96`; per-checkpoint `high_sustain_p75_mult = 2.183x / 2.572x / 2.576x / 2.611x`, mean `2.486x`), preserving legacy `v7` mode intact.
    - Fixed `src/env_profiler.py` L447 (`player_healing + self_healing` -> `player_healing`; standalone script, `0.000000` impact on `eval_train_gate.py`/`solver.py`).
    - Added opt-in `cal_path` and `load_high_sustain_mult()` to `src/solver.py` (`load_calibrated_checkpoints`, `_HighSustainScopedModel`) and opt-in `--parquet` / `--cal-path` (with Vault-path guard) to `src/eval_train_gate.py`.
    - Snapshotted `data/v11_p0_oof_baseline.npz` (`n=9,882`, frozen `v10.0` physics + `v7` cal: `mean_pcorr = +0.037466`, neutral `-0.001734` dataset shift vs `v1` `n=13,908`).
    - Profiled read-only enemy barriers (`d_player_barriering` nonzero `13.6%->20.7%->32.3%->36.5%`, conditional median `301->331->751->918`, averaging `49.5%->59.8%` of `d_pheal` at `late/end`) for Phase 1A/2A context.
    - Updated `docs/V11_DEV_STATE.md` (incl. Phase 5D `Crushing Fists` multi-target stun escalation, verified 61-col `cus_*` semantics, 3 untouched legacy `v7` call-sites for Phase 2A/6, and Phase 4A/4C survival-coupled fight duration critique), `docs/ASSUMPTIONS_AND_RECALIBRATION.md`, `docs/V11_CHANGE_LOG.md`, and applied 5 PM+User authorized `docs/PLAYBOOK.md` amendments (Before-and-After ETA, Proactive Turn-Splitting Ceilings + No-Truncation Recovery, Live Running Turn & Retry Counter, PM-Only Phase Placement, Explicit User-vs-PM Addressing & 1-Click PM Relay Block).
  - *Deferred / Out-of-Scope:* Per-match draft-specific enemy sustain & barrier modeling (Phase 1A/2A); user critique on Billy survival extending total fight duration & preventing team collapse (escalated unplaced to PM).
- **Hard Invariants (PASS / FAIL):**
  - `py_compile -W error` (`src/audit_v7_stats.py`, `src/env_profiler.py`, `src/solver.py`, `src/eval_train_gate.py`): **PASS** | BOM scan (`src/` + `scripts/`): **PASS** (`0` remaining)
  - Legacy parity (`eval_train_gate.py --compare-baseline data/v10_p3j_oof_baseline.npz`): **PASS** (exact `0.000000` `mean_delta`, `0.000000` `paired_se`, `5/5` splits exact `0.0`)
  - Frozen archives (`data/v7_train_calibration.json`, `data/v10_p3j_oof_baseline.npz`, `data/phantom_billy_matches.parquet`, `docs/PLAYBOOK.md`, `docs/V9_DEV_STATE.md`, `docs/V10_VAULT_REPORT.md`): **PASS** (untouched)
  - Build/ability/slot/active legality & export checks: `N/A` (no solver/timeline/export logic altered)
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY, `data/v11_prebroker_train.parquet`, `n=9,882`):**
  - *Baseline Reference:* `data/v11_p0_oof_baseline.npz` (`mean_pcorr = +0.037466` | `15m=+0.02822`, `22m=+0.03101`, `30m=+0.04439`, `cross_14.4k=+0.03437`, `cross_25.6k=+0.04934`)
  - *Isolated Mechanisms:*
    - **Ablation A (Non-Heal Refresh Only):** `mean_pcorr = +0.037460`, `Delta = -0.000007 +/- 0.000034` (`z = -0.21`, `splits = 1/5`, `folds = 1/5`)
    - **Ablation B (Double-Count Fix Only, `/300s * 3.2`):** `mean_pcorr = +0.037000`, `Delta = -0.000467 +/- 0.000176` (`z = -2.65`, `splits = 0/5`, `folds = 1/5` | `30m d=-0.001085`, `cross_25.6k d=-0.000721`)
    - **Ablation C (Option 2-v2 Combat-Only HPS Only):** `mean_pcorr = +0.037390`, `Delta = -0.000076 +/- 0.000032` (`z = -2.38`, `splits = 2/5`, `folds = 1/5` | `15m d=+0.000037`, `cross_14.4k d=+0.000101`, `22m d=-0.000083`, `cross_25.6k d=-0.000151`, `30m d=-0.000284`)
  - *Cumulative Stack (`A + C`, full `data/v11_train_calibration.json`):* `mean_pcorr = +0.037384`, `Delta = -0.000083 +/- 0.000046` (`z = -1.79`, `splits = 2/5`, `folds = 1/5`; fold deltas `+0.000168, -0.000076, -0.000140, -0.000185, -0.000159`)
  - *3-Option Symmetric Diagnosis (for tiny `A+C` shift `-0.000083` & split sign pattern):*
    1. **Bug / Missing Cost / Offsetting Error:** Fixing the broken `mid_14.4k` `180s/300s` denominator raised `mid` HPS (`8.40 -> 12.91`), lifting both mid-game splits (`15m +0.000027`, `cross_14.4k +0.000088`). At `late`/`end`, stripping `Fortitude` + double-count lowered average-lobby HPS slightly (`31.1->27.8`, `46.0->40.0`); because average-lobby `eval_train_gate.py` cannot yet condition on whether the enemy draft actually has high sustain (Phase 2A), average-lobby `pcorr` penalizes any reduction in anti-heal credit when players selectively buy `Healbane`/`Decay`/`Toxic Bullets` in high-sustain drafts (selection proxy). Alternatively, `k_nonlethal = 1.5` could slightly overestimate non-lethal combat seconds at `late/end` (under-estimating true in-fight HPS by `~10-15%`).
    2. **Real Playerbase Execution / Awareness Gap:** Players in `22m/30m` matches buy anti-heal predominantly into heavy-sustain drafts (or teams that are snowballing with lifesteal), creating positive selection on anti-heal items that an unconditioned average-lobby HPS downward adjustment slightly reduces.
    3. **Unknown / Inconclusive:** At `|Delta| = 0.000083` (`z = -1.79`, `< 1/12` of the `0.0010` material threshold), the average-lobby shift is statistically marginal and cannot cleanly separate selection bias from `k_nonlethal` calibration until Phase 2B draft-conditioned `pcorr` and counter-item interaction lift are live.
- **Material Movers (`>= 1.0%` up to top 10 + total count; or top 2-3 if none `>= 1.0%`):**
  - **Neutral Lobby (`Phantom_Cluster0_Bashdown`):** `0` items `>= 1.0%` at all checkpoints.
    - `mid_14.4k` top 3: `Decay +0.144%` (`+6.87%->+7.03%`), `Healbane +0.133%` (`+3.82%->+3.96%`), `Spirit Burn +0.111%` (`+7.88%->+8.00%`). Watchlist: `Toxic Bullets +0.064%`, `Inhibitor +0.049%`, `Crippling Headshot +0.034%`, `Cheat Death -0.014%`.
    - `late_25.6k` top 3: `Juggernaut -0.103%`, `Plated Armor -0.101%`, `Bullet Resilience -0.074%`. Watchlist: `Healbane -0.064%`, `Spirit Burn -0.054%`, `Decay -0.053%`, `Inhibitor -0.025%`, `Crippling Headshot -0.018%`, `Toxic Bullets -0.008%`, `Cheat Death -0.006%`.
    - `end_38.4k` top 3: `Juggernaut -0.112%`, `Decay -0.105%`, `Healbane -0.103%`. Watchlist: `Spirit Burn -0.102%`, `Inhibitor -0.069%`, `Cheat Death -0.050%`, `Toxic Bullets -0.040%`, `Crippling Headshot -0.017%`.
  - **High-Sustain Stress (per-checkpoint `high_sustain_p75_mult`):** `0` items `>= 1.0%` at all checkpoints.
    - `mid_14.4k` top 3: `Healbane +0.603%` (`+4.43%->+5.06%`), `Decay +0.597%` (`+7.48%->+8.12%`), `Spirit Burn +0.448%` (`+8.33%->+8.82%`). Watchlist: `Toxic Bullets +0.243%`, `Inhibitor +0.219%`, `Crippling Headshot +0.162%`, `Cheat Death -0.014%`.
    - `late_25.6k` & `end_38.4k` anti-heal watchlist: nearly invariant (`-0.050%` to `+0.011%`) because higher empirical `Top2_p90 / p75` (`2.58x-2.61x` vs `2.25x`) offsets `Fortitude`-stripped `p75`.
- **Assumptions Added / Updated (`docs/ASSUMPTIONS_AND_RECALIBRATION.md`):**
  - Updated `v7_train_calibration.json` -> `v11_train_calibration.json` and `HIGH_SUSTAIN_P75_MULT` entries.
  - Added 3 `[ASSUMPTION]` entries with invalidation triggers: `V11_K_NONLETHAL = 1.5`, residual `dtaken==0` sub-step `f_comb_post` proxy, and linear hero-FE OLS `Fortitude`+`Healing Rite` OOC stripping.
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items:**
  - `None` new in Section 3 Sandbox queue (all healing telemetry semantics resolved via Train data).
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `9` (incl. `3` failed-script retries + `2` platform response-generation failures) | Post-Report Review Turns = `3` (Review Turn 1 + 1b retry for Check 3 dtype bug + Review Turn 2A/2B doc polish & commit/push).
  - *Bugs & Retries (Nature & Quantity):* `4` script/env bugs (`3` Execution, `1` Review) + `2` platform response failures + `2` minor UX/warning snags (self-audited from Turn 1 onward):
    1. *Script / Schema-Assumption Bug (Exec Turn 1):* Assumed `team` column was integer `0/1` (`1 - tm`), causing `TypeError: unsupported operand type(s) for -: 'int' and 'str'` (`team` is `'Team0'`/`'Team1'`). Fixed in Exec Turn 2.
    2. *Environment / Windows Pipe Encoding Snag (Exec Turn 6):* `subprocess.run(..., capture_output=True, text=True)` defaulted child stdout pipe to `cp1252`, crashing `eval_train_gate.py --compare-baseline` on Unicode `Delta` (`U+0394`) at L452. Fixed in Exec Turn 7 with `PYTHONUTF8=1` / `PYTHONIOENCODING=utf-8` and explicit `encoding="utf-8"`.
    3. *Script / String-Escape Bug (Exec Turn 8):* Wrote a `\u` escape inside a non-raw triple-quoted Python string when appending to `docs/V11_CHANGE_LOG.md`, emitting a literal `U+0394` byte caught by the pure-ASCII hygiene gate. Fixed in Exec Turn 9.
    4. *Script / Dtype Bug (Review Turn 1):* Check 3 promoted Polars `uint64` + `int64` to `float64` on `starts`, causing `IndexError` at L417. Fixed in Review Turn 1b (`2.56s`) with explicit `np.int64`.
    5. *Platform Response-Generation Failures (`2` occurrences: after Exec Turn 2 stdout and after Stop 1 user approval):* Long single-turn responses failed to emit and required user nudges; resolved by splitting across focused turns.
    6. *Minor Non-Fatal / UX Snags (`2`):* Non-fatal `RuntimeWarning: Mean of empty slice` on `low15_l` in Exec Turn 2 + manual turn-label slip after Exec Turn 6 retry; and a relay-clarity miss after Review Turn 1b (omitted clear PM-only label & 1-click relay block, fixed immediately).
  - *PM Post-Report Review Turn 1 Verifications (All Read-Only, Confirmed `[TELEMETRY]`):*
    1. Zero double-subtraction in `f_comb_post`: `src/audit_v7_stats.py` L188 subtracts Fortitude/HRite from every substep before computing `dtaken==0` vs `dtaken>=0.25*HP`; `stats_player_damage_taken` proved 100% hero-only (`r=0.999999`, `sum(taken)/sum(dealt)=1.000000` on `19,764` team-matches); remaining `dtaken==0` mass is `95.1%..99.8%` PvE farming + kit/lifesteal/OOC teammate healing.
    2. Zero stray `* 3.2` multipliers: only `src/solver.py` L154 exists (strictly bypassed when `hps_already_active_fight=True`); 3 legacy `v7` call-sites (`solver.py` L2940/L4514, L3009/L3607, `eval_train_gate.py` L254) intentionally left untouched for Phase 2A/6 cutover.
    3. Full 61-col `cus_*` audit (`n=9,882`): `0/61` cumulative; strict binary `eqTS% + empty% == 100%`; `cus_bullet_*` (`7` cols) are signed deltas of cumulative integer `%` (`min=-94..-41`); `cus_*_dist_*` (`32` cols) are per-interval damage sums; `cus_comeback_gold_urn` & `cus_trooper_kill_excluded` (`2` cols) are `100%` empty `[]`.
  - *Quirks & Out-of-Scope User Escalations:*
    1. *User Process Preference (Playbook candidate):* When responses risk hitting output limits, split them across turns rather than shortening/omitting reasoning or important details.
    2. *User Governance Question:* Should deciding which roadmap phase an out-of-scope observation belongs in remain strictly PM scope (worker describes gap unplaced) rather than worker-suggested?
    3. *User Modeling Critique (kept unplaced for PM triage):* `death_ttk_s` only captures fights ending in death; evaluating Billy's build value should consider total potential fight length and survival-driven team impact (when Billy survives longer, he keeps dealing damage, absorbing damage, and peeling so his team fights longer/more effectively; when he dies, the team collapses faster).
    4. *Data Quirk Noted:* `cus_acc_*` columns in `v2` parquets are per-interval counts (NOT cumulative like `stats_*`).
---

## Phase 1A-0: Audit Prep, 156-Item Reference Screen & Stratified 4-Batch Lock (2027-01-01 -- DONE)

- **Branch / Commit:** `exp/v11-dev` (base: `5c1ffd9`; committed & pushed on `exp/v11-dev` after PM Final Review Turn 1)
- **Mode:** Deterministic Audit Prep, Asset/Telemetry Extraction & Schema Lock (zero physics, solver, timeline, or calibration edits; PM+User authorized `docs/PLAYBOOK.md` governance amendments applied in Review Turn 1)
- **Hypothesis Budget / Degrees of Freedom:** `0` (deterministic data prep, rubric/schema specification, and non-binding item scan only)
- **Requested vs. Actually Implemented:**
  - *Requested:* Reconcile hero IDs across `data/assets/`, `src/counter_potency.py`, and `data/v11_prebroker_train.parquet` (`n=9,882`); inspect `ability_stats` format; screen all 156 shop items; extract per-hero Train telemetry and stratified `11/11/11/10` 4-batch split; pass Stop 1 Design Gate; implement `src/prep_hero_audit.py` + Git-tracked `data/audit_packets/` (`manifest.json`, `batch_1..4.json`) with zero legacy `counter_potency.py` anchoring; initialize `docs/ENEMY_ABILITY_AUDIT.md`; update `docs/V11_DEV_STATE.md` (incl. Phase 2A & Phase 6B Fed-Carry & Build-Aware Enemy Threat Weighting escalation) and `docs/V11_CHANGE_LOG.md`; verify all hard gates.
  - *Actually Implemented:*
    - Reconciled exact `43/43` enemy hero parity (`data/assets/heroes.json`, `src/counter_potency.py`, `data/v11_prebroker_train.parquet` `n=9,882`, `4/4` signature/ult abilities per hero, lowest coverage `Baba` `n=752` / `4.7%` enemy-side) and `156/156` shop item parity `[VDATA][TELEMETRY]`.
    - Verified `ability_stats` (`34,956/108,702` enemy rows, `12` unique keys) tracks permanent-stacking counters only (not general per-ability damage/casts), confirming packet design pairing full `.vdata` ability specs with hero-level Train telemetry `[TELEMETRY]`.
    - Applied Stop 1 PM + User architectural pivot: decoupled hero-kit physics from subjective counterbuy sorting, expanded rubric to **14 orthogonal hero-kit axes** (`raw x reliability = effective`, explicit `enemy_barrier_shield_threat` + per-ability `barrier_damage_type`, split `single_hit_spirit_nuke_threat` vs. `telegraphed_spell_parry_dodge_threat`, promoted `ability_cast_spam_threat`), saved 156-item `.vdata` scan purely as non-binding `phase2a_axis_coupling_candidates` in `manifest.json`, and stripped all legacy `src/counter_potency.py` values out of `batch_1..4.json`.
    - Created `src/prep_hero_audit.py` (`465` lines, `28,642` bytes, includes `--generate` and `--print-batch B --slice START:END` reader + Vault guard) and generated Git-tracked `data/audit_packets/`: `manifest.json` (`100.2 KB`), `batch_1.json` (`182.3 KB`), `batch_2.json` (`177.9 KB`), `batch_3.json` (`177.2 KB`), `batch_4.json` (`158.1 KB`) in `0.37s`.
    - Initialized `docs/ENEMY_ABILITY_AUDIT.md` (`137` lines) with locked 14-axis rubric, provenance key, 5-band calibration anchors, JSON/Markdown schemas, and 4-batch completion tracker.
    - Updated `docs/V11_DEV_STATE.md` (Section 3.8, Phase 1A-0 status, 14-axis architecture, and Phase 2A / Phase 6B Fed-Carry & Build-Aware Enemy Threat Weighting user escalation), `docs/V11_CHANGE_LOG.md`, and applied PM+User authorized `docs/PLAYBOOK.md` governance amendments in Review Turn 1 (Meta-Principle, Interface-First Delegation, Visible PM Freshness Ticker, Direct User<->Worker Domain Loop & No-Rushing Ownership, Broadened PM Handoff Routing, and drop post-mortem rule). Left `docs/ASSUMPTIONS_AND_RECALIBRATION.md` untouched (zero new model priors introduced).
  - *Deferred / Out-of-Scope:* Subjective hero ability scoring (Batches 1-4), cross-batch consistency check & post-audit diff vs. legacy `src/counter_potency.py` (Red-Team), and mechanical item-to-axis coupling (Phase 2A).
- **Hard Invariants (PASS / FAIL):**
  - `py_compile -W error` (`src/prep_hero_audit.py`): **PASS** | BOM scan (`src/` + `scripts/`, `18` `.py` files): **PASS** (`0` remaining)
  - Packet invariants (`data/audit_packets/`): **PASS** (`43/43` unique enemy heroes, `0` duplicates, Billy #72 excluded, `4/4` abilities each, `0` legacy `counter_potency` strings or imports, `0` Vault access, pure ASCII + no BOM across all 5 JSON files, `--print-batch 1 --slice 0:2` verified).
  - Legacy parity (`eval_train_gate.py --compare-baseline data/v10_p3j_oof_baseline.npz`, `19.93s`): **PASS** (exact `0.000000` `mean_delta`, `0.000000` `paired_se`, `aligned = true`, `5/5` splits exact `0.0`).
  - Hygiene & frozen archives: **PASS** (`pure_ascii=True`, `bom=False` across all 5 `docs/` files and 5 `data/audit_packets/*.json` files; Vault parquets and all frozen `v10.0` archives untouched).
  - Build/ability/slot/active legality & export checks: `N/A` (zero physics, solver, timeline, or export edits).
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):**
  - *Baseline Reference:* `data/v10_p3j_oof_baseline.npz` (`mean_cv_pcorr = +0.0392`, `n_train = 13,908`).
  - *Cumulative Stack:* `Delta = +0.0000 +/- 0.0000` (`z = +0.00`, `5/5` splits exact `0.0`).
  - *3-Option Symmetric Diagnosis:* `N/A` (zero physics, solver, or calibration edits).
- **Material Movers (`>= 1.0%` up to top 10 + total count; or top 2-3 if none `>= 1.0%`):**
  - `N/A (zero physics, solver, or calibration changes)`
- **Assumptions Added / Updated (`docs/ASSUMPTIONS_AND_RECALIBRATION.md`):**
  - `None` (zero new model or calibration priors introduced; Batches 1-4 will tag hero-level reliability judgments `[ASSUMPTION]` directly inside `data/v11_hero_ability_audit.json`).
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items:**
  - `None` new in Phase 1A-0 (Batches 1-4 will surface per-ability `.vdata` ambiguities such as Dispel/Counterspell edge cases into the PM triage queue).
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `7` (incl. `0` retries; plus `1` Stop 1 PM+User Design Gate between Turns 2 and 3) | Post-Report Review Turns = `1` (PM+User authorized `docs/PLAYBOOK.md` governance amendments, pre-commit gates, and commit/push on `exp/v11-dev`).
  - *Bugs & Retries (Nature & Quantity):* `0` total (`0` script/relay bugs, `0` code/logic bugs, `0` environment/API snags, `0` platform drops).
  - *Quirks & Out-of-Scope User Escalations:*
    - `ability_stats` in `v2` parquets contains only `12` permanent-stacking keys across `34,956/108,702` enemy rows (not general per-ability damage/casts); documented cleanly in `manifest.json` and packet telemetry design.
    - User escalation (already placed by PM into Phase 2A & Phase 6B in `docs/V11_DEV_STATE.md`): **Fed-Carry & Build-Aware Enemy Threat Weighting** (non-uniform enemy threat weighting by net worth / damage share / item build, plus fed single-carry / spirit-nuker Flex stress scenarios).
---

## Phase 1A Batch 1: 11-Hero Enemy Ability Audit (2027-01-02 -- DONE)

- **Branch / Commit:** `exp/v11-dev` (base: `b529c18`)
- **Mode:** First-Principles Ability Audit & Docs (zero `src/` edits)
- **Hypothesis Budget / Degrees of Freedom:** `0` physics/solver variants tested (`11` Batch 1 enemy heroes audited across `44` signature/ult abilities and `14` locked orthogonal hero-kit axes; `1` read-only global 43-hero telemetry anchor recalibration pass during User calibration).
- **Requested vs. Actually Implemented:**
  - *Requested:* Produce `data/audit_packets/audit_batch_1.json` for 11 assigned heroes (Shiv 19, Mina 63, Dynamo 11, Silver 80, Yamato 27, Ivy 20, Apollo 77, Graves 76, Rat King 84, Mirage 52, Solomon 85), append 11 Section 4.2 entries and flip Batch 1 to `DONE` in `docs/ENEMY_ABILITY_AUDIT.md`, log genuine `[UNCERTAIN - ESCALATE]` ambiguities in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3, append this `docs/V11_CHANGE_LOG.md` entry, and apply the PM+User-authorized `docs/PLAYBOOK.md` `Set-Location` amendment.
  - *Actually Implemented:* All 5 deliverables completed and verified (`data/audit_packets/audit_batch_1.json`, `docs/ENEMY_ABILITY_AUDIT.md`, `docs/ASSUMPTIONS_AND_RECALIBRATION.md`, `docs/V11_CHANGE_LOG.md`, `docs/PLAYBOOK.md`). Confirmed Patch 5044 barriers are universal (`barrier_damage_type: "all"` across all 32 active `MODIFIER_VALUE_BARRIER_HEALTH` entries), separated kit vs. item-sourced and self vs. team barriering via Train telemetry, and anchored `MelP`/`Sust`/`Barr`/`Gun` against global 43-hero ceilings. Zero reads/greps/imports of `src/counter_potency.py`; `item_potency_overrides: {}` across all 11 heroes.
  - *Deferred / Out-of-Scope:* Batches 2-4 (32 remaining heroes), fresh Red-Team cross-batch consistency audit & legacy `counter_potency.py` diff, Phase 2A mechanical item-to-axis coupling, and PM-placed out-of-scope observations below.
- **Hard Invariants (PASS / FAIL):**
  - `py_compile -W error`: `N/A` (zero `.py` edits) | ASCII & BOM scan (`5` modified files): **PASS** (`bom=False`, `pure_ascii=True` on all 5 files)
  - Batch 1 deterministic schema/rubric gate: **PASS** (`VALIDATION_ERRORS=0`; `11/11` exact `batch_1.json` order, `4/4` abilities, `14/14` axes, `17/17` `mechanic_flags`, `100%` `0.05` grid + `effective == round(raw * rel, 2)`, `barrier_damage_type == "none"` iff `provides_barrier == "none"`, `0` `counter_potency` occurrences, verbatim `telemetry_snapshot` parity, `batch1_DONE=True`, `11/11` Markdown headings).
  - Numerical parity / Build & export legality: `N/A` (zero `src/`, Vault parquet, or frozen `v10.0` archive edits).
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):**
  - *Baseline Reference:* `data/v11_p0_oof_baseline.npz` (`n_train = 9,882` Pure-Patch Train; zero physics/solver changes).
  - *Isolated Mechanisms:* `N/A (audit & docs only)`
  - *Cumulative Stack:* `Delta = +0.0000 +/- 0.0000` (zero `src/` edits)
  - *3-Option Symmetric Diagnosis:* `N/A (zero physics, solver, or calibration edits)`
- **Material Movers (`>= 1.0%` up to top 10 + total count; or top 2-3 if none `>= 1.0%`):**
  - `N/A (zero physics, solver, or calibration changes)`
- **Assumptions Added / Updated (`docs/ASSUMPTIONS_AND_RECALIBRATION.md`):**
  - Per-ability and per-axis practical reliability estimates tagged `[ASSUMPTION]` directly in `data/audit_packets/audit_batch_1.json` and `docs/ENEMY_ABILITY_AUDIT.md`; `9` consolidated `[UNCERTAIN - ESCALATE]` mechanical ambiguities added to `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3.
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items (`9` rows / `11` ability flags added to PM Triage Queue):**
  1. Shiv `Bloodletting` defer-clear vs. anti-heal exemption.
  2. Silver `Boot Kick`, Wolf `Go For The Throat`, and Wolf `Mauling Leap` non-stunning partial melee-parry & `Counterspell` interactions.
  3. Silver `Lycan Curse` auto-activation at max bloodlust / 20% HP under Silence.
  4. Yamato `Flying Slash` arrival hit vs. `Counterspell` / melee Parry.
  5. Apollo `Riposte` deflection vs. Billy `Bashdown` & `Chain Gang`.
  6. Apollo `Itani Lo Sahn` `1.5s` charge stun-interruptibility & `Counterspell` parry window (slash vs. delayed burst).
  7. Rat King `Royal Pestments` telemetry gap (`PBarr=283.3` / `Abs=693.9` vs. `15-25%` MaxHP kit barrier).
  8. Mirage `Djinn's Mark` active/expiry detonation vs. `Counterspell`.
  9. Solomon `Move Piece` alt-fire cast-count (`Restorative Locket`) & `Rook Battery` `CombatBarrier=100` (leftover/piece health vs. real barrier).
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `14` (incl. `3` retries) | Post-Report Review Turns = `2` (incl. `0` retries; Review Turn 1 template/anchor inspection + Review Turn 2 doc updates, 5-file hygiene check, commit & push).
  - *Bugs & Retries (Nature & Quantity):* `3` script/relay bugs (Turn 3->4 `batch_1.json` `telemetry` key name; Turn 6->7 parquet `items_item_id` column match; Turn 7->8 list-typed barriering column terminal value extraction), `0` code/logic bugs, `2` minor non-retry snags (Turn 1 missing `Set-Location`; Turn 12 truncated `ASSUMPTIONS_AND_RECALIBRATION.md` stdout).
  - *Quirks, Calibration Lessons & PM-Placed Out-of-Scope User Observations:*
    - Global 43-hero telemetry anchor check (Exec Turn 9) caught and corrected within-batch scale stretching on `MelP`, `Sust`, `Barr`, and `Gun` (recommended for Batches 2-4 from Turn 1).
    - User rubric-friction caveat logged: current 14-axis rubric/anchoring tensions are expected to cause some downstream issues, though no further resolution is practical within Batch 1.
    - PM-placed out-of-scope observations:
      - Non-stunning partial parry vs. full stun-parry -> **Phase 5A/5B** (+ Batch 2-4 / Red-Team flagging).
      - 4-Way Mobility Sub-Type Split (`engage` / `escape` / `evasive` / `ally_save`, explicitly separating in-fight hard-to-hit evasive mobility from disengage/escape) -> **Phase 2A, Phase 4A/4B/4C, and Phase 5B** (+ Batch 2-4 note tagging & Red-Team backfill onto Batch 1).
      - Innate kit vs. item-conditional / ally-cast threats -> **Phase 2A & Phase 6B** (+ Batch 2-4 explicit kit-vs-item note split & Red-Team separation check).
      - Axis naming clarity -> JSON keys frozen through Batch 4; optional interface cleanup at **Phase 1A Red-Team -> Phase 2A**.
    - Authorized `docs/PLAYBOOK.md` amendment (Sections 1 & 4): explicit `Set-Location` directory navigation inside PowerShell blocks.
---

## Phase 1A Batch 2: 11-Hero Enemy Ability Audit (2027-01-02 -- DONE)

- **Branch / Commit:** `exp/v11-dev` (base: `0d604fd`)
- **Mode:** First-Principles Ability Audit & Docs (zero `src/` edits)
- **Hypothesis Budget / Degrees of Freedom:** `0` physics/solver variants tested (`11` Batch 2 enemy heroes audited across `44` signature/ult abilities and `14` locked orthogonal hero-kit axes; anchored from Turn 1 against the Global 43-Hero Telemetry Anchor Leaderboard and Batch 1 scores).
- **Requested vs. Actually Implemented:**
  - *Requested:* Produce `data/audit_packets/audit_batch_2.json` for 11 assigned heroes (Lash 31, Venator 65, Seven 2, Paradox 10, Infernus 1, Holliday 14, Mo & Krill 18, McGinnis 8, The Doorman 69, Deadman Danny 78, Baba 88), append 11 Section 4.2 entries and flip Batch 2 to `DONE` in `docs/ENEMY_ABILITY_AUDIT.md`, log genuine `[UNCERTAIN - ESCALATE]` ambiguities in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3, and append this `docs/V11_CHANGE_LOG.md` entry at commit prep.
  - *Actually Implemented:* All 4 deliverables completed and verified (`data/audit_packets/audit_batch_2.json`, `docs/ENEMY_ABILITY_AUDIT.md`, `docs/ASSUMPTIONS_AND_RECALIBRATION.md`, `docs/V11_CHANGE_LOG.md`). Verified all 3 innate Batch 2 barriers (`Paradoxical Swap` T1, `Doorway` T2, `Baba's Brew`) as universal `"all"` (`CombatBarrier` in `.vdata`), tagged all 11 heroes with 4-way mobility sub-types (`engage`/`escape`/`evasive`/`ally_save`), flagged melee/partial-parry edge cases (`Venator` `Gutshot` T3 blessed heavy melee, `Baba` `Granny Long Legs` spirit melee overrides), and documented kit-vs-item barrier/sustain separations (`Deadman Danny`, `Baba`, `Seven`, plus Fortitude OOC traps on `Venator`, `The Doorman`, `Paradox`) explicitly in axis notes for uniform Phase 1A Red-Team `kit_only` normalization. Zero reads/greps/imports of `src/counter_potency.py`; `item_potency_overrides: {}` across all 11 heroes.
  - *Deferred / Out-of-Scope:* Batches 3-4 (21 remaining heroes), fresh Red-Team cross-batch consistency & `kit_only` normalization audit + legacy `counter_potency.py` diff, Phase 2A mechanical item-to-axis coupling, and PM-placed out-of-scope observations below.
- **Hard Invariants (PASS / FAIL):**
  - `py_compile -W error`: `N/A` (zero `.py` edits) | ASCII & BOM scan (`4` modified files): **PASS** (`bom=False`, `pure_ascii=True` on all 4 files)
  - Batch 2 deterministic schema/rubric gate: **PASS** (`VALIDATION_ERRORS=0`; `11/11` exact `batch_2.json` order, `4/4` abilities, `14/14` axes, `17/17` `mechanic_flags`, `100%` `0.05` grid + `effective == round(raw * rel, 2)`, `barrier_damage_type == "none"` iff `provides_barrier == "none"`, 4-way mobility sub-type tag on `11/11` heroes, `0` `counter_potency` occurrences, verbatim `telemetry_snapshot` parity, `batch2_DONE=True`, `11/11` Markdown headings).
  - Numerical parity / Build & export legality: `N/A` (zero `src/`, Vault parquet, frozen `v10.0` archive, `docs/V11_DEV_STATE.md`, or `docs/PLAYBOOK.md` edits).
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):**
  - *Baseline Reference:* `data/v11_p0_oof_baseline.npz` (`n_train = 9,882` Pure-Patch Train; zero physics/solver changes).
  - *Isolated Mechanisms:* `N/A (audit & docs only)`
  - *Cumulative Stack:* `Delta = +0.0000 +/- 0.0000` (zero `src/` edits)
  - *3-Option Symmetric Diagnosis:* `N/A (zero physics, solver, or calibration edits)`
- **Material Movers (`>= 1.0%` up to top 10 + total count; or top 2-3 if none `>= 1.0%`):**
  - `N/A (zero physics, solver, or calibration changes)`
- **Assumptions Added / Updated (`docs/ASSUMPTIONS_AND_RECALIBRATION.md`):**
  - Per-ability and per-axis practical reliability estimates tagged `[ASSUMPTION]` directly in `data/audit_packets/audit_batch_2.json` and `docs/ENEMY_ABILITY_AUDIT.md`; `6` new `[UNCERTAIN - ESCALATE]` mechanical ambiguities added to `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3.
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items (`6` rows added to PM Triage Queue in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3):**
  1. Holliday `Spirit Lasso` active-drag stun-interruptibility (`AbilityChannelTime=0`, no `CHANNELLED` flag in `.vdata`).
  2. McGinnis `Heavy Barrage` stun-interruptibility (`AbilityChannelTime=0`, `EXCLUSIVE_USE` in `.vdata`).
  3. The Doorman `Hotel Guest` `1.0s` channel (`CANNOT_CANCEL_DURING_CHANNEL`) hard-CC interruptibility & `Counterspell` parry window (banish cast vs. checkout damage).
  4. Deadman Danny `Chimera Mk1` (`CANNOT_CANCEL_DURING_CHANNEL`) hard-CC interruptibility during flight / forced overheat dive.
  5. Baba `Granny Long Legs` spirit melee-override Parry (full stun-parry vs. non-stunning partial block vs. unparryable) & `Counterspell` interactions.
  6. Baba `Feed The Birds` early-interrupt behavior (full cancel vs. partial pigeon barrage) & `Dispel Magic` bread-stack cleansing pre-barrage.
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `7` (incl. `0` retries; plus `1` no-command direct User <-> Worker Domain Calibration Checkpoint turn between Turns 2 and 3) | Post-Report Review Turns = `2` (incl. `0` retries; Review Turn 1 changelog template inspection + Review Turn 2 changelog append, 4-file hygiene/status gate, commit & push).
  - *Bugs & Retries (Nature & Quantity):* `2` total (`2` script/relay bugs, `0` code/logic bugs, `0` environment/API snags, `0` platform drops): Exec Turn 3 read `behaviors` instead of `behaviours` in `items.json` (non-blocking) and filtered `item_slot_type == "tech"` instead of `"spirit"` on the Weapon/(Weapon+Spirit) build-variance check (fixed in Exec Turn 4).
  - *Quirks & PM-Placed Out-of-Scope User Observations:*
    1. Burst air-mobility vs. sustained hover-kiting -> **Phase 2A & Phase 4C** (+ Batch 3-4 note tags & Red-Team backfill).
    2. Multi-archetype per-hero `W/(W+S)` build variance -> **Phase 2A** (Fed-Carry & Build-Aware Enemy Threat Weighting) **& Phase 6B**.
    3. Close-range knockback / anti-dive peel disruption (`Venator` `Gutshot`, etc.) -> **Phase 2A & Phase 4A/4B**.
    4. `melee_parry_threat` neutral-weave (`Rebuttal`) vs. stun-confirmed (`Debuff Resist`/`Unstoppable`) split -> **Phase 2A & Phase 5A/5B** (+ Batch 3-4 note tags & Red-Team backfill).
    5. `Counterspell` telegraphed/reactable vs. `0.0s` prediction-only split (`Mo & Krill` `Combo`, `Lady Geist` `Soul Exchange`) -> **Phase 2A & Phase 5A** (+ Batch 3-4 note tags & Red-Team audit).
    6. Exhaust local `.vdata`/repo inspection before asking User verifiable mechanical questions -> reinforced directly in **Batch 3-4 Launch Prompts** (no mid-phase `PLAYBOOK.md` edit; revisit at Phase 1 -> Phase 2 consolidation).
## Phase 1A Batch 3: 11-Hero Enemy Ability Audit (2027-01-02 -- DONE)

- **Branch / Commit:** `exp/v11-dev` (base: `0ed313d`)
- **Mode:** First-Principles Ability Audit & Docs (zero `src/` edits)
- **Hypothesis Budget / Degrees of Freedom:** `0` physics/solver variants tested (`11` Batch 3 enemy heroes audited across `44` signature/ult abilities and `14` locked orthogonal hero-kit axes; anchored from Turn 1 against the Global 43-Hero Telemetry Anchor Leaderboard and finalized Batch 1-2 scores).
- **Requested vs. Actually Implemented:**
  - *Requested:* Produce `data/audit_packets/audit_batch_3.json` for 11 assigned heroes (Haze 13, Bebop 15, Abrams 6, Pocket 50, Grey Talon 17, Vyper 58, Victor 66, Viscous 35, Violet 86, Rem 79, Kelvin 12), append 11 Section 4.2 entries and flip Batch 3 to `DONE` in `docs/ENEMY_ABILITY_AUDIT.md`, log genuine `[UNCERTAIN - ESCALATE]` ambiguities in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3, and append this `docs/V11_CHANGE_LOG.md` entry at commit prep.
  - *Actually Implemented:* All 4 deliverables completed and verified (`data/audit_packets/audit_batch_3.json`, `docs/ENEMY_ABILITY_AUDIT.md`, `docs/ASSUMPTIONS_AND_RECALIBRATION.md`, `docs/V11_CHANGE_LOG.md`). Verified innate `Vyper` `Slither` T3 barrier (`MODIFIER_VALUE_BARRIER_HEALTH`) as universal `"all"`, confirmed unused `CombatBarrier=0` fields on `Violet` `Still Life` and `Victor` `Shocking Reanimation`, documented explicit kit-vs-item barrier/sustain/on-hit separations (`Vyper` innate-dominant `Barr=0.72` & T3-gated `OnHt=0.56`; `Violet`, `Pocket`, `Viscous` `kit_only=0.00` item-sourced barriers; `Rem` `kit_only=0.00` raw barrier + innate `Tag Along` T2 `+35%` barrier amp/ally redirect driving `#2/43` `TeamBarr`; `Victor` defining `#1/43` self-sustain `0.90`; `Kelvin` & `Rem` ally-weighted sustain with OOC `Healing Rite` share; `Haze` & `Bebop` `Fortitude` OOC traps), tagged all 11 heroes with 4-way mobility sub-types plus aerial/melee/spell-parry sub-type tags, flagged close-range anti-dive peel (`Bebop` `Exploding Uppercut`, `Viscous` `Puddle Punch`/`The Cube`, `Rem` `Pillow Toss`, `Kelvin` `Frozen Shelter`) and non-stunning full Melee Parry (`Viscous` `Puddle Punch`), and recorded `2` exceptional `item_potency_overrides` (`Haze`: `Disarming Hex` does not cancel active `Bullet Dance`; `Pocket`: `Dispel Magic` does not cleanse ultimate `Affliction`, requiring `Divine Barrier`; remaining `9` heroes strictly `{}`). Zero reads/greps/imports of `src/counter_potency.py`.
  - *Deferred / Out-of-Scope:* Batch 4 (10 remaining heroes), fresh Phase 1A Red-Team cross-batch audit (verify uniform `kit_only` vs. `typical_build` normalization, audit `non_ult` vs. `ult_only` cleanse shares across all 43 heroes, and confirm `Violet` `Living Ink` values strictly against Patch 5044 raw `.vdata` properties + legacy `counter_potency.py` diff), Phase 2A mechanical item-to-axis coupling, and PM-placed out-of-scope observations below.
- **Hard Invariants (PASS / FAIL):**
  - `py_compile -W error`: `N/A` (zero `.py` edits) | ASCII & BOM scan (`4` modified files): **PASS** (`bom=False`, `pure_ascii=True` on all 4 files)
  - Batch 3 deterministic schema/rubric gate: **PASS** (`errors=0`; `11/11` exact `batch_3.json` order, `4/4` abilities, `14/14` axes, `17/17` `mechanic_flags`, `100%` `0.05` grid + `effective == round(raw * rel, 2)`, `barrier_damage_type == "none"` iff `provides_barrier == "none"`, 4-way mobility + aerial/melee/spell-parry sub-type tags present, `0` `counter_potency` occurrences, verbatim `telemetry_snapshot` parity, Batch 3 `DONE` + `11/11` Markdown sections).
  - Numerical parity / Build & export legality: `N/A` (zero `src/`, Vault parquet, frozen `v10.0` archive, `docs/V11_DEV_STATE.md`, or `docs/PLAYBOOK.md` edits).
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):**
  - *Baseline Reference:* `data/v11_p0_oof_baseline.npz` (`n_train = 9,882` Pure-Patch Train; zero physics/solver changes).
  - *Isolated Mechanisms:* `N/A (audit & docs only)`
  - *Cumulative Stack:* `Delta = +0.0000 +/- 0.0000` (zero `src/` edits)
  - *3-Option Symmetric Diagnosis:* `N/A (zero physics, solver, or calibration edits)`
- **Material Movers (`>= 1.0%` up to top 10 + total count; or top 2-3 if none `>= 1.0%`):**
  - `N/A (zero physics, solver, or calibration changes)`
- **Assumptions Added / Updated (`docs/ASSUMPTIONS_AND_RECALIBRATION.md`):**
  - Per-ability and per-axis practical reliability estimates tagged `[ASSUMPTION]` directly in `data/audit_packets/audit_batch_3.json` and `docs/ENEMY_ABILITY_AUDIT.md`; `4` new `[UNCERTAIN - ESCALATE]` mechanical ambiguities added to `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3.
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items (`4` rows added to PM Triage Queue in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3):**
  1. Haze `Bullet Dance` (`EXCLUSIVE_USE`, `AbilityChannelTime=0`) Patch 5044 stun / Billy `Chain Gang` interruptibility.
  2. Bebop `Exploding Uppercut` standard Melee Parry interaction (non-stunning partial parry vs. unparryable / `Counterspell`-only).
  3. Vyper `Petrifying Bola` `Counterspell` parry & `PetrifyDamageBreakThreshold=200` early-break behavior.
  4. Rem `Tag Along` knock-off by Billy `Chain Gang` (ultimate tether/pull) & `Cursed Relic` strip interaction.
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `7` (incl. `1` retry on Exec Turn 3; plus `1` no-command direct User <-> Worker Domain Calibration Checkpoint turn between Turns 3 and 4) | Post-Report Review Turns = `2` (incl. `0` retries; Review Turn 1 changelog template inspection + Review Turn 2 changelog append, 4-file hygiene/status gate, commit & push).
  - *Bugs & Retries (Nature & Quantity):* `2` total (`1` script/relay bug, `0` code/logic bugs, `1` environment/API snag, `0` platform drops): (1) Exec Turn 2 inspected `pyarrow.ParquetFile.schema.names` (leaf names returning repeated `"element"`) instead of `schema_arrow.names`, skipping the Train parquet item/build-split printout (fixed in Exec Turn 3, Retry 1); (2) `Violet` `Living Ink` has an empty active `desc` string in `data/assets/items.json` (resolved via raw `.vdata` properties + external Deadlock patch documentation; flagged for Phase 1A Red-Team Patch 5044 `.vdata` verification).
  - *Quirks & PM-Placed Out-of-Scope User Observations:*
    1. Ultimate-vs-non-ultimate cleanse split (`Dispel Magic` vs. `Divine Barrier` on `Pocket` `Affliction`, `Rem` `Naptime`, `Violet` `Abstract Landscape`) -> **Phase 2A** (+ Batch 4 note tagging & Red-Team 43-hero audit).
    2. Three-way melee-parry taxonomy (`full_stun_parry` neutral weave vs. `non_stunning_block` like `Viscous` `Puddle Punch` / `Silver` vs. `stun_confirmed_unparryable` like `Abrams`) -> **Phase 2A & Phase 5A/5B**; `Disarming Hex` vs. `Metal Skin` divergence on `Haze` `Bullet Dance` -> **Phase 2A**.
    3. Conditional/bimodal mobility and build-archetype variance (`Rem` ally-proximity `Tag Along` survivability, `Kelvin` bimodal `Ice Path` uptime, uncommon `Bebop` ult-hover builds) -> **Phase 2A** (Build-Aware Enemy Threat Weighting), **Phase 4A/4C** (Dynamic Encounter Regimes & 3D Spacing), and **Phase 6B** (Build-Variant Flex Stress Scenarios).
## Phase 1A Batch 4: 10-Hero Enemy Ability Audit -- FINAL Hero Batch (2027-01-02 -- DONE)

- **Branch / Commit:** `exp/v11-dev` (base: `7064e36`)
- **Mode:** First-Principles Ability Audit & Docs (zero `src/` edits)
- **Hypothesis Budget / Degrees of Freedom:** `0` physics/solver variants tested (`10` final Batch 4 enemy heroes audited across `40` signature/ult abilities and `14` locked orthogonal hero-kit axes, completing `43/43` enemy hero audits; anchored from Turn 1 against the Global 43-Hero Telemetry Anchor Leaderboard and finalized Batch 1-3 scores).
- **Requested vs. Actually Implemented:**
  - *Requested:* Produce `data/audit_packets/audit_batch_4.json` for the final 10 assigned heroes (Warden 25, Drifter 64, Paige 67, Vindicta 3, Calico 16, Wraith 7, Celeste 81, Lady Geist 4, Nurse Harrow 87, Sinclair 60), append 10 Section 4.2 entries and flip Batch 4 to `DONE` in `docs/ENEMY_ABILITY_AUDIT.md`, log genuine `[UNCERTAIN - ESCALATE]` ambiguities in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3, and append this `docs/V11_CHANGE_LOG.md` entry at commit prep.
  - *Actually Implemented:* All 4 deliverables completed and verified (`data/audit_packets/audit_batch_4.json`, `docs/ENEMY_ABILITY_AUDIT.md`, `docs/ASSUMPTIONS_AND_RECALIBRATION.md`, `docs/V11_CHANGE_LOG.md`). Verified all 4 active Batch 4 barriers (`Warden` `Willpower`, `Paige` `Plot Armor`, `Wraith` `Project Mind` T2, `Celeste` `Dazzling Trick`) use `MODIFIER_VALUE_BARRIER_HEALTH` -> universal `"all"`, and tagged unused `CombatBarrier=0` entries (`Paige` `Rallying Charge`, `Calico` `Return to Shadows`) as `"none"`. Locked Batch 4 global defining anchors (`Paige` `Barr=0.90` `#1/43` hybrid innate+item; `Celeste` `Barr=0.81` `#3/43` hybrid + `Carny Life` `weapon_primary` hidden passive discovery `AirControlPercent=44%`/`AirControlAccelPercent=10%`/`75%` shoot MS/`bullet_reflect_amount=1.0`/`4.0` stam raising `Mob=0.72` & `Air=0.32` + `Shining Wonder` `AbilityChannelTime=9999` paper trap `ChIn=0.00`; `Warden` `Barr=0.72` `#5/43` 100% innate `Willpower` & stun-resilient `Last Stand` aura `ChIn=0.20`; `Vindicta` `Air=0.90` `#1/43` `sustained_hover`; `Nurse Harrow` `Sust=0.85` `#2/43` 92% ally-targeted `Healing Needles` with `DOES_NOT_COUNT_AS_ABILITY_USE`/`DO_NOT_ALLOW_SPAM_PROC`; `Lady Geist` `Sust=0.81` `#3/43` self-sustain), separated `Calico` (`Mel=0.64`, frequent parryable neutral weaves + non-stunning `Leaping Slash`) vs. `Drifter` (`Mel=0.36`, non-stunning `Rend`, rare weaves, engage-only TP `Mob=0.45`), calibrated `Wraith` (`Spam=0.81`, `OnHt=0.81`) and `Sinclair` (`Mob=0.60`, `SpPr=0.72`, `Mel=0.14`), flagged OOC traps (`Warden` Fort `57.1%`, `Drifter` Fort `40.9%`, `Sinclair` Fort `18.6%`, `Paige` Healing Rite `24.4%`), enforced all mandatory sub-type tags, and kept `item_potency_overrides={}` across all 10 heroes. Zero reads/greps/imports of `src/counter_potency.py`.
  - *Deferred / Out-of-Scope & Red-Team Flags:* Flagged for immediate Phase 1A Red-Team + Cross-43-Hero Generalization Audit before deterministic merge into `data/v11_hero_ability_audit.json`: (1) `Lady Geist` `NoFtHl` self-damage recovery inflation + `Soul Exchange` `0.1s` prediction-only parity vs. `Mo & Krill` `Combo` (`0.0s`); (2) `Sinclair` base-kit vs. dynamic copied-ult split; (3) uniform `kit_only` vs. `typical_build` normalization (`Paige`/`Celeste`/`Wraith` hybrid vs. `Warden` 100% innate); (4) inspect `Dispel Magic` `.vdata` cast-while-disabled flags before Sandbox triage for `Sinclair` `Rabbit Hex`.
- **Hard Invariants (PASS / FAIL):**
  - `py_compile -W error`: `N/A` (zero `.py` edits) | ASCII & BOM scan (`4` modified files): **PASS** (`bom=False`, `pure_ascii=True` on all 4 files)
  - Batch 4 deterministic schema/rubric gate: **PASS** (`VALIDATION ERRORS: 0`; `10/10` exact `batch_4.json` order, `4/4` abilities, `14/14` axes, `17/17` `mechanic_flags`, `100%` `0.05` grid + `effective == round(raw * rel, 2)`, `barrier_damage_type == "none"` iff `provides_barrier == "none"`, 4-way mobility + aerial/cleanse/melee/spell-parry sub-type tags present, `0` `counter_potency` occurrences, verbatim `telemetry_snapshot` parity, Batch 4 `DONE` + `10/10` Markdown sections).
  - Numerical parity / Build & export legality: `N/A` (zero `src/`, Vault parquet, frozen `v10.0` archive, `docs/V11_DEV_STATE.md`, or `docs/PLAYBOOK.md` edits).
- **Isolated + Cumulative Telemetry (NEUTRAL `Delta` ONLY):**
  - *Baseline Reference:* `data/v11_p0_oof_baseline.npz` (`n_train = 9,882` Pure-Patch Train; zero physics/solver changes).
  - *Isolated Mechanisms:* `N/A (audit & docs only)`
  - *Cumulative Stack:* `Delta = +0.0000 +/- 0.0000` (zero `src/` edits)
  - *3-Option Symmetric Diagnosis:* `N/A (zero physics, solver, or calibration edits)`
- **Material Movers (`>= 1.0%` up to top 10 + total count; or top 2-3 if none `>= 1.0%`):**
  - `N/A (zero physics, solver, or calibration changes)`
- **Assumptions Added / Updated (`docs/ASSUMPTIONS_AND_RECALIBRATION.md`):**
  - Per-ability and per-axis practical reliability estimates tagged `[ASSUMPTION]` directly in `data/audit_packets/audit_batch_4.json` and `docs/ENEMY_ABILITY_AUDIT.md`; `6` new `[UNCERTAIN - ESCALATE]` mechanical ambiguities added to `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3.
- **Unknowns / `[UNCERTAIN - ESCALATE]` Items (`6` rows added to PM Triage Queue in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` Section 3):**
  1. Warden `Last Stand` `2.0s` pre-T3 windup stun/Curse interruptibility, full vs. partial CD refund on interrupt, and confirmation active `6-10s` `EXCLUSIVE_USE` aura persists through stuns (`Chain Gang` confirmed non-interrupting).
  2. Drifter `Rend` standard Melee Parry interaction (confirmed non-stunning; partial block vs. unparryable).
  3. Calico `Leaping Slash` standard Melee Parry interaction (confirmed non-stunning; partial block vs. unparryable).
  4. Lady Geist `Life Drain` (`AbilityChannelTime=0`, `CANNOT_CANCEL_DURING_CHANNEL`) hard-CC tether break vs. LOS/`28m`-only break.
  5. Lady Geist `Soul Exchange` HP-percentage swap vs. anti-heal (`Healbane`/`Toxic Bullets`/`Decay`).
  6. Sinclair `Rabbit Hex` lockout of self-cast `Dispel Magic` once transformed (check `Dispel Magic` `.vdata` cast-while-disabled flags before Sandbox triage).
- **Process Log, Bugs & Snags:**
  - *Turns:* Execution Turns = `10` (incl. `1` retry on Exec Turn 4; plus `1` no-command direct User <-> Worker Domain Calibration Checkpoint turn between Turns 4 and 5) | Post-Report Review Turns = `2` (incl. `0` retries; Review Turn 1 changelog template inspection + Review Turn 2 changelog append, 4-file hygiene/status gate, commit & push).
  - *Bugs & Retries (Nature & Quantity):* `1` total (`1` script/relay bug, `0` code/logic bugs, `0` environment/API snags, `0` platform drops): Exec Turn 3 keyed `data/audit_packets/batch_4.json` with `"telemetry_snapshot"` instead of `"telemetry"`, raising `KeyError` (fixed in Exec Turn 4, Retry 1).
  - *Quirks & PM-Placed Out-of-Scope User Observations:*
    1. Positional high-ground / front base-bridge elevation by squishy ranged heroes (`Wraith` TP, `Mirage`, `Holliday`, etc.) -> **Phase 4C** (3D Spacing `P(d,z)` & terrain elevation) **& Phase 2A** (separated from kit-innate `aerial_vertical_kite`).
    2. Systematic cross-43-hero generalization & adjustment pass (hidden `weapon_primary`/`starting_stats` passives, channel paper traps, 3-way melee parry, sub-type note backfill, uniform `kit_only` baseline) -> Immediate next step: **Phase 1A Red-Team + Cross-43-Hero Generalization Audit** prior to deterministic merge into `data/v11_hero_ability_audit.json`.
    3. Draft-dependent copied-ultimate scaling for `Sinclair` `Audience Participation` -> **Phase 2A** (ingest allied 5-hero draft alongside enemy 6-hero draft when `Sinclair` is present).
    4. Proposed Playbook lesson (inspect `starting_stats` + `weapon_primary`/non-signature slots, not just `signature1..4`) -> Held for **Phase 1 -> Phase 2 `docs/PLAYBOOK.md` principle consolidation check**.
