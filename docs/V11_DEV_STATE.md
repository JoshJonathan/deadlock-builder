# Deadlock Builder (Billy, Pre-Broker Patch 5044 / Client 6913) -- `v11` Dev State & Master Roadmap

**Active Branch:** `exp/v11-dev` (cut from clean `main @ 0513325`, tag `v10.0`)
**Last Updated:** 2027-01-01 (Phase 1A-0)
**Permanent Companion Docs:** `docs/PLAYBOOK.md` | `docs/V11_CHANGE_LOG.md` | `docs/ASSUMPTIONS_AND_RECALIBRATION.md`
**Frozen Historical Archives (DO NOT MODIFY):** `docs/V9_DEV_STATE.md` | `docs/V10_VAULT_REPORT.md` | `data/phantom_billy_matches.parquet`

---

## 1. Frozen `v10.0` Reference Baseline (`main @ 0513325`)

- **Model & Export Coverage:** `156/156` live T1-T4 shop items explicitly modeled (`EXPLICITLY_MODELED_PASSIVES` len=156); 100% of Billy's 4 abilities & 12 T1-T3 upgrades `.vdata`-plumbed; unified 5s/12s fight clock & shared 12s stamina pool; single-CD option-value actives & rotation-CD collision; `src/counter_potency.py` (43 heroes x 14 counter items); 3-worker / 3-build hybrid (`Balanced`, `vs Heavy Spirit`, `vs Heavy Gun/Melee`); automated 156-item Optional/Flex discovery; `4x16` Build Editor export.
- **Frozen `v10.0` Train 5-Fold OOF Gate (`data/v10_p3j_oof_baseline.npz`, `n_train = 13,908`, `< 2026-12-10T00:00:00Z`):**
  - `mean_pcorr = +0.03920` (`0.039200`)
  - Splits: `15m = +0.03513` (`Q4-Q1 +4.11% +/- 1.07%`, `z=+3.85`, `n=13,813`) | `22m = +0.03805` (`+3.82% +/- 1.04%`, `z=+3.66`, `n=13,162`) | `30m = +0.03913` (`+4.20% +/- 1.37%`, `z=+3.07`, `n=7,218`) | `cross_14.4k = +0.03665` (`+4.15% +/- 1.02%`, `z=+4.09`, `n=13,737`) | `cross_25.6k = +0.04704` (`+5.45% +/- 1.06%`, `z=+5.13`, `n=10,607`).
  - Phase 0B-1 post-BOM-strip parity check (`eval_train_gate.py --compare-baseline data/v10_p3j_oof_baseline.npz`): exact `0.000000` delta across all 5 splits (`19.34s`).
- **Frozen `v10.0` One-Shot Dec 10-15 Vault (`n_vault = 5,469`, `1,785` acct clusters, see `docs/V10_VAULT_REPORT.md`):**
  - Primary (Train-fitted frozen nuisance): **`+0.02787`** (`v9.1` `+0.02815`; `dmean = -0.000283 +/- 0.005193`, `z = -0.054`, `3/5` splits improved).
  - Secondary (Vault-native 5-fold OOF): **`+0.03153`** (`v9.1` `+0.03198`; `dmean = -0.000451 +/- 0.005286`, `z = -0.085`, `4/5` splits improved).
  - Takeaway driving `v11`: Average-lobby `pcorr` hit diminishing returns + winner's-curse shrinkage (`-19.6%` Train->Vault-Native) on an underpowered `5.5k` Vault; `v11` moves to draft-conditioned modeling, combat-only sustain, wave/macro/3D/parry physics, and a larger dual pre-Broker holdout.

---

## 2. Locked `v11` Dataset & Validation Strategy

- **Strict Pre-Broker Patch Boundary:** Stay 100% pre-Broker across all `v11` development, calibration, and final holdout evaluation. Never inspect or ingest Broker-era matches (`>= Dec 22` Broker launch cutoff).
- **Immutable `v10.0` Archive:** Never overwrite or modify `data/phantom_billy_matches.parquet` (`v10.0` historical snapshot). All `v11` data lives in a separate `v2` Vortex parquet created in Phase 0B-2.
- **`v2` Vortex Extraction & Verified Partitions (Completed Phase 0B-2 via `src/extract_v2_prebroker.py`):**
  - **Manifest & Schema (`[TELEMETRY]`):** `v2/manifest.json` (`v370`, `2027-01-01T05:53:07Z`); single denormalized `match_player` table (no separate `match_info` table), uniform `g4` (`166` source cols, `0` `g3` files remaining). Manifest-first zero-HTTP pruning selected `365/2,539` Vortex files (`85.6%` pruned: `274` `base` `part-146..159` + `39` `residual` + `52` `delta`), extracting `155` columns (`47` baseline + `47` `v2` extra + `61` flat snake_case `cus_*` fields; `0` nulls across all 155 columns; exact column names listed in Section 3.7).
  - **Empirically Validated UTC Patch Boundaries (`[TELEMETRY]`):** `steam-info` raw timestamps confirmed `PST (UTC-8)`:
    - `6889` (`+25` base HP, `near_player_split_pct 25->40`): `2026-11-29T17:57:48` PST = `2026-11-30T01:57:48Z` (Billy `stats.max_health[1]` floor shifts `750 -> 775` cleanly in `02:00Z` hour). Pure-Patch Train lower cutoff locked at **`2026-11-30T03:00:00Z`** (user-approved Option A, 1h clean post-`6889` buffer). Note for PM: `6894` (`rejuvinator_drop_duration 7.5->6.5`) landed at `2026-12-01T13:06:35` PST = `2026-12-01T21:06:35Z`.
    - `6938` (Broker launch, `+69` added `item_id`s vs `6916`): `2026-12-22T13:49:40` PST = `2026-12-22T21:49:40Z`; earliest empirical Broker `item_id` match at `2026-12-22T21:57:49Z` (all modes, `mid=159056133`) / `2026-12-22T21:58:33Z` (Normal, `mid=159056163`); `0` occurrences strictly before `21:00:00Z` (`57+ min` buffer). Virgin Vault upper cutoff locked at **`< 2026-12-22T21:00:00Z`**.
  - **Three Strictly Isolated Local Zstd Parquets (`21,562` clean 12-player / 6v6 / 0-abandon / 0-Broker matches; `0` dupes, `0` cross-file overlaps; gitignored via `data/*.parquet`):**
    1. **Pure-Patch Train (`data/v11_prebroker_train.parquet`):** **`9,882` matches** (`118,584` rows, `145.7 MB`, `2026-11-30T03:00:55Z .. 2026-12-09T23:57:03Z`).
    2. **Semi-Fresh Sealed Vault (`data/v11_prebroker_vault_dec10_15.parquet`):** **`5,550` matches** (`66,600` rows, `81.8 MB`, `2026-12-10T00:00:44Z .. 2026-12-16T02:02:52Z`, SEALED).
    3. **100% Virgin Sealed Vault (`data/v11_prebroker_vault_virgin_dec16_22.parquet`):** **`6,130` matches** (`73,560` rows, `90.1 MB`, `2026-12-16T02:03:33Z .. 2026-12-22T20:58:27Z`, SEALED).
    - **Combined Pre-Broker Holdout (`Dec 10 .. Dec 22 21:00Z`):** **`11,680` matches** (`5,550 + 6,130`), strictly sealed until Phase 8 one-shot evaluation.
