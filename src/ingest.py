from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import duckdb
import httpx

API_BASE = "https://api.deadlock-api.com"
DATA_BASE = "https://data.deadlock-api.com"
MANIFEST_URL = f"{DATA_BASE}/v1/manifest.json"

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

BILLY_HERO_ID = 72
DEFAULT_MAX_CLIENT_VERSION = 6913
KNOWN_COSMETIC_MODIFIERS = {
    "modifier_citadel_viewing_fireplace",
    "modifier_hideout_snow_run",
}

ASSET_ENDPOINTS = {
    "client_versions": "/v1/assets/client-versions",
    "heroes": "/v1/assets/heroes",
    "items": "/v1/assets/items",
    "ranks": "/v1/assets/ranks",
    "modifiers": "/v1/assets/modifiers",
}


def natural_sort_key(text: str) -> list[tuple[int, Any]]:
    return [(0, int(tok)) if tok.isdigit() else (1, tok.lower()) for tok in re.split(r"(\d+)", text)]


def fetch_json(client: httpx.Client, url: str) -> Any:
    resp = client.get(url, follow_redirects=True)
    resp.raise_for_status()
    return resp.json()


def collect_parquet_urls(obj: Any, base_url: str) -> list[str]:
    """Recursively collect .parquet URLs from a manifest table entry."""
    urls: list[str] = []
    if isinstance(obj, str):
        if ".parquet" in obj:
            urls.append(obj if obj.startswith("http") else urljoin(base_url + "/", obj.lstrip("/")))
    elif isinstance(obj, list):
        for item in obj:
            urls.extend(collect_parquet_urls(item, base_url))
    elif isinstance(obj, dict):
        for val in obj.values():
            urls.extend(collect_parquet_urls(val, base_url))
    return sorted(set(urls), key=natural_sort_key)


def extract_manifest_tables(manifest: Any) -> dict[str, list[str]]:
    """Normalize manifest structure into {table_name: [naturally_sorted_parquet_urls]}."""
    tables: dict[str, list[str]] = {}
    if not isinstance(manifest, dict):
        return tables

    raw_tables = manifest.get("tables", manifest)
    if isinstance(raw_tables, dict):
        for name, entry in raw_tables.items():
            urls = collect_parquet_urls(entry, DATA_BASE)
            if urls:
                tables[name] = urls
    elif isinstance(raw_tables, list):
        for entry in raw_tables:
            if isinstance(entry, dict):
                name = str(entry.get("name") or entry.get("table") or "unknown")
                urls = collect_parquet_urls(entry, DATA_BASE)
                if urls:
                    tables[name] = urls
    return tables


def _index_by_id(seq: Any) -> dict[str, dict[str, Any]]:
    if not isinstance(seq, list):
        return {}
    return {
        str(x.get("id", x.get("class_name", idx))): x
        for idx, x in enumerate(seq)
        if isinstance(x, dict)
    }


