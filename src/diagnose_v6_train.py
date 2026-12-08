from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

from heroes.billy import BillyCombatModel
from items_v4 import aggregate_build_stats
from solver import ASSETS_DIR, PHANTOM_CHECKPOINTS, ShopItem, load_shop_and_hero

CACHE_PATH = Path("data/phantom_billy_matches.parquet")
BILLY_HERO_ID = 72
TAG_RE = re.compile(r"<[^>]+>")


def clean_html(s: str | None) -> str:
    return " ".join(TAG_RE.sub("", s or "").split())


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


def fit_logistic_predict(X: np.ndarray, y: np.ndarray, l2: float = 1e-3, max_iter: int = 25) -> np.ndarray:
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


def ols_residual(y: np.ndarray, X: np.ndarray) -> np.ndarray:
    mu = X.mean(axis=0)
    sd = np.where(X.std(axis=0) > 1e-8, X.std(axis=0), 1.0)
    Xs = np.column_stack([np.ones(len(X)), (X - mu) / sd])
    beta, *_ = np.linalg.lstsq(Xs, y, rcond=None)
    return y - Xs @ beta


def eval_train_records(
    records: list[dict[str, Any]],
    model: BillyCombatModel,
    cp: Any,
    zero_new_passives: bool = False,
    hps_override: float | None = None,
) -> tuple[float, float, float, np.ndarray, np.ndarray]:
    new_keys = (
        "return_fire_b_ref", "return_fire_s_ref", "heroic_aura_team_mult",
        "torment_pulse_flat", "torment_pulse_sp", "siphon_hp_pct",
        "witchmail_cd_per_hit", "kevlar_barrier", "kevlar_sp",
        "ballistic_wd_per_hero", "healing_tempo_fr", "healing_tempo_ms",
        "mercurial_magic_base", "mercurial_magic_sp", "focus_lens_amp",
        "cheat_death_stall", "flat_heal_12s_extra",
    )
    scores = []
    for rec in records:
        st_vec, _, _ = aggregate_build_stats(rec["items"])
        if zero_new_passives:
            for k in new_keys:
                st_vec[k] = 0.0
            # Also strip newly modeled items' non-innate buffs by ignoring their special names
            filtered_items = [
                it for it in rec["items"]
                if it.name not in {
                    "Return Fire", "Heroic Aura", "Fleetfoot", "Restorative Shot",
                    "Slowing Bullets", "Reactive Barrier", "Escalating Resilience",
                    "Torment Pulse", "Crippling Headshot", "Siphon Bullets",
                    "Witchmail", "Indomitable", "Mystic Burst",
                }
            ]
            # Keep innate stats of those items via bare copy only if needed; simpler: compare directly
            _ = filtered_items
        m = model.evaluate_build(st_vec, rec["names"], cp, "bashdown_tempo", hps_override=hps_override)
        scores.append(m.objective_score)

    X = np.array([r["ctrl"] for r in records])
    y = np.array([r["won"] for r in records])
    s = np.array(scores)
    win_res = y - fit_logistic_predict(X, y)
    sc_res = ols_residual(s, X)
    qs = np.percentile(sc_res, [25, 50, 75])
    q1 = win_res[sc_res <= qs[0]]
    q4 = win_res[sc_res > qs[2]]
    lift = float(q4.mean() - q1.mean())
    se = float(np.sqrt(q4.var() / len(q4) + q1.var() / len(q1)))
    corr = float(np.corrcoef(sc_res, win_res)[0, 1])
    return lift, lift / max(se, 1e-6), corr, sc_res, win_res


