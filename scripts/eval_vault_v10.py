from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

REPO_ROOT = Path(__file__).resolve().parent.parent
SPLIT_KEYS = ("15m", "22m", "30m", "cross_14.4k", "cross_25.6k")
BILLY_HERO_ID = 72
DEFAULT_CUTOFF_UTC = "2026-12-10T00:00:00Z"


def _group_matches(df: pl.DataFrame) -> tuple[dict[int, list[dict[str, Any]]], list[int], set[int]]:
    groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    times: dict[int, int] = {}
    heroes: set[int] = set()
    for row in df.iter_rows(named=True):
        mid = int(row["match_id"])
        groups[mid].append(row)
        heroes.add(int(row["hero_id"]))
        if mid not in times:
            times[mid] = int(row["_start_utc"].timestamp())
    mids = sorted(times.keys(), key=lambda m: (times[m], m))
    return groups, mids, heroes


def _extract_part(
    groups: dict[int, list[dict[str, Any]]],
    mids: list[int],
    hero_idx: dict[int, int],
    n_h: int,
    shop_by_id: dict[int, Any],
    model: Any,
    etg: Any,
    agg_fn: Any,
    cps: Any,
) -> dict[str, dict[str, np.ndarray]]:
    out: dict[str, dict[str, np.ndarray]] = {}
    specs = [
        ("15m", "time", 900, cps[1]),
        ("22m", "time", 1320, cps[2]),
        ("30m", "time", 1800, cps[3]),
        ("cross_14.4k", "cross", 14400.0, cps[1]),
        ("cross_25.6k", "cross", 25600.0, cps[2]),
    ]
    for key, kind, target, cp in specs:
        m_out, accts, scores, wins, X_rows = [], [], [], [], []
        for mid in mids:
            players = groups[mid]
            billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
            if not billy:
                continue
            if kind == "time":
                t_eval = int(target)
                if int(billy["duration_s"]) < t_eval + 120:
                    continue
                b_nw = etg.val_at_time(billy.get("stats_time_stamp_s"), billy.get("stats_net_worth"), t_eval)
                if b_nw is None or b_nw < cp.budget * 0.50:
                    continue
                souls_eval = b_nw
                cost_floor = cp.budget * 0.45
                f0 = b_nw / 1000.0
            else:
                target_nw = float(target)
                t_c = etg.first_nw_cross_time(billy.get("stats_time_stamp_s"), billy.get("stats_net_worth"), target_nw)
                if t_c is None or int(billy["duration_s"]) < t_c + 90:
                    continue
                t_eval = t_c
                souls_eval = target_nw
                cost_floor = target_nw * 0.55
                f0 = t_c / 60.0
            b_team = billy["team"]
            ally_nw, enemy_nws = 0.0, []
            draft = np.zeros(2 * n_h, dtype=np.float64)
            valid = True
            for p in players:
                nw = etg.val_at_time(p.get("stats_time_stamp_s"), p.get("stats_net_worth"), t_eval)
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
            owned = etg.owned_at_time(billy, t_eval, shop_by_id)
            if len(owned) < 4:
                continue
            st_vec, total_cost, _ = agg_fn(owned)
            if total_cost < cost_floor:
                continue
            m = model.evaluate_build(st_vec, {x.name for x in owned}, cp, "bashdown_tempo", total_souls=souls_eval)
            enemy_nw = sum(enemy_nws)
            base_c = np.array([
                f0, f0 ** 2,
                total_cost / 1000.0, (total_cost / 1000.0) ** 2,
                (ally_nw - enemy_nw) / 1000.0, (ally_nw - enemy_nw) / max(1.0, ally_nw + enemy_nw),
                float(billy.get("avg_badge") or 100.0), max(enemy_nws) / max(1.0, enemy_nw),
            ], dtype=np.float64)
            m_out.append(mid)
            accts.append(int(billy["account_id"]))
            scores.append(float(m.objective_score))
            wins.append(1.0 if billy["won"] else 0.0)
            X_rows.append(np.concatenate([base_c, draft]))
        sc_arr = np.array(scores, dtype=np.float64)
        w_arr = np.array(wins, dtype=np.float64)
        X_arr = np.array(X_rows, dtype=np.float64)
        if not (np.all(np.isfinite(sc_arr)) and np.all(np.isfinite(w_arr)) and np.all(np.isfinite(X_arr))):
            raise RuntimeError(f"Non-finite values detected on split {key}")
        out[key] = {
            "mids": np.array(m_out, dtype=np.int64),
            "accts": np.array(accts, dtype=np.int64),
            "scores": sc_arr,
            "wins": w_arr,
            "X": X_arr,
        }
    return out


