from __future__ import annotations

import json
import math
import random
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

from heroes.billy import BillyCombatModel
from items_v4 import _aggregate_build_stats_raw, aggregate_build_stats
from solver import META_BENCHMARKS, PHANTOM_CHECKPOINTS, ShopItem, load_shop_and_hero

CACHE_PATH = Path("data/phantom_billy_matches.parquet")
BILLY_HERO_ID = 72


def val_at_time(times: list[int] | None, vals: list[Any] | None, target_s: int) -> float | None:
    if not times or not vals:
        return None
    best = None
    for t, v in zip(times, vals):
        if t is not None and t <= target_s and v is not None:
            best = float(v)
        elif t is not None and t > target_s:
            break
    return best


def first_nw_cross_time(times: list[int] | None, nws: list[Any] | None, target_nw: float) -> int | None:
    if not times or not nws:
        return None
    for t, nw in zip(times, nws):
        if t is not None and nw is not None and float(nw) >= target_nw:
            return int(t)
    return None


def owned_at_time(billy: dict[str, Any], t_s: int, shop_by_id: dict[int, ShopItem]) -> list[ShopItem]:
    iids = billy.get("items_item_id") or []
    btimes = billy.get("items_game_time_s") or []
    stimes = billy.get("items_sold_time_s") or []
    owned_ids: set[int] = set()
    owned_items: list[ShopItem] = []
    for idx, iid in enumerate(iids):
        iid_int = int(iid)
        bt = int(btimes[idx]) if idx < len(btimes) and btimes[idx] is not None else 0
        st = int(stimes[idx]) if idx < len(stimes) and stimes[idx] is not None else 0
        if bt <= t_s and (st == 0 or st > t_s) and iid_int in shop_by_id and iid_int not in owned_ids:
            owned_ids.add(iid_int)
            owned_items.append(shop_by_id[iid_int])
    return owned_items