- **Post-Broker Event Note:** The Broker holiday event has ended and Deadlock returned to normal mode (exact end date unverified; optional future read-only asset diff vs. `6916` if we ever want to evaluate expanding the virgin holdout post-event).
- **Validation & Anti-Overfitting Discipline:**
  - **Hypothesis-Budget Discipline:** Track every ablation family and cumulative degrees of freedom in `docs/V11_CHANGE_LOG.md`; rely on first-principles `.vdata`/telemetry grounding rather than greedy OOF hill-climbing.
  - **Upgraded Phase 2 Metrics:** Pair average-lobby `pcorr` with **draft-conditioned `pcorr`** (evaluating each match against its actual enemy 6-hero draft) and **counter-item interaction lift** (testing whether counter items gain score and win lift specifically when their target threats appear).
  - **Neutral Telemetry:** Empirical metrics are reported as neutral `Delta` with 3-option symmetric diagnosis (see `docs/PLAYBOOK.md` Section 3.3 & 3.5); only invariants are PASS/FAIL.

---

## 3. Verified Core API Signatures (Live `src/` @ `exp/v11-dev`)

*Extracted directly via Python `inspect` on Python `3.13.7` during Phase 0B-1 (`exp/v11-dev @ 0513325` post-BOM strip). Do NOT guess APIs -- check here first or re-run `inspect` after any signature change.*

**Import Convention:** `src/__init__.py` and `src/heroes/__init__.py` do **not** exist. Scripts run from repo root must prepend `os.path.abspath("src")` to `sys.path`:

```python
import os, sys
sys.path.insert(0, os.path.abspath("src"))
```

*(Base dataclasses `Checkpoint`, `BuildMetrics`, `LobbyRegime`, `EncounterRegime`, and abstract `HeroCombatModel` are defined in `src/heroes/base.py`.)*

### 3.1 `src/items_v4.py` (`import items_v4`)
- **`@dataclass ShopItem` (L390):**
  - Fields: `id: int`, `name: str`, `class_name: str`, `slot: str`, `tier: int`, `cost: int`, `is_active: bool`, `component_classes: list[str]`, `props: dict[str, float]`, `scales: dict[str, tuple[float, str]]`, `innate_keys: set[str]`, `passive_keys: set[str]`, `active_keys: set[str]`, `ctrl_wpa: float | None = None`, `pick_rate: float = 0.0`
  - Methods: `innate(self, key: str) -> float` (L408), `non_innate(self, key: str) -> float` (L411), `prop(self, key: str) -> float` (L414), `scale(self, key: str) -> float` (L417)
- **Key Functions:**
  - `L308 dim_stack(values: list[float]) -> float`
  - `L322 lookup_step(table: list[tuple[int, float]], spent: int) -> float`
  - `L332 parse_level_curve(hero_json: dict[str, Any]) -> list[tuple[int, int, int]]`
  - `L349 boons_and_ap_at_souls(curve: list[tuple[int, int, int]], souls: float) -> tuple[float, int]`
  - `L364 parse_num(raw: Any) -> float`
  - `L373 extract_section_prop_keys(tooltip_sections: list[dict[str, Any]] | None) -> tuple[set[str], set[str], set[str]]`
  - `L421 compute_analytical_cultist_dividend(cultist_item: ShopItem | None, cp_name: str, owns_now: bool, prev_stage: int) -> tuple[int, int]`
  - `L476 load_shop_and_hero(assets_dir: Path, audit_path: Path, hero_id: int) -> tuple[dict[int, ShopItem], dict[str, ShopItem], dict[str, Any], list[dict[str, Any]]]`
  - `L549 _aggregate_build_stats_raw(build: list[ShopItem]) -> tuple[dict[str, Any], int, int]`
  - `L1792 _get_item_delta(it: ShopItem)`
  - `L1828 aggregate_build_stats(build: list[ShopItem]) -> tuple[dict[str, Any], int, int]`
- **Key Constants:** `EXPLICITLY_MODELED_PASSIVES: set(len=156)`, `TIER_COST: dict(len=4, keys=[1, 2, 3, 4])`, `INVESTMENT_WEAPON_PCT` / `INVESTMENT_VIT_HP_PCT` / `INVESTMENT_SPIRIT_FLAT` (`list[tuple[int, float]]`, len=12), `CD_DIV_GUARD_S = 0.5`, `LEGACY_FIGHT_WINDOW_S = 12.0`.

### 3.2 `src/heroes/billy.py` (`from heroes.billy import BillyCombatModel`)
- **`class BillyCombatModel(HeroCombatModel)` (L491):**
  - Class attrs: `hero_id = 72`, `hero_name = 'Billy'`, `archetypes: list(len=1)`
  - `L498 __init__(self, hero_json: dict[str, Any], kit_items: list[dict[str, Any]]) -> None`
  - `L595 evaluate_build(self, stats: dict[str, Any], item_names: set[str], cp: Checkpoint, archetype: str, total_souls: float | None = None, lobby_override: str | None = None, hps_override: float | None = None, skill_order: str | None = None, ability_levels: tuple[int, int, int, int] | None = None, need_details: bool = True) -> BuildMetrics`
- **Module Helpers:** `_ds_keep(values)` (L249), `_k1(v)` (L257), `_smooth_t(ap_f, thr, hw=1.5)` (L261), `_shared_bar_ehp_piecewise(...)` (L266), `_pnum(raw, default=0.0)` (L345), `_ab_prop(ab, key, default=0.0)` (L354), `_ab_upg(ab, tier_1idx, name, scale_only=False, default=0.0)` (L364), `_pack_lobby(reg)` (L424), `_pack_enc(enc, enc_w)` (L442).
- **Key Constants:** `PHANTOM_LOBBY_ENSEMBLE` (`list[LobbyRegime]`, len=3), `SKEWED_TRIGGER_LOBBIES` (`dict`, keys `['spirit_skew', 'gun_skew']`), `ENCOUNTER_REGIMES` (`dict`, keys `['duel_1v1', 'skirmish_3v3', 'teamfight_6v6']`), `ARCHETYPE_ENCOUNTER_MIX` (`dict`, len=3), `ACTIVE_ITEM_CAST_LOCKS` (`tuple`, len=21), `AIRBORNE_DRAFT_PREVALENCE = 0.2`, `CTRL_TARGET_MATCH_EFF = 0.5`, `MANUAL_HEAVY_LAND_RATE = 0.72`, `GUN_HIT_RATE = 0.55`, `BILLY_SPREAD_HS_PROB = 0.045`, `SOURCE2_HU_TO_M = 0.0254`.

