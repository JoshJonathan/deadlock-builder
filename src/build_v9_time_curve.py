from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
CACHE_PATH = DATA_DIR / "phantom_billy_matches.parquet"
OUT_PATH = DATA_DIR / "v9_train_time_curve.json"

BILLY_HERO_ID = 72
DEFAULT_TRAIN_CUTOFF_UTC = "2026-12-10T00:00:00Z"


def utc_timestamp_expr(df: pl.DataFrame, col: str = "start_time") -> pl.Expr:
    dtype = df.schema[col]
    if isinstance(dtype, pl.Datetime):
        if dtype.time_zone is None:
            return pl.col(col).dt.replace_time_zone("UTC")
        return pl.col(col).dt.convert_time_zone("UTC")
    return pl.from_epoch(pl.col(col), time_unit="s").dt.replace_time_zone("UTC")


def load_train_billy_df(
    parquet_path: Path,
    cutoff_utc: str | None = DEFAULT_TRAIN_CUTOFF_UTC,
    legacy_60pct: bool = False,
) -> tuple[pl.DataFrame, dict[str, Any]]:
    df = pl.read_parquet(parquet_path)
    ts_utc = utc_timestamp_expr(df, "start_time")
    billy_df = df.filter(pl.col("hero_id") == BILLY_HERO_ID).with_columns(ts_utc.alias("_start_utc"))

    if legacy_60pct:
        billy_df = billy_df.sort(["_start_utc", "match_id"])
        n_train = int(billy_df.height * 0.60)
        train_df = billy_df.head(n_train)
        split_meta = {"split_mode": "legacy_60pct"}
    else:
        assert cutoff_utc is not None
        cutoff_dt = datetime.fromisoformat(cutoff_utc.replace("Z", "+00:00")).astimezone(timezone.utc)
        train_df = billy_df.filter(pl.col("_start_utc") < pl.lit(cutoff_dt))
        split_meta = {"train_cutoff_utc": cutoff_utc}

    return train_df, split_meta


def interp_nw(ts: list[int] | None, nws: list[Any] | None, target_s: int) -> float | None:
    if not ts or not nws:
        return None
    pts = [(float(t), float(v)) for t, v in zip(ts, nws) if t is not None and v is not None]
    if not pts:
        return None
    if pts[0][0] > 0.0:
        pts.insert(0, (0.0, 0.0))
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    if target_s <= xs[-1]:
        return float(np.interp(float(target_s), xs, ys))
    return ys[-1]


def owned_shopable_count_at(row: dict[str, Any], t_s: int, valid_ids: set[int]) -> int:
    iids = row.get("items_item_id") or []
    bts = row.get("items_game_time_s") or []
    sts = row.get("items_sold_time_s") or []
    seen: set[int] = set()
    for idx, iid in enumerate(iids):
        ii = int(iid)
        if ii not in valid_ids:
            continue
        bt = int(bts[idx]) if idx < len(bts) and bts[idx] is not None else 0
        st = int(sts[idx]) if idx < len(sts) and sts[idx] is not None else 0
        if bt <= t_s and (st == 0 or st > t_s):
            seen.add(ii)
    return len(seen)


def build_time_curve(
    train_df: pl.DataFrame,
    shop_ids: set[int],
    max_min: int = 42,
    split_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    rows = list(train_df.iter_rows(named=True))
    n_train = len(rows)
    if n_train == 0:
        raise RuntimeError("No Train Billy matches found before cutoff.")

    minutes_out: list[dict[str, Any]] = []
    prev_nw = 0.0

    for m in range(1, max_min + 1):
        t_s = m * 60
        elig = [r for r in rows if int(r["duration_s"]) >= t_s]
        n_el = len(elig)
        p_reach = n_el / n_train
        nws = [v for r in elig if (v := interp_nw(r.get("stats_time_stamp_s"), r.get("stats_net_worth"), t_s)) is not None]
        med_nw = float(np.median(nws)) if nws else prev_nw
        spm = med_nw - prev_nw
        prev_nw = med_nw

        counts = [owned_shopable_count_at(r, t_s, shop_ids) for r in elig]
        denom = max(n_el, 1)
        minutes_out.append({
            "min": m,
            "p_reach": round(p_reach, 4),
            "med_nw": round(med_nw, 1),
            "spm": round(spm, 1),
            "p_s9": round(sum(1 for c in counts if c >= 9) / denom, 4),
            "p_s10": round(sum(1 for c in counts if c >= 10) / denom, 4),
            "p_s11": round(sum(1 for c in counts if c >= 11) / denom, 4),
            "p_s12": round(sum(1 for c in counts if c >= 12) / denom, 4),
        })

    payload: dict[str, Any] = {"n_train": n_train}
    if split_meta:
        payload.update(split_meta)
    payload["minutes"] = minutes_out
    return payload


def main() -> None:
    ap = argparse.ArgumentParser(description="Build leak-free Train-only v9_train_time_curve.json")
    ap.add_argument("--train-cutoff-utc", type=str, default=DEFAULT_TRAIN_CUTOFF_UTC, help="Strict UTC upper bound (Train < cutoff)")
    ap.add_argument("--legacy-60pct", action="store_true", help="Reproduce legacy chronological 60% Train split for parity verification")
    ap.add_argument("--verify-only", type=str, default=None, help="Compare generated curve against existing JSON without writing")
    ap.add_argument("--out", type=str, default=str(OUT_PATH))
    args = ap.parse_args()

    items_raw = json.loads((ASSETS_DIR / "items.json").read_text(encoding="utf-8"))
    shop_ids = {
        int(i["id"])
        for i in items_raw
        if isinstance(i, dict)
        and i.get("type") == "upgrade"
        and int(i.get("item_tier") or 99) <= 4
        and i.get("shopable", True)
    }

    train_df, split_meta = load_train_billy_df(
        CACHE_PATH,
        cutoff_utc=None if args.legacy_60pct else args.train_cutoff_utc,
        legacy_60pct=args.legacy_60pct,
    )
    payload = build_time_curve(train_df, shop_ids, max_min=42, split_meta=split_meta)

    if args.verify_only:
        ref = json.loads(Path(args.verify_only).read_text(encoding="utf-8"))
        assert payload["n_train"] == ref["n_train"], f"n_train mismatch: {payload['n_train']} vs {ref['n_train']}"
        max_diffs: dict[str, float] = {}
        for gen_r, ref_r in zip(payload["minutes"], ref["minutes"]):
            assert gen_r["min"] == ref_r["min"]
            for k in ("p_reach", "med_nw", "spm", "p_s9", "p_s10", "p_s11", "p_s12"):
                d = abs(float(gen_r[k]) - float(ref_r[k]))
                max_diffs[k] = max(max_diffs.get(k, 0.0), d)
        print(f"VERIFICATION against {args.verify_only} (n_train={payload['n_train']}):")
        for k, d in max_diffs.items():
            print(f"  max |diff| {k:<8} = {d:.6f}")
        return

    out_path = Path(args.out)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote Train-only time curve ({payload['n_train']:,} matches, {split_meta}) -> {out_path}")


if __name__ == "__main__":
    main()