def main() -> None:
    shop_by_id, _, hero_json, kit_items = load_shop_and_hero(BILLY_HERO_ID)
    model = BillyCombatModel(hero_json, kit_items)
    items_raw = json.loads((ASSETS_DIR / "items.json").read_text(encoding="utf-8"))
    raw_by_name = {str(i["name"]): i for i in items_raw if isinstance(i, dict) and i.get("type") == "upgrade"}

    # 1. Exact tooltip inspection for suspicious newly-modeled items
    print("=" * 100)
    print("1. EXACT TOOLTIP SECTIONS FOR HIGH-DISCREPANCY NEWLY MODELED ITEMS")
    print("=" * 100)
    for nm in [
        "Return Fire", "Heroic Aura", "Fleetfoot", "Restorative Shot",
        "Slowing Bullets", "Reactive Barrier", "Ballistic Enchantment",
        "Escalating Resilience", "Torment Pulse", "Crippling Headshot",
    ]:
        raw = raw_by_name.get(nm)
        if not raw:
            continue
        print(f"\n[{nm}] T{raw.get('item_tier')} {raw.get('item_slot_type')} act={raw.get('is_active_item')}")
        for sec in raw.get("tooltip_sections") or []:
            st = sec.get("section_type", "?")
            for a in sec.get("section_attributes") or []:
                keys = []
                for kp in ("properties", "important_properties", "elevated_properties"):
                    for p in a.get(kp) or []:
                        keys.append(p.get("important_property") if isinstance(p, dict) else str(p))
                loc = clean_html(a.get("loc_string"))
                print(f"  [{st}] keys={keys}" + (f" | {loc}" if loc else ""))

    # 2. Load TRAIN ONLY (chronological first 60% — VAULT IS UNTOUCHED!)
    df = pl.read_parquet(CACHE_PATH)
    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    match_times: dict[int, int] = {}
    for row in df.iter_rows(named=True):
        mid = int(row["match_id"])
        match_groups[mid].append(row)
        if mid not in match_times:
            st_val = row["start_time"]
            match_times[mid] = int(st_val.timestamp()) if hasattr(st_val, "timestamp") else int(st_val)

    sorted_mids = sorted(match_times.keys(), key=lambda m: match_times[m])
    train_mids = set(sorted_mids[: int(len(sorted_mids) * 0.60)])

    windows = [
        ("15m (mid_14.4k)",  900,  PHANTOM_CHECKPOINTS[1], 12.0),
        ("22m (late_25.6k)", 1320, PHANTOM_CHECKPOINTS[2], 20.0),
        ("30m (end_38.4k)",  1800, PHANTOM_CHECKPOINTS[3], 26.0),
    ]

    print("\n" + "=" * 100)
    print("2. TRAIN-ONLY ABLATION & PER-ITEM SIGN-CONFLICT AUDIT (VAULT LOCKED)")
    print("=" * 100)
    for label, t_s, cp, v5_hps in windows:
        records = []
        for mid in train_mids:
            players = match_groups[mid]
            billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
            if not billy or int(billy["duration_s"]) < t_s + 120:
                continue
            b_team = billy["team"]
            ally_nw, enemy_nws = 0.0, []
            valid = True
            for p in players:
                nw = val_at_time(p.get("stats_time_stamp_s"), p.get("stats_net_worth"), t_s)
                if nw is None:
                    valid = False
                    break
                if p["team"] == b_team:
                    ally_nw += nw
                else:
                    enemy_nws.append(nw)
            if not valid or not enemy_nws:
                continue
            enemy_nw = sum(enemy_nws)
            tot_nw = max(1.0, ally_nw + enemy_nw)
            badge = float(billy.get("avg_badge") or 100.0)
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
            _, total_cost, _ = aggregate_build_stats(owned_items)
            if total_cost < cp.budget * 0.45:
                continue
            records.append({
                "items": owned_items,
                "names": {x.name for x in owned_items},
                "won": 1.0 if billy["won"] else 0.0,
                "ctrl": [
                    total_cost / 1000.0,
                    (total_cost / 1000.0) ** 2,
                    (ally_nw - enemy_nw) / 1000.0,
                    (ally_nw - enemy_nw) / tot_nw,
                    badge,
                    max(enemy_nws) / max(1.0, enemy_nw),
                ],
            })

        lift_v6, z_v6, r_v6, sc_res, win_res = eval_train_records(records, model, cp)
        lift_hps, z_hps, r_hps, _, _ = eval_train_records(records, model, cp, hps_override=v5_hps)
        lift_nop, z_nop, r_nop, _, _ = eval_train_records(records, model, cp, zero_new_passives=True)

        # Also check sub-metric partial correlations on TRAIN
        X = np.array([r["ctrl"] for r in records])
        sub_dps, sub_fehp, sub_sehp, sub_util = [], [], [], []
        for r in records:
            st_vec, _, _ = aggregate_build_stats(r["items"])
            m = model.evaluate_build(st_vec, r["names"], cp, "bashdown_tempo")
            sub_dps.append(m.skirmish_dps)
            sub_fehp.append(m.effective_hp_focus)
            sub_sehp.append(m.effective_hp_sustained)
            sub_util.append(m.engage_utility_score)

        def pc(a: list[float]) -> float:
            return float(np.corrcoef(ols_residual(np.array(a), X), win_res)[0, 1])

        print(f"\n[{label} | TRAIN n={len(records):,}]")
        print(f"  v6 Full           : Q4-Q1={lift_v6:+.2%} (z={z_v6:+.2f}) | pcorr={r_v6:+.4f}")
        print(f"  v6 w/ v5 HPS      : Q4-Q1={lift_hps:+.2%} (z={z_hps:+.2f}) | pcorr={r_hps:+.4f}")
        print(f"  v6 ZeroNewPassives: Q4-Q1={lift_nop:+.2%} (z={z_nop:+.2f}) | pcorr={r_nop:+.4f}")
        print(f"  Sub-metric pcorr  : DPS={pc(sub_dps):+.4f} | FEHP={pc(sub_fehp):+.4f} | SEHP={pc(sub_sehp):+.4f} | Util={pc(sub_util):+.4f}")

        # Item-level sign-conflict ranking (items pulling pcorr DOWN the most!)
        sc_std = max(sc_res.std(), 1e-6)
        item_counts: dict[str, list[int]] = defaultdict(list)
        for i, rec in enumerate(records):
            for nm in rec["names"]:
                item_counts[nm].append(i)

        conflicts = []
        for nm, idxs in item_counts.items():
            if len(idxs) < 50:
                continue
            mask = np.zeros(len(records), dtype=bool)
            mask[idxs] = True
            sc_z = float((sc_res[mask].mean() - sc_res[~mask].mean()) / sc_std)
            w_diff = float(win_res[mask].mean() - win_res[~mask].mean())
            # Negative impact = item has high score residual (+z) & negative win (-w), OR vice versa
            impact = sc_z * w_diff * (len(idxs) / len(records))
            if impact < -0.0005:
                conflicts.append((impact, nm, len(idxs), sc_z, w_diff))
        conflicts.sort(key=lambda x: x[0])
        print("  Top Sign-Conflict Items Hurting Train pcorr (ScoreZ vs TrainWinΔ):")
        for imp, nm, cnt, sz, wd in conflicts[:10]:
            print(f"    {nm:<24} (n={cnt:>4}) | v6 ScoreZ={sz:+.2f}σ | TrainWinΔ={wd:+.2%} | drag={imp:+.5f}")


if __name__ == "__main__":
    main()