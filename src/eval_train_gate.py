from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

from heroes.billy import BillyCombatModel
from items_v4 import _aggregate_build_stats_raw, aggregate_build_stats
from solver import META_BENCHMARKS, PHANTOM_CHECKPOINTS, ShopItem, load_calibrated_checkpoints, load_shop_and_hero

CACHE_PATH = Path("data/phantom_billy_matches.parquet")
BILLY_HERO_ID = 72
SPLIT_KEYS = ("15m", "22m", "30m", "cross_14.4k", "cross_25.6k")
DEFAULT_TRAIN_CUTOFF_UTC = "2026-12-10T00:00:00Z"


def utc_timestamp_expr(df: pl.DataFrame, col: str = "start_time") -> pl.Expr:
    dtype = df.schema[col]
    if isinstance(dtype, pl.Datetime):
        if dtype.time_zone is None:
            return pl.col(col).dt.replace_time_zone("UTC")
        return pl.col(col).dt.convert_time_zone("UTC")
    return pl.from_epoch(pl.col(col), time_unit="s").dt.replace_time_zone("UTC")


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


def weighted_corr(x: np.ndarray, y: np.ndarray, w: np.ndarray) -> float:
    sw = float(w.sum())
    if sw <= 0.0:
        return 0.0
    mx = float(np.dot(w, x)) / sw
    my = float(np.dot(w, y)) / sw
    dx = x - mx
    dy = y - my
    vx = float(np.dot(w, dx * dx))
    vy = float(np.dot(w, dy * dy))
    if vx <= 1e-18 or vy <= 1e-18:
        return 0.0
    return float(np.dot(w, dx * dy)) / math.sqrt(vx * vy)


def compute_paired_bootstrap(
    cand_arrays: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    base_npz_path: Path,
    n_boot: int = 400,
    k_folds: int = 5,
) -> dict[str, Any]:
    if not base_npz_path.exists():
        return {"aligned": False, "reason": f"missing baseline file {base_npz_path}"}
    base = np.load(base_npz_path)

    base_sc: dict[str, np.ndarray] = {}
    base_win: dict[str, np.ndarray] = {}
    for k in SPLIT_KEYS:
        if f"{k}_accts" not in base:
            return {"aligned": False, "reason": f"missing key {k} in baseline"}
        accts_c, _, _ = cand_arrays[k]
        accts_b = base[f"{k}_accts"]
        if len(accts_c) != len(accts_b) or not np.array_equal(accts_c, accts_b):
            return {"aligned": False, "reason": f"sample misalignment on split {k}"}
        base_sc[k] = base[f"{k}_sc"].astype(np.float64)
        base_win[k] = base[f"{k}_win"].astype(np.float64)

    split_deltas: dict[str, float] = {}
    for k in SPLIT_KEYS:
        _, sc_c, win_c = cand_arrays[k]
        c_r = float(np.corrcoef(sc_c, win_c)[0, 1])
        b_r = float(np.corrcoef(base_sc[k], base_win[k])[0, 1])
        split_deltas[k] = c_r - b_r
    mean_delta = float(np.mean(list(split_deltas.values())))
    splits_improved = sum(1 for d in split_deltas.values() if d > 0.0)

    folds_improved = 0
    fold_deltas: list[float] = []
    for f in range(k_folds):
        f_ds: list[float] = []
        for k in SPLIT_KEYS:
            accts_c, sc_c, win_c = cand_arrays[k]
            m = (accts_c % k_folds) == f
            if int(m.sum()) < 20:
                continue
            c_r = float(np.corrcoef(sc_c[m], win_c[m])[0, 1])
            b_r = float(np.corrcoef(base_sc[k][m], base_win[k][m])[0, 1])
            f_ds.append(c_r - b_r)
        fd = float(np.mean(f_ds)) if f_ds else 0.0
        fold_deltas.append(round(fd, 6))
        if fd > 0.0:
            folds_improved += 1

    all_accts = np.unique(np.concatenate([cand_arrays[k][0] for k in SPLIT_KEYS]))
    n_accts = len(all_accts)
    idx_map = {k: np.searchsorted(all_accts, cand_arrays[k][0]) for k in SPLIT_KEYS}

    rng = np.random.default_rng(7777)
    boot_deltas = np.empty(n_boot, dtype=np.float64)
    for b in range(n_boot):
        draw = rng.integers(0, n_accts, size=n_accts)
        counts = np.bincount(draw, minlength=n_accts).astype(np.float64)
        tot_d = 0.0
        for k in SPLIT_KEYS:
            w = counts[idx_map[k]]
            _, sc_c, win_c = cand_arrays[k]
            tot_d += weighted_corr(sc_c, win_c, w) - weighted_corr(base_sc[k], base_win[k], w)
        boot_deltas[b] = tot_d / len(SPLIT_KEYS)

    paired_se = float(np.std(boot_deltas, ddof=1))
    paired_z = mean_delta / max(paired_se, 1e-9)

    return {
        "aligned": True,
        "mean_delta": round(mean_delta, 6),
        "paired_se": round(paired_se, 6),
        "paired_z": round(paired_z, 3),
        "splits_improved": int(splits_improved),
        "folds_improved": int(folds_improved),
        "fold_deltas": fold_deltas,
        "split_deltas": {k: round(v, 6) for k, v in split_deltas.items()},
    }


