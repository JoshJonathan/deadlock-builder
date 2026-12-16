from __future__ import annotations

import itertools
import random
import re
import time
from collections import Counter, defaultdict
from contextlib import contextmanager
from dataclasses import replace
from pathlib import Path
from typing import Any, Iterator

import numpy as np
import polars as pl

import heroes.billy as billy_mod
from heroes.base import BuildMetrics, Checkpoint
from heroes.billy import BillyCombatModel
from items_v4 import aggregate_build_stats
from solver import (
    META_BENCHMARKS,
    PHANTOM_CHECKPOINTS,
    ShopItem,
    build_candidate_pool,
    compute_save_float_factor,
    cultist_budget_dividend,
    has_redundant_component,
    load_shop_and_hero,
)
from validate_v7 import BILLY_HERO_ID, CACHE_PATH, owned_at_time, val_at_time


class LocalTimer:
    def __init__(self, title: str) -> None:
        self.title = title
        self.t0 = time.perf_counter()
        self.totals: dict[str, float] = defaultdict(float)
        self.counts: dict[str, int] = defaultdict(int)
        self.order: list[str] = []

    @contextmanager
    def stage(self, name: str) -> Iterator[None]:
        if name not in self.order:
            self.order.append(name)
        s = time.perf_counter()
        try:
            yield
        finally:
            self.totals[name] += time.perf_counter() - s
            self.counts[name] += 1

    def report(self) -> None:
        wall = max(time.perf_counter() - self.t0, 1e-9)
        print("\n" + "=" * 86)
        print(f"{self.title}  (Total Wall Time: {wall:.2f}s)")
        print("=" * 86)
        print(f"  {'Stage':<44} {'Time':>9} {'% Wall':>8} {'Calls':>7}")
        print("  " + "-" * 72)
        for name in self.order:
            dt = self.totals[name]
            print(f"  {name:<44} {dt:8.2f}s {(dt / wall) * 100.0:7.1f}% {self.counts[name]:7,d}")
        print("=" * 86)


def fit_joint_logistic_clustered(
    X_ctrl: np.ndarray,
    X_draft: np.ndarray,
    X_items: np.ndarray,
    y: np.ndarray,
    accts: np.ndarray,
    l2_ctrl: float = 0.5,
    l2_draft: float = 15.0,
    l2_item: float = 8.0,
    max_iter: int = 25,
) -> tuple[np.ndarray, np.ndarray, float]:
    """
    Joint L2-regularized logistic regression over continuous controls (standardized)
    + binary 12-hero Draft FE (natural 0/1) + binary Item indicators (natural 0/1).
    Returns (item_ame, item_clustered_se, mean_p_1mp) via cluster-robust sandwich covariance.
    """
    mu = X_ctrl.mean(axis=0)
    sd = np.where(X_ctrl.std(axis=0) > 1e-8, X_ctrl.std(axis=0), 1.0)
    Xc = (X_ctrl - mu) / sd
    X = np.column_stack([np.ones(len(y)), Xc, X_draft, X_items])
    n_c = Xc.shape[1]
    n_d = X_draft.shape[1]
    n_i = X_items.shape[1]

    lam = np.zeros(X.shape[1], dtype=np.float64)
    lam[1 : 1 + n_c] = l2_ctrl
    lam[1 + n_c : 1 + n_c + n_d] = l2_draft
    lam[1 + n_c + n_d :] = l2_item
    Lmat = np.diag(lam)

    w = np.zeros(X.shape[1], dtype=np.float64)
    for _ in range(max_iter):
        z = np.clip(X @ w, -20.0, 20.0)
        p = 1.0 / (1.0 + np.exp(-z))
        W = np.clip(p * (1.0 - p), 1e-6, 0.25)
        grad = X.T @ (p - y) + lam * w
        H = (X.T * W) @ X + Lmat
        step = np.linalg.solve(H, grad)
        w -= step
        if np.max(np.abs(step)) < 1e-6:
            break

    z = np.clip(X @ w, -20.0, 20.0)
    p = 1.0 / (1.0 + np.exp(-z))
    W = np.clip(p * (1.0 - p), 1e-6, 0.25)
    H = (X.T * W) @ X + Lmat
    H_inv = np.linalg.inv(H)

    # Cluster-robust meat matrix: sum_g (u_g u_g^T) grouped by account_id
    resid = y - p
    scores = X * resid[:, None]
    uniq_accts, inv_idx = np.unique(accts, return_inverse=True)
    G = len(uniq_accts)
    U = np.zeros((G, X.shape[1]), dtype=np.float64)
    np.add.at(U, inv_idx, scores)
    meat = U.T @ U
    cov = H_inv @ meat @ H_inv

    ame_scale = float(np.mean(p * (1.0 - p)))
    i0 = 1 + n_c + n_d
    item_beta = w[i0 : i0 + n_i]
    item_se = np.sqrt(np.maximum(0.0, np.diag(cov)[i0 : i0 + n_i]))
    return item_beta * ame_scale, item_se * ame_scale, ame_scale