### 3.3 `src/counter_potency.py` (`import counter_potency`)
- **Key Functions:**
  - `L522 get_hero_potency(item_name: str, hero_id: int) -> float`
  - `L530 score_draft_potency(item_name: str, enemy_hero_ids: Sequence[int]) -> float`
  - `L547 get_lobby_mean_per_hero_potency(item_name: str) -> float`
  - `L575 _approx_draft_mean_and_p90(item_name: str) -> tuple[float, float]`
  - `L620 get_lobby_expected_potency(item_name: str) -> float`
  - `L627 get_flex_tail_profile(item_name: str, top_k: int = 8) -> dict[str, Any]`
- **Key Constants:** `COUNTER_POTENCY_TABLE` (`dict`, len=14), `ITEM_TARGETING_MODE` (`dict`, len=14), `TRAIN_DRAFT_STATS` (`dict`, len=14), `HERO_NAMES` (`dict`, len=43), `TRAIN_ENEMY_HERO_COUNTS` / `TRAIN_ENEMY_PICK_RATES` (`dict`, len=43), `TRAIN_CUTOFF_UTC = '2026-12-10T00:00:00Z'`, `TRAIN_N_MATCHES = 13908`.

### 3.4 `src/timeline.py` (`import timeline`)
- **`@dataclass ShopVisit` (L17):** `buy_ids: tuple[int, ...]`, `sell_ids: tuple[int, ...] = ()`
- **`@dataclass TimelineConfig` (L24):** `tau_lane_s: float = 1.5`, `tau_mid_s: float = 5.5`, `tau_late_s: float = 7.5`, `tau_scale: float = 1.0`, `beta_tempo: float = 0.2`, `beta_down_lane: float = 1.0`, `beta_down_late: float = 0.35`, `td_neg_floor: float = -0.5`, `presence_weight: float = 1.0`, `flex_soft_pen: float = 0.04` | Method: `L44 detour_seconds(self, t_min: float) -> float`
- **`@dataclass _MinuteState` (L58):** `m_idx`, `v_idx`, `owned_ids`, `owned_mask`, `cum_earned`, `cum_spent_gross`, `cum_sell_loss`, `cum_farm_loss`, `cum_cultist_div`, `sold_mask`, `rebuy_count`, `true_sells`, `total_score`, `raw_power_int`, `presence_loss_int`, `prev_rc`, `trips_phase`, `first_48k`
- **`@dataclass TimelineEval` (L81):** `total_score`, `raw_power_integral`, `presence_loss`, `farm_loss_souls`, `total_sell_loss`, `total_trips`, `trips_by_phase`, `true_sells`, `rebuy_count`, `cultist_dividend_total`, `visit_log`, `minute_scores`, `minute_nws`, `final_items`, `first_48k_nws`, `minute_eff_terms: list[float] = factory(list)`
- **`class ContinuousTimelineEvaluator` (L134):**
  - `L137 __init__(self, model: HeroCombatModel, shop_by_id: dict[int, ShopItem], checkpoints: list[Checkpoint], archetype: str, ability_steps: list[tuple[str, int, int, int]] | None = None, config: TimelineConfig | None = None, all_comp_fn: Any = None, interp_cp_fn: Any = None, ab_at_souls_fn: Any = None, time_curve_path: Path = WindowsPath('data/v9_train_time_curve.json'), soul_bucket_g: int = 200) -> None`
  - `L304 set_ability_steps(self, ability_steps: list[tuple[str, int, int, int]] | None) -> None`
  - `L310 _ab_at_exact_souls(self, avail_souls: float) -> tuple[int, int, int, int] | None`
  - `L325 _eval_mask_at_min(self, owned_ids: tuple[int, ...], owned_mask: int, m_idx: int, avail_souls: float) -> float`
  - `L379 calibrate_baseline(self, ref_plans: list[list[ShopVisit]]) -> None`
  - `L394 _preview_visit_fast(self, owned_ids: tuple[int, ...], owned_mask: int, visit: ShopVisit, slot_cap: int) -> tuple[bool, bool, tuple[int, ...], int, int, int, int]`
  - `L472 evaluate_score_fast(self, visits: list[ShopVisit], prefix_state: _MinuteState | None = None, forbid_rebuy: bool = True) -> float`
  - `L629 build_prefix_checkpoints(self, visits: list[ShopVisit]) -> tuple[TimelineEval, list[_MinuteState], list[int]]`
  - `L811 evaluate_plan(self, visits: list[ShopVisit]) -> TimelineEval`
- **Key Functions:**
  - `L101 _item_pve_clear_equiv(it: ShopItem) -> float`
  - `L816 plan_from_buy_sequence(item_names_ordered: list[str], shop_by_name: dict[str, ShopItem], sell_schedule: dict[int, list[str]] | None = None) -> list[ShopVisit]`
  - `L830 optimize_action_plan(evaluator: ContinuousTimelineEvaluator, seed_plans: list[tuple[str, list[ShopVisit]]], pool: list[ShopItem], component_chain_fn: Any = None, all_comp_fn: Any = None, max_rounds: int = 3, m3_inner_top_k: int = 32, m4_top_k_r0: int = 10, m4_top_k_later: int = 6) -> tuple[list[ShopVisit], TimelineEval, list[str]]`
  - `L1378 plan_from_solver_path(curves, shop_by_name, shop_by_id) -> list[ShopVisit]`
  - `L1409 build_cultist_seed(shop_by_name: dict[str, ShopItem]) -> list[ShopVisit]`
  - `L1421 build_lane_anchor_plan(eval_model, pool, checkpoints, archetype, ability_steps=None, all_comp_fn=None, interp_cp_fn=None, ab_at_souls_fn=None) -> list[ShopVisit]`
  - `L1511 project_timeline_to_checkpoints(evl, eval_res, checkpoints, shop_by_name, levels_by_cp=None) -> list[tuple[Checkpoint, list[ShopItem], BuildMetrics, int, int, int]]`
  - `L1593 format_timeline_lines(eval_res: TimelineEval) -> list[str]`
  - `L1610 slice_visit_log_by_checkpoints(evl, eval_res, checkpoints, shop_by_name) -> tuple[list[list[dict[str, Any]]], list[dict[str, Any]]]`
  - `L1669 format_phase_visits(visits_slice: list[dict[str, Any]]) -> str`
  - `L1690 _parse_unlock_and_ap_orders(ab_steps) -> tuple[tuple[int, int, int], list[int]]`
  - `L1702 compile_legal_ability_steps(level_curve, unlock_order_3, ap_seq_12) -> list[tuple[str, int, int, int]]`
  - `L1743 optimize_ability_order_continuous(eval_model, shop_by_id, checkpoints, archetype, visits, seed_ab_steps, extra_ab_seeds=None, config=None, soul_bucket_g=200, all_comp_fn=None, interp_cp_fn=None, ab_at_souls_fn=None) -> tuple[list[tuple[str, int, int, int]], int, int]`
  - `L1871 score_plans_shared_baseline(eval_model, shop_by_id, checkpoints, archetype, plan_specs, config=None, horizon_32m=32, soul_bucket_g=0) -> dict[str, dict[str, Any]]`

