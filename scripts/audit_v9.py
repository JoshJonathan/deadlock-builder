from __future__ import annotations

import argparse
import concurrent.futures
import re
import sys
import time
from dataclasses import replace
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from heroes.base import BuildMetrics, Checkpoint  # noqa: E402
from heroes.billy import BillyCombatModel  # noqa: E402
from solver import (  # noqa: E402
    META_BENCHMARKS,
    _LobbyScopedModel,
    build_candidate_pool,
    has_redundant_component,
    load_calibrated_checkpoints,
    load_shop_and_hero,
)
from timeline import (  # noqa: E402
    ContinuousTimelineEvaluator,
    DEFAULT_V9_CONFIG,
    ShopVisit,
    TimelineEval,
    build_cultist_seed,
    optimize_action_plan,
    plan_from_buy_sequence,
)

DEFAULT_AB_STEPS: list[tuple[str, int, int, int]] = [
    ("Bashdown", 0, 0, 0), ("Blasted", 0, 0, 500), ("Rising Ram", 0, 0, 1400), ("Chain Gang", 0, 0, 3200),
    ("Rising Ram", 1, 1, 1), ("Blasted", 1, 1, 2), ("Bashdown", 1, 1, 3), ("Bashdown", 2, 2, 5),
    ("Bashdown", 3, 5, 10), ("Chain Gang", 1, 1, 11), ("Blasted", 2, 2, 13), ("Blasted", 3, 5, 18),
    ("Chain Gang", 2, 2, 20), ("Rising Ram", 2, 2, 22), ("Rising Ram", 3, 5, 27), ("Chain Gang", 3, 5, 32),
]


class _BuffedModel:
    """Top-level spawn-safe wrapper applying a synthetic multiplicative buff when `target_item` is owned."""

    def __init__(self, base_model: BillyCombatModel, target_item: str, mult: float) -> None:
        self.base_model = base_model
        self.target_item = target_item
        self.mult = mult
        self.level_curve = base_model.level_curve
        self.archetypes = base_model.archetypes

    def evaluate_build(
        self,
        stats: dict[str, Any],
        item_names: set[str],
        cp: Checkpoint,
        archetype: str,
        total_souls: float | None = None,
        lobby_override: str | None = None,
        hps_override: float | None = None,
        skill_order: str | None = None,
        ability_levels: tuple[int, int, int, int] | None = None,
        need_details: bool = True,
    ) -> BuildMetrics:
        m = self.base_model.evaluate_build(
            stats, item_names, cp, archetype,
            total_souls=total_souls, lobby_override=lobby_override,
            hps_override=hps_override, skill_order=skill_order,
            ability_levels=ability_levels, need_details=need_details,
        )
        if self.target_item in item_names:
            return replace(m, objective_score=m.objective_score * self.mult)
        return m


def _make_meta_seed(cluster_name: str, shop_by_name: dict[str, Any]) -> list[ShopVisit]:
    cp_map = META_BENCHMARKS[cluster_name]
    seen: set[str] = set()
    ordered: list[str] = []
    for cp_name in ("early_4.8k", "mid_14.4k", "late_25.6k", "end_38.4k"):
        for nm in cp_map.get(cp_name, ()):
            if nm in shop_by_name and nm not in seen:
                seen.add(nm)
                ordered.append(nm)
    return plan_from_buy_sequence(ordered, shop_by_name)


def _check_plan_legality(
    evl: ContinuousTimelineEvaluator,
    ev: TimelineEval,
    shop_by_name: dict[str, Any],
) -> tuple[list[str], float, int]:
    """Replay visit_log minute-by-minute; return (violations, max_lane_float_2_7m, worst_lane_min)."""
    violations: list[str] = []
    if ev.rebuy_count != 0:
        violations.append(f"rebuy_count={ev.rebuy_count}")

    visits_by_min: dict[int, list[dict[str, Any]]] = {}
    for v in ev.visit_log:
        visits_by_min.setdefault(int(v["min"]), []).append(v)

    owned: list[Any] = []
    ever_sold: set[int] = set()
    cur_spent = 0
    max_lane_float = 0.0
    worst_lane_min = 0

    for m_idx in range(evl.n_mins):
        m_num = m_idx + 1
        cap = evl.max_slots_at_m[m_idx]
        for v in visits_by_min.get(m_num, ()):
            for s_nm in v.get("sells", ()):
                s_it = shop_by_name[s_nm]
                owned = [x for x in owned if x.id != s_it.id]
                ever_sold.add(s_it.id)
            for u_nm in v.get("upgrades", ()):
                u_it = shop_by_name[u_nm]
                owned = [x for x in owned if x.id != u_it.id]
            for b_nm in v.get("buys", ()):
                b_it = shop_by_name[b_nm]
                if b_it.id in ever_sold:
                    violations.append(f"m{m_num}: rebuy of {b_nm}")
                if any(x.id == b_it.id for x in owned):
                    violations.append(f"m{m_num}: duplicate {b_nm}")
                owned.append(b_it)
            cur_spent = int(v["spent"])
            if len(owned) > cap:
                violations.append(f"m{m_num}: slots={len(owned)} > cap={cap}")
            n_act = sum(1 for x in owned if x.is_active)
            if n_act > 4:
                violations.append(f"m{m_num}: actives={n_act} > 4")
            if has_redundant_component(owned):
                violations.append(f"m{m_num}: redundant upstream+downstream component held")

        if 2 <= m_num <= 7:
            fl = float(ev.minute_nws[m_idx]) - float(cur_spent)
            if fl > max_lane_float:
                max_lane_float = fl
                worst_lane_min = m_num

    return violations, max_lane_float, worst_lane_min