class PerturbedBillyWrapper:
    """Applies trial-specific non-.vdata assumption jitter without mutating permanent code."""

    def __init__(self, base_model: BillyCombatModel, mults: dict[str, float]) -> None:
        self.base = base_model
        self.m = mults

    def evaluate_build(
        self,
        stats: dict[str, Any],
        item_names: set[str],
        cp: Checkpoint,
        archetype: str,
        total_souls: float | None = None,
    ) -> BuildMetrics:
        st = dict(stats)
        m_ar = self.m["active_res"]
        for k in ("temp_b_res_focus", "temp_b_res_sust", "temp_s_res_focus", "temp_s_res_sust"):
            if st[k]:
                st[k] = [min(0.85, x * m_ar) for x in st[k]]

        m_bar = self.m["barrier"]
        for k in ("barrier_hp_all", "barrier_hp_bullet", "barrier_hp_spirit", "barrier_hp_sp_coeff", "kevlar_barrier"):
            st[k] = st[k] * m_bar

        m_rng = self.m["range"]
        st["global_range_pct"] *= m_rng
        st["imbue_range_pct"] *= m_rng

        st["lifestrike_flat_heal"] *= self.m["lifestrike"]
        st["lifestrike_pct_heal"] *= self.m["lifestrike"]
        st["esc_res_per_shot"] *= self.m["esc_res"]
        st["bonus_move_speed"] *= self.m["ms"]
        st["perm_combat_move_speed"] *= self.m["ms"]

        return self.base.evaluate_build(st, item_names, cp, archetype, total_souls=total_souls)