### 3.5 `src/solver.py` (`import solver`)
- **Model Wrapper Classes:**
  - `L871 _LobbyScopedModel(base_model: BillyCombatModel, lobby_override: str, min_macro_budget: int = 4800, full_macro_budget: int = 11200)` -> `evaluate_build(...)` (L888)
  - `L3218 _HighSustainScopedModel(inner: Any, cal_path: Path | str | None = None)` -> `evaluate_build(...)` *(uses per-checkpoint `high_sustain_p75_mult` when `cal_path` is passed, else legacy `2.25`)*
  - `L3531 _ConditionalStressModel(inner: Any, mode: str, base_model_ref: BillyCombatModel)` -> `evaluate_build(...)` (L3549)
- **Key Functions:**
  - `L89 all_component_classes(it: ShopItem) -> frozenset[str]` | `L93 component_chain(it: ShopItem) -> tuple[ShopItem, ...]`
  - `L97 load_shop_and_hero(hero_id: int)` *(Note: 1-arg wrapper around `items_v4.load_shop_and_hero`)*
  - `L108 load_high_sustain_mult(cal_path: Path | str | None = None, cp_name: str | None = None) -> float`
  - `L122 load_calibrated_checkpoints(use_empirical_cal: bool = True, include_ultra: bool = True, cal_path: Path | str | None = None) -> list[Checkpoint]` *(defaults to frozen `v7`; opt-in `v11` JSON with `hps_already_active_fight=True` loads combat HPS directly without `* 3.2`)*
  - `L189 cultist_budget_dividend(cp_name: str, owns_now: bool, prev_stage: int) -> tuple[int, int]`
  - `L243 has_redundant_component(build: list[ShopItem]) -> bool` | `L252 compute_sell_loss(prev_build, new_build) -> int` | `L327 compute_save_float_factor(...) -> float`
  - `L361 build_candidate_pool(shop_by_id: dict[int, ShopItem]) -> list[ShopItem]`
  - `L379 optimize_checkpoint(model, pool, cp, archetype, prev_build=None, prior_cum_loss=0, prev_cultist_stage=0, restarts=75, steps=190, rng_seed=42, eval_cache=None, polish_seeds=2, ability_levels=None, enable_2x2=False)`
  - `L947 interpolate_checkpoint(checkpoints: list[Checkpoint], souls: int, max_slots_override: int | None = None) -> Checkpoint`
  - `L1011 ability_levels_at_souls(level_curve, ability_steps, souls: float) -> tuple[int, int, int, int] | None`
  - `L1046 optimize_transition_buy_order(...) -> dict[str, Any]` | `L1333 evaluate_path_continuous_curves(...) -> list[dict[str, Any]]`
  - `L1381 beam_search_trajectory(...)` | `L2141 optimize_ability_order(...)` | `L2358 solve_joint_trajectory(...)`
  - `L2418 slim_beam_search_trajectory(...)` | `L2644 solve_slim_stage1_trajectory(...)`
  - `L2694 run_stage2_timeline(eff_model, shop_by_id, shop_by_name, pool, checkpoints, arch, s1_best, s1_alt, ab_steps, levels_by_cp, max_rounds=5)`
  - `L2891 _solve_archetype_worker(args: tuple[str, str | None, bool, int, bool])`
  - `L2952 analyze_utility_swaps(...)` | `L3223 analyze_continuous_flex_swaps(...)`
  - `L3609 _train_two_plus_draft_pct(item_name: str, min_pot: float = 0.8) -> tuple[list[str], float]`
  - `L3627 _classify_counter_family(it: ShopItem, stats: dict[str, Any], targeting_mode: str) -> str | None`
  - `L3640 discover_optional_flex_items(base_model, native_model, shop_by_name, checkpoints, archetype, tag, base_visits, ab_steps) -> dict[int, list[dict[str, Any]]]`
  - `L4182 export_ingame_builds(model, shop_by_name, checkpoints, best_paths, best_ab_steps, best_ab_levels, branch_results, swap_tables, timeline_evals=None, timeline_visits=None) -> None`
  - `L4469 main() -> None`
- **Key Constants:** `ABILITY_NAMES = ('Bashdown', 'Blasted', 'Rising Ram', 'Chain Gang')`, `ABILITY_SHORT = ('B', 'Bl', 'R', 'CG')`, `DRAFT_BRANCH_SPECS` (len=2), `HIGH_SUSTAIN_P75_MULT = 2.25`, `KNOWN_TRAP_ITEMS` (len=6), `BINARY_UTILITY_CATALOG` (len=31), `META_BENCHMARKS` (len=2), `PHANTOM_CHECKPOINTS` (len=4), `PHASE_SOUL_GRIDS` (len=5), `TRAJECTORY_CP_WEIGHTS` (len=5), `INVESTMENT_MAJOR_BREAKPOINTS` (len=6), `TIER_CUM_AP = (0, 1, 3, 8)`, `TIER_STEP_AP = (0, 1, 2, 5)`.

### 3.6 `src/eval_train_gate.py` (`import eval_train_gate`)
- **Key Functions:**
  - `L27 utc_timestamp_expr(df: pl.DataFrame, col: str = 'start_time') -> pl.Expr`
  - `L36 val_at_time(times: list[int] | None, vals: list[Any] | None, target_s: int) -> float | None`
  - `L48 first_nw_cross_time(times: list[int] | None, nws: list[Any] | None, target_nw: float) -> int | None`
  - `L57 owned_at_time(billy: dict[str, Any], t_s: int, shop_by_id: dict[int, ShopItem]) -> list[ShopItem]`
  - `L73 oof_logistic_and_ols_residuals(X, y, s, accts, k_folds=5, l2_log=15.0, l2_ols=5.0) -> tuple[np.ndarray, np.ndarray]`
  - `L119 cluster_q4_q1(sc_res, win_res, accts) -> tuple[float, float, float, float]`
  - `L140 weighted_corr(x, y, w) -> float`
  - `L155 compute_paired_bootstrap(cand_arrays, base_npz_path: Path, n_boot: int = 400, k_folds: int = 5) -> dict[str, Any]`
  - `L234 run_parity_and_sanity(shop_by_id, shop_by_name, model: BillyCombatModel) -> tuple[bool, str]`
  - `L267 main() -> None` *(CLI flags: `--train-cutoff-utc`, `--parquet`, `--cal-path`, `--save-baseline`, `--compare-baseline`; Vault paths rejected)*
