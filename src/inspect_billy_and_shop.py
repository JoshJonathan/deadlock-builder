from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import silhouette_score

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
CACHE_PATH = DATA_DIR / "phantom_billy_matches.parquet"
BILLY_HERO_ID = 72


def extract_prop_val(prop_obj: Any) -> Any:
    if isinstance(prop_obj, dict):
        return prop_obj.get("value", prop_obj.get("raw_value"))
    return prop_obj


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
    heroes_raw = json.loads((ASSETS_DIR / "heroes.json").read_text(encoding="utf-8"))
    items_raw = json.loads((ASSETS_DIR / "items.json").read_text(encoding="utf-8"))
    heroes = {int(h["id"]): h for h in heroes_raw if isinstance(h, dict) and "id" in h}
    items = {int(i["id"]): i for i in items_raw if isinstance(i, dict) and "id" in i}

    # --- PART A: BILLY EXACT PATCH 5044 STATS & ABILITIES ---
    billy = heroes[BILLY_HERO_ID]
    print("=" * 74)
    print("A. BILLY EXACT BASE STATS & LEVEL SCALING (Patch 5044)")
    print("=" * 74)
    for k, v in billy.get("starting_stats", {}).items():
        val = v.get("value") if isinstance(v, dict) else v
        print(f"  {k:<32}: {val}")
    if "standard_level_up_upgrades" in billy:
        print("\nPer-boon upgrades:")
        for k, v in billy["standard_level_up_upgrades"].items():
            print(f"  {k:<32}: {v}")

    print("\nBilly Kit Items (Weapon & Abilities):")
    billy_kit = [it for it in items.values() if it.get("hero") == BILLY_HERO_ID]
    for it in billy_kit:
        print(f"\n  [{it.get('type')}] {it.get('name')} (id={it.get('id')}, class={it.get('class_name')})")
        if it.get("weapon_info"):
            print("    weapon_info:", {k: v for k, v in it["weapon_info"].items() if not isinstance(v, (dict, list))})
        props = it.get("properties") or {}
        compact_props = {}
        for pk, pv in props.items():
            val = extract_prop_val(pv)
            if val not in (None, "", "0", 0, "0.0", "false", False):
                scale = pv.get("scale_function") if isinstance(pv, dict) else None
                compact_props[pk] = f"{val} (scale={scale.get('stat_scale')}*{scale.get('specific_stat_scale_type')})" if isinstance(scale, dict) and scale.get("stat_scale") else val
        print(f"    properties ({len(compact_props)}): {compact_props}")
        if it.get("upgrades"):
            for idx, upg in enumerate(it["upgrades"], 1):
                up_props = upg.get("property_upgrades", [])
                print(f"    upgrade T{idx}: {[(u.get('name'), u.get('bonus')) for u in up_props]}")

    # --- PART B: SHOP ITEM JSON SCHEMA & COMMON PROPERTY KEYS ---
    shop_items = {
        iid: it for iid, it in items.items()
        if it.get("type") == "upgrade" and int(it.get("item_tier") or 99) <= 4 and it.get("shopable", True)
    }
    print("\n" + "=" * 74)
    print(f"B. SHOP ITEM SCHEMA ({len(shop_items)} T1-T4 shopable upgrades)")
    print("=" * 74)
    sample_names = {"Stalker", "Crushing Fists", "Juggernaut", "Dispel Magic", "Cultist Sacrifice", "Hunter's Aura"}
    for it in shop_items.values():
        if it.get("name") in sample_names:
            props = {k: extract_prop_val(v) for k, v in (it.get("properties") or {}).items() if extract_prop_val(v) not in (None, "", "0", 0, "0.0")}
            print(f"\n  {it['name']} (T{it.get('item_tier')} {it.get('item_slot_type')}, cost={it.get('cost')}, active={it.get('is_active_item')})")
            print(f"    component_items: {it.get('component_items')} | upgrades_to: {it.get('upgrades_to')}")
            print(f"    properties: {props}")

    prop_freq = Counter()
    for it in shop_items.values():
        for k, v in (it.get("properties") or {}).items():
            if extract_prop_val(v) not in (None, "", "0", 0, "0.0"):
                prop_freq[k] += 1
    print("\nTop 40 Most Common Non-Zero Item Property Keys Across Shop:")
    for k, c in prop_freq.most_common(40):
        print(f"  {k:<36}: {c}")

    # --- PART C: ALL BILLY ITEMS >= 8% PICK RATE (THE FULL CORE + FLEX SPINE) ---
    print("\n" + "=" * 74)
    print("C. PHANTOM+ BILLY ITEMS BY PICK RATE (>= 8% Pick, Local WPA)")
    print("=" * 74)
    df = pl.read_parquet(CACHE_PATH)
    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in df.iter_rows(named=True):
        match_groups[int(row["match_id"])].append(row)
    n_matches = len(match_groups)

    purchase_records: list[tuple[int, float, float, int, int]] = []
    winning_final_builds: list[set[int]] = []

    for mid, players in match_groups.items():
        billy_p = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
        if not billy_p:
            continue
        b_team = billy_p["team"]
        b_iids = billy_p["items_item_id"] or []
        b_times = billy_p["items_game_time_s"] or []
        b_solds = billy_p["items_sold_time_s"] or []
        seen: set[int] = set()
        final_kept: set[int] = set()

        for idx, iid in enumerate(b_iids):
            iid_int = int(iid)
            if iid_int not in shop_items:
                continue
            sold_t = int(b_solds[idx]) if idx < len(b_solds) and b_solds[idx] is not None else 0
            if sold_t == 0:
                final_kept.add(iid_int)
            if iid_int in seen:
                continue
            seen.add(iid_int)
            t_buy = int(b_times[idx]) if idx < len(b_times) and b_times[idx] is not None else 0
            ally_nw = sum(val_at_time(p["stats_time_stamp_s"], p["stats_net_worth"], t_buy) for p in players if p["team"] == b_team)
            enemy_nw = sum(val_at_time(p["stats_time_stamp_s"], p["stats_net_worth"], t_buy) for p in players if p["team"] != b_team)
            nw_diff_pct = (ally_nw - enemy_nw) / max(ally_nw + enemy_nw, 1000.0)
            purchase_records.append((iid_int, float(t_buy), float(nw_diff_pct), 1 if billy_p["won"] else 0, 1 if sold_t == 0 else 0))

        if billy_p["won"] and len(final_kept) >= 8:
            winning_final_builds.append(final_kept)

    rec_arr = np.array(purchase_records)
    t_min = rec_arr[:, 1] / 60.0
    nw_d = rec_arr[:, 2]
    y_buy = rec_arr[:, 3].astype(int)
    lr = LogisticRegression(max_iter=500).fit(np.column_stack([nw_d, t_min, nw_d * t_min]), y_buy)
    exp_p = lr.predict_proba(np.column_stack([nw_d, t_min, nw_d * t_min]))[:, 1]
    res = y_buy - exp_p

    by_item: dict[int, list[int]] = defaultdict(list)
    for idx, rec in enumerate(purchase_records):
        by_item[int(rec[0])].append(idx)

    rows_out = []
    for iid, idxs in by_item.items():
        pick = len(idxs) / n_matches
        if pick < 0.08:
            continue
        sub_res = res[idxs]
        sub_exp = exp_p[idxs]
        even_mask = (sub_exp >= 0.40) & (sub_exp <= 0.60)
        even_wpa = float(sub_res[even_mask].mean()) if even_mask.sum() >= 15 else float("nan")
        it = shop_items[iid]
        rows_out.append({
            "name": it["name"],
            "tier": int(it.get("item_tier", 0)),
            "slot": str(it.get("item_slot_type", ""))[:3],
            "pick": pick,
            "t_med": float(np.median(t_min[idxs])),
            "keep": float(rec_arr[idxs, 4].mean()),
            "raw_wr": float(y_buy[idxs].mean()),
            "exp_wr": float(sub_exp.mean()),
            "wpa": float(sub_res.mean()),
            "even_wpa": even_wpa,
        })

    rows_out.sort(key=lambda r: r["pick"], reverse=True)
    header = f"{'Item':<24} {'T':>1} {'Cat':>3} {'Pick':>6} {'tMed':>5} {'Keep':>5} {'RawWR':>6} {'ExpWR':>6} {'WPA':>7} {'EvenWPA':>8}"
    print(header)
    print("-" * len(header))
    for r in rows_out:
        ev = f"{r['even_wpa']:+7.2%}" if not np.isnan(r["even_wpa"]) else "    n/a"
        print(
            f"{r['name'][:24]:<24} {r['tier']:>1} {r['slot']:>3} {r['pick']:>5.1%} "
            f"{r['t_med']:>4.1f}m {r['keep']:>4.0%} {r['raw_wr']:>5.1%} {r['exp_wr']:>5.1%} "
            f"{r['wpa']:>+6.2%} {ev:>8}"
        )

    # --- PART D: CLUSTERING WINNING PHANTOM+ BILLY BUILDS (T3/T4 DEFINING ITEMS) ---
    print("\n" + "=" * 74)
    print(f"D. WINNING PHANTOM+ BILLY BUILD ARCHETYPES (n={len(winning_final_builds)} winning builds)")
    print("=" * 74)
    t34_freq = Counter(iid for b in winning_final_builds for iid in b if int(shop_items[iid].get("item_tier", 0)) >= 3)
    vocab = [iid for iid, c in t34_freq.most_common(35) if c >= len(winning_final_builds) * 0.04]
    M = np.array([[1.0 if iid in b else 0.0 for iid in vocab] for b in winning_final_builds])

    for k in (2, 3, 4):
        km = KMeans(n_clusters=k, n_init=20, random_state=42)
        lbl = km.fit_predict(M)
        print(f"  k={k} -> silhouette={silhouette_score(M, lbl):.3f}")

    km = KMeans(n_clusters=2, n_init=20, random_state=42)
    lbl = km.fit_predict(M)
    for c in range(2):
        sub = M[lbl == c]
        means = sub.mean(axis=0)
        other = M[lbl != c].mean(axis=0)
        top_diff = np.argsort(-(means - other))[:8]
        top_abs = np.argsort(-means)[:6]
        print(f"\n  Build Cluster {c} (n={sub.shape[0]}, {sub.shape[0]/len(M):.1%} of winning builds):")
        print("    Most common T3/T4:", ", ".join(f"{shop_items[vocab[i]]['name']} ({means[i]:.0%})" for i in top_abs))
        print("    Most distinctive :", ", ".join(f"{shop_items[vocab[i]]['name']} ({means[i]:.0%} vs {other[i]:.0%})" for i in top_diff))


if __name__ == "__main__":
    main()