def run_prefix_parity_suite() -> tuple[bool, str]:
    shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(72)
    checkpoints = load_calibrated_checkpoints(use_empirical_cal=True, include_ultra=True)
    model = BillyCombatModel(hero_json, kit_items)
    evl = ContinuousTimelineEvaluator(
        model, shop_by_id, checkpoints, "bashdown_tempo",
        ability_steps=DEFAULT_AB_STEPS, config=DEFAULT_V9_CONFIG,
    )
    base_plan = build_cultist_seed(shop_by_name)
    evl.calibrate_baseline([base_plan])

    base_ev, states, v_exec_min = evl.build_prefix_checkpoints(base_plan)
    evl._plan_score_cache.clear()
    base_fast = evl.evaluate_score_fast(base_plan, prefix_state=None)
    max_diff = abs(base_ev.total_score - base_fast)
    worst = f"base_ev_vs_fast diff={max_diff:.3e}" if max_diff > 0 else ""

    def prefix_for(first_changed_vi: int) -> Any:
        if first_changed_vi <= 0 or (first_changed_vi - 1) >= len(v_exec_min):
            return None
        prev_vi = first_changed_vi - 1
        m_prev = v_exec_min[prev_vi]
        if m_prev <= 0 or m_prev >= len(states):
            return None
        st_idx = m_prev
        while st_idx > 0 and states[st_idx].v_idx > prev_vi:
            st_idx -= 1
        return states[st_idx] if st_idx > 0 else None

    # Build diverse mutations covering Bundle, Split, Reorder, Swap, Drop, CancelSell, Append
    mutations: list[tuple[str, int, list[ShopVisit]]] = []
    n_v = len(base_plan)

    # Bundles
    for i in (1, 4, 8, 12, 15):
        if i + 1 < n_v:
            v1, v2 = base_plan[i], base_plan[i + 1]
            merged = ShopVisit(buy_ids=v1.buy_ids + v2.buy_ids, sell_ids=tuple(dict.fromkeys(v1.sell_ids + v2.sell_ids)))
            mutations.append((f"bundle@{i}", i, base_plan[:i] + [merged] + base_plan[i + 2:]))

    # Reorders
    for i, j in ((1, 3), (3, 1), (5, 8), (8, 5), (10, 13), (14, 11), (16, 14)):
        if i < n_v and j < n_v:
            t = list(base_plan)
            mv = t.pop(i)
            t.insert(j, mv)
            mutations.append((f"move@{i}->{j}", min(i, j), t))

    # Swaps (early, mid, late)
    swap_targets = [
        (1, "Close Quarters"),
        (2, "Healing Rite"),
        (5, "Spirit Armor" if "Spirit Armor" in shop_by_name else "Cold Front"),
        (7, "Mystic Vulnerability" if "Mystic Vulnerability" in shop_by_name else "Healbane"),
        (11, "Point Blank"),
        (13, "Berserker"),
        (15, "Plated Armor"),
        (17, "Unstoppable"),
    ]
    for vi, new_nm in swap_targets:
        if vi < n_v and new_nm in shop_by_name:
            t = list(base_plan)
            t[vi] = ShopVisit(buy_ids=(shop_by_name[new_nm].id,), sell_ids=t[vi].sell_ids)
            mutations.append((f"swap@{vi}->{new_nm}", vi, t))

    # Drops
    for vi in (2, 7, 10, 13, 16):
        if vi < n_v:
            mutations.append((f"drop@{vi}", vi, base_plan[:vi] + base_plan[vi + 1:]))

    # Cancel sells
    for vi, v in enumerate(base_plan):
        if v.sell_ids:
            t = list(base_plan)
            t[vi] = ShopVisit(buy_ids=v.buy_ids, sell_ids=())
            mutations.append((f"cancelsell@{vi}", vi, t))

    # Split test on a bundled base plan
    b_plan = list(base_plan)
    b_plan[2:4] = [ShopVisit(buy_ids=b_plan[2].buy_ids + b_plan[3].buy_ids)]
    _, b_states, b_vexec = evl.build_prefix_checkpoints(b_plan)
    m_prev_b = b_vexec[1]
    st_b = m_prev_b
    while st_b > 0 and b_states[st_b].v_idx > 1:
        st_b -= 1
    p_split = b_states[st_b] if st_b > 0 else None
    evl._plan_score_cache.clear()
    sc_full_s = evl.evaluate_score_fast(base_plan, prefix_state=None)
    evl._plan_score_cache.clear()
    sc_pref_s = evl.evaluate_score_fast(base_plan, prefix_state=p_split)
    d_sp = abs(sc_full_s - sc_pref_s)
    if d_sp > max_diff:
        max_diff, worst = d_sp, f"split@2 diff={d_sp:.3e}"

    # Appends
    for nm in ("Unstoppable", "Inhibitor", "Plated Armor"):
        if nm in shop_by_name:
            mutations.append((f"append@{nm}", n_v - 1, base_plan + [ShopVisit(buy_ids=(shop_by_name[nm].id,))]))

    for label, ch_vi, trial in mutations:
        p_st = prefix_for(ch_vi)
        evl._plan_score_cache.clear()
        sc_full = evl.evaluate_score_fast(trial, prefix_state=None)
        evl._plan_score_cache.clear()
        sc_pref = evl.evaluate_score_fast(trial, prefix_state=p_st)
        d = abs(sc_full - sc_pref)
        if d > max_diff:
            max_diff = d
            worst = f"{label} (full={sc_full:.12f}, pref={sc_pref:.12f}, diff={d:.3e})"

    ok = max_diff < 1e-12
    n_tot = len(mutations) + 2
    msg = f"tested={n_tot} mutations | max_abs_diff={max_diff:.3e}" + (f" ({worst})" if worst else "")
    return ok, msg