- **Key Constants:** `BILLY_HERO_ID = 72`, `DEFAULT_TRAIN_CUTOFF_UTC = '2026-12-10T00:00:00Z'`, `SPLIT_KEYS = ('15m', '22m', '30m', 'cross_14.4k', 'cross_25.6k')`, `PHANTOM_CHECKPOINTS` (len=4), `META_BENCHMARKS` (len=2).

### 3.6b `src/audit_v7_stats.py` (`--v11` calibration mode, updated Phase 1B)
- **CLI Entrypoint:** `python -u src/audit_v7_stats.py [--v11] [--parquet PATH] [--out PATH] [--train-cutoff-utc UTC] [--verify-only JSON] [--skip-confounder]`
- **Output Artifact (`--v11`):** `data/v11_train_calibration.json` (`schema_version = 'v11_combat_hps_v1'`, `hps_already_active_fight = True`, `n_train = 9,882`; never overwrites frozen `data/v7_train_calibration.json`).
- **Intentionally Untouched Legacy `v7` Call-Sites (Queued for Phase 2A/6 Cutover):** (1) `src/solver.py` L2940 (`_solve_archetype_worker`) & L4514 (`main`) call `load_calibrated_checkpoints(...)` without `cal_path`; (2) `src/solver.py` L3009 (`analyze_utility_swaps`) & L3607 (`_ConditionalStressModel`) still use `HIGH_SUSTAIN_P75_MULT = 2.25`; (3) `src/eval_train_gate.py` L254 (`run_parity_and_sanity`) smoke-tests `PHANTOM_CHECKPOINTS` (`v7`, while all 5 OOF splits use CLI `checkpoints`).

### 3.7 `src/extract_v2_prebroker.py` (`import extract_v2_prebroker`, added Phase 0B-2)
- **CLI Entrypoint:** `python -u src/extract_v2_prebroker.py [--dry-run] [--train-start-utc 2026-11-30T03:00:00Z] [--train-end-utc 2026-12-10T00:00:00Z] [--virgin-start-utc 2026-12-16T02:02:53Z] [--vault-end-utc 2026-12-22T21:00:00Z] [--out-dir data] [--threads 0]`
- **Key Functions:** `fetch_v2_manifest`, `fetch_broker_item_ids`, `collect_manifest_files`, `prune_manifest_files`, `build_select_expressions`, `extract_file_batch`, `finalize_and_filter_clean_matches`, `run_extraction`.
- **Key Constants:** `DIRECT_EXTRA_COLS` (`len=47`), `CUS_FIELDS` (`len=61`), `DEFAULT_TRAIN_START_UTC = '2026-11-30T03:00:00Z'`, `DEFAULT_TRAIN_END_UTC = '2026-12-10T00:00:00Z'`, `DEFAULT_VIRGIN_START_UTC = '2026-12-16T02:02:53Z'`, `DEFAULT_VAULT_END_UTC = '2026-12-22T21:00:00Z'`.
- **Exact 155-Column Schema (`data/v11_prebroker_*.parquet`, `0` nulls, `start_time` & `created_at` UTC):**
  - *Baseline (`47` cols, matching `data/phantom_billy_matches.parquet`):* `match_id`, `start_time`, `duration_s`, `match_mode`, `game_mode`, `avg_badge`, `average_badge_team0`, `average_badge_team1`, `winning_team`, `match_outcome`, `account_id`, `player_slot`, `team`, `hero_id`, `won`, `kills`, `deaths`, `assists`, `net_worth`, `last_hits`, `denies`, `assigned_lane`, `player_level`, `abandon_match_time_s`, `created_at`, `items_game_time_s`, `items_item_id`, `items_sold_time_s`, `items_imbued_ability_id`, `stats_time_stamp_s`, `stats_net_worth`, `stats_player_damage`, `stats_player_damage_taken`, `stats_damage_mitigated`, `stats_damage_absorbed`, `stats_player_healing`, `stats_self_healing`, `stats_heal_prevented`, `stats_max_health`, `stats_weapon_power`, `stats_tech_power`, `stats_bullet_kills`, `stats_melee_kills`, `stats_ability_kills`, `death_game_time_s`, `death_killer_slot`, `death_ttk_s`.
  - *Items, Objectives, Mid-Boss, 3D Death & Context (`21` cols):* `items_flags`, `items_upgrade_id`, `game_mode_version`, `objectives_mask_team0`, `objectives_mask_team1`, `objectives_destroyed_time_s`, `objectives_creep_damage`, `objectives_creep_damage_mitigated`, `objectives_player_damage`, `objectives_player_damage_mitigated`, `objectives_first_damage_time_s`, `objectives_team_objective`, `objectives_team`, `objectives_player_spirit_damage`, `mid_boss_team_killed`, `mid_boss_team_claimed`, `mid_boss_destroyed_time_s`, `death_pos`, `death_killer_pos`, `death_duration_s`, `ability_stats`.
  - *Economy, Orbs, PvE, Shots, Healing & Barriers Time-Series (`26` cols):* `stats_gold_lane_creep`, `stats_gold_lane_creep_orbs`, `stats_gold_neutral_creep`, `stats_gold_neutral_creep_orbs`, `stats_gold_denied`, `stats_possible_creeps`, `stats_creep_kills`, `stats_neutral_kills`, `stats_denies`, `stats_creep_damage`, `stats_neutral_damage`, `stats_boss_damage`, `stats_self_damage`, `stats_gold_source_breakable_gold`, `stats_gold_source_item_cultist_sacrifice_gold`, `stats_gold_source_item_trophy_collector_gold`, `stats_gold_source_item_goose_egg_gold`, `stats_hero_bullets_hit`, `stats_hero_bullets_hit_crit`, `stats_shots_hit`, `stats_shots_missed`, `stats_teammate_healing`, `stats_heal_lost`, `stats_player_barriering`, `stats_teammate_barriering`, `stats_absorption_provided`.
  - *Flattened `custom_user_stats` (`61` `List(Int32)` cols -- verified across all `9,882` Train matches / `118,584` rows in Phase 1B Check 3 `[TELEMETRY]`):*
    - **Encoding Invariants:** `0/61` `cus_*` columns are cumulative (`dec%active = 32.6%..54.0%` on every populated column). Strict binary list length (`eqTS% + empty% == 100.0%`): either aligned 1:1 with `stats_time_stamp_s`, or empty `[]` for the entire player-row when all-zero (never partially truncated).
    - **Parry (`2` -- per-interval event counts):** `cus_parry_success` (`eqTS=80.8%`, `empty=19.2%`, `p50_nz=1.0`, `max=1,416` outlier), `cus_parry_miss` (`eqTS=90.9%`, `empty=9.1%`, `p50_nz=1.0`).
    - **Bullet Rates (`7` -- SIGNED DELTAS OF CUMULATIVE INTEGER %, NOT interval levels):** `cus_bullet_stun_hit_rate`, `cus_bullet_stun_headshot_hit_rate`, `cus_bullet_hero_hit_rate`, `cus_bullet_headshot_rate`, `cus_bullet_lucky_shot_rate`, `cus_bullet_in_hit_rate`, `cus_bullet_in_headshot_rate` (`eqTS=100.0%`, `min=-94..-41`, `max=50..100`; `v[0]` = initial `%`, `v[t] = rate[t] - rate[t-1]`; `cumsum` recovers cumulative `%`; use `cus_acc_*` ratios for per-interval rates).
    - **Enemy Hero Accuracy (`9` -- per-interval counts):** `cus_acc_hits`, `cus_acc_headshots`, `cus_acc_shots`, `cus_acc_lucky_shots`, `cus_acc_immobile_hits` (`nz=1.4%`, `p50_nz=5`), `cus_acc_immobile_headshots` (`nz=0.7%`, `p50_nz=2`), `cus_acc_in_hits`, `cus_acc_in_headshots`, `cus_acc_in_shots` (`eqTS=100.0%`, `min=0`).
    - **Enemy Hero Falloff (`6` -- per-interval counts by falloff band):** `cus_falloff_no`, `cus_falloff_partial`, `cus_falloff_max`, `cus_falloff_in_no`, `cus_falloff_in_partial`, `cus_falloff_in_max` (`eqTS=83.3%..100.0%`, `min=0`).
    - **3D Combat Distance Buckets (`32` -- per-interval damage sums, NOT shot counts):** `cus_in_bullet_dist_*`, `cus_out_bullet_dist_*`, `cus_in_ability_dist_*`, `cus_out_ability_dist_*` (`_10`, `_20`, `_30`, `_40`, `_50`, `_75`, `_100`, `_inf`; `eqTS=99.2%..100.0%` on `_10/_20` down to `8.3%..65.3%` on `_inf`, `max` up to `23,578`).
    - **Macro / Economy Misc (`5`):** `cus_unspent_gold_min`, `cus_unspent_ap_min` (per-interval values, `eqTS=92.6%`, `empty=7.4%`); `cus_comeback_gold` (per-interval value, `eqTS=99.3%`, `empty=0.7%`); `cus_comeback_gold_urn` and `cus_trooper_kill_excluded` (`100.0%` empty `[]` across all `118,584` rows in pre-Broker Train).