def oof_logistic_and_ols_residuals(
    X: np.ndarray,
    y: np.ndarray,
    s: np.ndarray,
    accts: np.ndarray,
    k_folds: int = 5,
    l2_log: float = 15.0,
    l2_ols: float = 5.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Account-grouped K-fold out-of-fold cross-fitting strictly on Train."""
    folds = accts % k_folds
    win_res = np.zeros_like(y, dtype=np.float64)
    sc_res = np.zeros_like(s, dtype=np.float64)

    for f in range(k_folds):
        va = folds == f
        tr = ~va
        X_tr, X_va = X[tr], X[va]
        y_tr, s_tr = y[tr], s[tr]

        mu = X_tr.mean(axis=0)
        sd = np.where(X_tr.std(axis=0) > 1e-8, X_tr.std(axis=0), 1.0)
        Xs_tr = np.column_stack([np.ones(len(X_tr)), (X_tr - mu) / sd])
        Xs_va = np.column_stack([np.ones(len(X_va)), (X_va - mu) / sd])

        eye = np.eye(Xs_tr.shape[1])
        eye[0, 0] = 0.0

        # Logistic nuisance model
        w = np.zeros(Xs_tr.shape[1])
        for _ in range(20):
            z = np.clip(Xs_tr @ w, -20.0, 20.0)
            p = 1.0 / (1.0 + np.exp(-z))
            W = np.clip(p * (1.0 - p), 1e-6, 0.25)
            step = np.linalg.solve((Xs_tr.T * W) @ Xs_tr + l2_log * eye, Xs_tr.T @ (p - y_tr) + l2_log * (eye @ w))
            w -= step
            if np.max(np.abs(step)) < 1e-6:
                break
        p_va = 1.0 / (1.0 + np.exp(-np.clip(Xs_va @ w, -20.0, 20.0)))
        win_res[va] = y[va] - p_va

        # Ridge OLS nuisance model for build score
        beta = np.linalg.solve(Xs_tr.T @ Xs_tr + l2_ols * eye, Xs_tr.T @ s_tr)
        sc_res[va] = s[va] - (Xs_va @ beta)

    return sc_res, win_res


def cluster_q4_q1(sc_res: np.ndarray, win_res: np.ndarray, accts: np.ndarray) -> tuple[float, float, float, float]:
    qs = np.percentile(sc_res, [25, 50, 75])
    m1 = sc_res <= qs[0]
    m4 = sc_res > qs[2]

    def gvar(v: np.ndarray, c: np.ndarray) -> tuple[float, float]:
        n = len(v)
        mu = float(v.mean())
        sums: dict[int, float] = defaultdict(float)
        for val, cl in zip(v - mu, c):
            sums[int(cl)] += float(val)
        return mu, float(sum(sv * sv for sv in sums.values())) / max(n * n, 1)

    mu4, v4 = gvar(win_res[m4], accts[m4])
    mu1, v1 = gvar(win_res[m1], accts[m1])
    lift = mu4 - mu1
    se = float(np.sqrt(v4 + v1))
    corr = float(np.corrcoef(sc_res, win_res)[0, 1])
    return lift, se, lift / max(se, 1e-6), corr


def run_parity_and_sanity(shop_by_id: dict[int, ShopItem], shop_by_name: dict[str, ShopItem], model: BillyCombatModel) -> tuple[bool, str]:
    all_items = list(shop_by_id.values())
    rng = random.Random(7373)
    for _ in range(100):
        b = rng.sample(all_items, rng.randint(1, 12))
        sf, cf, af = aggregate_build_stats(b)
        sr, cr, ar = _aggregate_build_stats_raw(b)
        if cf != cr or af != ar:
            return False, f"Aggregator cost/active mismatch: {cf}!={cr} or {af}!={ar}"
        for k in sr:
            if isinstance(sr[k], list):
                if len(sf[k]) != len(sr[k]) or any(abs(x - y) > 1e-12 for x, y in zip(sf[k], sr[k])):
                    return False, f"Aggregator list mismatch on key '{k}'"
            elif abs(float(sf[k]) - float(sr[k])) > 1e-12:
                return False, f"Aggregator scalar mismatch on key '{k}': {sf[k]} vs {sr[k]}"

    for cp in PHANTOM_CHECKPOINTS:
        for bname, cp_map in META_BENCHMARKS.items():
            items = [shop_by_name[n] for n in cp_map[cp.name] if n in shop_by_name]
            st, _, _ = aggregate_build_stats(items)
            for arch in model.archetypes:
                m = model.evaluate_build(st, {x.name for x in items}, cp, arch)
                vals = (m.objective_score, m.skirmish_dps, m.burst_5s_dmg, m.effective_hp_focus, m.effective_hp_sustained)
                if any((not math.isfinite(v)) or v <= 0.0 for v in vals):
                    return False, f"Invalid non-finite/non-positive metric on {bname}/{arch}/{cp.name}: {vals}"

    return True, "Parity (100 builds <1e-12) & physics sanity OK"


def main() -> None:
    t0 = time.perf_counter()
    shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(BILLY_HERO_ID)
    model = BillyCombatModel(hero_json, kit_items)

    ok_ps, ps_msg = run_parity_and_sanity(shop_by_id, shop_by_name, model)
    if not ok_ps:
        payload = {"passed": False, "mean_cv_pcorr": -1.0, "metrics": {}, "summary": ps_msg}
        print(ps_msg, file=sys.stderr)
        print(json.dumps(payload))
        sys.exit(1)

    df = pl.read_parquet(CACHE_PATH)
    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    match_times: dict[int, int] = {}
    all_heroes: set[int] = set()
    for row in df.iter_rows(named=True):
        mid = int(row["match_id"])
        match_groups[mid].append(row)
        all_heroes.add(int(row["hero_id"]))
        if mid not in match_times:
            st_val = row["start_time"]
            match_times[mid] = int(st_val.timestamp()) if hasattr(st_val, "timestamp") else int(st_val)

    # STRICTLY TRAIN-ONLY (first 60% chronologically; Vault is NEVER touched here)
    sorted_mids = sorted(match_times.keys(), key=lambda m: match_times[m])
    train_mids = sorted_mids[: int(len(sorted_mids) * 0.60)]
    hero_list = sorted(h for h in all_heroes if h != BILLY_HERO_ID)
    hero_idx = {h: i for i, h in enumerate(hero_list)}
    n_h = len(hero_list)

    metrics: dict[str, dict[str, float]] = {}

    print("=" * 94)
    print(f"TRAIN-ONLY 5-FOLD OOF GATE (n_train_matches={len(train_mids):,} | VAULT STRICTLY EXCLUDED)")
    print("=" * 94)

    # 1. Fixed-time windows
    for key, t_s, cp in [
        ("15m", 900, PHANTOM_CHECKPOINTS[1]),
        ("22m", 1320, PHANTOM_CHECKPOINTS[2]),
        ("30m", 1800, PHANTOM_CHECKPOINTS[3]),
    ]:
        scores, wins, accts, X_rows = [], [], [], []
        for mid in train_mids:
            players = match_groups[mid]
            billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
            if not billy or int(billy["duration_s"]) < t_s + 120:
                continue
            b_nw = val_at_time(billy.get("stats_time_stamp_s"), billy.get("stats_net_worth"), t_s)
            if b_nw is None or b_nw < cp.budget * 0.50:
                continue
            b_team = billy["team"]
            ally_nw, enemy_nws = 0.0, []
            draft = np.zeros(2 * n_h, dtype=np.float64)
            valid = True
            for p in players:
                nw = val_at_time(p.get("stats_time_stamp_s"), p.get("stats_net_worth"), t_s)
                if nw is None:
                    valid = False
                    break
                hid = int(p["hero_id"])
                if p["team"] == b_team:
                    ally_nw += nw
                    if hid in hero_idx:
                        draft[hero_idx[hid]] = 1.0
                else:
                    enemy_nws.append(nw)
                    if hid in hero_idx:
                        draft[n_h + hero_idx[hid]] = 1.0
            if not valid or not enemy_nws:
                continue
            owned = owned_at_time(billy, t_s, shop_by_id)
            if len(owned) < 4:
                continue
            st_vec, total_cost, _ = aggregate_build_stats(owned)
            if total_cost < cp.budget * 0.45:
                continue
            m = model.evaluate_build(st_vec, {x.name for x in owned}, cp, "bashdown_tempo", total_souls=b_nw)
            enemy_nw = sum(enemy_nws)
            base_c = np.array([
                b_nw / 1000.0, (b_nw / 1000.0) ** 2,
                total_cost / 1000.0, (total_cost / 1000.0) ** 2,
                (ally_nw - enemy_nw) / 1000.0, (ally_nw - enemy_nw) / max(1.0, ally_nw + enemy_nw),
                float(billy.get("avg_badge") or 100.0), max(enemy_nws) / max(1.0, enemy_nw),
            ])
            scores.append(m.objective_score)
            wins.append(1.0 if billy["won"] else 0.0)
            accts.append(int(billy["account_id"]))
            X_rows.append(np.concatenate([base_c, draft]))

        sc_res, win_res = oof_logistic_and_ols_residuals(np.array(X_rows), np.array(wins), np.array(scores), np.array(accts))
        lift, se, z, corr = cluster_q4_q1(sc_res, win_res, np.array(accts))
        metrics[key] = {"pcorr": round(corr, 5), "q4_q1": round(lift, 5), "z": round(z, 2), "n": len(wins)}
        print(f"  {key:<12} [TRAIN OOF | n={len(wins):>4}] Q4-Q1={lift:+.2%} ± {se:.2%} (z={z:+.2f}) | pcorr={corr:+.4f}")

    # 2. Survivorship-free matched-NW crossing windows
    for key, target_nw, cp in [
        ("cross_14.4k", 14400.0, PHANTOM_CHECKPOINTS[1]),
        ("cross_25.6k", 25600.0, PHANTOM_CHECKPOINTS[2]),
    ]:
        scores, wins, accts, X_rows = [], [], [], []
        for mid in train_mids:
            players = match_groups[mid]
            billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
            if not billy:
                continue
            t_c = first_nw_cross_time(billy.get("stats_time_stamp_s"), billy.get("stats_net_worth"), target_nw)
            if t_c is None or int(billy["duration_s"]) < t_c + 90:
                continue
            b_team = billy["team"]
            ally_nw, enemy_nws = 0.0, []
            draft = np.zeros(2 * n_h, dtype=np.float64)
            valid = True
            for p in players:
                nw = val_at_time(p.get("stats_time_stamp_s"), p.get("stats_net_worth"), t_c)
                if nw is None:
                    valid = False
                    break
                hid = int(p["hero_id"])
                if p["team"] == b_team:
                    ally_nw += nw
                    if hid in hero_idx:
                        draft[hero_idx[hid]] = 1.0
                else:
                    enemy_nws.append(nw)
                    if hid in hero_idx:
                        draft[n_h + hero_idx[hid]] = 1.0
            if not valid or not enemy_nws:
                continue
            owned = owned_at_time(billy, t_c, shop_by_id)
            if len(owned) < 4:
                continue
            st_vec, total_cost, _ = aggregate_build_stats(owned)
            if total_cost < target_nw * 0.55:
                continue
            m = model.evaluate_build(st_vec, {x.name for x in owned}, cp, "bashdown_tempo", total_souls=target_nw)
            enemy_nw = sum(enemy_nws)
            base_c = np.array([
                t_c / 60.0, (t_c / 60.0) ** 2,
                total_cost / 1000.0, (total_cost / 1000.0) ** 2,
                (ally_nw - enemy_nw) / 1000.0, (ally_nw - enemy_nw) / max(1.0, ally_nw + enemy_nw),
                float(billy.get("avg_badge") or 100.0), max(enemy_nws) / max(1.0, enemy_nw),
            ])
            scores.append(m.objective_score)
            wins.append(1.0 if billy["won"] else 0.0)
            accts.append(int(billy["account_id"]))
            X_rows.append(np.concatenate([base_c, draft]))

        sc_res, win_res = oof_logistic_and_ols_residuals(np.array(X_rows), np.array(wins), np.array(scores), np.array(accts))
        lift, se, z, corr = cluster_q4_q1(sc_res, win_res, np.array(accts))
        metrics[key] = {"pcorr": round(corr, 5), "q4_q1": round(lift, 5), "z": round(z, 2), "n": len(wins)}
        print(f"  {key:<12} [TRAIN OOF | n={len(wins):>4}] Q4-Q1={lift:+.2%} ± {se:.2%} (z={z:+.2f}) | pcorr={corr:+.4f}")

    mean_pcorr = float(np.mean([v["pcorr"] for v in metrics.values()]))
    elapsed = time.perf_counter() - t0
    summary = (
        f"mean_pcorr={mean_pcorr:+.4f} | "
        + " ".join(f"{k}={v['pcorr']:+.4f}" for k, v in metrics.items())
        + f" | {elapsed:.1f}s"
    )
    print("-" * 94)
    print(f"GATE SUMMARY: {summary}")
    print(json.dumps({
        "passed": True,
        "mean_cv_pcorr": round(mean_pcorr, 6),
        "metrics": metrics,
        "summary": summary,
    }))


if __name__ == "__main__":
    main()