def _legality_worker(args: tuple[str, str | None, int]) -> dict[str, Any]:
    arch, lob_ov, rounds = args
    t0 = time.perf_counter()
    shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(72)
    checkpoints = load_calibrated_checkpoints(use_empirical_cal=True, include_ultra=True)
    base_model = BillyCombatModel(hero_json, kit_items)
    eff_model: Any = _LobbyScopedModel(base_model, lob_ov) if lob_ov else base_model
    pool = build_candidate_pool(shop_by_id)

    adv_float_seqs: dict[str, list[str]] = {
        "bashdown_tempo@spirit_skew": [
            "Monster Rounds", "Extra Health", "Spirit Resilience", "Sprint Boots", "Enduring Speed",
            "Enchanter's Emblem", "Spirit Strike", "Spirit Snatch", "Bullet Resist Shredder",
            "Hunter's Aura", "Scourge", "Spellbreaker", "Juggernaut", "Colossus",
        ],
        "bashdown_tempo@gun_skew": [
            "Monster Rounds", "Battle Vest", "Bullet Resilience", "Stalker", "Sprint Boots",
            "Enduring Speed", "Enchanter's Emblem", "Bullet Resist Shredder", "Point Blank",
            "Hunter's Aura", "Plated Armor", "Juggernaut", "Colossus",
        ],
    }
    label = f"{arch}@{lob_ov}" if lob_ov else arch
    seeds = [
        ("meta_bashdown", _make_meta_seed("Phantom_Cluster0_Bashdown", shop_by_name)),
        ("meta_brawler", _make_meta_seed("Phantom_Cluster1_Brawler", shop_by_name)),
        ("cultist_basin", build_cultist_seed(shop_by_name)),
    ]
    if label in adv_float_seqs:
        adv_seq = [nm for nm in adv_float_seqs[label] if nm in shop_by_name]
        seeds.append(("adv_lane_float", plan_from_buy_sequence(adv_seq, shop_by_name)))
    evl = ContinuousTimelineEvaluator(
        eff_model, shop_by_id, checkpoints, arch,
        ability_steps=DEFAULT_AB_STEPS, config=DEFAULT_V9_CONFIG,
    )
    evl.calibrate_baseline([pl for _, pl in seeds])
    _, opt_ev, _ = optimize_action_plan(evl, seeds, pool, max_rounds=rounds)
    violations, max_fl, fl_min = _check_plan_legality(evl, opt_ev, shop_by_name)
    return {
        "label": label,
        "J": opt_ev.total_score,
        "trips": opt_ev.total_trips,
        "sells": opt_ev.true_sells,
        "rebuys": opt_ev.rebuy_count,
        "violations": violations,
        "max_lane_float": max_fl,
        "worst_lane_min": fl_min,
        "dt": time.perf_counter() - t0,
    }