### 3.8 `src/prep_hero_audit.py` (Phase 1A-0 Audit Prep & Packet Reader)
- **CLI Entrypoint:** `python -u src/prep_hero_audit.py [--generate] [--print-batch B --slice START:END] [--parquet PATH] [--assets-dir DIR] [--out-dir DIR]`
- **Artifacts:** `data/audit_packets/manifest.json` (`14` orthogonal hero-kit axes, rubric, 4-batch split, non-binding `phase2a_axis_coupling_candidates` for all 156 shop items) + `data/audit_packets/batch_1.json .. batch_4.json` (`11/11/11/10` = `43` enemy heroes, `4/4` `.vdata` abilities each, Train `n=9,882` telemetry incl. `NoFtHl`/barriers/`top6_items`, zero legacy `counter_potency.py` values).
---

## 4. `v11` Master Roadmap (Phases 0 Through 8)

### Phase 0: Foundation, Hygiene & Pre-Broker Data Extraction
- [x] **0A-1 (DONE -- Read-Only Discovery):** Repo hygiene & Vortex `v2` schema/patch-boundary audit. Found 7 UTF-8 BOM files in `src/`, confirmed `1.85x-1.93x` `player_healing + self_healing` double-count bug in `audit_v7_stats.py`, identified `6883 -> 6889` Nov 28-29 minor patch boundary and `6913 -> 6916` Street Brawl `items.upgrades` drift, and audited `v2` telemetry fields.
- [x] **0A-2 (DONE -- Read-Only Discovery):** `v10.0` solver, Flex, and export UX defect audit. Confirmed 8 concrete `v10.0` defects (`Stalker` sign flip, hardcoded `Melee Lifesteal`, `_post_delta` pre-`m0` blind spot, `gun_skew` core/AP suboptimality, `vs Heavy Spirit` same-minute split & bucket misplacement, false lane headers, contradictory notes, stale headers) and surfaced the API-guessing friction fixed by Section 3 above.
- [x] **0B-1 (DONE -- `exp/v11-dev @ e85a916`):** Cut `exp/v11-dev` from `main @ 0513325`; stripped all 7 `src/` UTF-8 BOMs (`0` remaining across `src/` + `scripts/`, `py_compile -W error` 7/7, exact `0.000000` OOF parity); extracted live `inspect` Core API Signatures; created permanent `docs/PLAYBOOK.md`, `docs/V11_DEV_STATE.md`, `docs/V11_CHANGE_LOG.md`, and `docs/ASSUMPTIONS_AND_RECALIBRATION.md`.
- [x] **0B-2 (DONE -- Current Phase):** `v2` Vortex Pre-Broker + Sealed Vault Extraction via standalone `src/extract_v2_prebroker.py` (`155` cols, `0` nulls, `0` Broker items). Empirically validated `6889` (`2026-11-30T01:57:48Z`, Train start locked `03:00:00Z`) and `6938` Broker launch (`2026-12-22T21:49:40Z`, earliest Broker match `21:57:49Z`, Virgin Vault cutoff locked `< 21:00:00Z`). Wrote 3 strictly disjoint parquets: Pure-Patch Train (`9,882`), Semi-Fresh Vault Dec 10-15 (`5,550`), and 100% Virgin Vault Dec 16-22 (`6,130`; `11,680` combined holdout). Resolved `stats_heal_lost` (`r=0.999983` victim mirror of enemy `stats_heal_prevented`) and confirmed `stats_player_healing == stats_self_healing + stats_teammate_healing` on `100.00%` of Train rows.