def _run_score_worker(src_dir: Path, mode: str, out_npz: Path, cutoff_utc: str) -> None:
    t0 = time.perf_counter()
    src_resolved = src_dir.resolve()
    repo_src = (REPO_ROOT / "src").resolve()
    sys.path = [p for p in sys.path if Path(p or ".").resolve() != repo_src]
    sys.path.insert(0, str(src_resolved))

    import eval_train_gate as etg
    import heroes.billy as billy_mod
    import items_v4 as items_mod
    import solver as solver_mod

    for mod in (etg, billy_mod, items_mod, solver_mod):
        mod_path = Path(mod.__file__).resolve()
        if not mod_path.is_relative_to(src_resolved):
            raise RuntimeError(f"Import leakage: {mod.__name__} loaded from {mod_path}, expected under {src_resolved}")

    shop_by_id, shop_by_name, hero_json, kit_items = solver_mod.load_shop_and_hero(BILLY_HERO_ID)
    model = billy_mod.BillyCombatModel(hero_json, kit_items)
    ok_ps, ps_msg = etg.run_parity_and_sanity(shop_by_id, shop_by_name, model)
    if not ok_ps:
        raise RuntimeError(f"Parity/sanity failed for {src_resolved}: {ps_msg}")

    cutoff_dt = datetime.fromisoformat(cutoff_utc.replace("Z", "+00:00")).astimezone(timezone.utc)
    raw_df = pl.read_parquet(REPO_ROOT / "data/phantom_billy_matches.parquet")
    df_utc = raw_df.with_columns(etg.utc_timestamp_expr(raw_df, "start_time").alias("_start_utc"))
    train_df = df_utc.filter(pl.col("_start_utc") < pl.lit(cutoff_dt))
    assert train_df["_start_utc"].max() < cutoff_dt, "Train cutoff guard violated"

    tr_groups, tr_mids, tr_heroes = _group_matches(train_df)
    hero_list = sorted(h for h in tr_heroes if h != BILLY_HERO_ID)
    hero_idx = {h: i for i, h in enumerate(hero_list)}
    tr_billy_accts = np.array(
        sorted({int(p["account_id"]) for mid in tr_mids for p in tr_groups[mid] if int(p["hero_id"]) == BILLY_HERO_ID}),
        dtype=np.int64,
    )

    tr_data = _extract_part(
        tr_groups, tr_mids, hero_idx, len(hero_list), shop_by_id, model, etg,
        items_mod.aggregate_build_stats, solver_mod.PHANTOM_CHECKPOINTS,
    )
    save: dict[str, np.ndarray] = {
        "hero_list": np.array(hero_list, dtype=np.int64),
        "tr_billy_accts": tr_billy_accts,
        "n_train_matches": np.array([len(tr_mids)], dtype=np.int64),
    }
    for k, d in tr_data.items():
        for fn, arr in d.items():
            save[f"tr_{k}_{fn}"] = arr

    if mode == "both":
        vault_df = df_utc.filter(pl.col("_start_utc") >= pl.lit(cutoff_dt))
        assert vault_df["_start_utc"].min() >= cutoff_dt, "Vault cutoff guard violated"
        va_groups, va_mids, va_heroes = _group_matches(vault_df)
        unseen_heroes = sorted(h for h in (va_heroes - tr_heroes) if h != BILLY_HERO_ID)
        va_data = _extract_part(
            va_groups, va_mids, hero_idx, len(hero_list), shop_by_id, model, etg,
            items_mod.aggregate_build_stats, solver_mod.PHANTOM_CHECKPOINTS,
        )
        save["n_vault_matches"] = np.array([len(va_mids)], dtype=np.int64)
        save["vault_unseen_heroes"] = np.array(unseen_heroes, dtype=np.int64)
        for k, d in va_data.items():
            for fn, arr in d.items():
                save[f"va_{k}_{fn}"] = arr

    np.savez_compressed(out_npz, **save)
    print(f"[worker] src={src_resolved} mode={mode} elapsed={time.perf_counter() - t0:.2f}s", flush=True)