def check_patch_drift(live_assets: dict[str, Any], max_client_version: int = DEFAULT_MAX_CLIENT_VERSION) -> tuple[bool, list[str]]:
    """Read-only guard comparing live API assets against local data/assets/ before any write."""
    reasons: list[str] = []
    live_vers = live_assets["client_versions"]
    live_latest = live_vers[-1] if isinstance(live_vers, list) and live_vers else live_vers
    print(f"\n=== PATCH-DRIFT GUARD (max_client_version={max_client_version}) ===")
    print(f"  Live latest client_version: {live_latest}")

    try:
        if int(live_latest) > max_client_version:
            reasons.append(f"live client_version {live_latest} > {max_client_version}")
    except Exception:
        reasons.append(f"unparseable client_version: {live_latest!r}")

    local_files_present = all((ASSETS_DIR / f"{k}.json").exists() for k in ASSET_ENDPOINTS)
    if not local_files_present:
        print("  Local data/assets/ incomplete; skipping local diff comparison.")
        return (len(reasons) == 0), reasons

    local = {k: json.loads((ASSETS_DIR / f"{k}.json").read_text(encoding="utf-8")) for k in ASSET_ENDPOINTS}
    loc_vers = local["client_versions"]
    loc_latest = loc_vers[-1] if isinstance(loc_vers, list) and loc_vers else loc_vers
    print(f"  Local latest client_version: {loc_latest}")

    loc_h, live_h = _index_by_id(local["heroes"]), _index_by_id(live_assets["heroes"])
    h_diffs = [k for k in set(loc_h) | set(live_h) if loc_h.get(k) != live_h.get(k)]
    print(f"  heroes.json diffs   : {len(h_diffs)} (Billy id={BILLY_HERO_ID} equal={loc_h.get(str(BILLY_HERO_ID)) == live_h.get(str(BILLY_HERO_ID))})")
    if h_diffs:
        reasons.append(f"heroes.json changed ({len(h_diffs)} diffs)")

    loc_i, live_i = _index_by_id(local["items"]), _index_by_id(live_assets["items"])
    kit_diffs, upg_diffs, other_diffs = [], [], []
    for k in sorted(set(loc_i) | set(live_i), key=natural_sort_key):
        a, b = loc_i.get(k), live_i.get(k)
        if a == b:
            continue
        ref = b or a
        label = f"{k}:{ref.get('name', ref.get('class_name'))}"
        if ref.get("hero") == BILLY_HERO_ID:
            kit_diffs.append(label)
        elif ref.get("type") == "upgrade":
            upg_diffs.append(label)
        else:
            other_diffs.append(label)
    print(f"  items.json diffs    : billy_kit={kit_diffs} | upgrades={upg_diffs} | other={other_diffs}")
    if kit_diffs or upg_diffs:
        reasons.append(f"Billy/shop upgrade diffs detected (kit={kit_diffs}, upg={upg_diffs})")

    ranks_equal = local["ranks"] == live_assets["ranks"]
    print(f"  ranks.json equal    : {ranks_equal}")
    if not ranks_equal:
        reasons.append("ranks.json changed")

    loc_m, live_m = _index_by_id(local["modifiers"]), _index_by_id(live_assets["modifiers"])
    m_added = sorted([live_m[k].get("class_name", k) for k in set(live_m) - set(loc_m)])
    m_removed = sorted([loc_m[k].get("class_name", k) for k in set(loc_m) - set(live_m)])
    m_changed = sorted([live_m[k].get("class_name", k) for k in set(loc_m) & set(live_m) if loc_m[k] != live_m[k]])
    unexpected_mods = (set(m_added) - KNOWN_COSMETIC_MODIFIERS) | set(m_removed) | set(m_changed)
    print(f"  modifiers.json diffs: added={m_added} | removed={m_removed} | changed={m_changed}")
    if unexpected_mods:
        reasons.append(f"unexpected modifiers diffs: {sorted(unexpected_mods)}")

    ok = len(reasons) == 0
    print("  GUARD VERDICT       :", "CLEAN" if ok else "BLOCKED -> " + "; ".join(reasons))
    return ok, reasons


def inspect_assets(assets: dict[str, Any]) -> None:
    versions = assets["client_versions"]
    latest_version = versions[-1] if isinstance(versions, list) and versions else versions
    oldest_version = versions[0] if isinstance(versions, list) and versions else versions
    print(f"\n=== PATCH / CLIENT VERSION ===\nLatest: {latest_version} (oldest in list: {oldest_version})")

    print("\n=== RANKS ===")
    ranks = assets["ranks"]
    if isinstance(ranks, list):
        for r in ranks:
            tier = r.get("tier")
            name = r.get("name")
            badge_min = tier * 10 + 1 if isinstance(tier, int) else None
            print(f"  tier={tier:<2} | name={name:<12} | subrank_I_code={badge_min}")

    heroes = assets["heroes"]
    billy = next(
        (h for h in heroes if isinstance(h, dict) and "billy" in str(h.get("name", "")).lower()),
        None,
    )
    print("\n=== TARGET HERO: BILLY ===")
    if not billy:
        print("  WARNING: 'Billy' not found by name.")
        return

    billy_id = billy.get("id")
    print(f"  id={billy_id} | name={billy.get('name')} | class_name={billy.get('class_name')}")
    if "starting_stats" in billy:
        print(f"  starting_stats keys: {list(billy['starting_stats'].keys())}")

    items = assets["items"]
    billy_items = [i for i in items if isinstance(i, dict) and i.get("hero") == billy_id]
    print(f"  kit items ({len(billy_items)}):")
    for it in billy_items:
        print(f"    id={it.get('id')} | type={it.get('type')} | name={it.get('name')} | class={it.get('class_name')}")

    upgrades = [i for i in items if isinstance(i, dict) and i.get("type") == "upgrade" and i.get("shopable", True)]
    slot_counts: dict[str, int] = {}
    tier_counts: dict[Any, int] = {}
    for u in upgrades:
        slot = str(u.get("item_slot_type"))
        tier = u.get("item_tier")
        slot_counts[slot] = slot_counts.get(slot, 0) + 1
        tier_counts[tier] = tier_counts.get(tier, 0) + 1

    print("\n=== SHOP UPGRADES SUMMARY ===")
    print(f"  total upgrades: {len(upgrades)}")
    print(f"  by slot: {slot_counts}")
    print(f"  by tier: {dict(sorted(tier_counts.items(), key=lambda kv: str(kv[0])))}")


