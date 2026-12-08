from __future__ import annotations

import json
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

from heroes.billy import BillyCombatModel
from items_v4 import aggregate_build_stats
from solver import AUDIT_PATH, PHANTOM_CHECKPOINTS, ShopItem, load_shop_and_hero
from timing import StageTimer

_VAL_TIMER: StageTimer | None = None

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


def fit_logistic_predict(X: np.ndarray, y: np.ndarray, l2: float = 15.0, max_iter: int = 25) -> np.ndarray:
    _t0 = time.perf_counter()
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
    out = 1.0 / (1.0 + np.exp(-np.clip(Xs @ w, -20.0, 20.0)))
    if _VAL_TIMER is not None:
        _VAL_TIMER.add_time("  [sub] Logistic regression fits", time.perf_counter() - _t0)
    return out


def ols_residual(y: np.ndarray, X: np.ndarray, l2: float = 5.0) -> np.ndarray:
    _t0 = time.perf_counter()
    mu = X.mean(axis=0)
    sd = np.where(X.std(axis=0) > 1e-8, X.std(axis=0), 1.0)
    Xs = np.column_stack([np.ones(len(X)), (X - mu) / sd])
    eye = np.eye(Xs.shape[1])
    eye[0, 0] = 0.0
    beta = np.linalg.solve(Xs.T @ Xs + l2 * eye, Xs.T @ y)
    res = y - Xs @ beta
    if _VAL_TIMER is not None:
        _VAL_TIMER.add_time("  [sub] OLS residual solves", time.perf_counter() - _t0)
    return res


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
        return mu, float(sum(s * s for s in sums.values())) / max(n * n, 1)

    mu4, v4 = gvar(win_res[m4], accts[m4])
    mu1, v1 = gvar(win_res[m1], accts[m1])
    lift = mu4 - mu1
    se = float(np.sqrt(v4 + v1))
    corr = float(np.corrcoef(sc_res, win_res)[0, 1])
    return lift, se, lift / max(se, 1e-6), corr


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