def fit_train_nuisance_and_apply(
    X_tr: np.ndarray,
    y_tr: np.ndarray,
    s_tr: np.ndarray,
    X_va: np.ndarray,
    y_va: np.ndarray,
    s_va: np.ndarray,
    l2_log: float = 15.0,
    l2_ols: float = 5.0,
) -> tuple[np.ndarray, np.ndarray]:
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
    win_res = y_va - p_va

    beta = np.linalg.solve(Xs_tr.T @ Xs_tr + l2_ols * eye, Xs_tr.T @ s_tr)
    sc_res = s_va - (Xs_va @ beta)
    return sc_res, win_res


def paired_bootstrap_dicts(
    cand: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    base: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    weighted_corr_fn: Any,
    n_boot: int = 400,
    k_folds: int = 5,
    seed: int = 7777,
) -> dict[str, Any]:
    split_deltas: dict[str, float] = {}
    for k in SPLIT_KEYS:
        ac_c, sc_c, w_c = cand[k]
        ac_b, sc_b, w_b = base[k]
        if not np.array_equal(ac_c, ac_b):
            raise RuntimeError(f"Alignment mismatch on split {k}")
        split_deltas[k] = float(np.corrcoef(sc_c, w_c)[0, 1] - np.corrcoef(sc_b, w_b)[0, 1])
    mean_delta = float(np.mean(list(split_deltas.values())))
    splits_improved = sum(1 for d in split_deltas.values() if d > 0.0)

    folds_improved = 0
    fold_deltas: list[float] = []
    for f in range(k_folds):
        f_ds = []
        for k in SPLIT_KEYS:
            ac_c, sc_c, w_c = cand[k]
            _, sc_b, w_b = base[k]
            m = (ac_c % k_folds) == f
            if int(m.sum()) < 20:
                continue
            f_ds.append(float(np.corrcoef(sc_c[m], w_c[m])[0, 1] - np.corrcoef(sc_b[m], w_b[m])[0, 1]))
        fd = float(np.mean(f_ds)) if f_ds else 0.0
        fold_deltas.append(round(fd, 6))
        if fd > 0.0:
            folds_improved += 1

    all_accts = np.unique(np.concatenate([cand[k][0] for k in SPLIT_KEYS]))
    n_accts = len(all_accts)
    idx_map = {k: np.searchsorted(all_accts, cand[k][0]) for k in SPLIT_KEYS}
    rng = np.random.default_rng(seed)
    boot_deltas = np.empty(n_boot, dtype=np.float64)
    for b in range(n_boot):
        counts = np.bincount(rng.integers(0, n_accts, size=n_accts), minlength=n_accts).astype(np.float64)
        tot = 0.0
        for k in SPLIT_KEYS:
            w = counts[idx_map[k]]
            tot += weighted_corr_fn(cand[k][1], cand[k][2], w) - weighted_corr_fn(base[k][1], base[k][2], w)
        boot_deltas[b] = tot / len(SPLIT_KEYS)
    se = float(np.std(boot_deltas, ddof=1))
    return {
        "mean_delta": round(mean_delta, 6),
        "paired_se": round(se, 6),
        "paired_z": round(mean_delta / max(se, 1e-9), 3),
        "ci95": [round(float(np.percentile(boot_deltas, 2.5)), 6), round(float(np.percentile(boot_deltas, 97.5)), 6)],
        "splits_improved": int(splits_improved),
        "folds_improved": int(folds_improved),
        "fold_deltas": fold_deltas,
        "split_deltas": {k: round(v, 6) for k, v in split_deltas.items()},
        "n_acct_clusters": int(n_accts),
    }