def inspect_parquet_schemas(manifest: Any, describe_remote: bool = True) -> None:
    print("\n=== DATA LAKE MANIFEST ===")
    if isinstance(manifest, dict):
        print(f"  version: {manifest.get('version')} | top-level keys: {list(manifest.keys())}")
        if "views" in manifest:
            views = manifest["views"]
            view_names = list(views.keys()) if isinstance(views, dict) else [
                v.get("name") if isinstance(v, dict) else str(v) for v in views
            ]
            print(f"  views ({len(view_names)}): {view_names}")

    tables = extract_manifest_tables(manifest)
    print(f"  parquet tables discovered ({len(tables)}):")
    for tname, urls in tables.items():
        base_urls = [u for u in urls if "part-" in u.lower()]
        delta_urls = [u for u in urls if "/delta/" in u.lower()]
        newest = delta_urls[-1] if delta_urls else urls[-1]
        print(f"    - {tname}: {len(urls)} files (base={len(base_urls)}, delta={len(delta_urls)} | latest: {newest})")

    if not tables or not describe_remote:
        return

    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")

    targets = [t for t in tables if any(k in t.lower() for k in ("match_info", "match_player"))]
    for tname in targets[:2]:
        urls = tables[tname]
        base_urls = [u for u in urls if "part-" in u.lower()]
        sample_url = base_urls[-1] if base_urls else urls[-1]
        print(f"\n=== SCHEMA: {tname} (from newest base partition) ===")
        print(f"  URL: {sample_url}")
        rows = con.execute(f"DESCRIBE SELECT * FROM read_parquet('{sample_url}')").fetchall()
        for col_name, col_type, *_ in rows:
            print(f"    {col_name:<32} {col_type}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Patch-guarded Deadlock asset & manifest ingestion")
    ap.add_argument("--check-only", action="store_true", help="Run read-only live patch-drift guard without writing files")
    ap.add_argument("--manifest-only", action="store_true", help="Verify patch-drift guard and refresh data/manifest.json only (preserve local data/assets/)")
    ap.add_argument("--max-client-version", type=int, default=DEFAULT_MAX_CLIENT_VERSION, help="Abort if live client_version exceeds this value")
    ap.add_argument("--allow-gameplay-drift", action="store_true", help="Override patch-drift guard (use only for intentional new-patch migration)")
    ap.add_argument("--skip-schema-describe", action="store_true", help="Skip remote DuckDB DESCRIBE probe")
    args = ap.parse_args()

    with httpx.Client(timeout=30.0, headers={"User-Agent": "deadlock-personal-builder/0.1"}) as client:
        live_assets: dict[str, Any] = {}
        for name, path in ASSET_ENDPOINTS.items():
            url = f"{API_BASE}{path}"
            print(f"Fetching {url} ...")
            live_assets[name] = fetch_json(client, url)

        ok, reasons = check_patch_drift(live_assets, max_client_version=args.max_client_version)
        if not ok and not args.allow_gameplay_drift:
            print(f"\nABORTED: Patch-drift guard triggered ({'; '.join(reasons)}). Zero files written.", file=sys.stderr)
            sys.exit(2)

        print(f"\nFetching {MANIFEST_URL} ...")
        manifest = fetch_json(client, MANIFEST_URL)

        if args.check_only:
            inspect_parquet_schemas(manifest, describe_remote=not args.skip_schema_describe)
            print("\nCheck-only complete. Zero files written.")
            return

        if not args.manifest_only:
            for name, data in live_assets.items():
                (ASSETS_DIR / f"{name}.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
            inspect_assets(live_assets)
        else:
            print("\n--manifest-only active: preserving local data/assets/ untouched.")

        (DATA_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        print(f"Updated {DATA_DIR / 'manifest.json'}")
        inspect_parquet_schemas(manifest, describe_remote=not args.skip_schema_describe)


if __name__ == "__main__":
    main()
