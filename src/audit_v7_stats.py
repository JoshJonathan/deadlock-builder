from __future__ import annotations

import argparse
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

from heroes.billy import dim_stack
from items_v4 import aggregate_build_stats
from solver import ShopItem, load_shop_and_hero

CACHE_PATH = Path("data/phantom_billy_matches.parquet")
V11_TRAIN_PATH = Path("data/v11_prebroker_train.parquet")
OUT_CAL_V7 = Path("data/v7_train_calibration.json")
OUT_CAL_V11 = Path("data/v11_train_calibration.json")
BILLY_HERO_ID = 72
DEFAULT_TRAIN_CUTOFF_UTC = "2026-12-10T00:00:00Z"
V11_K_NONLETHAL = 1.5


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


def idx_at_time(times: list[int] | None, target_s: int) -> int:
    if not times:
        return -1
    best_i = -1
    for i, t in enumerate(times):
        if t is not None and t <= target_s:
            best_i = i
        elif t is not None and t > target_s:
            break
    return best_i


def item_overlap_frac(
    btimes: list[int] | None,
    iids: list[int] | None,
    stimes: list[int] | None,
    target_id: int,
    t0_s: int,
    t1_s: int,
) -> float:
    if not btimes or not iids or t1_s <= t0_s or target_id < 0:
        return 0.0
    n_it = min(len(btimes), len(iids), len(stimes) if stimes else len(iids))
    tot = 0.0
    for k in range(n_it):
        if int(iids[k]) != target_id:
            continue
        bt = float(btimes[k]) if btimes[k] is not None else 0.0
        st_raw = stimes[k] if (stimes and k < len(stimes)) else 0
        st = float(st_raw) if (st_raw is not None and st_raw > 0) else 1e9
        lo = max(float(t0_s), bt)
        hi = min(float(t1_s), st)
        if hi > lo:
            tot += hi - lo
    return min(1.0, tot / float(t1_s - t0_s))


def _fit_ridge_ols(X: np.ndarray, y: np.ndarray, ridge: float = 1e-4) -> np.ndarray:
    reg = ridge * np.eye(X.shape[1], dtype=np.float64)
    reg[0, 0] = 0.0
    return np.linalg.solve(X.T @ X + reg, X.T @ y)


def fit_logistic_predict(X: np.ndarray, y: np.ndarray, l2: float = 1.0, max_iter: int = 25) -> np.ndarray:
    """Standardized L2-regularized Newton-Raphson logistic regression."""
    mu = X.mean(axis=0)
    sd = np.where(X.std(axis=0) > 1e-8, X.std(axis=0), 1.0)
    Xs = np.column_stack([np.ones(len(X)), (X - mu) / sd])
    w = np.zeros(Xs.shape[1])
    eye = np.eye(Xs.shape[1])
    eye[0, 0] = 0.0
    for _ in range(max_iter):
        z = np.clip(Xs @ w, -20.0, 20.0)
        p = 1.0 / (1.0 + np.exp(-z))
        W = np.clip(p * (1.0 - p), 1e-6, 0.25)
        grad = Xs.T @ (p - y) + l2 * (eye @ w)
        H = (Xs.T * W) @ Xs + l2 * eye
        step = np.linalg.solve(H, grad)
        w -= step
        if np.max(np.abs(step)) < 1e-6:
            break
    return 1.0 / (1.0 + np.exp(-np.clip(Xs @ w, -20.0, 20.0)))


def cluster_robust_diff_se(vals: np.ndarray, mask: np.ndarray, clusters: np.ndarray) -> tuple[float, float]:
    """Difference in means (mask=True minus mask=False) with account_id cluster-robust SE."""
    def group_var(v: np.ndarray, c: np.ndarray) -> tuple[float, float]:
        n = len(v)
        mu = float(v.mean())
        sums: dict[Any, float] = defaultdict(float)
        for val, cl in zip(v - mu, c):
            sums[cl] += float(val)
        return mu, float(sum(s * s for s in sums.values())) / max(n * n, 1)

    m1, v1 = group_var(vals[mask], clusters[mask])
    m0, v0 = group_var(vals[~mask], clusters[~mask])
    return m1 - m0, float(np.sqrt(v1 + v0))


