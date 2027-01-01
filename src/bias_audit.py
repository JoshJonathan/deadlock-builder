from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl
from sklearn.linear_model import LogisticRegression

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
CACHE_PATH = DATA_DIR / "phantom_billy_matches.parquet"
OUT_JSON = DATA_DIR / "billy_empirical_audit.json"
BILLY_HERO_ID = 72
DEFAULT_TRAIN_CUTOFF_UTC = "2026-12-10T00:00:00Z"


def utc_timestamp_expr(df: pl.DataFrame, col: str = "start_time") -> pl.Expr:
    dtype = df.schema[col]
    if isinstance(dtype, pl.Datetime):
        if dtype.time_zone is None:
            return pl.col(col).dt.replace_time_zone("UTC")
        return pl.col(col).dt.convert_time_zone("UTC")
    return pl.from_epoch(pl.col(col), time_unit="s").dt.replace_time_zone("UTC")


def val_at_time(times: list[int] | None, vals: list[Any] | None, target_s: int) -> float:
    if not times or not vals:
        return 0.0
    best = 0.0
    for t, v in zip(times, vals):
        if t is not None and t <= target_s and v is not None:
            best = float(v)
        elif t is not None and t > target_s:
            break
    return best


def main() -> None:
    ap = argparse.ArgumentParser(description="Train-only skill- and personal-NW-controlled Billy item audit")
    ap.add_argument("--train-cutoff-utc", type=str, default=DEFAULT_TRAIN_CUTOFF_UTC, help="Strict UTC Train upper bound (Train < cutoff; Vault strictly excluded)")
    args = ap.parse_args()

    items_raw = json.loads((ASSETS_DIR / "items.json").read_text(encoding="utf-8"))
    shop_items = {
        int(i["id"]): i
        for i in items_raw
        if isinstance(i, dict)
        and i.get("type") == "upgrade"
        and int(i.get("item_tier") or 99) <= 4
        and i.get("shopable", True)
    }

    cutoff_dt = datetime.fromisoformat(args.train_cutoff_utc.replace("Z", "+00:00")).astimezone(timezone.utc)
    raw_df = pl.read_parquet(CACHE_PATH)
    train_df = raw_df.with_columns(utc_timestamp_expr(raw_df, "start_time").alias("_start_utc")).filter(
        pl.col("_start_utc") < pl.lit(cutoff_dt)
    )
    if train_df.height == 0:
        raise RuntimeError(f"No Train rows found strictly before {args.train_cutoff_utc}")
    max_train_ts = train_df["_start_utc"].max()
    assert max_train_ts is not None and max_train_ts < cutoff_dt, "Vault leakage guard violated!"

    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in train_df.iter_rows(named=True):
        match_groups[int(row["match_id"])].append(row)

    acct_games: Counter[int] = Counter()
    acct_wins: Counter[int] = Counter()
    billy_matches: list[dict[str, Any]] = []

    for mid, players in match_groups.items():
        b = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
        if not b:
            continue
        aid = int(b["account_id"])
        won = 1 if b["won"] else 0
        acct_games[aid] += 1
        acct_wins[aid] += won
        billy_matches.append({"match_id": mid, "billy": b, "players": players, "aid": aid, "won": won})

    n_matches = len(billy_matches)
    repeat_players = sum(1 for c in acct_games.values() if c >= 4)
    repeat_match_share = sum(c for c in acct_games.values() if c >= 4) / max(n_matches, 1)
    print(f"TRAIN-ONLY BIAS AUDIT (cutoff < {args.train_cutoff_utc} | n_train={n_matches:,} | VAULT EXCLUDED)")
    print(f"Unique Billy accounts: {len(acct_games)} | Repeat accounts (>=4 games): {repeat_players} ({repeat_match_share:.1%} of matches)")

    prior_wr = sum(acct_wins.values()) / max(n_matches, 1)
    prior_n = 10.0

    records: list[tuple[int, float, float, float, float, float, float, int, int, int]] = []
    match_bought_items: list[set[int]] = []
    match_meta: list[dict[str, Any]] = []

    for m_idx, m in enumerate(billy_matches):
        b = m["billy"]
        players = m["players"]
        aid = m["aid"]
        won = m["won"]
        b_team = b["team"]
        g_tot = acct_games[aid]
        w_tot = acct_wins[aid]
        loo_wr = ((w_tot - won) + prior_n * prior_wr) / ((g_tot - 1) + prior_n)
        log_g = float(np.log1p(g_tot - 1))
        badge = float(b["avg_badge"])

        b_iids = b["items_item_id"] or []
        b_times = b["items_game_time_s"] or []
        b_solds = b["items_sold_time_s"] or []
        seen: set[int] = set()

        for idx, iid in enumerate(b_iids):
            iid_int = int(iid)
            if iid_int not in shop_items or iid_int in seen:
                continue
            seen.add(iid_int)
            t_buy = int(b_times[idx]) if idx < len(b_times) and b_times[idx] is not None else 0
            sold_t = int(b_solds[idx]) if idx < len(b_solds) and b_solds[idx] is not None else 0

            ally_nw = sum(val_at_time(p["stats_time_stamp_s"], p["stats_net_worth"], t_buy) for p in players if p["team"] == b_team)
            enemy_nw = sum(val_at_time(p["stats_time_stamp_s"], p["stats_net_worth"], t_buy) for p in players if p["team"] != b_team)
            billy_nw = val_at_time(b["stats_time_stamp_s"], b["stats_net_worth"], t_buy)

            team_nw_diff = (ally_nw - enemy_nw) / max(ally_nw + enemy_nw, 1000.0)
            billy_share = (billy_nw / max(ally_nw, 500.0)) - (1.0 / 6.0)
            records.append((
                iid_int, float(t_buy), float(team_nw_diff), float(billy_share),
                badge, float(loo_wr), log_g, won, 1 if sold_t == 0 else 0, m_idx
            ))

        match_bought_items.append(seen)
        match_meta.append({
            "aid": aid,
            "won": won,
            "duration_s": int(b["duration_s"]),
            "badge": badge,
            "loo_wr": loo_wr,
            "log_g": log_g,
            "team": b_team,
            "billy": b,
            "players": players,
        })

    arr = np.array(records, dtype=float)
    t_min = arr[:, 1] / 60.0
    team_nw = arr[:, 2]
    billy_sh = arr[:, 3]
    badge_arr = (arr[:, 4] - 95.0) / 10.0
    loo_arr = arr[:, 5] - prior_wr
    logg_arr = arr[:, 6]
    y_buy = arr[:, 7].astype(int)

    Xa = np.column_stack([team_nw, t_min, team_nw * t_min])
    pa = LogisticRegression(max_iter=500).fit(Xa, y_buy).predict_proba(Xa)[:, 1]
    res_a = y_buy - pa

    Xb = np.column_stack([team_nw, billy_sh, t_min, team_nw * t_min, badge_arr, loo_arr, logg_arr])
    pb = LogisticRegression(max_iter=500).fit(Xb, y_buy).predict_proba(Xb)[:, 1]
    res_b = y_buy - pb

    by_item: dict[int, list[int]] = defaultdict(list)
    for idx, rec in enumerate(records):
        by_item[int(rec[0])].append(idx)

    time_resid_cache: dict[int, np.ndarray] = {}

    def get_match_residuals_at(t_bucket_s: int) -> np.ndarray:
        if t_bucket_s in time_resid_cache:
            return time_resid_cache[t_bucket_s]
        elig_idxs = [i for i, mm in enumerate(match_meta) if mm["duration_s"] >= t_bucket_s]
        feats = []
        ys = []
        for i in elig_idxs:
            mm = match_meta[i]
            b_team = mm["team"]
            players = mm["players"]
            ally_nw = sum(val_at_time(p["stats_time_stamp_s"], p["stats_net_worth"], t_bucket_s) for p in players if p["team"] == b_team)
            enemy_nw = sum(val_at_time(p["stats_time_stamp_s"], p["stats_net_worth"], t_bucket_s) for p in players if p["team"] != b_team)
            billy_nw = val_at_time(mm["billy"]["stats_time_stamp_s"], mm["billy"]["stats_net_worth"], t_bucket_s)
            tnw = (ally_nw - enemy_nw) / max(ally_nw + enemy_nw, 1000.0)
            bsh = (billy_nw / max(ally_nw, 500.0)) - (1.0 / 6.0)
            feats.append([tnw, bsh, (mm["badge"] - 95.0) / 10.0])
            ys.append(mm["won"])
        Xf = np.array(feats)
        yf = np.array(ys)
        pf = LogisticRegression(max_iter=500).fit(Xf, yf).predict_proba(Xf)[:, 1]
        res_map = np.full(n_matches, np.nan)
        for idx_pos, m_i in enumerate(elig_idxs):
            res_map[m_i] = yf[idx_pos] - pf[idx_pos]
        time_resid_cache[t_bucket_s] = res_map
        return res_map

    acct_to_matches: dict[int, list[int]] = defaultdict(list)
    for m_i, mm in enumerate(match_meta):
        if acct_games[mm["aid"]] >= 4:
            acct_to_matches[mm["aid"]].append(m_i)

    min_buys = max(125, int(n_matches * 0.015))
    audit_rows: list[dict[str, Any]] = []

    for iid, idxs in by_item.items():
        if len(idxs) < min_buys:
            continue
        it = shop_items[iid]
        t_med_s = float(np.median(arr[idxs, 1]))
        t_bucket = max(120, int(round(t_med_s / 120.0) * 120))
        res_at_t = get_match_residuals_at(t_bucket)

        deltas = []
        weights = []
        for aid, m_list in acct_to_matches.items():
            bought_r = []
            not_bought_r = []
            for m_i in m_list:
                rv = res_at_t[m_i]
                if np.isnan(rv):
                    continue
                if iid in match_bought_items[m_i]:
                    bought_r.append(rv)
                else:
                    not_bought_r.append(rv)
            if bought_r and not_bought_r:
                n1, n0 = len(bought_r), len(not_bought_r)
                w = (n1 * n0) / (n1 + n0)
                deltas.append(float(np.mean(bought_r) - np.mean(not_bought_r)))
                weights.append(w)

        if weights and sum(weights) >= 20:
            w_arr = np.array(weights)
            d_arr = np.array(deltas)
            within_delta = float(np.sum(w_arr * d_arr) / np.sum(w_arr))
            within_eff_n = float(np.sum(w_arr))
            within_se = float(np.sqrt(np.sum((w_arr ** 2) * ((d_arr - within_delta) ** 2))) / np.sum(w_arr))
        else:
            within_delta, within_se, within_eff_n = float("nan"), float("nan"), 0.0

        buyer_badge = float(np.mean(arr[idxs, 4]))
        buyer_loo = float(np.mean(arr[idxs, 5]))
        buyer_nw_share = float(np.mean(arr[idxs, 3]))
        naive_wpa = float(np.mean(res_a[idxs]))
        ctrl_wpa = float(np.mean(res_b[idxs]))
        ctrl_se = float(np.std(res_b[idxs], ddof=1) / np.sqrt(len(idxs)))

        audit_rows.append({
            "id": iid,
            "name": it["name"],
            "tier": int(it.get("item_tier", 0)),
            "slot": str(it.get("item_slot_type", "")),
            "cost": int(it.get("cost") or 0),
            "n": len(idxs),
            "pick_rate": len(idxs) / n_matches,
            "t_med_min": t_med_s / 60.0,
            "keep_rate": float(np.mean(arr[idxs, 8])),
            "raw_wr": float(np.mean(y_buy[idxs])),
            "naive_wpa": naive_wpa,
            "ctrl_wpa": ctrl_wpa,
            "ctrl_se": ctrl_se,
            "within_delta": None if np.isnan(within_delta) else within_delta,
            "within_se": None if np.isnan(within_se) else within_se,
            "within_eff_n": within_eff_n,
            "buyer_avg_badge": buyer_badge,
            "buyer_loo_wr": buyer_loo,
            "buyer_personal_nw_share": buyer_nw_share,
        })

    audit_rows.sort(key=lambda r: r["ctrl_wpa"], reverse=True)
    avg_badge_all = float(np.mean([m["badge"] for m in match_meta]))
    print(f"Dataset baseline: AvgBadge={avg_badge_all:.2f} | PriorWR={prior_wr:.2%}\n")

    hdr = (
        f"{'Item':<22} {'T':>1} {'Pick':>5} {'NaiveWPA':>8} {'CtrlWPA':>8} {'±SE':>5} "
        f"{'WithinΔ':>8} {'±SE':>5} {'BadgeΔ':>6} {'LOO_WR':>6} {'PersNW':>7}"
    )

    def fmt_row(r: dict[str, Any]) -> str:
        wd = f"{r['within_delta']:+7.2%}" if r["within_delta"] is not None else "    n/a"
        ws = f"{r['within_se']:4.2%}" if r["within_se"] is not None else "  n/a"
        return (
            f"{r['name'][:22]:<22} {r['tier']:>1} {r['pick_rate']:>4.1%} "
            f"{r['naive_wpa']:>+7.2%} {r['ctrl_wpa']:>+7.2%} {r['ctrl_se']:>4.2%} "
            f"{wd:>8} {ws:>5} {r['buyer_avg_badge'] - avg_badge_all:>+5.2f} "
            f"{r['buyer_loo_wr']:>5.1%} {r['buyer_personal_nw_share']:>+6.2%}"
        )

    print("TOP 20 BY SKILL + PERSONAL-NW CONTROLLED WPA:")
    print(hdr)
    print("-" * len(hdr))
    for r in audit_rows[:20]:
        print(fmt_row(r))

    print("\nBOTTOM 15 BY SKILL + PERSONAL-NW CONTROLLED WPA:")
    print(hdr)
    print("-" * len(hdr))
    for r in audit_rows[-15:]:
        print(fmt_row(r))

    payload = {
        "train_cutoff_utc": args.train_cutoff_utc,
        "n_train": n_matches,
        "baseline_badge": avg_badge_all,
        "baseline_wr": prior_wr,
        "items": audit_rows,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"\nSaved Train-only skill-controlled audit ({n_matches:,} matches) to {OUT_JSON}")


if __name__ == "__main__":
    main()
