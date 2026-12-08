from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

from heroes.billy import BillyCombatModel
from items_v4 import aggregate_build_stats
from solver import (
    AUDIT_PATH,
    META_BENCHMARKS,
    PHANTOM_CHECKPOINTS,
    ShopItem,
    load_shop_and_hero,
)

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


def ols_residual(y: np.ndarray, X: np.ndarray) -> np.ndarray:
    X_aug = np.column_stack([np.ones(len(y)), X])
    beta, *_ = np.linalg.lstsq(X_aug, y, rcond=None)
    return y - X_aug @ beta


def main() -> None:
    shop_by_id, shop_by_name, hero_json, kit_items = load_shop_and_hero(72)
    model = BillyCombatModel(hero_json, kit_items)

    audit_by_name: dict[str, dict[str, Any]] = {}
    if AUDIT_PATH.exists():
        for r in json.loads(AUDIT_PATH.read_text(encoding="utf-8")).get("items", []):
            audit_by_name[r["name"]] = r

    # =========================================================================
    # TEST 1: REAL-MATCH WIN-RATE BACKTEST (Controlled for Item Spend + Team NW Diff)
    # =========================================================================
    print("=" * 98)
    print("1. OUT-OF-SAMPLE PHANTOM+ WIN-RATE VALIDATION (Controlled for Billy Spend & Team NW Lead)")
    print("=" * 98)

    df = pl.read_parquet(CACHE_PATH)
    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in df.iter_rows(named=True):
        match_groups[int(row["match_id"])].append(row)

    eval_windows = [
        ("15m (mid_14.4k)",  900, PHANTOM_CHECKPOINTS[1]),
        ("22m (late_25.6k)", 1320, PHANTOM_CHECKPOINTS[2]),
        ("30m (end_38.4k)",  1800, PHANTOM_CHECKPOINTS[3]),
    ]

    for label, t_s, cp in eval_windows:
        scores, spends, team_diffs, wins = [], [], [], []
        dps_arr, fehp_arr, sehp_arr, util_arr = [], [], [], []

        for mid, players in match_groups.items():
            billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
            if not billy or int(billy["duration_s"]) < t_s + 120:
                continue

            # Compute team net worth diff at t_s to strip out match-state snowballing
            b_team = billy["team"]
            ally_nw, enemy_nw = 0.0, 0.0
            valid_nw = True
            for p in players:
                nw = val_at_time(p.get("stats_time_stamp_s"), p.get("stats_net_worth"), t_s)
                if nw is None:
                    valid_nw = False
                    break
                if p["team"] == b_team:
                    ally_nw += nw
                else:
                    enemy_nw += nw
            if not valid_nw:
                continue

            # Reconstruct Billy's exact owned items at t_s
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

            if len(owned_items) < 4:
                continue

            st_vec, total_cost, _ = aggregate_build_stats(owned_items)
            if total_cost < cp.budget * 0.45:
                continue

            m = model.evaluate_build(st_vec, {x.name for x in owned_items}, cp, "bashdown_tempo")
            scores.append(m.objective_score)
            spends.append(float(total_cost))
            team_diffs.append(ally_nw - enemy_nw)
            wins.append(1.0 if billy["won"] else 0.0)
            dps_arr.append(m.skirmish_dps)
            fehp_arr.append(m.effective_hp_focus)
            sehp_arr.append(m.effective_hp_sustained)
            util_arr.append(m.engage_utility_score)

        scores_a = np.array(scores)
        spends_a = np.array(spends)
        td_a = np.array(team_diffs)
        wins_a = np.array(wins)

        # Residualize BOTH build score AND win outcome against Billy item spend, spend^2, and team NW lead
        controls = np.column_stack([spends_a / 1000.0, (spends_a / 1000.0) ** 2, td_a / 1000.0])
        score_res = ols_residual(scores_a, controls)
        win_res = ols_residual(wins_a, controls)

        # Quartiles of residualized physics score (pure build quality at equal spend & equal game state)
        qs = np.percentile(score_res, [25, 50, 75])
        q1 = win_res[score_res <= qs[0]]
        q2 = win_res[(score_res > qs[0]) & (score_res <= qs[1])]
        q3 = win_res[(score_res > qs[1]) & (score_res <= qs[2])]
        q4 = win_res[score_res > qs[2]]
        spread = float(np.mean(q4) - np.mean(q1))
        se = float(np.sqrt(np.var(q4) / len(q4) + np.var(q1) / len(q1)))
        z = spread / max(se, 1e-6)

        # Partial correlation of each physics sub-component with controlled win rate
        def pcorr(arr: list[float]) -> float:
            r = ols_residual(np.array(arr), controls)
            return float(np.corrcoef(r, win_res)[0, 1])

        print(f"\n[{label} | n={len(wins_a):,} games]")
        print(
            f"  Controlled Win-Rate Residual by Physics Score Quartile: "
            f"Q1={np.mean(q1):+.2%} | Q2={np.mean(q2):+.2%} | Q3={np.mean(q3):+.2%} | Q4={np.mean(q4):+.2%}"
        )
        print(f"  Q4 - Q1 Controlled Lift = {spread:+.2%} ± {se:.2%} (z = {z:+.2f})")
        print(
            f"  Sub-metric Partial Corr with Controlled Win: "
            f"Score={pcorr(scores):+.4f} | DPS={pcorr(dps_arr):+.4f} | "
            f"FEHP={pcorr(fehp_arr):+.4f} | SEHP={pcorr(sehp_arr):+.4f} | Util={pcorr(util_arr):+.4f}"
        )

    # =========================================================================
    # TEST 2: ITEM-BY-ITEM PHYSICS MARGINAL VALUE vs EMPIRICAL CtrlWPA AUDIT
    # =========================================================================
    print("\n" + "=" * 98)
    print("2. ITEM-BY-ITEM MARGINAL PHYSICS VALUE (at late_25.6k) vs EMPIRICAL PHANTOM+ CtrlWPA")
    print("=" * 98)
    # Neutral 6-item mid-game spine (~13.6k) to measure marginal value per 1,600g of adding each candidate item
    spine_names = ["Stalker", "Spirit Snatch", "Battle Vest", "Cultist Sacrifice", "Extra Charge", "Enduring Speed"]
    spine = [shop_by_name[n] for n in spine_names]
    cp_test = PHANTOM_CHECKPOINTS[2]  # late_25.6k
    base_st, _, _ = aggregate_build_stats(spine)
    base_m = model.evaluate_build(base_st, set(spine_names), cp_test, "bashdown_tempo")

    inspect_items = sorted(
        set(list(audit_by_name.keys())[:45] + [
            "Bullet Resilience", "Spirit Resilience", "Juggernaut", "Colossus",
            "Plated Armor", "Spellbreaker", "Hunter's Aura", "Crushing Fists",
            "Rapid Recharge", "Greater Expansion", "Spirit Snatch", "Lifestrike",
            "Enchanter's Emblem", "Battle Vest", "Swift Striker", "Berserker",
            "Point Blank", "Close Quarters", "Weapon Shielding", "Spirit Shielding",
            "Guardian Ward", "Dispel Magic", "Healbane", "Slowing Hex",
            "Scourge", "Inhibitor", "Stamina Mastery", "Rebuttal", "Counterspell", "Metal Skin",
        ])
    )

    rows = []
    for nm in inspect_items:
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
        d_score_pct = ((tm.objective_score - base_m.objective_score) / base_m.objective_score) * 100.0
        eff_per_1600 = d_score_pct / (net_cost / 1600.0)
        d_dps = ((tm.skirmish_dps - base_m.skirmish_dps) / base_m.skirmish_dps) * 100.0
        d_fehp = ((tm.effective_hp_focus - base_m.effective_hp_focus) / base_m.effective_hp_focus) * 100.0
        aud = audit_by_name.get(nm)
        wpa = aud["ctrl_wpa"] if aud else None
        pick = aud["pick_rate"] if aud else 0.0
        rows.append((eff_per_1600, d_score_pct, d_dps, d_fehp, net_cost, nm, it.tier, it.slot[:3], wpa, pick))

    rows.sort(key=lambda x: x[0], reverse=True)
    print(f"{'Item':<24} {'T/Cat':<7} {'+Cost':>6} | {'ΔSc/1.6k':>8} {'ΔScore':>7} {'ΔDPS':>7} {'ΔFEHP':>7} | {'CtrlWPA':>8} {'Pick':>6}")
    print("-" * 98)
    for eff, dsc, ddps, dfehp, nc, nm, tier, sl, wpa, pick in rows:
        wpa_s = f"{wpa:+.2%}" if wpa is not None else "    n/a"
        print(f"{nm:<24} T{tier} {sl:<4} {nc:>6,} | {eff:+7.2f}% {dsc:+6.1f}% {ddps:+6.1f}% {dfehp:+6.1f}% | {wpa_s:>8} {pick:>5.1%}")


if __name__ == "__main__":
    main()