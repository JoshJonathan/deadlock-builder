from __future__ import annotations

import json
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

ASSET_ENDPOINTS = {
    "client_versions": "/v1/assets/client-versions",
    "heroes": "/v1/assets/heroes",
    "items": "/v1/assets/items",
    "ranks": "/v1/assets/ranks",
    "modifiers": "/v1/assets/modifiers",
}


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
    return urls


def extract_manifest_tables(manifest: Any) -> dict[str, list[str]]:
    """Normalize manifest structure into {table_name: [parquet_urls]}."""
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


def inspect_assets(assets: dict[str, Any]) -> None:
    versions = assets["client_versions"]
    latest_version = versions[0] if isinstance(versions, list) and versions else versions
    print(f"\n=== PATCH / CLIENT VERSION ===\nLatest: {latest_version}")

    # Ranks check
    print("\n=== RANKS ===")
    ranks = assets["ranks"]
    if isinstance(ranks, list):
        for r in ranks:
            tier = r.get("tier")
            name = r.get("name")
            badge_min = tier * 10 + 1 if isinstance(tier, int) else None
            print(f"  tier={tier:<2} | name={name:<12} | subrank_I_code={badge_min}")

    # Billy hero check
    heroes = assets["heroes"]
    billy = next(
        (h for h in heroes if isinstance(h, dict) and "billy" in str(h.get("name", "")).lower()),
        None,
    )
    print("\n=== TARGET HERO: BILLY ===")
    if not billy:
        print("  WARNING: 'Billy' not found by name. Available hero names:")
        print(" ", [h.get("name") for h in heroes if isinstance(h, dict)])
        return

    billy_id = billy.get("id")
    print(f"  id={billy_id} | name={billy.get('name')} | class_name={billy.get('class_name')}")
    if "starting_stats" in billy:
        print(f"  starting_stats keys: {list(billy['starting_stats'].keys())}")

    # Billy abilities/weapons & shop upgrades summary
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

    print(f"\n=== SHOP UPGRADES SUMMARY ===")
    print(f"  total upgrades: {len(upgrades)}")
    print(f"  by slot: {slot_counts}")
    print(f"  by tier: {dict(sorted(tier_counts.items(), key=lambda kv: str(kv[0])))}")


def inspect_parquet_schemas(manifest: Any) -> None:
    print("\n=== DATA LAKE MANIFEST ===")
    if isinstance(manifest, dict):
        print(f"  top-level keys: {list(manifest.keys())}")
        if "views" in manifest:
            views = manifest["views"]
            view_names = list(views.keys()) if isinstance(views, dict) else [
                v.get("name") if isinstance(v, dict) else str(v) for v in views
            ]
            print(f"  views ({len(view_names)}): {view_names}")

    tables = extract_manifest_tables(manifest)
    print(f"  parquet tables discovered ({len(tables)}):")
    for tname, urls in tables.items():
        print(f"    - {tname}: {len(urls)} files (latest: {urls[-1]})")

    if not tables:
        print("  NOTE: No parquet URLs auto-detected; check data/manifest.json structure.")
        return

    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")

    targets = [t for t in tables if any(k in t.lower() for k in ("match_info", "match_player"))]
    for tname in targets[:2]:
        sample_url = tables[tname][-1]
        print(f"\n=== SCHEMA: {tname} (from newest file) ===")
        print(f"  URL: {sample_url}")
        rows = con.execute(f"DESCRIBE SELECT * FROM read_parquet('{sample_url}')").fetchall()
        for col_name, col_type, *_ in rows:
            print(f"    {col_name:<32} {col_type}")


def main() -> None:
    with httpx.Client(timeout=30.0, headers={"User-Agent": "deadlock-personal-builder/0.1"}) as client:
        assets: dict[str, Any] = {}
        for name, path in ASSET_ENDPOINTS.items():
            url = f"{API_BASE}{path}"
            print(f"Fetching {url} ...")
            data = fetch_json(client, url)
            assets[name] = data
            (ASSETS_DIR / f"{name}.json").write_text(json.dumps(data, indent=2), encoding="utf-8")

        inspect_assets(assets)

        print(f"\nFetching {MANIFEST_URL} ...")
        manifest = fetch_json(client, MANIFEST_URL)
        (DATA_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        inspect_parquet_schemas(manifest)


if __name__ == "__main__":
    main()