def fast_perturbed_solve(
    wrapper: PerturbedBillyWrapper,
    pool: list[ShopItem],
    seed_builds: list[list[ShopItem]],
    cp: Checkpoint,
    archetype: str,
    rng: random.Random,
) -> list[ShopItem]:
    """Fast multi-start + exhaustive 1-swap/2-drop local polish for Monte Carlo robustness."""
    eligible = [
        it for it in pool
        if it.cost <= cp.budget + 1200
        and not (cp.budget >= 25600 and it.tier == 1)
        and not (cp.budget >= 25600 and it.name == "Trophy Collector")
    ]
    prev_cstage = 1 if cp.name == "late_25.6k" else (2 if cp.name == "end_38.4k" else 0)
    seen: dict[frozenset[str], tuple[list[ShopItem], float]] = {}

    def is_valid(b: list[ShopItem]) -> tuple[bool, int]:
        if not b or len(b) > cp.max_slots:
            return False, 0
        if len({x.id for x in b}) != len(b):
            return False, 0
        if sum(1 for x in b if x.is_active) > 4:
            return False, 0
        if has_redundant_component(b):
            return False, 0
        owns_cult = any(x.name == "Cultist Sacrifice" for x in b)
        div, _ = cultist_budget_dividend(cp.name, owns_cult, prev_cstage)
        if sum(x.cost for x in b) > cp.budget + div:
            return False, div
        return True, div

    def score(b: list[ShopItem], div: int) -> float:
        key = frozenset(x.name for x in b)
        if key in seen:
            return seen[key][1]
        st, cost, _ = aggregate_build_stats(b)
        m = wrapper.evaluate_build(st, set(key), cp, archetype, total_souls=cp.budget + div)
        unspent_div = min(div, max(0, (cp.budget + div) - cost))
        div_carry = 1.0 + 0.55 * (unspent_div / max(cp.budget, 1))
        eff = m.objective_score * compute_save_float_factor(None, b, cp) * div_carry
        seen[key] = (list(b), eff)
        return eff

    # Seed from known strong builds + 12 randomized hill-climbs
    starts: list[list[ShopItem]] = [[x for x in sb if x in eligible] for sb in seed_builds]
    for _ in range(12):
        cur: list[ShopItem] = []
        shuf = eligible[:]
        rng.shuffle(shuf)
        for cand in shuf:
            comp = set(cand.component_classes)
            trial = [x for x in cur if x.class_name not in comp] + [cand]
            ok, _ = is_valid(trial)
            if ok:
                cur = trial
        if cur:
            starts.append(cur)

    for start in starts:
        ok, div = is_valid(start)
        if not ok:
            continue
        cur = list(start)
        cur_sc = score(cur, div)
        for _ in range(70):
            trial = cur[:]
            mv = rng.random()
            cand = rng.choice(eligible)
            if cand in trial:
                continue
            comp = set(cand.component_classes)
            if mv < 0.50 and trial:
                idx = rng.randrange(len(trial))
                trial[idx] = cand
                trial = [x for x in trial if x.id == cand.id or x.class_name not in comp]
            elif mv < 0.80 and len(trial) >= 2:
                i1, i2 = rng.sample(range(len(trial)), 2)
                rem = {trial[i1].id, trial[i2].id}
                trial = [x for x in trial if x.id not in rem and x.class_name not in comp] + [cand]
            else:
                trial = [x for x in trial if x.class_name not in comp] + [cand]
            ok2, div2 = is_valid(trial)
            if ok2:
                sc2 = score(trial, div2)
                if sc2 > cur_sc:
                    cur, cur_sc = trial, sc2

    # Exhaustive 1-swap / 2-drop polish from best candidate
    best_b, best_sc = max(seen.values(), key=lambda x: x[1])
    for _pass in range(4):
        improved = False
        cur_ids = {x.id for x in best_b}
        for cand in eligible:
            if cand.id in cur_ids:
                continue
            comp = set(cand.component_classes)
            # 0-drop add
            t0 = [x for x in best_b if x.class_name not in comp] + [cand]
            ok, div = is_valid(t0)
            if ok:
                sc = score(t0, div)
                if sc > best_sc + 1e-6:
                    best_b, best_sc, improved = t0, sc, True
                    break
            # 1-drop swap
            for idx in range(len(best_b)):
                rem_id = best_b[idx].id
                t1 = [x for x in best_b if x.id != rem_id and x.class_name not in comp] + [cand]
                ok, div = is_valid(t1)
                if ok:
                    sc = score(t1, div)
                    if sc > best_sc + 1e-6:
                        best_b, best_sc, improved = t1, sc, True
                        break
            if improved:
                break
        if improved:
            continue
        # 2-drop upgrade into T3/T4
        for d1, d2 in itertools.combinations(best_b, 2):
            rem = {d1.id, d2.id}
            base_rem = [x for x in best_b if x.id not in rem]
            for cand in eligible:
                if cand.cost < 3200 or cand.id in cur_ids:
                    continue
                comp = set(cand.component_classes)
                t2 = [x for x in base_rem if x.class_name not in comp] + [cand]
                ok, div = is_valid(t2)
                if ok:
                    sc = score(t2, div)
                    if sc > best_sc + 1e-6:
                        best_b, best_sc, improved = t2, sc, True
                        break
            if improved:
                break
        if not improved:
            break
    return best_b