### Phase 1: 43-Hero Ability-by-Ability Audit & Combat-Only Enemy HPS
- [x] **1A-0 (DONE -- Current Phase). Audit Prep, 156-Item Reference Screen & Stratified 4-Batch Lock:** Built `src/prep_hero_audit.py` and Git-tracked `data/audit_packets/` (`manifest.json` + `batch_1..4.json`; `11/11/11/10` = `43/43` enemy heroes, `4/4` `.vdata` abilities each, Train `n=9,882` telemetry, `0` legacy `counter_potency.py` values to prevent anchoring). Locked the decoupled **14-axis hero-kit physics architecture** (`raw x reliability = effective`, explicit `enemy_barrier_shield_threat` + per-ability `barrier_damage_type`, separate `single_hit_spirit_nuke_threat`, `telegraphed_spell_parry_dodge_threat`, and `ability_cast_spam_threat`; 156-item `.vdata` scan saved as non-binding `phase2a_axis_coupling_candidates` for Phase 2A). Initialized `docs/ENEMY_ABILITY_AUDIT.md` rubric/schema skeleton.
- [ ] **1A (NEXT -- Batches 1-4 + Red-Team). 43-Hero Ability-by-Ability Audit:** Execute 4 parallel/sequential worker batches (`11/11/11/10` reading `data/audit_packets/batch_1..4.json` via `--print-batch B --slice START:END`) to populate `data/v11_hero_ability_audit.json` and `docs/ENEMY_ABILITY_AUDIT.md` across all 14 orthogonal hero-kit axes, followed by a fresh read-only Red-Team cross-batch audit and post-audit diff vs. legacy `src/counter_potency.py`.
- [x] **1B (DONE -- Current Phase). Combat-Only Enemy HPS Estimation & Pure-Patch Train Calibration:** Fixed `src/audit_v7_stats.py` (opt-in `--v11` / `--parquet` / `--out`) and `src/env_profiler.py` L447; wired opt-in `cal_path` / `--parquet` into `src/solver.py` and `src/eval_train_gate.py` (`0.000000` legacy parity). Note: `stats_heal_lost` semantics were already resolved in Phase 0B-2 (`r=0.999983` victim mirror of enemy `stats_heal_prevented`). Discovered and resolved 4 legacy calibration distortions: (1) `player_healing + self_healing` double-count, (2) erroneous enemy `stats_heal_prevented` added instead of victim `stats_heal_lost`, (3) hardcoded `/ 300.0` denominator (`early` `360s` overstated `1.20x`, `mid` `180s` understated `0.60x`), and (4) hidden `* 3.2` multiplier in `solver.py`. Verified `[TELEMETRY]` that base regen, fountain, Healing Bats, Medic Troopers, and standard OOC regen items are NOT recorded in `stats_player_healing`, whereas `Fortitude` (`+6.64/+4.91/+3.85 HP/s` hero-FE OLS) and `Healing Rite` ARE. Built Option 2-v2 active-fight HPS (`data/v11_train_calibration.json`, `n=9,882`: `early 7.16/11.01`, `mid 12.91/18.32`, `late 27.84/36.51`, `end 40.00/51.96`; per-checkpoint `high_sustain_p75_mult = 2.183x..2.611x`, mean `2.486x`). Snapshotted `data/v11_p0_oof_baseline.npz` (`mean_pcorr = +0.037466`); isolated + cumulative neutral-`Delta` OOF ablations (`A: -0.000007`, `B: -0.000467`, `C: -0.000076`, `A+C: -0.000083 +/- 0.000046`, `z=-1.79`, `2/5` splits; `0` items `>= 1.0%`). Read-only enemy barrier profile logged for Phase 1A/2A (`d_player_barriering` nonzero `13.6%->36.5%`, `49.5%->59.8%` of `d_pheal` at `late/end`).

### Phase 2: Draft-Conditioned Validation Harness & Counter-Item Interaction Lift
- [ ] **2A. Per-Match Draft Ingestion, Item-to-Axis Coupling & Fed-Carry/Build-Aware Threat Weighting:** Refactor `BillyCombatModel` and `eval_train_gate.py` so match evaluation ingests the actual 6-hero enemy draft and couples any relevant shop item mechanically to Phase 1A's 14 orthogonal hero-kit axes (using `manifest.json` `phase2a_axis_coupling_candidates` as reference, eliminating average-lobby dilution `AIRBORNE_DRAFT_PREVALENCE = 0.20`, `CTRL_TARGET_MATCH_EFF = 0.50`, and Phase 3J's `W3_POT_DEF` double-discounting). **User Escalation (Fed-Carry & Build-Aware Enemy Threat Weighting):** Enemy threat is not uniform `1/6`; evaluate per-enemy net-worth, damage-share, and item-build weighting from Train telemetry (e.g., Spirit Lash vs. Gun Lash, fed enemy carry vs. underfarmed support) rather than treating all 6 enemies as equal static clones.
- [ ] **2B. Draft-Conditioned `pcorr` & Counter-Item Interaction Lift:** Add draft-conditioned 5-fold OOF `pcorr` alongside average-lobby `pcorr`, add explicit counter-item interaction lift diagnostics (do `Phantom Strike`, `Slowing Hex`, `Dispel Magic`, `Unstoppable`, `Healbane`, `Decay`, `Disarming Hex`, `Knockdown` gain win/score lift specifically in high-threat drafts?), and wire hypothesis-budget tracking.

### Phase 3: Wave-Aligned Early Timeline, Laning Economy, PvE Macro & Patch-Adaptive Priors
- [ ] **3A. Wave-Aligned Early Timeline & Laning Economy:** Align minute 0-8 timeline to live Deadlock wave cadence (starting souls `600`, Wave 1 `0:16 -> 0:30`, median first buy `63s` `[TELEMETRY]`), model orb security (including bullet velocity & reload-timing vulnerability), ranged wave clear vs. point-blank minion finishes, and anti-poke lane sustain (explicitly modeling `Melee Lifesteal` poke/parry contest difficulty in ranged lanes).
- [ ] **3B. PvE Clear, Camp Self-Damage & Macro Activity Allocation:** Model all-investment weapon + melee PvE DPS, unparriable heavy-melee camp clear, camp clumping, camp + Sinner's Sacrifice HP self-damage / Healing Bat / rebase detours, breakable boxes, golden statue / Soul Urn / Mid-Boss buffs, early lane jungle steals, macro activity allocation, objective DPS, endogenous flex-slot unlocks (replacing exogenous static `slot_probs`), a full map traversal / farming / buffs / objectives pass, and escape-tool split-pushing evaluation.
- [ ] **3C. Economy ROI Check, Patch-Adaptive Macro Priors & `timeline.py` Clamp Audit:** Run a low-priority ROI check on detailed first-order soul income, make macro priors patch-adaptive via calibration scripts rather than hardcoded constants, and audit all 73 clamps in `src/timeline.py` (logged in Phase 3I) alongside revisiting `beta_down_lane` and Stage 2 search noise.