def _summarize_model(
    arrays: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    q4_fn: Any,
    label: str,
) -> dict[str, Any]:
    metrics: dict[str, dict[str, float]] = {}
    raw_corrs: list[float] = []
    print(f"--- {label} ---")
    for k in SPLIT_KEYS:
        ac, sc, wr = arrays[k]
        lift, se, z, corr = q4_fn(sc, wr, ac)
        raw_corrs.append(corr)
        metrics[k] = {"pcorr": round(corr, 6), "q4_q1": round(lift, 6), "se": round(se, 6), "z": round(z, 2), "n": int(len(ac))}
        print(f"  {k:<12} [n={len(ac):>5}] Q4-Q1={lift:+.2%} +/- {se:.2%} (z={z:+.2f}) | pcorr={corr:+.5f}")
    mean_raw = float(np.mean(raw_corrs))
    print(f"  MEAN pcorr = {mean_raw:+.6f}")
    return {"mean_pcorr": round(mean_raw, 6), "splits": metrics}


def _verify_alignment(d9: Any, d10: Any, prefix: str) -> None:
    for k in SPLIT_KEYS:
        for fn in ("mids", "accts"):
            if not np.array_equal(d9[f"{prefix}_{k}_{fn}"], d10[f"{prefix}_{k}_{fn}"]):
                raise RuntimeError(f"v9.1 vs v10.0 mismatch on {prefix}_{k}_{fn}")
        if float(np.max(np.abs(d9[f"{prefix}_{k}_wins"] - d10[f"{prefix}_{k}_wins"]))) > 1e-12:
            raise RuntimeError(f"v9.1 vs v10.0 win mismatch on {prefix}_{k}")
        if float(np.max(np.abs(d9[f"{prefix}_{k}_X"] - d10[f"{prefix}_{k}_X"]))) > 1e-12:
            raise RuntimeError(f"v9.1 vs v10.0 confounder X mismatch on {prefix}_{k}")