def main() -> None:
    timer = LocalTimer("STEP 1 DIAGNOSTIC AUDIT RUNTIME PROFILE")

    with timer.stage("0. Load assets, model & Train parquet"):
        shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(BILLY_HERO_ID)
        model = BillyCombatModel(hero_json, kit_items)
        pool = build_candidate_pool(shop_by_id)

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
        train_mids = set(sorted_mids[: int(len(sorted_mids) * 0.60)])
        hero_list = sorted(h for h in all_heroes if h != BILLY_HERO_ID)
        hero_idx = {h: i for i, h in enumerate(hero_list)}
        n_h = len(hero_list)

    # =========================================================================
    # 1. REAL INCOMING DAMAGE & FOCUS_FIRE_DPS CALIBRATION (TRAIN ONLY)
    # =========================================================================
    with timer.stage("1. Real incoming DPS & damage schema audit"):
        dmg_cols = [c for c in df.columns if re.search(r"damage|dmg|dps|taken|bullet|ability|spirit|kill|death", c, re.I)]
        print("=" * 102)
        print("1. PARQUET DAMAGE SCHEMA & REAL ENEMY HERO-DPS CALIBRATION (TRAIN ONLY, n=5,048)")
        print("=" * 102)
        print("  Relevant parquet columns:", dmg_cols)

        has_pdmg = "stats_player_damage" in df.columns
        has_ptaken = "stats_player_damage_taken" in df.columns
        cp_times = [
            ("early_4.8k", 360, 320.0),
            ("mid_14.4k",  840, 620.0),
            ("late_25.6k", 1380, 920.0),
            ("end_38.4k",  1920, 1250.0),
        ]
        if has_pdmg:
            print(f"\n  {'Checkpoint':<11} | {'Hand-Typed':>10} | {'Enemy6 AvgDPS':>13} | {'Top3 EnemyDPS':>13} | {'BillyTakenDPS':>13} | {'Implied Peak3x':>14}")
            print("  " + "-" * 86)
            for cp_name, t_s, hand_dps in cp_times:
                e6_dps_list, top3_dps_list, btaken_list = [], [], []
                for mid in train_mids:
                    players = match_groups[mid]
                    billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
                    if not billy or int(billy["duration_s"]) < t_s:
                        continue
                    b_team = billy["team"]
                    t0 = max(60, t_s - 240)
                    dt = max(60, t_s - t0)
                    e_rates = []
                    for e in players:
                        if e["team"] == b_team:
                            continue
                        ts = e.get("stats_time_stamp_s")
                        d1 = val_at_time(ts, e.get("stats_player_damage"), t_s)
                        d0 = val_at_time(ts, e.get("stats_player_damage"), t0)
                        if d1 is not None and d0 is not None:
                            e_rates.append(max(0.0, d1 - d0) / dt)
                    if len(e_rates) >= 5:
                        e_rates.sort(reverse=True)
                        e6_dps_list.append(sum(e_rates))
                        top3_dps_list.append(sum(e_rates[:3]))
                    if has_ptaken:
                        ts = billy.get("stats_time_stamp_s")
                        tk1 = val_at_time(ts, billy.get("stats_player_damage_taken"), t_s)
                        tk0 = val_at_time(ts, billy.get("stats_player_damage_taken"), t0)
                        if tk1 is not None and tk0 is not None:
                            btaken_list.append(max(0.0, tk1 - tk0) / dt)

                e6_med = float(np.median(e6_dps_list)) if e6_dps_list else 0.0
                t3_med = float(np.median(top3_dps_list)) if top3_dps_list else 0.0
                tk_med = float(np.median(btaken_list)) if btaken_list else 0.0
                # Active teamfight burst (~4.0x match-averaged top-3 enemy output, since players fight ~25% of match time)
                implied_peak = t3_med * 4.0
                tk_s = f"{tk_med:10.1f}/s" if btaken_list else "         n/a"
                print(f"  {cp_name:<11} | {hand_dps:8.0f}/s | {e6_med:11.1f}/s | {t3_med:11.1f}/s | {tk_s:>13} | {implied_peak:12.0f}/s")

        if "death_ttk_s" in df.columns and "death_game_time_s" in df.columns:
            print("\n  Real Billy Death TTK & Post-Mitigation Focus DPS (death_ttk_s on TRAIN):")
            print(f"  {'Window':<12} | {'Deaths':>6} | {'Med TTK':>7} {'p25 TTK':>8} | {'Med HP':>7} | {'PostMit DPS':>11} | {'Implied Raw(~1.6x)':>18}")
            print("  " + "-" * 80)
            for w_name, t_lo, t_hi in [("0-8m (4.8k)", 0, 480), ("8-17m (14.4k)", 480, 1020), ("17-26m (25.6k)", 1020, 1560), ("26m+ (38.4k)", 1560, 3600)]:
                ttks, hps, raw_dps = [], [], []
                for mid in train_mids:
                    billy = next((p for p in match_groups[mid] if int(p["hero_id"]) == BILLY_HERO_ID), None)
                    if not billy:
                        continue
                    dts = billy.get("death_game_time_s") or []
                    dttks = billy.get("death_ttk_s") or []
                    ts = billy.get("stats_time_stamp_s")
                    mhs = billy.get("stats_max_health")
                    for dt_s, ttk in zip(dts, dttks):
                        if dt_s is None or ttk is None:
                            continue
                        if t_lo <= dt_s < t_hi and 0.5 <= float(ttk) <= 30.0:
                            hp = val_at_time(ts, mhs, int(dt_s))
                            if hp and hp > 400:
                                ttks.append(float(ttk))
                                hps.append(float(hp))
                                raw_dps.append(float(hp) / float(ttk))
                if ttks:
                    med_ttk = float(np.median(ttks))
                    p25_ttk = float(np.percentile(ttks, 25))
                    med_hp = float(np.median(hps))
                    post_dps = float(np.median(raw_dps))
                    print(f"  {w_name:<12} | {len(ttks):>6,} | {med_ttk:6.2f}s {p25_ttk:7.2f}s | {med_hp:7.0f} | {post_dps:9.0f}/s | {post_dps * 1.6:16.0f}/s")

    # =========================================================================
    # 2. JOINT MULTI-ITEM RIDGE LOGISTIC WPA (22m & 30m, TRAIN ONLY)
    # =========================================================================
    with timer.stage("2. Joint multi-item logistic WPA (22m & 30m)"):
        print("\n" + "=" * 102)
        print("2. JOINT MULTI-ITEM RIDGE LOGISTIC WPA (Controls: billy_nw + item_spend + team_nw + DraftFE + ALL Items)")
        print("   Eliminates co-purchase multicollinearity | account_id cluster-robust sandwich SEs | TRAIN ONLY")
        print("=" * 102)

        for label, t_s, min_n in [("22m (late_25.6k)", 1320, 40), ("30m (end_38.4k)", 1800, 30)]:
            rec_owned: list[set[str]] = []
            rec_y, rec_acct, ctrl_rows, draft_rows = [], [], [], []
            item_freq: Counter[str] = Counter()

            for mid in train_mids:
                players = match_groups[mid]
                billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
                if not billy or int(billy["duration_s"]) < t_s + 120:
                    continue
                b_nw = val_at_time(billy.get("stats_time_stamp_s"), billy.get("stats_net_worth"), t_s)
                if b_nw is None or b_nw < 6000:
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
                names = {x.name for x in owned}
                item_spend = sum(x.cost for x in owned)
                enemy_nw = sum(enemy_nws)

                rec_owned.append(names)
                for nm in names:
                    item_freq[nm] += 1
                rec_y.append(1.0 if billy["won"] else 0.0)
                rec_acct.append(int(billy["account_id"]))
                ctrl_rows.append([
                    b_nw / 1000.0,
                    (b_nw / 1000.0) ** 2,
                    item_spend / 1000.0,
                    (item_spend / 1000.0) ** 2,
                    (ally_nw - enemy_nw) / 1000.0,
                    (ally_nw - enemy_nw) / max(1.0, ally_nw + enemy_nw),
                    float(billy.get("avg_badge") or 100.0),
                    max(enemy_nws) / max(1.0, enemy_nw),
                ])
                draft_rows.append(draft)

            active_items = sorted(nm for nm, cnt in item_freq.items() if cnt >= min_n)
            X_items = np.zeros((len(rec_owned), len(active_items)), dtype=np.float64)
            for i, nm_set in enumerate(rec_owned):
                for j, nm in enumerate(active_items):
                    if nm in nm_set:
                        X_items[i, j] = 1.0

            ames, ses, _ = fit_joint_logistic_clustered(
                np.array(ctrl_rows),
                np.array(draft_rows),
                X_items,
                np.array(rec_y),
                np.array(rec_acct),
            )

            rows = []
            for nm, ame, se in zip(active_items, ames, ses):
                z = ame / max(se, 1e-6)
                rows.append((ame, se, z, item_freq[nm], nm, shop_by_name[nm].tier, shop_by_name[nm].slot[:3]))
            rows.sort(key=lambda r: r[0], reverse=True)

            print(f"\n--- {label} Joint Multi-Item Conditional WPA (n={len(rec_y):,}, {len(active_items)} items modeled jointly) ---")
            print(f"  {'Item':<24} {'T/Cat':<6} {'n':>5} | {'JointAME':>9} {'ClustSE':>8} {'z':>6}")
            print("  " + "-" * 66)
            for ame, se, z, cnt, nm, tier, sl in rows[:18]:
                print(f"  {nm:<24} T{tier} {sl:<3} {cnt:>5} | {ame:+8.2%} {se:7.2%} {z:+6.2f}")
            print("  ... (Bottom 10 Conditional Drag Items) ...")
            for ame, se, z, cnt, nm, tier, sl in rows[-10:]:
                print(f"  {nm:<24} T{tier} {sl:<3} {cnt:>5} | {ame:+8.2%} {se:7.2%} {z:+6.2f}")
            by_nm = {r[4]: r for r in rows}
            print("  --- Spotlight Core/T4 Items ---")
            for snm in ("Colossus", "Juggernaut", "Crushing Fists", "Plated Armor", "Scourge", "Spellbreaker", "Lifestrike", "Rapid Recharge", "Greater Expansion", "Dispel Magic", "Debuff Reducer", "Cultist Sacrifice", "Enchanter's Emblem", "Bullet Resist Shredder"):
                if snm in by_nm:
                    ame, se, z, cnt, nm, tier, sl = by_nm[snm]
                    print(f"  {nm:<24} T{tier} {sl:<3} {cnt:>5} | {ame:+8.2%} {se:7.2%} {z:+6.2f}")

    # =========================================================================
    # 3. MONTE CARLO OPTIMIZER'S CURSE STRESS TEST (70 PERTURBED SOLVES)
    # =========================================================================
    print("\n" + "=" * 102)
    print("3. MONTE CARLO OPTIMIZER'S CURSE STRESS TEST (Non-.vdata assumptions jittered ±25% to -35%/+25%)")
    print("   Unconstrained checkpoint optimization -> exposes fragile exploits vs rock-solid core items")
    print("=" * 102)

    orig_enc = dict(billy_mod.ENCOUNTER_REGIMES)
    orig_lob = list(billy_mod.PHANTOM_LOBBY_ENSEMBLE)

    mc_specs = [
        ("bashdown_tempo", PHANTOM_CHECKPOINTS[2], 25, [
            ["Battle Vest", "Enduring Speed", "Guardian Ward", "Stalker", "Greater Expansion", "Rapid Recharge", "Spirit Snatch", "Bullet Resilience", "Spirit Resilience", "Cultist Sacrifice"],
            META_BENCHMARKS["Phantom_Cluster0_Bashdown"]["late_25.6k"],
        ]),
        ("bashdown_tempo", PHANTOM_CHECKPOINTS[3], 25, [
            ["Bullet Resist Shredder", "Battle Vest", "Enduring Speed", "Stalker", "Greater Expansion", "Rapid Recharge", "Spirit Snatch", "Bullet Resilience", "Spirit Resilience", "Cultist Sacrifice", "Colossus", "Crushing Fists"],
            ["Bullet Resist Shredder", "Battle Vest", "Enchanter's Emblem", "Stalker", "Greater Expansion", "Spirit Snatch", "Bullet Resilience", "Spirit Resilience", "Cultist Sacrifice", "Hunter's Aura", "Colossus", "Juggernaut"],
            META_BENCHMARKS["Phantom_Cluster0_Bashdown"]["end_38.4k"],
        ]),
        ("chain_gang_initiator", PHANTOM_CHECKPOINTS[3], 20, [
            ["Bullet Resist Shredder", "Enchanter's Emblem", "Guardian Ward", "Stalker", "Greater Expansion", "Spirit Snatch", "Bullet Resilience", "Spirit Resilience", "Cultist Sacrifice", "Escalating Resilience", "Colossus", "Juggernaut"],
            META_BENCHMARKS["Phantom_Cluster0_Bashdown"]["end_38.4k"],
        ]),
    ]

    for arch, base_cp, n_trials, seed_name_lists in mc_specs:
        with timer.stage(f"3. Monte Carlo: {arch} @ {base_cp.name} ({n_trials}x)"):
            rng = random.Random(7200 + base_cp.budget + len(arch))
            seed_builds = [[shop_by_name[n] for n in lst if n in shop_by_name] for lst in seed_name_lists]
            counts: Counter[str] = Counter()

            try:
                for _t in range(n_trials):
                    mults = {
                        "active_res": rng.uniform(0.65, 1.25),
                        "barrier": rng.uniform(0.65, 1.25),
                        "range": rng.uniform(0.70, 1.25),
                        "lifestrike": rng.uniform(0.75, 1.25),
                        "esc_res": rng.uniform(0.75, 1.25),
                        "ms": rng.uniform(0.75, 1.25),
                    }
                    m_cleave = rng.uniform(0.75, 1.25)
                    m_ult_p = rng.uniform(0.70, 1.25)
                    m_ult_v = rng.uniform(0.70, 1.25)
                    m_team = rng.uniform(0.75, 1.25)
                    m_ha = rng.uniform(0.75, 1.25)
                    m_a65 = rng.uniform(0.75, 1.25)
                    b_shift = rng.uniform(-0.06, 0.06)

                    billy_mod.ENCOUNTER_REGIMES = {
                        k: replace(
                            v,
                            aoe_cleave_targets=1.0 + (v.aoe_cleave_targets - 1.0) * m_cleave,
                            ult_cast_prob=min(0.95, v.ult_cast_prob * m_ult_p),
                            ult_value_mult=v.ult_value_mult * m_ult_v,
                            allied_followup_mult=v.allied_followup_mult * m_team,
                            hunter_aura_coverage=min(1.0, v.hunter_aura_coverage * m_ha),
                            above_65_uptime=min(0.60, v.above_65_uptime * m_a65),
                        )
                        for k, v in orig_enc.items()
                    }
                    billy_mod.PHANTOM_LOBBY_ENSEMBLE = [
                        replace(r, bullet_dmg_share=max(0.20, min(0.80, r.bullet_dmg_share + b_shift)))
                        for r in orig_lob
                    ]
                    pert_cp = replace(
                        base_cp,
                        focus_fire_dps=base_cp.focus_fire_dps * rng.uniform(0.75, 1.25),
                        enemy_target_hps=base_cp.enemy_target_hps * rng.uniform(0.75, 1.25),
                    )
                    wrapper = PerturbedBillyWrapper(model, mults)
                    best_b = fast_perturbed_solve(wrapper, pool, seed_builds, pert_cp, arch, rng)
                    for it in best_b:
                        counts[it.name] += 1
            finally:
                billy_mod.ENCOUNTER_REGIMES = orig_enc
                billy_mod.PHANTOM_LOBBY_ENSEMBLE = orig_lob

            print(f"\n--- Inclusion Stability: `{arch}` @ `{base_cp.name}` ({n_trials} perturbed solves) ---")
            for nm, cnt in counts.most_common(18):
                pct = 100.0 * cnt / n_trials
                tier = shop_by_name[nm].tier
                sl = shop_by_name[nm].slot[:3]
                bar = "#" * int(round(pct / 5.0))
                tag = "LOCKED" if pct >= 80 else ("CORE-FLEX" if pct >= 45 else "FRAGILE")
                print(f"  {nm:<24} T{tier} {sl:<3} | {pct:5.1f}% ({cnt:>2}/{n_trials}) {bar:<20} [{tag}]")

    timer.report()


if __name__ == "__main__":
    main()