### Phase 4: Dynamic Encounter Regimes, 3D Spacing & Mobility Mechanics
- [ ] **4A. Dynamic Encounter Regimes & Cooldown Conservation:** Split monolithic encounter scoring into **Contested Brawl**, **Offensive Chase-Pick**, and **Defensive Disengage** regimes; fix Rising Ram disengage EHP double-dip and enforce strict cooldown conservation across engage/chase/disengage uses. Account for survival-coupled fight duration and team-collapse asymmetry (staying alive lets Billy keep absorbing damage, dealing damage, and peeling so his team fights longer and more effectively; dying early accelerates a 5v6 collapse).
- [ ] **4B. Gap-Close, Stickiness, Lockdown Clock & Ram Reach Gate:** Decouple gap-close from stickiness and from the lockdown / reinforcement-arrival clock; add an explicit Rising Ram T2 reach-feasibility gate `P(d <= ram_reach)`; evaluate `Blasted T2` inter-slam repositioning downtime.
- [ ] **4C. 3D Spacing `P(d, z)`, Aerial Actives & Mobility Pass:** Ground 3D combat distance/elevation `P(d, z)` in `v2` distance/falloff telemetry (auditing `stickiness_mult` slope/ceiling and `los_hold_util` weight); empirically check `>12s` prolonged fight / siege regimes (revisiting `death_ttk_s` which measures fights ending in death only, currently bounded via `V11_K_NONLETHAL = 1.5`, alongside survival-coupled fight duration); model vertical-reach actives (`Warp Stone`, `Majestic Leap`, `Magic Carpet`), `Fleetfoot`'s live-MS shooting passive, Dash-Jump stamina efficiency, melee lunge land-rate (beyond flat `0.72`) and map traversal/escape credit, self-aim tracking trade-off, frontline space creation, and `2v2` / `1v1` / `6v6` cadence alignment.

### Phase 5: Parry/Stagger State, HMC, Generalized Immobilized Accuracy & Reactive Counterbuilding
- [ ] **5A. Parry/Stagger State & HMC Parry-Baiting:** Build explicit shared parry/stagger state (primary parry, teammate dash-in parries capping melee aggression, light-melee parry risk, parry stun damage amp + escape lockout) and first-principles Heavy Melee Cancel (HMC) parry-baiting (whiffed-parry animation lock, momentum cut, risk-free follow-ups feeding `manual_heavy_12s`, `P(bait) < 1`, honest feint/option-value clock cost).
- [ ] **5B. Generalized Immobilized Accuracy & `v2` Telemetry Grounding:** Ground parry frequency/punish and generalized immobilized hit-rate + headshot vulnerability (both self and enemy, beyond headshots alone) in `v2` `Parry Success/Miss` and `Stun/Immobile` accuracy telemetry.
- [ ] **5C. General Reactive Enemy Counterbuilding:** Model reactive enemy counter-item buying (e.g., elevated `Rebuttal` buy rate into melee-heavy Billy builds, anti-heal/resist adaptation into spirit/sustain) net of the enemy's own soul and slot opportunity cost.
- [ ] **5D (PM Escalation). `Crushing Fists` Multi-Target Stun Probability & Timing:** Audit per-target stack buildup across multiple enemies, probability and timing of actually stunning targets under target switching vs. multi-target Bashdown cleave stacking, decay/fight-window timing, and synergy with generalized immobilized accuracy & parry risk. **Mandatory Phase 5 Turn-1 read-only check:** inspect how `src/items_v4.py` and `src/heroes/billy.py` currently model `Crushing Fists` stun (`+0.948pp @24m / +0.610pp @39m` flat scalar in Phase 0A-2) before redesigning.

### Phase 6: Multi-Swap Flex Budget, Team Delegation, Traceable Reasoning & `v10.0` Solver/Flex Defect Fixes
- [ ] **6A. Fix All 8 Phase 0A-2 Confirmed `v10.0` Solver/Flex Defects:**
  1. `Stalker` sign flip in Flex/lane evaluation.
  2. Hardcoded `Melee Lifesteal` Flex injection.
  3. `_post_delta` pre-`m0` blind spot.
  4. `gun_skew` core / ability-order suboptimality.
  5. `vs Heavy Spirit` same-minute split & bucket misplacement.
  6. False lane headers in exported builds.
  7. Contradictory item/swap notes.
  8. Stale headers across dossier/exports.
- [ ] **6B. Multi-Swap Flex Budget, Fed-Carry Stress Scenarios, Team Delegation & Traceable Reasoning:** Support coordinated multi-item Flex pivots (tracking cumulative slot/active/sell-loss budget), model team delegation (ally shred/auras/CC/anti-heal vs. Billy's marginal slot value), **model fed-single-carry and fed-spirit-nuker stress scenarios for Optional/Flex recommendations (User Escalation: Fed-Carry & Build-Aware Enemy Threat Weighting)**, enforce 100% traceable note generation (zero flavor text), and run a bounded playstyle-regimes check.

### Phase 7: Deadlock Build Editor UX Overhaul
- [ ] **7A. Box-Grouped 1:1 UI-Field Blueprint (`src/solver.py`, `data/billy_ingame_builds.md`):**
  - Separate copyable **Build Name** block.
  - Concise **Build Description** with active-item boilerplate stripped.
  - **Box-Grouped Categories** matching Deadlock's Build Editor layout 1:1 (Category Name, Category Description, Item Grid with concise natural item notes).
  - Separate non-copied **Audit Column** (deltas, target timings, active counts, swap/sell mechanics) kept cleanly out of pasted in-game fields.
  - Optional clipboard stepper helper for frictionless in-game transcription, plus updated `scripts/audit_v9.py` (or `audit_v11.py`) export verification.

### Phase 8: Final Temporal Holdout Evaluation, Ledger Freeze & `v11.0` Release
- [ ] **8A. One-Shot Sealed Pre-Broker Holdout Evaluation:** Score frozen `v11` vs. frozen `v10.0` (`main @ 0513325`) via pre-registered one-shot holdout script, reporting **100% Virgin `Dec 16 .. pre-Broker Dec 22`** separately AND **Combined `Dec 10 .. pre-Broker Dec 22`** (`~11.6k`), across both average-lobby and draft-conditioned / interaction-lift metrics.
- [ ] **8B. Ledger Freeze & `v11.0` Tag:** Write `docs/V11_VAULT_REPORT.md`, freeze `docs/V11_DEV_STATE.md`, `docs/V11_CHANGE_LOG.md`, and `docs/ASSUMPTIONS_AND_RECALIBRATION.md`, merge `exp/v11-dev` -> `main`, and tag `v11.0`.