def _disc_worker(args: tuple[str, str, str, float, int]) -> dict[str, Any]:
    family, target_item, mode, mult, rounds = args
    t0 = time.perf_counter()
    shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(72)
    checkpoints = load_calibrated_checkpoints(use_empirical_cal=True, include_ultra=True)
    base_model = BillyCombatModel(hero_json, kit_items)
    pool = build_candidate_pool(shop_by_id)

    # Seed strictly excluding target_item (never hand-feed cultist_basin for econ test)
    seed_vis = _make_meta_seed("Phantom_Cluster1_Brawler", shop_by_name)
    t_id = shop_by_name[target_item].id
    seed_vis = [v for v in seed_vis if t_id not in v.buy_ids]

    eff_model: Any = _BuffedModel(base_model, target_item, mult) if mode == "score_mult" else base_model
    evl = ContinuousTimelineEvaluator(
        eff_model, shop_by_id, checkpoints, "bashdown_tempo",
        ability_steps=DEFAULT_AB_STEPS, config=DEFAULT_V9_CONFIG,
    )
    if mode == "cultist_rate":
        evl.cultist_rate_at_m = [r * mult for r in evl.cultist_rate_at_m]

    evl.calibrate_baseline([seed_vis])
    opt_vis, opt_ev, _ = optimize_action_plan(evl, [("clean_seed", seed_vis)], pool, max_rounds=rounds)
    bought_names = [nm for v in opt_ev.visit_log for nm in v["buys"]]
    discovered = target_item in bought_names
    bought_min = next((v["min"] for v in opt_ev.visit_log if target_item in v["buys"]), None)
    violations, _, _ = _check_plan_legality(evl, opt_ev, shop_by_name)
    return {
        "family": family,
        "target": target_item,
        "discovered": discovered,
        "bought_min": bought_min,
        "J": opt_ev.total_score,
        "violations": violations,
        "dt": time.perf_counter() - t0,
    }


def check_exported_ingame_builds() -> tuple[bool, str]:
    p = ROOT / "data" / "billy_ingame_builds.md"
    if not p.exists():
        return True, "skipped (data/billy_ingame_builds.md not present)"
    _, shop_by_name, _, _ = load_shop_and_hero(72)
    text = p.read_text(encoding="utf-8-sig")
    sections = re.split(r"^## ", text, flags=re.MULTILINE)[1:]
    if len(sections) != 3:
        return False, f"expected 3 exported builds, found {len(sections)}"
    errs: list[str] = []
    core_pat = re.compile(r"^\d+\.\s+\*\*(.+?)\*\* - ")
    opt_pat = re.compile(r"^\s*-\s+\*\*(.+?)\*\* - ")
    for sec in sections:
        title = sec.splitlines()[0].strip()
        # Strip collapsible copy-paste mirror blocks before scanning build categories
        body = re.sub(r"<details>.*?</details>", "", sec, flags=re.DOTALL)
        seen: set[str] = set()
        core_actives: set[str] = set()
        for ln in body.splitlines():
            m_c = core_pat.match(ln)
            m_o = None if m_c else opt_pat.match(ln)
            m = m_c or m_o
            if not m:
                continue
            nm = m.group(1).strip()
            if nm in seen:
                errs.append(f"{title}: duplicate '{nm}'")
            seen.add(nm)
            it = shop_by_name.get(nm)
            if it is None:
                errs.append(f"{title}: unknown shop item '{nm}'")
            elif m_c and it.is_active:
                core_actives.add(nm)
        if len(core_actives) > 4:
            errs.append(f"{title}: {len(core_actives)} core actives > 4")
    if errs:
        return False, "; ".join(errs[:5])
    return True, f"verified {len(sections)} exported builds (0 duplicates, all valid shop names, <=4 core actives)"