def main() -> None:
    global _VAL_TIMER
    timer = StageTimer("VALIDATE v7.3 RUNTIME PROFILE")
    _VAL_TIMER = timer
    with timer.stage("0. Load assets & hero model"):
        shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(BILLY_HERO_ID)
    model = BillyCombatModel(hero_json, kit_items)
    audit_by_name = {
        r["name"]: r
        for r in (json.loads(AUDIT_PATH.read_text(encoding="utf-8")).get("items", []) if AUDIT_PATH.exists() else [])
    }

    _t_io = time.perf_counter()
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

    sorted_mids = sorted(match_times.keys(), key=lambda m: match_times[m])
    split_idx = int(len(sorted_mids) * 0.60)
    train_mids = set(sorted_mids[:split_idx])
    vault_mids = set(sorted_mids[split_idx:])
    hero_list = sorted(h for h in all_heroes if h != BILLY_HERO_ID)
    hero_idx = {h: i for i, h in enumerate(hero_list)}
    n_h = len(hero_list)

    # =========================================================================
    # 1. FIXED-TIME VALIDATION (NW-FIXED + 12-HERO DRAFT FE + CLUSTERED SEs)
    # =========================================================================
    timer.add_time("1. Parquet read + match grouping", time.perf_counter() - _t_io)
    _t_s1 = time.perf_counter()
    print("=" * 106)
    print("1. v7.3 PURE FIXED-TIME VALIDATION (Controls: billy_nw + item_spend + team_nw + badge + max_e_share + 12-Hero Draft FE | Clustered SEs)")
    print("=" * 106)
    eval_windows = [
        ("15m (mid_14.4k)",  900,  PHANTOM_CHECKPOINTS[1]),
        ("22m (late_25.6k)", 1320, PHANTOM_CHECKPOINTS[2]),
        ("30m (end_38.4k)",  1800, PHANTOM_CHECKPOINTS[3]),
    ]
    for label, t_s, cp in eval_windows:
        for split_name, mid_set in [("TRAIN", train_mids), ("VAULT", vault_mids)]:
            scores, wins, accts, X_rows = [], [], [], []
            for mid in mid_set:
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
                owned_items = owned_at_time(billy, t_s, shop_by_id)
                if len(owned_items) < 4:
                    continue
                st_vec, total_cost, _ = aggregate_build_stats(owned_items)
                if total_cost < cp.budget * 0.45:
                    continue

                m = model.evaluate_build(st_vec, {x.name for x in owned_items}, cp, "bashdown_tempo", total_souls=b_nw)
                enemy_nw = sum(enemy_nws)
                base_c = np.array([
                    b_nw / 1000.0,
                    (b_nw / 1000.0) ** 2,
                    total_cost / 1000.0,
                    (total_cost / 1000.0) ** 2,
                    (ally_nw - enemy_nw) / 1000.0,
                    (ally_nw - enemy_nw) / max(1.0, ally_nw + enemy_nw),
                    float(billy.get("avg_badge") or 100.0),
                    max(enemy_nws) / max(1.0, enemy_nw),
                ])
                scores.append(m.objective_score)
                wins.append(1.0 if billy["won"] else 0.0)
                accts.append(int(billy["account_id"]))
                X_rows.append(np.concatenate([base_c, draft]))

            X = np.array(X_rows)
            y = np.array(wins)
            s = np.array(scores)
            a = np.array(accts)
            win_res = y - fit_logistic_predict(X, y, l2=15.0)
            sc_res = ols_residual(s, X, l2=5.0)
            lift, se, z, corr = cluster_q4_q1(sc_res, win_res, a)
            print(f"  {label:<17} [{split_name:<5} | n={len(y):>4}] Q4-Q1={lift:+.2%} ± {se:.2%} (z={z:+.2f}) | pcorr={corr:+.4f}")

    # =========================================================================
    # 2. SURVIVORSHIP-FREE MATCHED-NW CROSSING-TIME VALIDATION (ALL MATCH LENGTHS!)
    # =========================================================================
    timer.add_time("2. Sec 1 Fixed-Time (6 splits)", time.perf_counter() - _t_s1)
    _t_s2 = time.perf_counter()
    print("\n" + "=" * 106)
    print("2. PURE SURVIVORSHIP-FREE MATCHED-NW CROSSING (All Match Durations | Controlled for t_cross + item_spend + TeamNW + Draft FE)")
    print("=" * 106)
    for label, target_nw, cp in [
        ("Cross 14.4k NW", 14400.0, PHANTOM_CHECKPOINTS[1]),
        ("Cross 25.6k NW", 25600.0, PHANTOM_CHECKPOINTS[2]),
    ]:
        for split_name, mid_set in [("TRAIN", train_mids), ("VAULT", vault_mids)]:
            scores, wins, accts, X_rows = [], [], [], []
            for mid in mid_set:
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
                owned_items = owned_at_time(billy, t_c, shop_by_id)
                if len(owned_items) < 4:
                    continue
                st_vec, total_cost, _ = aggregate_build_stats(owned_items)
                if total_cost < target_nw * 0.55:
                    continue

                m = model.evaluate_build(st_vec, {x.name for x in owned_items}, cp, "bashdown_tempo", total_souls=target_nw)
                enemy_nw = sum(enemy_nws)
                base_c = np.array([
                    t_c / 60.0,
                    (t_c / 60.0) ** 2,
                    total_cost / 1000.0,
                    (total_cost / 1000.0) ** 2,
                    (ally_nw - enemy_nw) / 1000.0,
                    (ally_nw - enemy_nw) / max(1.0, ally_nw + enemy_nw),
                    float(billy.get("avg_badge") or 100.0),
                    max(enemy_nws) / max(1.0, enemy_nw),
                ])
                scores.append(m.objective_score)
                wins.append(1.0 if billy["won"] else 0.0)
                accts.append(int(billy["account_id"]))
                X_rows.append(np.concatenate([base_c, draft]))

            X = np.array(X_rows)
            y = np.array(wins)
            s = np.array(scores)
            a = np.array(accts)
            win_res = y - fit_logistic_predict(X, y, l2=15.0)
            sc_res = ols_residual(s, X, l2=5.0)
            lift, se, z, corr = cluster_q4_q1(sc_res, win_res, a)
            print(f"  {label:<17} [{split_name:<5} | n={len(y):>4}] Q4-Q1={lift:+.2%} ± {se:.2%} (z={z:+.2f}) | pcorr={corr:+.4f}")

    # =========================================================================
    # 3. NEUTRAL 4.8k/4.8k/4.8k MARGINAL ITEM VALUE AUDIT @ late_25.6k
    # =========================================================================
    timer.add_time("3. Sec 2 Matched-NW Cross (4 splits)", time.perf_counter() - _t_s2)
    _t_s3 = time.perf_counter()
    print("\n" + "=" * 100)
    print("3. v7 MARGINAL VALUE AUDIT ON NEUTRAL 4.8k/4.8k/4.8k SPINE @ late_25.6k")
    print("=" * 100)
    spine_names = ["Cultist Sacrifice", "Stalker", "Battle Vest", "Enduring Speed", "Guardian Ward", "Spirit Snatch", "Bullet Resist Shredder"]
    spine = [shop_by_name[n] for n in spine_names]
    cp_test = PHANTOM_CHECKPOINTS[2]
    base_st, _, _ = aggregate_build_stats(spine)
    base_m = model.evaluate_build(base_st, set(spine_names), cp_test, "bashdown_tempo")

    check_names = [
        "Bullet Resilience", "Spirit Resilience", "Juggernaut", "Colossus",
        "Diviner's Kevlar", "Witchmail", "Escalating Resilience", "Crippling Headshot",
        "Frenzy", "Siphon Bullets", "Torment Pulse", "Ballistic Enchantment",
        "Healing Tempo", "Leech", "Vampiric Burst", "Fleetfoot", "Heroic Aura",
        "Return Fire", "Mercurial Magnum", "Quicksilver Reload", "Surge of Power",
        "Hunter's Aura", "Crushing Fists", "Greater Expansion", "Rapid Recharge",
        "Lifestrike", "Enchanter's Emblem", "Healbane", "Decay", "Plated Armor",
        "Spellbreaker", "Scourge", "Inhibitor", "Indomitable", "Cheat Death",
        "Focus Lens", "Arctic Blast", "Dispel Magic", "Berserker", "Point Blank",
        "Stamina Mastery", "Escalating Exposure",
    ]
    rows = []
    for nm in check_names:
        it = shop_by_name.get(nm)
        if not it or nm in spine_names:
            continue
        comp_set = set(it.component_classes)
        trial = [x for x in spine if x.class_name not in comp_set] + [it]
        net_cost = sum(x.cost for x in trial) - sum(x.cost for x in spine)
        if net_cost <= 0:
            continue
        t_st, _, _ = aggregate_build_stats(trial)
        tm = model.evaluate_build(t_st, {x.name for x in trial}, cp_test, "bashdown_tempo")
        dsc = ((tm.objective_score - base_m.objective_score) / base_m.objective_score) * 100.0
        ddps = ((tm.skirmish_dps - base_m.skirmish_dps) / base_m.skirmish_dps) * 100.0
        dfehp = ((tm.effective_hp_focus - base_m.effective_hp_focus) / base_m.effective_hp_focus) * 100.0
        aud = audit_by_name.get(nm)
        rows.append((dsc / (net_cost / 1600.0), dsc, ddps, dfehp, net_cost, nm, it.tier, it.slot[:3], aud["ctrl_wpa"] if aud else None, aud["pick_rate"] if aud else 0.0))

    rows.sort(key=lambda x: x[0], reverse=True)
    print(f"{'Item':<24} {'T/Cat':<7} {'+Cost':>6} | {'ΔSc/1.6k':>8} {'ΔScore':>7} {'ΔDPS':>7} {'ΔFEHP':>7} | {'CtrlWPA':>8} {'Pick':>6}")
    print("-" * 100)
    for eff, dsc, ddps, dfehp, nc, nm, tier, sl, wpa, pick in rows:
        wpa_s = f"{wpa:+.2%}" if wpa is not None else "    n/a"
        print(f"{nm:<24} T{tier} {sl:<4} {nc:>6,} | {eff:+7.2f}% {dsc:+6.1f}% {ddps:+6.1f}% {dfehp:+6.1f}% | {wpa_s:>8} {pick:>5.1%}")
    timer.add_time("4. Sec 3 Marginal item table", time.perf_counter() - _t_s3)

    # =========================================================================
    # 4. TRAIN-ONLY SKILL-ORDER (BASHDOWN vs BLASTED) & LAGGED-NW MEDIATOR CHECK
    # =========================================================================
    with timer.stage("5. Sec 4 Skill-Order & Lagged-NW Check"):
        print("\n" + "=" * 106)
        print("4. TRAIN-ONLY DIAGNOSTIC: BASHDOWN-FIRST vs BLASTED-FIRST & LAGGED TEAM-NW (t - 300s MEDIATOR CHECK)")
        print("=" * 106)
        for label, t_s, cp in [("15m (mid_14.4k)", 900, PHANTOM_CHECKPOINTS[1]), ("22m (late_25.6k)", 1320, PHANTOM_CHECKPOINTS[2])]:
            sc_bash, sc_blast, wins_4, accts_4, X_now_4, X_lag_4 = [], [], [], [], [], []
            t_lag = max(120, t_s - 300)
            for mid in train_mids:
                players = match_groups[mid]
                billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
                if not billy or int(billy["duration_s"]) < t_s + 120:
                    continue
                b_nw = val_at_time(billy.get("stats_time_stamp_s"), billy.get("stats_net_worth"), t_s)
                if b_nw is None or b_nw < cp.budget * 0.50:
                    continue
                b_team = billy["team"]
                a_now, e_nows, a_lag, e_lags = 0.0, [], 0.0, []
                draft = np.zeros(2 * n_h, dtype=np.float64)
                valid = True
                for p in players:
                    ts = p.get("stats_time_stamp_s")
                    nws = p.get("stats_net_worth")
                    nw1 = val_at_time(ts, nws, t_s)
                    nw0 = val_at_time(ts, nws, t_lag)
                    if nw1 is None or nw0 is None:
                        valid = False
                        break
                    hid = int(p["hero_id"])
                    if p["team"] == b_team:
                        a_now += nw1
                        a_lag += nw0
                        if hid in hero_idx:
                            draft[hero_idx[hid]] = 1.0
                    else:
                        e_nows.append(nw1)
                        e_lags.append(nw0)
                        if hid in hero_idx:
                            draft[n_h + hero_idx[hid]] = 1.0
                if not valid or not e_nows:
                    continue
                owned = owned_at_time(billy, t_s, shop_by_id)
                if len(owned) < 4:
                    continue
                st_vec, total_cost, _ = aggregate_build_stats(owned)
                if total_cost < cp.budget * 0.45:
                    continue
                names = {x.name for x in owned}
                sc_bash.append(model.evaluate_build(st_vec, names, cp, "bashdown_tempo", total_souls=b_nw, skill_order="bashdown_first").objective_score)
                sc_blast.append(model.evaluate_build(st_vec, names, cp, "bashdown_tempo", total_souls=b_nw, skill_order="blasted_first").objective_score)
                wins_4.append(1.0 if billy["won"] else 0.0)
                accts_4.append(int(billy["account_id"]))
                e_now = sum(e_nows)
                e_lag = sum(e_lags)
                badge = float(billy.get("avg_badge") or 100.0)
                X_now_4.append(np.concatenate([[b_nw / 1000.0, (b_nw / 1000.0) ** 2, total_cost / 1000.0, (total_cost / 1000.0) ** 2, (a_now - e_now) / 1000.0, (a_now - e_now) / max(1.0, a_now + e_now), badge, max(e_nows) / max(1.0, e_now)], draft]))
                X_lag_4.append(np.concatenate([[b_nw / 1000.0, (b_nw / 1000.0) ** 2, total_cost / 1000.0, (total_cost / 1000.0) ** 2, (a_lag - e_lag) / 1000.0, (a_lag - e_lag) / max(1.0, a_lag + e_lag), badge, max(e_lags) / max(1.0, e_lag)], draft]))

            y4, a4 = np.array(wins_4), np.array(accts_4)
            Xn, Xl = np.array(X_now_4), np.array(X_lag_4)
            wr_now = y4 - fit_logistic_predict(Xn, y4, l2=15.0)
            wr_lag = y4 - fit_logistic_predict(Xl, y4, l2=15.0)
            l_ba, se_ba, z_ba, r_ba = cluster_q4_q1(ols_residual(np.array(sc_bash), Xn, l2=5.0), wr_now, a4)
            l_bl, se_bl, z_bl, r_bl = cluster_q4_q1(ols_residual(np.array(sc_blast), Xn, l2=5.0), wr_now, a4)
            l_lg, se_lg, z_lg, r_lg = cluster_q4_q1(ols_residual(np.array(sc_bash), Xl, l2=5.0), wr_lag, a4)
            print(f"  {label:<17} [Bashdown-1st | TeamNW @ t    ]: Q4-Q1={l_ba:+.2%} ± {se_ba:.2%} (z={z_ba:+.2f}) | pcorr={r_ba:+.4f}")
            print(f"  {label:<17} [Blasted-1st  | TeamNW @ t    ]: Q4-Q1={l_bl:+.2%} ± {se_bl:.2%} (z={z_bl:+.2f}) | pcorr={r_bl:+.4f}")
            print(f"  {label:<17} [Bashdown-1st | LagNW @ t-300s]: Q4-Q1={l_lg:+.2%} ± {se_lg:.2%} (z={z_lg:+.2f}) | pcorr={r_lg:+.4f}")

    timer.report()


if __name__ == "__main__":
    main()