def main() -> None:
    ap = argparse.ArgumentParser(description="One-shot sealed Vault evaluation (v10.0 vs frozen v9.1)")
    ap.add_argument("--dry-run-train-sanity", action="store_true", help="Verify worktree + pipeline on Train only (0 Vault rows read)")
    ap.add_argument("--confirm-one-shot-vault", action="store_true", help="REQUIRED explicit guard to open and score the one-shot sealed Vault")
    ap.add_argument("--v91-ref", type=str, default="31ae17c", help="Frozen v9.1 git ref")
    ap.add_argument("--cutoff-utc", type=str, default=DEFAULT_CUTOFF_UTC)
    ap.add_argument("--n-boot", type=int, default=400)
    ap.add_argument("--_score-worker", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--src-dir", type=str, default=None, help=argparse.SUPPRESS)
    ap.add_argument("--mode", type=str, default="train", help=argparse.SUPPRESS)
    ap.add_argument("--out-npz", type=str, default=None, help=argparse.SUPPRESS)
    args = ap.parse_args()

    if args._score_worker:
        _run_score_worker(Path(args.src_dir), args.mode, Path(args.out_npz), args.cutoff_utc)
        return

    if args.dry_run_train_sanity == args.confirm_one_shot_vault:
        ap.error("Specify exactly one of --dry-run-train-sanity or --confirm-one-shot-vault.")

    t0 = time.perf_counter()
    sys.path.insert(0, str((REPO_ROOT / "src").resolve()))
    import eval_train_gate as etg

    mode = "train" if args.dry_run_train_sanity else "both"
    wt_dir = REPO_ROOT.parent / "deadlock-builder-v91-wt"
    if wt_dir.exists():
        raise RuntimeError(f"Worktree path already exists: {wt_dir}")

    with tempfile.TemporaryDirectory(prefix="vault_eval_") as tmpd:
        tmp = Path(tmpd)
        raw_v91_p = tmp / "raw_v91.npz"
        raw_v10_p = tmp / "raw_v10.npz"
        try:
            print(f"[setup] Creating temporary read-only git worktree at {wt_dir} ({args.v91_ref})...", flush=True)
            subprocess.run(["git", "worktree", "add", "--detach", str(wt_dir), args.v91_ref], cwd=REPO_ROOT, check=True)
            print(f"[score] Scoring frozen v9.1 ({args.v91_ref}) in isolated subprocess (mode={mode})...", flush=True)
            subprocess.run([
                sys.executable, str(Path(__file__).resolve()),
                "--_score-worker", "--src-dir", str(wt_dir / "src"),
                "--mode", mode, "--out-npz", str(raw_v91_p), "--cutoff-utc", args.cutoff_utc,
            ], cwd=REPO_ROOT, check=True)
            print(f"[score] Scoring frozen v10.0 (HEAD) in isolated subprocess (mode={mode})...", flush=True)
            subprocess.run([
                sys.executable, str(Path(__file__).resolve()),
                "--_score-worker", "--src-dir", str(REPO_ROOT / "src"),
                "--mode", mode, "--out-npz", str(raw_v10_p), "--cutoff-utc", args.cutoff_utc,
            ], cwd=REPO_ROOT, check=True)
        finally:
            if wt_dir.exists():
                print(f"[cleanup] Removing temporary worktree {wt_dir}...", flush=True)
                subprocess.run(["git", "worktree", "remove", "--force", str(wt_dir)], cwd=REPO_ROOT, check=True)

        with np.load(raw_v91_p) as _z9:
            d9 = {k: _z9[k] for k in _z9.files}
        with np.load(raw_v10_p) as _z10:
            d10 = {k: _z10[k] for k in _z10.files}
        _verify_alignment(d9, d10, "tr")

        tr_oof_v91: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
        tr_oof_v10: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
        for k in SPLIT_KEYS:
            ac = d9[f"tr_{k}_accts"]
            sc9, w9 = etg.oof_logistic_and_ols_residuals(d9[f"tr_{k}_X"], d9[f"tr_{k}_wins"], d9[f"tr_{k}_scores"], ac)
            sc10, w10 = etg.oof_logistic_and_ols_residuals(d10[f"tr_{k}_X"], d10[f"tr_{k}_wins"], d10[f"tr_{k}_scores"], ac)
            tr_oof_v91[k] = (ac, sc9, w9)
            tr_oof_v10[k] = (ac, sc10, w10)

        if args.dry_run_train_sanity:
            print("=" * 90)
            print("DRY-RUN TRAIN SANITY (ZERO VAULT ROWS TOUCHED)")
            print("=" * 90)
            for tag, arrs, base_p in [
                ("v9.1", tr_oof_v91, REPO_ROOT / "data/v9_1_oof_baseline.npz"),
                ("v10.0", tr_oof_v10, REPO_ROOT / "data/v10_p3j_oof_baseline.npz"),
            ]:
                with np.load(base_p) as ref:
                    max_sc_diff, max_w_diff = 0.0, 0.0
                    for k in SPLIT_KEYS:
                        ac, sc, wr = arrs[k]
                        assert np.array_equal(ac, ref[f"{k}_accts"]), f"{tag} {k} accts mismatch vs {base_p.name}"
                        max_sc_diff = max(max_sc_diff, float(np.max(np.abs(sc - ref[f"{k}_sc"]))))
                        max_w_diff = max(max_w_diff, float(np.max(np.abs(wr - ref[f"{k}_win"]))))
                print(f"  [{tag}] Parity vs {base_p.name}: max_sc_diff={max_sc_diff:.3e} max_win_diff={max_w_diff:.3e}")
                assert max_sc_diff < 1e-12 and max_w_diff < 1e-12, f"Parity check failed for {tag}"
            s9 = _summarize_model(tr_oof_v91, etg.cluster_q4_q1, "TRAIN OOF v9.1 (31ae17c worktree)")
            s10 = _summarize_model(tr_oof_v10, etg.cluster_q4_q1, "TRAIN OOF v10.0 (HEAD)")
            p_tr = paired_bootstrap_dicts(tr_oof_v10, tr_oof_v91, etg.weighted_corr, n_boot=args.n_boot)
            print(f"  TRAIN PAIRED BOOT: dmean={p_tr['mean_delta']:+.6f} +/- {p_tr['paired_se']:.6f} (z={p_tr['paired_z']:+.3f}) | splits={p_tr['splits_improved']}/5 | folds={p_tr['folds_improved']}/5")
            for k in SPLIT_KEYS:
                sc_ok, w_ok = fit_train_nuisance_and_apply(
                    d10[f"tr_{k}_X"], d10[f"tr_{k}_wins"], d10[f"tr_{k}_scores"],
                    d10[f"tr_{k}_X"], d10[f"tr_{k}_wins"], d10[f"tr_{k}_scores"],
                )
                assert np.all(np.isfinite(sc_ok)) and np.all(np.isfinite(w_ok))
            print(f"  FROZEN NUISANCE FITTER SMOKE CHECK: PASS | elapsed={time.perf_counter() - t0:.2f}s")
            print(json.dumps({"dry_run_passed": True, "v9_1_train": s9, "v10_0_train": s10, "train_paired": p_tr}))
            return

        _verify_alignment(d9, d10, "va")
        tr_accts_set = set(d9["tr_billy_accts"].tolist())
        unseen_heroes = d9["vault_unseen_heroes"].tolist()

        va_prim_v91, va_prim_v10 = {}, {}
        va_nat_v91, va_nat_v10 = {}, {}
        va_unseen_v91, va_unseen_v10 = {}, {}
        va_seen_v91, va_seen_v10 = {}, {}
        save_v91, save_v10 = {}, {}

        for k in SPLIT_KEYS:
            ac = d9[f"va_{k}_accts"]
            mids = d9[f"va_{k}_mids"]
            X_tr, y_tr = d9[f"tr_{k}_X"], d9[f"tr_{k}_wins"]
            X_va, y_va = d9[f"va_{k}_X"], d9[f"va_{k}_wins"]

            sc9_p, w9_p = fit_train_nuisance_and_apply(X_tr, y_tr, d9[f"tr_{k}_scores"], X_va, y_va, d9[f"va_{k}_scores"])
            sc10_p, w10_p = fit_train_nuisance_and_apply(X_tr, y_tr, d10[f"tr_{k}_scores"], X_va, y_va, d10[f"va_{k}_scores"])
            assert float(np.max(np.abs(w9_p - w10_p))) < 1e-12, f"Frozen win_res mismatch on {k}"
            va_prim_v91[k] = (ac, sc9_p, w9_p)
            va_prim_v10[k] = (ac, sc10_p, w10_p)

            sc9_n, w9_n = etg.oof_logistic_and_ols_residuals(X_va, y_va, d9[f"va_{k}_scores"], ac)
            sc10_n, w10_n = etg.oof_logistic_and_ols_residuals(X_va, y_va, d10[f"va_{k}_scores"], ac)
            va_nat_v91[k] = (ac, sc9_n, w9_n)
            va_nat_v10[k] = (ac, sc10_n, w10_n)

            is_unseen = np.array([int(a) not in tr_accts_set for a in ac], dtype=bool)
            va_unseen_v91[k] = (ac[is_unseen], sc9_p[is_unseen], w9_p[is_unseen])
            va_unseen_v10[k] = (ac[is_unseen], sc10_p[is_unseen], w10_p[is_unseen])
            va_seen_v91[k] = (ac[~is_unseen], sc9_p[~is_unseen], w9_p[~is_unseen])
            va_seen_v10[k] = (ac[~is_unseen], sc10_p[~is_unseen], w10_p[~is_unseen])

            for dst, raw_sc, sc_p, w_p, sc_n, w_n in [
                (save_v91, d9[f"va_{k}_scores"], sc9_p, w9_p, sc9_n, w9_n),
                (save_v10, d10[f"va_{k}_scores"], sc10_p, w10_p, sc10_n, w10_n),
            ]:
                dst[f"{k}_mids"] = mids
                dst[f"{k}_accts"] = ac
                dst[f"{k}_sc"] = sc_p
                dst[f"{k}_win"] = w_p
                dst[f"{k}_raw_sc"] = raw_sc
                dst[f"{k}_raw_win"] = y_va
                dst[f"{k}_native_sc"] = sc_n
                dst[f"{k}_native_win"] = w_n
                dst[f"{k}_is_unseen_acct"] = is_unseen

        np.savez_compressed(REPO_ROOT / "data/v9_1_vault_eval.npz", **save_v91)
        np.savez_compressed(REPO_ROOT / "data/v10_0_vault_eval.npz", **save_v10)

        print("=" * 94)
        print(f"ONE-SHOT SEALED VAULT EVALUATION (n_train={int(d9['n_train_matches'][0]):,} | n_vault={int(d9['n_vault_matches'][0]):,} | unseen_heroes={unseen_heroes})")
        print("=" * 94)
        tr_s9 = _summarize_model(tr_oof_v91, etg.cluster_q4_q1, "TRAIN 5-FOLD OOF: v9.1 (31ae17c)")
        tr_s10 = _summarize_model(tr_oof_v10, etg.cluster_q4_q1, "TRAIN 5-FOLD OOF: v10.0 (HEAD)")
        tr_pair = paired_bootstrap_dicts(tr_oof_v10, tr_oof_v91, etg.weighted_corr, n_boot=args.n_boot)

        va_p_s9 = _summarize_model(va_prim_v91, etg.cluster_q4_q1, "PRIMARY VAULT (TRAIN-FITTED FROZEN NUISANCE): v9.1")
        va_p_s10 = _summarize_model(va_prim_v10, etg.cluster_q4_q1, "PRIMARY VAULT (TRAIN-FITTED FROZEN NUISANCE): v10.0")
        va_p_pair = paired_bootstrap_dicts(va_prim_v10, va_prim_v91, etg.weighted_corr, n_boot=args.n_boot)
        va_p_pair_2k = paired_bootstrap_dicts(va_prim_v10, va_prim_v91, etg.weighted_corr, n_boot=2000)
        print(f"  PRIMARY PAIRED BOOT (400):  dmean={va_p_pair['mean_delta']:+.6f} +/- {va_p_pair['paired_se']:.6f} (z={va_p_pair['paired_z']:+.3f}) | 95%CI={va_p_pair['ci95']} | splits={va_p_pair['splits_improved']}/5 | folds={va_p_pair['folds_improved']}/5")
        print(f"  PRIMARY PAIRED BOOT (2000): dmean={va_p_pair_2k['mean_delta']:+.6f} +/- {va_p_pair_2k['paired_se']:.6f} (z={va_p_pair_2k['paired_z']:+.3f}) | 95%CI={va_p_pair_2k['ci95']}")

        va_n_s9 = _summarize_model(va_nat_v91, etg.cluster_q4_q1, "SECONDARY DIAG 1 (VAULT-NATIVE 5-FOLD OOF): v9.1")
        va_n_s10 = _summarize_model(va_nat_v10, etg.cluster_q4_q1, "SECONDARY DIAG 1 (VAULT-NATIVE 5-FOLD OOF): v10.0")
        va_n_pair = paired_bootstrap_dicts(va_nat_v10, va_nat_v91, etg.weighted_corr, n_boot=args.n_boot)
        print(f"  NATIVE OOF PAIRED BOOT:     dmean={va_n_pair['mean_delta']:+.6f} +/- {va_n_pair['paired_se']:.6f} (z={va_n_pair['paired_z']:+.3f}) | splits={va_n_pair['splits_improved']}/5 | folds={va_n_pair['folds_improved']}/5")

        va_u_s9 = _summarize_model(va_unseen_v91, etg.cluster_q4_q1, "SECONDARY DIAG 2A (UNSEEN-ACCOUNT VAULT, FROZEN): v9.1")
        va_u_s10 = _summarize_model(va_unseen_v10, etg.cluster_q4_q1, "SECONDARY DIAG 2A (UNSEEN-ACCOUNT VAULT, FROZEN): v10.0")
        va_u_pair = paired_bootstrap_dicts(va_unseen_v10, va_unseen_v91, etg.weighted_corr, n_boot=args.n_boot)
        print(f"  UNSEEN-ACCT PAIRED BOOT:    dmean={va_u_pair['mean_delta']:+.6f} +/- {va_u_pair['paired_se']:.6f} (z={va_u_pair['paired_z']:+.3f}) | splits={va_u_pair['splits_improved']}/5")

        va_s_s9 = _summarize_model(va_seen_v91, etg.cluster_q4_q1, "SECONDARY DIAG 2B (SEEN-ACCOUNT VAULT, FROZEN): v9.1")
        va_s_s10 = _summarize_model(va_seen_v10, etg.cluster_q4_q1, "SECONDARY DIAG 2B (SEEN-ACCOUNT VAULT, FROZEN): v10.0")
        va_s_pair = paired_bootstrap_dicts(va_seen_v10, va_seen_v91, etg.weighted_corr, n_boot=args.n_boot)
        print(f"  SEEN-ACCT PAIRED BOOT:      dmean={va_s_pair['mean_delta']:+.6f} +/- {va_s_pair['paired_se']:.6f} (z={va_s_pair['paired_z']:+.3f}) | splits={va_s_pair['splits_improved']}/5")

        elapsed = time.perf_counter() - t0
        print(f"--- TOTAL ELAPSED: {elapsed:.2f}s ---")
        payload = {
            "elapsed_s": round(elapsed, 2),
            "n_train": int(d9["n_train_matches"][0]),
            "n_vault": int(d9["n_vault_matches"][0]),
            "vault_unseen_heroes": unseen_heroes,
            "train_oof": {"v9_1": tr_s9, "v10_0": tr_s10, "paired": tr_pair},
            "vault_primary_frozen": {"v9_1": va_p_s9, "v10_0": va_p_s10, "paired_400": va_p_pair, "paired_2000": va_p_pair_2k},
            "vault_secondary_native_oof": {"v9_1": va_n_s9, "v10_0": va_n_s10, "paired": va_n_pair},
            "vault_secondary_unseen_acct": {"v9_1": va_u_s9, "v10_0": va_u_s10, "paired": va_u_pair},
            "vault_secondary_seen_acct": {"v9_1": va_s_s9, "v10_0": va_s_s10, "paired": va_s_pair},
        }
        print("JSON_RESULT_BEGIN")
        print(json.dumps(payload))
        print("JSON_RESULT_END")


if __name__ == "__main__":
    main()