def main() -> None:
    ap = argparse.ArgumentParser(description="Standalone v9.0 Invariant & Discoverability Audit Harness")
    ap.add_argument("--rounds", type=int, default=1, help="Stage 2 rounds per audit worker (default: 1)")
    ap.add_argument("--strict-lane-float", action="store_true", help="Opt-in strict gate: fail exit code if >=2,000g float occurs in 2..7m")
    ap.add_argument("--skip-discoverability", action="store_true", help="Run only prefix parity, legality, and lane float")
    args = ap.parse_args()

    t_start = time.perf_counter()
    hard_fail = False

    print("=" * 94)
    print(f"V9.0 INVARIANT & DISCOVERABILITY AUDIT (rounds={args.rounds})")
    print("=" * 94)

    # 1. Prefix parity
    p_ok, p_msg = run_prefix_parity_suite()
    print(f"[1. PREFIX PARITY] {'PASS' if p_ok else 'FAIL'} | {p_msg}")
    if not p_ok:
        hard_fail = True

    # 2. Exported builds check
    e_ok, e_msg = check_exported_ingame_builds()
    print(f"[2. EXPORT DUPES ] {'PASS' if e_ok else 'FAIL'} | {e_msg}")
    if not e_ok:
        hard_fail = True

    # 3. Legality + Lane Float (3 parallel workers)
    leg_jobs = [
        ("bashdown_tempo", None, args.rounds),
        ("bashdown_tempo", "spirit_skew", args.rounds),
        ("bashdown_tempo", "gun_skew", args.rounds),
    ]
    print("\n[3. LEGALITY & 2..7m LANE-FLOAT DIAGNOSTIC]")
    lane_float_flags = 0
    with concurrent.futures.ProcessPoolExecutor(max_workers=len(leg_jobs)) as ex:
        leg_results = list(ex.map(_legality_worker, leg_jobs))
    for r in leg_results:
        leg_ok = len(r["violations"]) == 0
        if not leg_ok:
            hard_fail = True
        fl_warn = r["max_lane_float"] >= 2000.0
        if fl_warn:
            lane_float_flags += 1
        if fl_warn:
            fl_tag = (
                f"STRICT_FAIL (>=2000g @ {r['worst_lane_min']}m)"
                if args.strict_lane_float
                else f"DIAG_WARN (>=2000g @ {r['worst_lane_min']}m; review)"
            )
        else:
            fl_tag = f"OK (max @ {r['worst_lane_min']}m)"
        print(
            f"  {r['label']:28s} | legal={'PASS' if leg_ok else 'FAIL'} | "
            f"J={r['J']:.4f} trips={r['trips']} sells={r['sells']} rebuys={r['rebuys']} | "
            f"lane_float={r['max_lane_float']:6.0f}g [{fl_tag}] ({r['dt']:.1f}s)"
        )
        for v in r["violations"][:5]:
            print(f"    VIOLATION: {v}")

    if args.strict_lane_float and lane_float_flags > 0:
        hard_fail = True

    # 4. Synthetic Buff Discoverability (5 parallel workers)
    if not args.skip_discoverability:
        disc_jobs = [
            ("Econ chain (T1->T3)",    "Cultist Sacrifice",     "cultist_rate", 2.50, args.rounds),
            ("Melee chain (T1->T3)",   "Point Blank",           "score_mult",   1.20, args.rounds),
            ("Spirit/CDR (T2->T4)",    "Transcendent Cooldown", "score_mult",   1.20, args.rounds),
            ("Active utility (T3)",    "Dispel Magic",          "score_mult",   1.20, args.rounds),
            ("Defensive tank (T4)",    "Plated Armor",          "score_mult",   1.20, args.rounds),
        ]
        print("\n[4. SYNTHETIC BUFF DISCOVERABILITY SUITE]")
        with concurrent.futures.ProcessPoolExecutor(max_workers=len(disc_jobs)) as ex:
            disc_results = list(ex.map(_disc_worker, disc_jobs))
        for r in disc_results:
            ok_d = r["discovered"] and len(r["violations"]) == 0
            if not ok_d:
                hard_fail = True
            when_s = f"bought @{r['bought_min']}m" if r["discovered"] else "NOT DISCOVERED"
            print(
                f"  {r['family']:24s} -> {r['target']:22s} | {'PASS' if ok_d else 'FAIL'} | "
                f"{when_s:14s} | J={r['J']:.4f} ({r['dt']:.1f}s)"
            )
            for v in r["violations"][:3]:
                print(f"    VIOLATION: {v}")

    dt_tot = time.perf_counter() - t_start
    print("-" * 94)
    lf_mode = "STRICT" if args.strict_lane_float else "DIAG_WARN"
    print(
        f"AUDIT SUMMARY: hard_invariants={'PASS' if not hard_fail else 'FAIL'} | "
        f"lane_float_2_7m[{lf_mode}]={lane_float_flags}/{len(leg_jobs)} | wall={dt_tot:.1f}s"
    )
    if hard_fail:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
