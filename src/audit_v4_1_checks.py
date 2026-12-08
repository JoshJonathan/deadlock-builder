from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
CACHE_PATH = DATA_DIR / "phantom_billy_matches.parquet"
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


def main() -> None:
    items_raw = json.loads((ASSETS_DIR / "items.json").read_text(encoding="utf-8"))
    kit = [i for i in items_raw if isinstance(i, dict) and i.get("hero") == BILLY_HERO_ID]
    cultist = next(i for i in items_raw if isinstance(i, dict) and i.get("name") == "Cultist Sacrifice")
    cultist_id = int(cultist["id"])

    print("=" * 92)
    print("1. BILLY EXACT ABILITY TOOLTIPS & UPGRADE DESCRIPTIONS (Patch 5044)")
    print("=" * 92)
    for ab in kit:
        if ab.get("type") != "ability":
            continue
        nm = ab.get("name")
        if nm in ("ability_punkgoat_slide", "Melee"):
            continue
        desc = ab.get("description") or {}
        print(f"\n[{nm}] class={ab.get('class_name')}")
        for k in ("desc", "t1_desc", "t2_desc", "t3_desc"):
            if desc.get(k):
                print(f"  {k:<8}: {clean_html(desc[k])}")
        for idx, upg in enumerate(ab.get("upgrades") or [], 1):
            print(f"  T{idx} raw  : {upg.get('property_upgrades')}")

    print("\n" + "=" * 92)
    print("2. EMPIRICAL CULTIST SACRIFICE SOUL DIVIDEND (Matched on 8m Net Worth)")
    print("=" * 92)
    df = pl.read_parquet(CACHE_PATH).filter(pl.col("hero_id") == BILLY_HERO_ID)

    # Compare NW gain from 8m -> 15m, 20m, 25m for early Cultist buyers (bought <= 11m) vs non-buyers
    rows = []
    for r in df.iter_rows(named=True):
        dur = int(r["duration_s"])
        if dur < 1200:
            continue
        ts = r["stats_time_stamp_s"]
        nw = r["stats_net_worth"]
        nw8 = val_at_time(ts, nw, 480)
        nw15 = val_at_time(ts, nw, 900)
        nw20 = val_at_time(ts, nw, 1200)
        nw25 = val_at_time(ts, nw, 1500) if dur >= 1500 else None
        if not nw8 or not nw15 or not nw20:
            continue

        iids = r["items_item_id"] or []
        itimes = r["items_game_time_s"] or []
        cult_t = None
        for iid, it in zip(iids, itimes):
            if int(iid) == cultist_id:
                cult_t = int(it)
                break

        grp = "early_cultist" if (cult_t is not None and cult_t <= 660) else ("no_cultist" if cult_t is None else "late_cultist")
        rows.append((grp, nw8, nw15, nw20, nw25))

    # Stratify into 4 equal-count quartiles by 8m net worth to remove "already ahead" confounding
    nw8_all = np.array([x[1] for x in rows])
    qs = np.percentile(nw8_all, [0, 25, 50, 75, 100])

    for label, idx in [("15m (900s)", 2), ("20m (1200s)", 3), ("25m (1500s)", 4)]:
        diffs = []
        weights = []
        n_c_tot, n_n_tot = 0, 0
        for q_i in range(4):
            lo, hi = qs[q_i], qs[q_i + 1] + (1 if q_i == 3 else 0)
            c_gains = [x[idx] - x[1] for x in rows if x[0] == "early_cultist" and lo <= x[1] < hi and x[idx] is not None]
            n_gains = [x[idx] - x[1] for x in rows if x[0] == "no_cultist" and lo <= x[1] < hi and x[idx] is not None]
            if len(c_gains) >= 20 and len(n_gains) >= 20:
                diffs.append(float(np.mean(c_gains) - np.mean(n_gains)))
                weights.append((len(c_gains) * len(n_gains)) / (len(c_gains) + len(n_gains)))
                n_c_tot += len(c_gains)
                n_n_tot += len(n_gains)
        matched_diff = float(np.sum(np.array(diffs) * np.array(weights)) / np.sum(weights))
        print(f"  8m -> {label:<12}: Early Cultist (n={n_c_tot}) vs No Cultist (n={n_n_tot}) matched NW gain = {matched_diff:+.0f} souls")


if __name__ == "__main__":
    main()