def _compute_v11_combat_hps(
    records: list[dict[str, Any]],
    ttks: list[float],
    hero_idx: dict[int, int],
    n_heroes: int,
    k_nonlethal: float = V11_K_NONLETHAL,
) -> dict[str, Any]:
    """
    Phase 1B Option 2-v2 active-fight combat-only enemy HPS estimator:
      1. Clean attempted healing per actual window dt: (d_player_healing + d_heal_lost) / dt_actual
         (eliminates self_healing double-count, wrong heal_prevented column, and hardcoded /300s bug).
      2. Per-player hero-FE OLS stripping of out-of-combat Fortitude & Healing Rite healing.
      3. Residual in-combat share f_comb_post via sub-step (dtaken==0) vs (dtaken>=0.25*HP) contrast.
      4. Active combat duty cycle D_c = (n_deaths * mean_TTK + max(0, HP_pools - n_deaths) * mean_TTK * k_nl) / dt_mean.
      5. Active-fight enemy HPS = adj_hps * (f_comb_post / D_c), with per-checkpoint Top-2 p90 / p75 tail multiplier.
    """
    n = len(records)
    dt_a = np.array([r["dt_act"] for r in records], dtype=np.float64)
    hp_a = np.array([r["max_hp"] for r in records], dtype=np.float64)
    ph_a = np.array([r["d_ph"] for r in records], dtype=np.float64)
    hl_a = np.array([r["d_hl"] for r in records], dtype=np.float64)
    dtk_a = np.array([r["d_dtk"] for r in records], dtype=np.float64)
    pd_a = np.array([r["d_pd"] for r in records], dtype=np.float64)
    cd_a = np.array([r["d_cd"] for r in records], dtype=np.float64)
    nd_a = np.array([r["d_nd"] for r in records], dtype=np.float64)
    n_deaths_a = np.array([r["n_deaths"] for r in records], dtype=np.float64)
    f_fort = np.array([r["f_fort"] for r in records], dtype=np.float64)
    f_hrite = np.array([r["f_hrite"] for r in records], dtype=np.float64)
    has_ch = np.array([r["has_ch"] for r in records], dtype=np.float64)

    preah_hps = (ph_a + hl_a) / dt_a
    clean_cal_hps = ph_a / dt_a
    clean_div300_hps = ph_a / 300.0

    # Hero-FE OLS for causal Fortitude & Healing Rite OOC rates
    X_base = np.column_stack([
        np.ones(n, dtype=np.float64),
        dtk_a / dt_a,
        pd_a / dt_a,
        cd_a / dt_a,
        nd_a / dt_a,
        f_fort,
        f_hrite,
        has_ch,
    ])
    H_fe = np.zeros((n, n_heroes), dtype=np.float64)
    for idx_r, r in enumerate(records):
        hi = hero_idx.get(r["hero_id"])
        if hi is not None:
            H_fe[idx_r, hi] = 1.0
    X_ols = np.hstack([X_base, H_fe])
    beta = _fit_ridge_ols(X_ols, preah_hps, ridge=1e-3)
    fort_rate = max(0.0, float(beta[5])) if np.sum(f_fort > 0.0) >= 20 else 0.0
    hrite_rate = max(0.0, float(beta[6])) if np.sum(f_hrite > 0.0) >= 20 else 0.0

    adj_hps = np.maximum(0.0, preah_hps - fort_rate * f_fort - hrite_rate * f_hrite)

    # Residual in-combat share f_comb_post via sub-step dtaken==0 vs dtaken>=0.25*HP
    sub_zero: list[float] = []
    sub_combat: list[float] = []
    for r in records:
        for s_dt, s_dtk, s_preah, s_ff, s_fh in r["substeps"]:
            s_adj = max(0.0, (s_preah / s_dt) - fort_rate * s_ff - hrite_rate * s_fh)
            if s_dtk == 0.0:
                sub_zero.append(s_adj)
            elif s_dtk >= 0.25 * r["max_hp"]:
                sub_combat.append(s_adj)

    mu_zero = float(np.mean(sub_zero)) if sub_zero else 0.0
    mu_comb = float(np.mean(sub_combat)) if sub_combat else float(np.mean(adj_hps))
    f_comb_post = float(np.clip(1.0 - (mu_zero / max(mu_comb, 1e-9)), 0.10, 0.95))

    # Active combat duty cycle D_c anchored to exact measured lethal time
    mean_pools = float(np.mean(dtk_a / np.maximum(hp_a, 1.0)))
    mean_nd = float(np.mean(n_deaths_a))
    ttk_mean = float(np.mean(ttks)) if ttks else 13.5
    ttk_p50 = float(np.median(ttks)) if ttks else 12.0
    dt_mean = float(np.mean(dt_a))
    t_lethal = mean_nd * ttk_mean
    nonleth_pools = max(0.0, mean_pools - mean_nd)
    t_active = t_lethal + nonleth_pools * ttk_mean * k_nonlethal
    duty_cycle = float(np.clip(t_active / max(dt_mean, 1.0), 0.02, 0.80))
    active_mult = f_comb_post / duty_cycle

    combat_hps = adj_hps * active_mult

    # Per-match Top-2 average combat HPS
    by_mid: dict[int, list[float]] = defaultdict(list)
    for r, val in zip(records, combat_hps):
        by_mid[r["match_id"]].append(float(val))
    top2_vals = [
        0.5 * (sv[0] + sv[1])
        for vals in by_mid.values()
        if len(vals) >= 3
        for sv in (sorted(vals, reverse=True),)
    ]

    p50_c = float(np.percentile(combat_hps, 50))
    p75_c = float(np.percentile(combat_hps, 75))
    p90_c = float(np.percentile(combat_hps, 90))
    mean_c = float(np.mean(combat_hps))
    top2_p90_c = float(np.percentile(top2_vals, 90)) if top2_vals else p90_c
    hs_mult = top2_p90_c / max(p75_c, 1e-6)

    return {
        "enemy_combat_hps_mean": round(mean_c, 2),
        "enemy_combat_hps_p50": round(p50_c, 2),
        "enemy_combat_hps_p75": round(p75_c, 2),
        "enemy_combat_hps_p90": round(p90_c, 2),
        "enemy_combat_hps_top2_p90": round(top2_p90_c, 2),
        "high_sustain_p75_mult": round(hs_mult, 3),
        "enemy_clean_cal_hps_mean": round(float(np.mean(clean_cal_hps)), 2),
        "enemy_clean_cal_hps_p75": round(float(np.percentile(clean_cal_hps, 75)), 2),
        "enemy_clean_div300_hps_mean": round(float(np.mean(clean_div300_hps)), 2),
        "enemy_clean_div300_hps_p75": round(float(np.percentile(clean_div300_hps, 75)), 2),
        "combat_hps_diagnostics": {
            "n_enemy_obs": n,
            "dt_actual_mean_s": round(dt_mean, 2),
            "preah_cal_mean": round(float(np.mean(preah_hps)), 3),
            "fort_ols_hps": round(fort_rate, 3),
            "hrite_ols_hps": round(hrite_rate, 3),
            "adj_cal_mean": round(float(np.mean(adj_hps)), 3),
            "adj_cal_p75": round(float(np.percentile(adj_hps, 75)), 3),
            "substep_dtaken0_n": len(sub_zero),
            "substep_dtaken0_mean": round(mu_zero, 3),
            "substep_combat_mean": round(mu_comb, 3),
            "f_comb_post": round(f_comb_post, 4),
            "hp_pools_taken_mean": round(mean_pools, 4),
            "n_deaths_mean": round(mean_nd, 4),
            "ttk_mean_s": round(ttk_mean, 2),
            "ttk_p50_s": round(ttk_p50, 2),
            "t_lethal_s": round(t_lethal, 2),
            "t_active_s": round(t_active, 2),
            "k_nonlethal": k_nonlethal,
            "duty_cycle": round(duty_cycle, 4),
            "active_fight_mult": round(active_mult, 3),
        },
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Leak-free Train-only calibration & 22m confounder audit")
    ap.add_argument("--train-cutoff-utc", type=str, default=DEFAULT_TRAIN_CUTOFF_UTC, help="Strict UTC Train upper bound (Train < cutoff; Vault strictly excluded)")
    ap.add_argument("--legacy-60pct", action="store_true", help="Reproduce legacy chronological 60% Train split for parity verification")
    ap.add_argument("--verify-only", type=str, default=None, help="Verify generated calibration against existing JSON without writing")
    ap.add_argument("--v11", action="store_true", help="Enable v11 Pure-Patch Train mode with Option 2-v2 active-fight combat-only HPS")
    ap.add_argument("--parquet", type=str, default=None, help="Override input Train parquet path (Vault files forbidden)")
    ap.add_argument("--out", type=str, default=None, help="Override output calibration JSON path")
    ap.add_argument("--skip-confounder", action="store_true", help="Skip Section 1 22m confounder audit table")
    args = ap.parse_args()

    parquet_path = Path(args.parquet) if args.parquet else (V11_TRAIN_PATH if args.v11 else CACHE_PATH)
    out_path = Path(args.out) if args.out else (OUT_CAL_V11 if args.v11 else OUT_CAL_V7)

    if "vault" in str(parquet_path).lower():
        raise RuntimeError(f"Vault isolation guard: refusing to read {parquet_path}")
    if args.v11 and out_path.resolve() == OUT_CAL_V7.resolve():
        raise RuntimeError(f"Refusing to overwrite frozen {OUT_CAL_V7} in --v11 mode")

    shop_by_id, shop_by_name, _, _ = load_shop_and_hero(BILLY_HERO_ID)
    fort_id = shop_by_name["Fortitude"].id if "Fortitude" in shop_by_name else -1
    hrite_id = shop_by_name["Healing Rite"].id if "Healing Rite" in shop_by_name else -1

    combat_heal_ids: set[int] = set()
    for it in shop_by_id.values():
        for k, v in it.props.items():
            if v == 0:
                continue
            kl = k.lower()
            if (
                "lifesteal" in kl
                or kl in (
                    "regeneration", "totalhealthregen", "lifestrikeheal",
                    "healfromhero", "healfromnpc", "healonkill", "healperstack",
                    "healonsuccess", "healonactivate", "healpercentperheadshot",
                    "healingpercast", "healpercentamount", "healonveil",
                    "parrysuccesshealpercentage", "healthstealpcthero",
                    "healampcastpercent", "healampregenpercent",
                )
            ):
                combat_heal_ids.add(it.id)
                break

    raw_df = pl.read_parquet(parquet_path)
    df_utc = raw_df.with_columns(utc_timestamp_expr(raw_df, "start_time").alias("_start_utc"))

    if args.legacy_60pct:
        m_df = df_utc.group_by("match_id").agg(pl.col("_start_utc").min().alias("_start_utc")).sort(["_start_utc", "match_id"])
        train_id_list = m_df.head(int(m_df.height * 0.60))["match_id"].to_list()
        train_df = df_utc.filter(pl.col("match_id").is_in(train_id_list))
        split_ts = int(m_df.head(int(m_df.height * 0.60))["_start_utc"].max().timestamp())
        split_label = "legacy_60pct"
    else:
        cutoff_dt = datetime.fromisoformat(args.train_cutoff_utc.replace("Z", "+00:00")).astimezone(timezone.utc)
        # STRICTLY FILTER TRAIN BEFORE TOUCHING ANY ROWS OR BUILDING all_hero_ids (ZERO VAULT LEAKAGE)
        train_df = df_utc.filter(pl.col("_start_utc") < pl.lit(cutoff_dt))
        if train_df.height == 0:
            raise RuntimeError(f"No Train rows found strictly before {args.train_cutoff_utc}")
        max_train_ts = train_df["_start_utc"].max()
        assert max_train_ts is not None and max_train_ts < cutoff_dt, "Vault leakage guard violated!"
        split_ts = int(cutoff_dt.timestamp())
        split_label = f"< {args.train_cutoff_utc}"

    min_train_ts = train_df["_start_utc"].min()
    max_train_ts_actual = train_df["_start_utc"].max()

    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    all_hero_ids: set[int] = set()
    for row in train_df.iter_rows(named=True):
        mid = int(row["match_id"])
        match_groups[mid].append(row)
        all_hero_ids.add(int(row["hero_id"]))

    train_mids = sorted(match_groups.keys())
    hero_list = sorted(h for h in all_hero_ids if h != BILLY_HERO_ID)
    hero_idx = {h: i for i, h in enumerate(hero_list)}
    n_heroes = len(hero_list)

    if not args.verify_only and not args.skip_confounder and not args.v11:
        # =========================================================================
        # 1. 22m ITEM WPA: ITEM_SPEND vs BILLY_NW vs +12-HERO DRAFT FE (TRAIN ONLY)
        # =========================================================================
        t_s = 1320
        rec_items: list[set[str]] = []
        rec_y, rec_acct, rec_unspent = [], [], []
        X_old_rows, X_nw_rows, X_draft_rows = [], [], []

        for mid in train_mids:
            players = match_groups[mid]
            billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
            if not billy or int(billy["duration_s"]) < t_s + 120:
                continue
            b_team = billy["team"]
            b_nw = val_at_time(billy.get("stats_time_stamp_s"), billy.get("stats_net_worth"), t_s)
            if b_nw is None or b_nw < 5000:
                continue

            ally_nw, enemy_nws = 0.0, []
            draft_vec = np.zeros(2 * n_heroes, dtype=np.float64)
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
                        draft_vec[hero_idx[hid]] = 1.0
                else:
                    enemy_nws.append(nw)
                    if hid in hero_idx:
                        draft_vec[n_heroes + hero_idx[hid]] = 1.0
            if not valid or not enemy_nws:
                continue

            enemy_nw = sum(enemy_nws)
            tot_nw = max(1.0, ally_nw + enemy_nw)
            badge = float(billy.get("avg_badge") or 100.0)
            max_e_share = max(enemy_nws) / max(1.0, enemy_nw)

            iids = billy.get("items_item_id") or []
            btimes = billy.get("items_game_time_s") or []
            stimes = billy.get("items_sold_time_s") or []
            owned_names: set[str] = set()
            item_spend = 0
            for idx, iid in enumerate(iids):
                iid_int = int(iid)
                bt = int(btimes[idx]) if idx < len(btimes) and btimes[idx] is not None else 0
                st = int(stimes[idx]) if idx < len(stimes) and stimes[idx] is not None else 0
                if bt <= t_s and (st == 0 or st > t_s) and iid_int in shop_by_id:
                    nm = shop_by_id[iid_int].name
                    if nm not in owned_names:
                        owned_names.add(nm)
                        item_spend += shop_by_id[iid_int].cost

            rec_items.append(owned_names)
            rec_y.append(1.0 if billy["won"] else 0.0)
            rec_acct.append(int(billy["account_id"]))
            rec_unspent.append(b_nw - item_spend)

            base_state = [
                (ally_nw - enemy_nw) / 1000.0,
                (ally_nw - enemy_nw) / tot_nw,
                badge,
                max_e_share,
            ]
            X_old_rows.append([item_spend / 1000.0, (item_spend / 1000.0) ** 2] + base_state)
            nw_feats = [b_nw / 1000.0, (b_nw / 1000.0) ** 2] + base_state
            X_nw_rows.append(nw_feats)
            X_draft_rows.append(np.concatenate([np.array(nw_feats), draft_vec]))

        y_a = np.array(rec_y)
        acct_a = np.array(rec_acct)
        unspent_a = np.array(rec_unspent)
        res_old = y_a - fit_logistic_predict(np.array(X_old_rows), y_a, l2=1e-2)
        res_nw = y_a - fit_logistic_predict(np.array(X_nw_rows), y_a, l2=1e-2)
        res_draft = y_a - fit_logistic_predict(np.array(X_draft_rows), y_a, l2=15.0)

        print("=" * 102)
        print(f"1. 22m CONFOUNDER AUDIT (TRAIN ONLY [{split_label}], n={len(y_a):,}, unique accounts={len(set(rec_acct)):,})")
        print("   Old = ctrl item_spend | NW-Fix = ctrl billy_nw | +DraftFE = billy_nw + 12-hero draft FE (clustered SE)")
        print("=" * 102)
        check_items = [
            "Juggernaut", "Colossus", "Crushing Fists", "Plated Armor", "Scourge",
            "Bullet Resilience", "Spirit Resilience", "Escalating Resilience",
            "Hunter's Aura", "Lifestrike", "Rapid Recharge", "Greater Expansion",
            "Dispel Magic", "Healbane", "Spirit Snatch", "Battle Vest",
            "Enchanter's Emblem", "Cultist Sacrifice", "Bullet Resist Shredder",
            "Point Blank", "Berserker", "Counterspell", "Metal Skin", "Warp Stone",
        ]
        print(f"{'Item (Owned @ 22m)':<22} {'n':>4} | {'Unspent d':>9} | {'OldWPA':>8} | {'NW-Fix':>8} | {'+DraftFE':>8} | {'ClustSE':>7}")
        print("-" * 82)
        for nm in check_items:
            mask = np.array([nm in s for s in rec_items])
            n_own = int(mask.sum())
            if n_own < 25:
                continue
            u_diff = float(unspent_a[mask].mean() - unspent_a[~mask].mean())
            w_old, _ = cluster_robust_diff_se(res_old, mask, acct_a)
            w_nw, _ = cluster_robust_diff_se(res_nw, mask, acct_a)
            w_dr, se_cl = cluster_robust_diff_se(res_draft, mask, acct_a)
            print(f"{nm:<22} {n_own:>4} | {u_diff:+9.0f} | {w_old:+7.2%} | {w_nw:+7.2%} | {w_dr:+7.2%} | {se_cl:6.2%}")

    # =========================================================================
    # 2. LEAK-FREE TRAIN-ONLY CALIBRATION: ENEMY RESISTS, HP, SP, SHRED, HPS & BOONS
    # =========================================================================
    print("\n" + "=" * 102)
    mode_lbl = "v11 COMBAT-ONLY HPS" if args.v11 else "legacy v7"
    print(f"2. LEAK-FREE TRAIN-ONLY CALIBRATION ({mode_lbl} | {parquet_path} | {split_label} | n_train={len(train_mids):,})")
    print("=" * 102)
    cp_times = {"early_4.8k": 360, "mid_14.4k": 840, "late_25.6k": 1380, "end_38.4k": 1920}
    cal_out: dict[str, Any] = {
        "split_ts": split_ts,
        "train_cutoff_utc": None if args.legacy_60pct else args.train_cutoff_utc,
        "n_train": len(train_mids),
        "checkpoints": {},
    }
    if args.v11:
        cal_out["schema_version"] = "v11_combat_hps_v1"
        cal_out["source_parquet"] = str(parquet_path).replace("\\", "/")
        cal_out["train_min_utc"] = min_train_ts.isoformat().replace("+00:00", "Z") if min_train_ts else None
        cal_out["train_max_utc"] = max_train_ts_actual.isoformat().replace("+00:00", "Z") if max_train_ts_actual else None
        cal_out["hps_estimator"] = "option_2_v2_hero_fe_fort_hrite_strip_lethal_anchored_dc"
        cal_out["hps_already_active_fight"] = True

    hs_mults: list[float] = []

    for cp_name, t_s in cp_times.items():
        e_bres, e_sres, e_hp, e_sp, e_bsh, e_ssh, e_hps = [], [], [], [], [], [], []
        v11_records: list[dict[str, Any]] = []
        v11_ttks: list[float] = []
        t0_s = max(0, t_s - 300)
        for mid in train_mids:
            players = match_groups[mid]
            billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
            if not billy or int(billy["duration_s"]) < t_s:
                continue
            b_team = billy["team"]
            lobby_bsh, lobby_ssh = [], []

            for e in players:
                if e["team"] == b_team:
                    continue
                ts = e.get("stats_time_stamp_s")
                hp = val_at_time(ts, e.get("stats_max_health"), t_s)
                sp = val_at_time(ts, e.get("stats_tech_power"), t_s)
                if hp and hp > 400:
                    e_hp.append(hp)
                if sp is not None:
                    e_sp.append(sp)

                iids = e.get("items_item_id") or []
                btimes = e.get("items_game_time_s") or []
                stimes = e.get("items_sold_time_s") or []

                if not args.v11:
                    # Legacy rolling 300s step-window enemy total healing (kept intact for v7 parity)
                    h0 = (
                        (val_at_time(ts, e.get("stats_player_healing"), t0_s) or 0.0)
                        + (val_at_time(ts, e.get("stats_self_healing"), t0_s) or 0.0)
                        + (val_at_time(ts, e.get("stats_heal_prevented"), t0_s) or 0.0)
                    ) if t0_s > 0 else 0.0
                    h1 = (
                        (val_at_time(ts, e.get("stats_player_healing"), t_s) or 0.0)
                        + (val_at_time(ts, e.get("stats_self_healing"), t_s) or 0.0)
                        + (val_at_time(ts, e.get("stats_heal_prevented"), t_s) or 0.0)
                    )
                    e_hps.append(max(0.0, h1 - h0) / 300.0)
                else:
                    i1 = idx_at_time(ts, t_s)
                    if i1 >= 0:
                        t1_act = int(ts[i1])
                        i0 = idx_at_time(ts, t0_s) if t0_s > 0 else -1
                        t0_act = int(ts[i0]) if i0 >= 0 else 0
                        dt_act = float(t1_act - t0_act)
                        if dt_act > 0.0:
                            def _diff(col_name: str) -> float:
                                arr = e.get(col_name)
                                v1 = float(arr[i1]) if (arr and i1 < len(arr) and arr[i1] is not None) else 0.0
                                v0 = float(arr[i0]) if (i0 >= 0 and arr and i0 < len(arr) and arr[i0] is not None) else 0.0
                                return max(0.0, v1 - v0)

                            d_ph = _diff("stats_player_healing")
                            d_hl = _diff("stats_heal_lost")
                            d_dtk = _diff("stats_player_damage_taken")
                            d_pd = _diff("stats_player_damage")
                            d_cd = _diff("stats_creep_damage")
                            d_nd = _diff("stats_neutral_damage")
                            hp_arr = e.get("stats_max_health")
                            mhp = float(hp_arr[i1]) if (hp_arr and i1 < len(hp_arr) and hp_arr[i1]) else 1000.0

                            d_gt = e.get("death_game_time_s") or []
                            d_ttk = e.get("death_ttk_s") or []
                            n_d = 0
                            for dk in range(min(len(d_gt), len(d_ttk))):
                                gt = d_gt[dk]
                                if gt is not None and t0_act < gt <= t1_act:
                                    n_d += 1
                                    ttk_v = d_ttk[dk]
                                    if ttk_v is not None and 0.0 < float(ttk_v) <= 60.0:
                                        v11_ttks.append(float(ttk_v))

                            f_fort = item_overlap_frac(btimes, iids, stimes, fort_id, t0_act, t1_act)
                            f_hrite = item_overlap_frac(btimes, iids, stimes, hrite_id, t0_act, t1_act)
                            has_ch = 0
                            for k_it in range(min(len(iids), len(btimes))):
                                iid_k = int(iids[k_it])
                                if iid_k not in combat_heal_ids:
                                    continue
                                bt_k = int(btimes[k_it]) if btimes[k_it] is not None else 0
                                st_k = int(stimes[k_it]) if (stimes and k_it < len(stimes) and stimes[k_it] is not None) else 0
                                if bt_k <= t1_act and (st_k == 0 or st_k > t0_act):
                                    has_ch = 1
                                    break

                            # Sub-step windows for residual f_comb_post contrast
                            substeps: list[tuple[float, float, float, float, float]] = []
                            ph_arr = e.get("stats_player_healing")
                            hl_arr = e.get("stats_heal_lost")
                            dtk_arr = e.get("stats_player_damage_taken")
                            start_k = max(0, i0 + 1)
                            for sk in range(start_k, i1 + 1):
                                st1 = int(ts[sk])
                                st0 = int(ts[sk - 1]) if sk > 0 else 0
                                sdt = float(st1 - st0)
                                if sdt <= 0.0:
                                    continue
                                p1 = float(ph_arr[sk]) if (ph_arr and sk < len(ph_arr) and ph_arr[sk] is not None) else 0.0
                                p0 = float(ph_arr[sk - 1]) if (sk > 0 and ph_arr and sk - 1 < len(ph_arr) and ph_arr[sk - 1] is not None) else 0.0
                                h1_s = float(hl_arr[sk]) if (hl_arr and sk < len(hl_arr) and hl_arr[sk] is not None) else 0.0
                                h0_s = float(hl_arr[sk - 1]) if (sk > 0 and hl_arr and sk - 1 < len(hl_arr) and hl_arr[sk - 1] is not None) else 0.0
                                dt1 = float(dtk_arr[sk]) if (dtk_arr and sk < len(dtk_arr) and dtk_arr[sk] is not None) else 0.0
                                dt0 = float(dtk_arr[sk - 1]) if (sk > 0 and dtk_arr and sk - 1 < len(dtk_arr) and dtk_arr[sk - 1] is not None) else 0.0
                                s_ff = item_overlap_frac(btimes, iids, stimes, fort_id, st0, st1)
                                s_fh = item_overlap_frac(btimes, iids, stimes, hrite_id, st0, st1)
                                substeps.append((sdt, max(0.0, dt1 - dt0), max(0.0, p1 - p0) + max(0.0, h1_s - h0_s), s_ff, s_fh))

                            v11_records.append({
                                "match_id": mid,
                                "hero_id": int(e["hero_id"]),
                                "dt_act": dt_act,
                                "max_hp": mhp,
                                "d_ph": d_ph,
                                "d_hl": d_hl,
                                "d_dtk": d_dtk,
                                "d_pd": d_pd,
                                "d_cd": d_cd,
                                "d_nd": d_nd,
                                "n_deaths": n_d,
                                "f_fort": f_fort,
                                "f_hrite": f_hrite,
                                "has_ch": has_ch,
                                "substeps": substeps,
                            })

                owned: list[ShopItem] = []
                seen_ids: set[int] = set()
                for idx, iid in enumerate(iids):
                    iid_int = int(iid)
                    bt = int(btimes[idx]) if idx < len(btimes) and btimes[idx] is not None else 0
                    st = int(stimes[idx]) if idx < len(stimes) and stimes[idx] is not None else 0
                    if bt <= t_s and (st == 0 or st > t_s) and iid_int in shop_by_id and iid_int not in seen_ids:
                        seen_ids.add(iid_int)
                        owned.append(shop_by_id[iid_int])

                st_e, _, _ = aggregate_build_stats(owned)
                b_base = dim_stack(st_e["perm_b_res_sources"] + st_e["temp_b_res_sust"])
                s_base = dim_stack(st_e["perm_s_res_sources"] + st_e["temp_s_res_sust"])
                if st_e["b_res_low_bonus"] > 0:
                    b_base = 0.5 * b_base + 0.5 * dim_stack([b_base, st_e["b_res_low_bonus"]])
                if st_e["s_res_low_bonus"] > 0:
                    s_base = 0.5 * s_base + 0.5 * dim_stack([s_base, st_e["s_res_low_bonus"]])
                e_bres.append(b_base)
                e_sres.append(s_base)

                b_srcs = (
                    list(st_e["bullet_shred_sources"])
                    + list(st_e.get("common_b_shred_sources", []))
                    + ([st_e["hunter_aura_shred"]] if st_e["hunter_aura_shred"] > 0 else [])
                )
                if b_srcs:
                    lobby_bsh.append(dim_stack(b_srcs))
                s_srcs = (
                    list(st_e["spirit_shred_sources"])
                    + list(st_e.get("common_s_shred_sources", []))
                    + ([st_e["spirit_snatch_shred"]] if st_e.get("spirit_snatch_shred", 0) > 0 else [])
                )
                if s_srcs:
                    lobby_ssh.append(dim_stack(s_srcs))

            lobby_bsh.sort(reverse=True)
            lobby_ssh.sort(reverse=True)
            e_bsh.append(dim_stack([0.60 * v for v in lobby_bsh[:2]]))
            e_ssh.append(dim_stack([0.60 * v for v in lobby_ssh[:2]]))

        row_cal: dict[str, Any] = {
            "enemy_hp_p50": round(float(np.median(e_hp)), 0),
            "enemy_sp_p50": round(float(np.median(e_sp)), 1),
            "enemy_bullet_resist_mean": round(float(np.mean(e_bres)), 4),
            "enemy_spirit_resist_mean": round(float(np.mean(e_sres)), 4),
            "enemy_b_shred": round(float(np.mean(e_bsh)), 4),
            "enemy_s_shred": round(float(np.mean(e_ssh)), 4),
        }
        if not args.v11:
            row_cal["enemy_tot_hps_mean"] = round(float(np.mean(e_hps)), 2)
            row_cal["enemy_tot_hps_p75"] = round(float(np.percentile(e_hps, 75)), 2)
            hps_str = f"HPS={row_cal['enemy_tot_hps_mean']:5.2f}/{row_cal['enemy_tot_hps_p75']:5.2f}"
        else:
            hps_block = _compute_v11_combat_hps(v11_records, v11_ttks, hero_idx, n_heroes)
            row_cal.update(hps_block)
            hs_mults.append(float(hps_block["high_sustain_p75_mult"]))
            d_h = hps_block["combat_hps_diagnostics"]
            hps_str = (
                f"CombatHPS={hps_block['enemy_combat_hps_mean']:5.2f}/{hps_block['enemy_combat_hps_p75']:5.2f}/"
                f"{hps_block['enemy_combat_hps_p90']:5.2f} (Top2p90={hps_block['enemy_combat_hps_top2_p90']:5.2f}, "
                f"mult={hps_block['high_sustain_p75_mult']:.2f}x, f_c={d_h['f_comb_post']:.2f}, Dc={d_h['duty_cycle']:.3f}, M={d_h['active_fight_mult']:.2f}x)"
            )

        cal_out["checkpoints"][cp_name] = row_cal
        print(
            f"  {cp_name:<10} | EnemyBRes={row_cal['enemy_bullet_resist_mean']:5.1%} | "
            f"EnemySRes={row_cal['enemy_spirit_resist_mean']:5.1%} | "
            f"HP={row_cal['enemy_hp_p50']:4.0f} | SP={row_cal['enemy_sp_p50']:5.1f} | "
            f"InShred B/S={row_cal['enemy_b_shred']:4.1%}/{row_cal['enemy_s_shred']:4.1%} | "
            f"{hps_str}"
        )

    if args.v11 and hs_mults:
        cal_out["high_sustain_p75_mult_mean"] = round(float(np.mean(hs_mults)), 3)

    nws_end, lvls_end = [], []
    for mid in train_mids:
        for p in match_groups[mid]:
            if p.get("net_worth") and p.get("player_level"):
                nws_end.append(float(p["net_worth"]))
                lvls_end.append(float(p["player_level"]))
    nws_a, lvls_a = np.array(nws_end), np.array(lvls_end)
    print("\nEmpirical Soul-to-Boon (player_level) Brackets on Train:")
    boon_curve = []
    for lo, hi in [(10000, 16000), (16000, 22000), (22000, 28000), (28000, 35000), (35000, 45000)]:
        m = (nws_a >= lo) & (nws_a < hi)
        if m.sum() >= 50:
            med_nw = float(np.median(nws_a[m]))
            med_lv = float(np.median(lvls_a[m]))
            boon_curve.append({"nw": round(med_nw, 0), "boons": round(med_lv, 1)})
            print(f"  NW {lo:>6,}-{hi:<6,} (n={m.sum():>5}): median NW={med_nw:6,.0f} -> median Boons={med_lv:.1f}")
    cal_out["boon_curve"] = boon_curve

    if args.verify_only:
        ref = json.loads(Path(args.verify_only).read_text(encoding="utf-8-sig"))
        print(f"\nVERIFICATION against {args.verify_only}:")
        for cp_name, gen_cp in cal_out["checkpoints"].items():
            ref_cp = ref["checkpoints"][cp_name]
            diffs = {k: round(float(gen_cp[k]) - float(ref_cp[k]), 5) for k in ref_cp}
            print(f"  {cp_name:<10} diffs: {diffs}")
        b_diffs = [(g["nw"] - r["nw"], g["boons"] - r["boons"]) for g, r in zip(cal_out["boon_curve"], ref["boon_curve"])]
        print(f"  boon_curve diffs: {b_diffs}")
        return

    out_path.write_text(json.dumps(cal_out, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"\nSaved completely leak-free Train-only calibration ({len(train_mids):,} matches) to {out_path}")


if __name__ == "__main__":
    main()
