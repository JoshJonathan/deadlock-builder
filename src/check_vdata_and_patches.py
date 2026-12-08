from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
CACHE_PATH = DATA_DIR / "phantom_billy_matches.parquet"
BILLY_HERO_ID = 72

CULPRIT_ITEMS = [
    "Fury Trance",
    "Warp Stone",
    "Metal Skin",
    "Glass Cannon",
    "Blood Tribute",
    "Hollow Point",
    "Active Reload",
    "Kinetic Dash",
    "Guardian Ward",
    "Fortitude",
    "Bullet Resilience",
    "Spirit Resilience",
    "Battle Vest",
    "Crushing Fists",
    "Juggernaut",
    "Spirit Snatch",
    "Lifestrike",
    "Cultist Sacrifice",
]


def main() -> None:
    items_raw = json.loads((ASSETS_DIR / "items.json").read_text(encoding="utf-8"))
    shop_by_name = {
        str(i["name"]): i
        for i in items_raw
        if isinstance(i, dict) and i.get("type") == "upgrade" and int(i.get("item_tier") or 99) <= 4
    }

    print("=" * 78)
    print("1. INSPECTING TOOLTIP_SECTIONS STRUCTURE (INNATE vs PASSIVE vs ACTIVE)")
    print("=" * 78)
    sample = shop_by_name["Fury Trance"]
    print("Top-level keys on Fury Trance:", list(sample.keys()))
    print("tooltip_sections on Fury Trance:")
    print(json.dumps(sample.get("tooltip_sections"), indent=2)[:1800])

    print("\n--- Section breakdown across culprit items ---")
    for name in CULPRIT_ITEMS:
        it = shop_by_name.get(name)
        if not it:
            continue
        sections = it.get("tooltip_sections") or []
        summary = []
        for s in sections:
            stype = s.get("section_type", "unknown")
            attrs = s.get("section_attributes") or []
            pnames = []
            for a in attrs:
                for key in ("properties", "important_properties", "elevated_properties"):
                    for p in a.get(key) or []:
                        if isinstance(p, dict):
                            pnames.append(p.get("important_property") or p.get("property") or str(p))
                        else:
                            pnames.append(str(p))
            summary.append(f"{stype}:{pnames}")
        print(f"  {name:<20} -> " + " | ".join(summary))

    # --- PART 2: PATCH DRIFT CHECK (Nov 26-29 vs Nov 30+) ---
    print("\n" + "=" * 78)
    print("2. PATCH STABILITY CHECK: Nov 26-29 vs Nov 30+ (Phantom+ Billy)")
    print("=" * 78)
    df = pl.read_parquet(CACHE_PATH).filter(pl.col("hero_id") == BILLY_HERO_ID)
    shop_by_id = {int(v["id"]): v["name"] for v in shop_by_name.values()}

    pre_n, post_n = 0, 0
    pre_w, post_w = 0, 0
    item_pre: dict[str, list[int]] = defaultdict(list)
    item_post: dict[str, list[int]] = defaultdict(list)

    for row in df.iter_rows(named=True):
        is_post = str(row["start_time"]) >= "2026-11-30"
        won = 1 if row["won"] else 0
        if is_post:
            post_n += 1
            post_w += won
        else:
            pre_n += 1
            pre_w += won

        seen = set()
        for iid in row["items_item_id"] or []:
            nm = shop_by_id.get(int(iid))
            if nm and nm not in seen:
                seen.add(nm)
                (item_post if is_post else item_pre)[nm].append(won)

    print(f"Nov 26-29: n={pre_n}, Billy WR={pre_w/max(pre_n,1):.2%}")
    print(f"Nov 30+  : n={post_n}, Billy WR={post_w/max(post_n,1):.2%}")

    print(f"\n{'Item':<22} {'PrePick':>7} {'PostPick':>8} {'PickΔ':>7} {'PreWR':>7} {'PostWR':>7} {'WRΔ':>7} {'z-stat':>7}")
    print("-" * 76)
    tracked = sorted(
        shop_by_name.keys(),
        key=lambda n: len(item_pre[n]) + len(item_post[n]),
        reverse=True,
    )[:25]
    for nm in tracked:
        a, b = item_pre[nm], item_post[nm]
        if len(a) < 50 or len(b) < 50:
            continue
        p1, p2 = len(a) / pre_n, len(b) / post_n
        w1, w2 = float(np.mean(a)), float(np.mean(b))
        se = float(np.sqrt(w1 * (1 - w1) / len(a) + w2 * (1 - w2) / len(b)))
        z = (w2 - w1) / max(se, 1e-6)
        print(f"{nm:<22} {p1:>6.1%} {p2:>7.1%} {p2-p1:>+6.1%} {w1:>6.1%} {w2:>6.1%} {w2-w1:>+6.1%} {z:>+6.2f}")


if __name__ == "__main__":
    main()