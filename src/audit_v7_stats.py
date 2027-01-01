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
OUT_CAL_V7 = Path("data/v7_train_calibration.json")
BILLY_HERO_ID = 72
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


def main() -> None:
    ap = argparse.ArgumentParser(description="Leak-free Train-only v7 calibration & 22m confounder audit")
    ap.add_argument("--train-cutoff-utc", type=str, default=DEFAULT_TRAIN_CUTOFF_UTC, help="Strict UTC Train upper bound (Train < cutoff; Vault strictly excluded)")
    ap.add_argument("--legacy-60pct", action="store_true", help="Reproduce legacy chronological 60% Train split for parity verification")
    ap.add_argument("--verify-only", type=str, default=None, help="Verify generated calibration against existing JSON without writing")
    args = ap.parse_args()

    shop_by_id, _, _, _ = load_shop_and_hero(BILLY_HERO_ID)

    raw_df = pl.read_parquet(CACHE_PATH)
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

    if not args.verify_only:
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
        print(f"{'Item (Owned @ 22m)':<22} {'n':>4} | {'Unspent Δ':>9} | {'OldWPA':>8} | {'NW-Fix':>8} | {'+DraftFE':>8} | {'ClustSE':>7}")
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
    print(f"2. LEAK-FREE TRAIN-ONLY CALIBRATION ({split_label} | n_train={len(train_mids):,} | VAULT EXCLUDED)")
    print("=" * 102)
    cp_times = {"early_4.8k": 360, "mid_14.4k": 840, "late_25.6k": 1380, "end_38.4k": 1920}
    v7_cal: dict[str, Any] = {
        "split_ts": split_ts,
        "train_cutoff_utc": None if args.legacy_60pct else args.train_cutoff_utc,
        "n_train": len(train_mids),
        "checkpoints": {},
    }

    for cp_name, t_s in cp_times.items():
        e_bres, e_sres, e_hp, e_sp, e_bsh, e_ssh, e_hps = [], [], [], [], [], [], []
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

                # Rolling 300s step-window enemy total healing (player + self + prevented)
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

                iids = e.get("items_item_id") or []
                btimes = e.get("items_game_time_s") or []
                stimes = e.get("items_sold_time_s") or []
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

        row_cal = {
            "enemy_hp_p50": round(float(np.median(e_hp)), 0),
            "enemy_sp_p50": round(float(np.median(e_sp)), 1),
            "enemy_bullet_resist_mean": round(float(np.mean(e_bres)), 4),
            "enemy_spirit_resist_mean": round(float(np.mean(e_sres)), 4),
            "enemy_b_shred": round(float(np.mean(e_bsh)), 4),
            "enemy_s_shred": round(float(np.mean(e_ssh)), 4),
            "enemy_tot_hps_mean": round(float(np.mean(e_hps)), 2),
            "enemy_tot_hps_p75": round(float(np.percentile(e_hps, 75)), 2),
        }
        v7_cal["checkpoints"][cp_name] = row_cal
        print(
            f"  {cp_name:<10} | EnemyBRes={row_cal['enemy_bullet_resist_mean']:5.1%} | "
            f"EnemySRes={row_cal['enemy_spirit_resist_mean']:5.1%} | "
            f"HP={row_cal['enemy_hp_p50']:4.0f} | SP={row_cal['enemy_sp_p50']:5.1f} | "
            f"InShred B/S={row_cal['enemy_b_shred']:4.1%}/{row_cal['enemy_s_shred']:4.1%} | "
            f"HPS={row_cal['enemy_tot_hps_mean']:5.2f}/{row_cal['enemy_tot_hps_p75']:5.2f}"
        )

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
    v7_cal["boon_curve"] = boon_curve

    if args.verify_only:
        ref = json.loads(Path(args.verify_only).read_text(encoding="utf-8"))
        print(f"\nVERIFICATION against {args.verify_only}:")
        for cp_name, gen_cp in v7_cal["checkpoints"].items():
            ref_cp = ref["checkpoints"][cp_name]
            diffs = {k: round(float(gen_cp[k]) - float(ref_cp[k]), 5) for k in ref_cp}
            print(f"  {cp_name:<10} diffs: {diffs}")
        b_diffs = [(g["nw"] - r["nw"], g["boons"] - r["boons"]) for g, r in zip(v7_cal["boon_curve"], ref["boon_curve"])]
        print(f"  boon_curve diffs: {b_diffs}")
        return

    OUT_CAL_V7.write_text(json.dumps(v7_cal, indent=2) + "\n", encoding="utf-8")
    print(f"\nSaved completely leak-free Train-only calibration ({len(train_mids):,} matches) to {OUT_CAL_V7}")


if __name__ == "__main__":
    main()