def run_parity_and_sanity(
    shop_by_id: dict[int, ShopItem],
    shop_by_name: dict[str, ShopItem],
    model: BillyCombatModel,
) -> tuple[bool, str]:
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
    ap = argparse.ArgumentParser(description="Train-only 5-fold OOF gate with optional paired bootstrap")
    ap.add_argument("--train-cutoff-utc", type=str, default=DEFAULT_TRAIN_CUTOFF_UTC, help="Strict UTC Train upper bound (Train < cutoff; Vault strictly excluded)")
    ap.add_argument("--parquet", type=str, default=None, help="Override Train parquet path (Vault files forbidden)")
    ap.add_argument("--cal-path", type=str, default=None, help="Override calibration JSON path (defaults to frozen v7_train_calibration.json)")
    ap.add_argument("--save-baseline", type=str, default=None, help="Save per-match OOF arrays (.npz) for paired tests")
    ap.add_argument("--compare-baseline", type=str, default=None, help="Compare against saved baseline (.npz)")
    args = ap.parse_args()

    parquet_path = Path(args.parquet) if args.parquet else CACHE_PATH
    if "vault" in str(parquet_path).lower():
        raise RuntimeError(f"Vault isolation guard: refusing to read {parquet_path}")

    checkpoints = (
        load_calibrated_checkpoints(use_empirical_cal=True, include_ultra=False, cal_path=args.cal_path)
        if args.cal_path
        else PHANTOM_CHECKPOINTS
    )

    t0 = time.perf_counter()
    shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(BILLY_HERO_ID)
    model = BillyCombatModel(hero_json, kit_items)

    ok_ps, ps_msg = run_parity_and_sanity(shop_by_id, shop_by_name, model)
    if not ok_ps:
        payload = {"passed": False, "mean_cv_pcorr": -1.0, "metrics": {}, "paired": None, "summary": ps_msg}
        print(ps_msg, file=sys.stderr)
        print(json.dumps(payload))
        sys.exit(1)

    cutoff_dt = datetime.fromisoformat(args.train_cutoff_utc.replace("Z", "+00:00")).astimezone(timezone.utc)
    raw_df = pl.read_parquet(parquet_path)
    # STRICTLY FILTER TRAIN BEFORE TOUCHING ANY ROWS OR BUILDING all_heroes (ZERO VAULT LEAKAGE)
    train_df = raw_df.with_columns(utc_timestamp_expr(raw_df, "start_time").alias("_start_utc")).filter(
        pl.col("_start_utc") < pl.lit(cutoff_dt)
    )
    if train_df.height == 0:
        raise RuntimeError(f"No Train rows found strictly before {args.train_cutoff_utc}")
    max_train_ts = train_df["_start_utc"].max()
    assert max_train_ts is not None and max_train_ts < cutoff_dt, "Vault leakage guard violated!"

    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    match_times: dict[int, int] = {}
    all_heroes: set[int] = set()
    for row in train_df.iter_rows(named=True):
        mid = int(row["match_id"])
        match_groups[mid].append(row)
        all_heroes.add(int(row["hero_id"]))
        if mid not in match_times:
            match_times[mid] = int(row["_start_utc"].timestamp())

    train_mids = sorted(match_times.keys(), key=lambda m: (match_times[m], m))
    hero_list = sorted(h for h in all_heroes if h != BILLY_HERO_ID)
    hero_idx = {h: i for i, h in enumerate(hero_list)}
    n_h = len(hero_list)

    metrics: dict[str, dict[str, float]] = {}
    oof_arrays: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}

    print("=" * 94)
    print(f"TRAIN-ONLY 5-FOLD OOF GATE (n_train={len(train_mids):,} | cutoff < {args.train_cutoff_utc} | VAULT EXCLUDED)")
    print("=" * 94)

    for key, t_s, cp in [
        ("15m", 900, checkpoints[1]),
        ("22m", 1320, checkpoints[2]),
        ("30m", 1800, checkpoints[3]),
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

        accts_arr = np.array(accts, dtype=np.int64)
        sc_res, win_res = oof_logistic_and_ols_residuals(np.array(X_rows), np.array(wins), np.array(scores), accts_arr)
        oof_arrays[key] = (accts_arr, sc_res, win_res)
        lift, se, z, corr = cluster_q4_q1(sc_res, win_res, accts_arr)
        metrics[key] = {"pcorr": round(corr, 5), "q4_q1": round(lift, 5), "z": round(z, 2), "n": len(wins)}
        print(f"  {key:<12} [TRAIN OOF | n={len(wins):>5}] Q4-Q1={lift:+.2%} ± {se:.2%} (z={z:+.2f}) | pcorr={corr:+.4f}")

    for key, target_nw, cp in [
        ("cross_14.4k", 14400.0, checkpoints[1]),
        ("cross_25.6k", 25600.0, checkpoints[2]),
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

        accts_arr = np.array(accts, dtype=np.int64)
        sc_res, win_res = oof_logistic_and_ols_residuals(np.array(X_rows), np.array(wins), np.array(scores), accts_arr)
        oof_arrays[key] = (accts_arr, sc_res, win_res)
        lift, se, z, corr = cluster_q4_q1(sc_res, win_res, accts_arr)
        metrics[key] = {"pcorr": round(corr, 5), "q4_q1": round(lift, 5), "z": round(z, 2), "n": len(wins)}
        print(f"  {key:<12} [TRAIN OOF | n={len(wins):>5}] Q4-Q1={lift:+.2%} ± {se:.2%} (z={z:+.2f}) | pcorr={corr:+.4f}")

    if args.save_baseline:
        out_p = Path(args.save_baseline)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        save_dict: dict[str, np.ndarray] = {}
        for k, (accts_arr, sc_res, win_res) in oof_arrays.items():
            save_dict[f"{k}_accts"] = accts_arr
            save_dict[f"{k}_sc"] = sc_res
            save_dict[f"{k}_win"] = win_res
        np.savez_compressed(out_p, **save_dict)

    paired: dict[str, Any] | None = None
    if args.compare_baseline:
        paired = compute_paired_bootstrap(oof_arrays, Path(args.compare_baseline))
        if paired.get("aligned"):
            print(
                f"  PAIRED BOOT  [400 acct-clusters] Δmean={paired['mean_delta']:+.4f} ± {paired['paired_se']:.4f} "
                f"(z={paired['paired_z']:+.2f}) | splits={paired['splits_improved']}/5 | folds={paired['folds_improved']}/5"
            )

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
        "train_cutoff_utc": args.train_cutoff_utc,
        "n_train": len(train_mids),
        "mean_cv_pcorr": round(mean_pcorr, 6),
        "metrics": metrics,
        "paired": paired,
        "summary": summary,
    }))


if __name__ == "__main__":
    main()
