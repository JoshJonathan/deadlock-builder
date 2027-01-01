from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import duckdb
import numpy as np
import polars as pl
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

DATA_BASE = "https://data.deadlock-api.com"
DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
CACHE_PATH = DATA_DIR / "phantom_billy_matches.parquet"

BILLY_HERO_ID = 72
PHANTOM_I_BADGE = 91
CUTOFF_DATE_UTC = "2026-11-26 00:00:00+00"
MINOR_PATCH_UTC = "2026-11-30 00:00:00+00"
DEFAULT_TRAIN_CUTOFF_UTC = "2026-12-10T00:00:00Z"

COUNTER_ITEM_KEYWORDS = [
    "Healbane",
    "Decay",
    "Toxic Bullets",
    "Curse",
    "Knockdown",
    "Slowing Hex",
    "Debuff Remover",
    "Silencer",
    "Unstoppable",
    "Metal Skin",
    "Warp Stone",
    "Phantom Strike",
    "Spirit Resilience",
    "Bullet Resilience",
]


def natural_sort_key(text: str) -> list[tuple[int, Any]]:
    return [(0, int(tok)) if tok.isdigit() else (1, tok.lower()) for tok in re.split(r"(\d+)", text)]


def utc_timestamp_expr(df: pl.DataFrame, col: str = "start_time") -> pl.Expr:
    dtype = df.schema[col]
    if isinstance(dtype, pl.Datetime):
        if dtype.time_zone is None:
            return pl.col(col).dt.replace_time_zone("UTC")
        return pl.col(col).dt.convert_time_zone("UTC")
    return pl.from_epoch(pl.col(col), time_unit="s").dt.replace_time_zone("UTC")


def parse_utc_iso(ts_str: str) -> datetime:
    return datetime.fromisoformat(ts_str.replace("Z", "+00:00")).astimezone(timezone.utc)


def load_assets() -> tuple[dict[int, dict[str, Any]], dict[int, dict[str, Any]]]:
    heroes_raw = json.loads((ASSETS_DIR / "heroes.json").read_text(encoding="utf-8"))
    items_raw = json.loads((ASSETS_DIR / "items.json").read_text(encoding="utf-8"))
    heroes = {int(h["id"]): h for h in heroes_raw if isinstance(h, dict) and "id" in h}
    items = {int(i["id"]): i for i in items_raw if isinstance(i, dict) and "id" in i}
    return heroes, items


def collect_match_player_urls(manifest: dict[str, Any]) -> list[str]:
    urls: list[str] = []

    def walk(obj: Any) -> None:
        if isinstance(obj, str) and ".parquet" in obj:
            urls.append(obj if obj.startswith("http") else urljoin(DATA_BASE + "/", obj.lstrip("/")))
        elif isinstance(obj, list):
            for x in obj:
                walk(x)
        elif isinstance(obj, dict):
            for v in obj.values():
                walk(v)

    raw_tables = manifest.get("tables", manifest)
    if isinstance(raw_tables, dict) and "match_player" in raw_tables:
        walk(raw_tables["match_player"])
    elif isinstance(raw_tables, list):
        for entry in raw_tables:
            if isinstance(entry, dict) and entry.get("name") == "match_player":
                walk(entry)
    return sorted(set(urls), key=natural_sort_key)


def group_by_partition(urls: list[str]) -> list[tuple[str, list[str]]]:
    groups: dict[str, list[str]] = defaultdict(list)
    for u in urls:
        parent = u.rsplit("/", 1)[0]
        groups[parent].append(u)

    def sort_key(item: tuple[str, list[str]]) -> tuple[int, int, int, list[tuple[int, Any]]]:
        path = item[0]
        p_low = path.lower()
        m_gen = re.search(r"/g(\d+)/", p_low)
        gen_num = int(m_gen.group(1)) if m_gen else -1
        if "/delta" in p_low:
            tier = 2
        elif "/residual" in p_low:
            tier = 1
        else:
            tier = 0
        m_part = re.search(r"part-(\d+)", p_low)
        part_num = int(m_part.group(1)) if m_part else -1
        return (gen_num, tier, part_num, natural_sort_key(path))

    ordered = sorted(groups.items(), key=sort_key, reverse=True)
    return [(parent, sorted(u_list, key=natural_sort_key)) for parent, u_list in ordered]


def sql_url_list(urls: list[str]) -> str:
    escaped = [u.replace("'", "''") for u in urls]
    return "[" + ", ".join(f"'{u}'" for u in escaped) + "]"


def extract_phantom_billy_matches(max_partitions: int = 60, target_matches: int = 3000) -> pl.DataFrame:
    manifest = json.loads((DATA_DIR / "manifest.json").read_text(encoding="utf-8"))
    all_urls = collect_match_player_urls(manifest)
    partitions = group_by_partition(all_urls)

    print(f"Found {len(all_urls)} match_player files across {len(partitions)} partitions.")
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    con.execute("SET threads TO 8;")

    base_parts = [p for p in partitions if "part-" in p[0].lower()]
    chronological = False
    if len(base_parts) >= 2:
        newest_dir, newest_urls = base_parts[0]
        mid_dir, mid_urls = base_parts[min(len(base_parts) // 2, len(base_parts) - 1)]
        n_min, n_max = con.execute(
            f"SELECT MIN(start_time), MAX(start_time) FROM read_parquet('{newest_urls[-1]}')"
        ).fetchall()[0]
        m_min, m_max, m_before_cutoff = con.execute(
            f"SELECT MIN(start_time), MAX(start_time), MAX(start_time) < TIMESTAMPTZ '{CUTOFF_DATE_UTC}' FROM read_parquet('{mid_urls[-1]}')"
        ).fetchall()[0]
        print(f"Probe newest ({newest_dir.rsplit('/', 1)[-1]}): {n_min} .. {n_max}")
        print(f"Probe middle ({mid_dir.rsplit('/', 1)[-1]}): {m_min} .. {m_max}")
        chronological = (n_min is not None and m_max is not None and n_min >= m_max) or bool(m_before_cutoff)
        print(f"Partition layout detected: {'CHRONOLOGICAL' if chronological else 'HASH / MIXED'}")

        modes = con.execute(
            f"""
            SELECT game_mode, match_mode, match_outcome, COUNT(*) AS rows
            FROM read_parquet('{newest_urls[-1]}')
            WHERE start_time >= TIMESTAMPTZ '{CUTOFF_DATE_UTC}'
            GROUP BY 1, 2, 3
            ORDER BY rows DESC
            LIMIT 10
            """
        ).fetchall()
        print("Mode/outcome sample in newest file:", modes)

    selected_dfs: list[pl.DataFrame] = []
    seen_matches: set[int] = set()
    scanned = 0

    for part_dir, urls in partitions:
        if scanned >= max_partitions:
            print(f"WARNING: Reached max_partitions={max_partitions} before chronological cutoff stop.")
            break
        label = part_dir.split("/match_player/")[-1] if "/match_player/" in part_dir else part_dir

        if chronological and "/delta" not in part_dir.lower() and "/residual" not in part_dir.lower():
            p_max, is_older = con.execute(
                f"SELECT MAX(start_time), MAX(start_time) < TIMESTAMPTZ '{CUTOFF_DATE_UTC}' FROM read_parquet({sql_url_list([urls[-1]])})"
            ).fetchall()[0]
            if is_older:
                print(f"Stopping at {label}: max start_time ({p_max}) precedes {CUTOFF_DATE_UTC}.")
                break

        scanned += 1
        print(f"[{scanned}] Querying {label} ({len(urls)} files)...")
        query = f"""
        WITH raw_slice AS (
            SELECT
                match_id,
                start_time,
                duration_s,
                match_mode,
                game_mode,
                COALESCE(average_badge, CAST((average_badge_team0 + average_badge_team1) / 2 AS UINTEGER)) AS avg_badge,
                average_badge_team0,
                average_badge_team1,
                winning_team,
                match_outcome,
                account_id,
                player_slot,
                team,
                hero_id,
                won,
                kills,
                deaths,
                assists,
                net_worth,
                last_hits,
                denies,
                assigned_lane,
                player_level,
                abandon_match_time_s,
                created_at,
                "items.game_time_s" AS items_game_time_s,
                "items.item_id" AS items_item_id,
                "items.sold_time_s" AS items_sold_time_s,
                "items.imbued_ability_id" AS items_imbued_ability_id,
                "stats.time_stamp_s" AS stats_time_stamp_s,
                "stats.net_worth" AS stats_net_worth,
                "stats.player_damage" AS stats_player_damage,
                "stats.player_damage_taken" AS stats_player_damage_taken,
                "stats.damage_mitigated" AS stats_damage_mitigated,
                "stats.damage_absorbed" AS stats_damage_absorbed,
                "stats.player_healing" AS stats_player_healing,
                "stats.self_healing" AS stats_self_healing,
                "stats.heal_prevented" AS stats_heal_prevented,
                "stats.max_health" AS stats_max_health,
                "stats.weapon_power" AS stats_weapon_power,
                "stats.tech_power" AS stats_tech_power,
                "stats.bullet_kills" AS stats_bullet_kills,
                "stats.melee_kills" AS stats_melee_kills,
                "stats.ability_kills" AS stats_ability_kills,
                "death_details.game_time_s" AS death_game_time_s,
                "death_details.killer_player_slot" AS death_killer_slot,
                "death_details.time_to_kill_s" AS death_ttk_s
            FROM read_parquet({sql_url_list(urls)}, union_by_name=true)
            WHERE start_time >= TIMESTAMPTZ '{CUTOFF_DATE_UTC}'
              AND game_mode = 'Normal'
              AND match_mode IN ('Ranked', 'Unranked')
              AND match_outcome = 'TeamWin'
              AND COALESCE(not_scored, false) = false
              AND COALESCE(low_pri_pool, false) = false
              AND COALESCE(new_player_pool, false) = false
              AND COALESCE(average_badge, CAST((average_badge_team0 + average_badge_team1) / 2 AS UINTEGER)) >= {PHANTOM_I_BADGE}
        ),
        dedup AS (
            SELECT *
            FROM raw_slice
            QUALIFY ROW_NUMBER() OVER (PARTITION BY match_id, player_slot ORDER BY created_at DESC) = 1
        ),
        billy_matches AS (
            SELECT DISTINCT match_id
            FROM dedup
            WHERE hero_id = {BILLY_HERO_ID}
        )
        SELECT d.*
        FROM dedup d
        INNER JOIN billy_matches b ON d.match_id = b.match_id
        """
        chunk = con.sql(query).pl()
        if chunk.height > 0:
            selected_dfs.append(chunk)
            new_ids = set(chunk["match_id"].unique().to_list())
            seen_matches.update(new_ids)
            print(f"    -> +{len(new_ids)} Billy matches (running total: {len(seen_matches)})")
        else:
            print("    -> 0 matching Billy games in this partition")

        if not chronological and len(seen_matches) >= target_matches:
            print(f"Reached target of {target_matches} Phantom+ Billy matches; stopping early.")
            break

    if not selected_dfs:
        raise RuntimeError("No matching Phantom+ Billy matches found. Check mode/date filters.")

    full_df = pl.concat(selected_dfs, how="vertical_relaxed")
    full_df = (
        full_df.with_columns(utc_timestamp_expr(full_df, "start_time").alias("start_time"))
        .sort("created_at", descending=True)
        .unique(subset=["match_id", "player_slot"], keep="first")
    )

    counts = full_df.group_by("match_id").agg(
        pl.len().alias("n_players"),
        pl.col("abandon_match_time_s").fill_null(0).max().alias("max_abandon"),
    )
    valid_ids = counts.filter((pl.col("n_players") == 12) & (pl.col("max_abandon") == 0))["match_id"]
    dropped = counts.height - valid_ids.len()
    full_df = full_df.filter(pl.col("match_id").is_in(valid_ids.implode()))

    assert full_df.height == valid_ids.len() * 12, "Integrity failure: row count != 12 * match_count"
    print(f"\nSaved {valid_ids.len():,} complete, zero-abandon Phantom+ Billy matches to {CACHE_PATH} (dropped {dropped:,} incomplete/abandon).")
    full_df.write_parquet(CACHE_PATH)
    return full_df


def partition_train_and_report_vault_bounds(df: pl.DataFrame, train_cutoff_utc: str) -> pl.DataFrame:
    """Strictly separate Train (< cutoff) from Sealed Vault (>= cutoff). Emits ONLY Vault count & UTC range."""
    cutoff_dt = parse_utc_iso(train_cutoff_utc)
    df_utc = df.with_columns(utc_timestamp_expr(df, "start_time").alias("_start_utc"))

    match_bounds = df_utc.group_by("match_id").agg(
        pl.col("_start_utc").min().alias("start_utc"),
        pl.len().alias("n_rows"),
    )
    bad_rows = match_bounds.filter(pl.col("n_rows") != 12).height
    if bad_rows > 0:
        raise RuntimeError(f"Integrity error: {bad_rows} matches do not have exactly 12 player rows.")

    train_m = match_bounds.filter(pl.col("start_utc") < pl.lit(cutoff_dt))
    vault_m = match_bounds.filter(pl.col("start_utc") >= pl.lit(cutoff_dt))

    def fmt_ts(val: Any) -> str:
        if val is None:
            return "n/a"
        return val.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    print("\n" + "=" * 72)
    print(f"TEMPORAL PARTITION INTEGRITY (EXPLICIT UTC CUTOFF: {train_cutoff_utc})")
    print("=" * 72)
    print(f"Total clean unique matches : {match_bounds.height:,} ({df_utc.height:,} player rows, 0 duplicate match_ids)")
    print(
        f"Train  (<  {train_cutoff_utc}) : {train_m.height:,} matches | "
        f"{fmt_ts(train_m['start_utc'].min())} .. {fmt_ts(train_m['start_utc'].max())}"
    )
    print(
        f"Vault  (>= {train_cutoff_utc}) : {vault_m.height:,} matches | "
        f"{fmt_ts(vault_m['start_utc'].min())} .. {fmt_ts(vault_m['start_utc'].max())} [SEALED - METADATA ONLY]"
    )

    train_df = df_utc.filter(pl.col("_start_utc") < pl.lit(cutoff_dt)).drop("_start_utc")
    return train_df


def last_val(arr: list[Any] | None) -> float:
    if not arr:
        return 0.0
    v = arr[-1]
    return float(v) if v is not None else 0.0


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


def analyze_dataset(
    df: pl.DataFrame,
    heroes: dict[int, dict[str, Any]],
    items: dict[int, dict[str, Any]],
    train_cutoff_utc: str,
) -> None:
    """Runs strictly on Train-only df (Vault already excluded before entering this function)."""
    shop_items = {
        iid: it
        for iid, it in items.items()
        if it.get("type") == "upgrade" and int(it.get("item_tier") or 99) <= 4
    }
    billy_abilities = {
        iid: it.get("name", str(iid))
        for iid, it in items.items()
        if it.get("hero") == BILLY_HERO_ID and it.get("type") == "ability"
    }

    item_cost = {}
    tier_cost_map = {1: 800, 2: 1600, 3: 3200, 4: 6400}
    for iid, it in shop_items.items():
        item_cost[iid] = int(it.get("cost") or tier_cost_map.get(int(it.get("item_tier", 1)), 800))

    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in df.iter_rows(named=True):
        match_groups[int(row["match_id"])].append(row)

    n_matches = len(match_groups)
    billy_rows = [r for rows in match_groups.values() for r in rows if int(r["hero_id"]) == BILLY_HERO_ID]
    billy_wins = sum(1 for r in billy_rows if r["won"])
    nov30_matches = sum(
        1 for rows in match_groups.values() if str(rows[0]["start_time"]) >= MINOR_PATCH_UTC[:10]
    )
    mode_counts = Counter(rows[0]["match_mode"] for rows in match_groups.values())
    durations = [rows[0]["duration_s"] / 60.0 for rows in match_groups.values()]
    badges = [rows[0]["avg_badge"] for rows in match_groups.values()]

    print("\n" + "=" * 72)
    print(f"1. PHANTOM+ BILLY TRAIN OVERVIEW (Train < {train_cutoff_utc} | VAULT EXCLUDED)")
    print("=" * 72)
    print(f"Complete zero-abandon matches : {n_matches} (Nov 30+ subset: {nov30_matches})")
    print(f"Match modes                   : {dict(mode_counts)}")
    print(f"Billy overall win rate        : {billy_wins / max(len(billy_rows), 1):.2%}")
    print(f"Avg lobby badge (91=Ph1)      : median={np.median(badges):.0f}, p75={np.percentile(badges, 75):.0f}, p90={np.percentile(badges, 90):.0f}")
    print(f"Match duration (min)          : median={np.median(durations):.1f}m (p25={np.percentile(durations, 25):.1f}m, p75={np.percentile(durations, 75):.1f}m)")

    enemy_hero_freq: Counter[int] = Counter()
    enemy_hero_wins_vs_billy: Counter[int] = Counter()
    killer_hero_counts: Counter[int] = Counter()
    ttk_by_phase: dict[str, list[float]] = {"0-15m": [], "15-25m": [], "25m+": []}
    enemy_counter_presence: Counter[str] = Counter()
    lobby_features: list[list[float]] = []
    lobby_outcomes: list[int] = []
    purchase_records: list[tuple[int, float, float, int, int]] = []
    billy_buy_counts: Counter[int] = Counter()
    billy_ability_first_max: Counter[str] = Counter()

    for mid, players in match_groups.items():
        billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
        if not billy:
            continue
        b_team = billy["team"]
        allies = [p for p in players if p["team"] == b_team and int(p["hero_id"]) != BILLY_HERO_ID]
        enemies = [p for p in players if p["team"] != b_team]
        slot_to_hero = {int(p["player_slot"]): int(p["hero_id"]) for p in players}

        d_times = billy["death_game_time_s"] or []
        d_killers = billy["death_killer_slot"] or []
        d_ttks = billy["death_ttk_s"] or []
        for dt, ks, ttk in zip(d_times, d_killers, d_ttks):
            if ks in slot_to_hero:
                killer_hero_counts[slot_to_hero[ks]] += 1
            if ttk is not None and 0.1 <= ttk <= 60.0:
                if dt < 900:
                    ttk_by_phase["0-15m"].append(float(ttk))
                elif dt < 1500:
                    ttk_by_phase["15-25m"].append(float(ttk))
                else:
                    ttk_by_phase["25m+"].append(float(ttk))

        e_weapon_spend = 0.0
        e_spirit_spend = 0.0
        e_vit_spend = 0.0
        e_total_heal = 0.0
        e_max_hp_sum = 0.0
        e_bullet_kills = 0.0
        e_ability_kills = 0.0
        counters_seen_this_match: set[str] = set()

        for e in enemies:
            hid = int(e["hero_id"])
            enemy_hero_freq[hid] += 1
            if not billy["won"]:
                enemy_hero_wins_vs_billy[hid] += 1
            e_total_heal += last_val(e["stats_player_healing"])  # player_healing == self + teammate (verified 100.0% Phase 0B-2)
            e_max_hp_sum += last_val(e["stats_max_health"])
            e_bullet_kills += last_val(e["stats_bullet_kills"])
            e_ability_kills += last_val(e["stats_ability_kills"])

            e_iids = e["items_item_id"] or []
            e_solds = e["items_sold_time_s"] or []
            for idx, iid in enumerate(e_iids):
                it = shop_items.get(int(iid))
                if not it:
                    continue
                sold_t = e_solds[idx] if idx < len(e_solds) else 0
                name = str(it.get("name", ""))
                for kw in COUNTER_ITEM_KEYWORDS:
                    if kw.lower() == name.lower():
                        counters_seen_this_match.add(kw)
                if not sold_t:
                    slot = it.get("item_slot_type")
                    c = item_cost.get(int(iid), 0)
                    if slot == "weapon":
                        e_weapon_spend += c
                    elif slot == "spirit":
                        e_spirit_spend += c
                    elif slot == "vitality":
                        e_vit_spend += c

        for kw in counters_seen_this_match:
            enemy_counter_presence[kw] += 1

        ally_max_hp_avg = np.mean([last_val(a["stats_max_health"]) for a in allies]) if allies else 0.0
        ally_frontline_count = sum(1 for a in allies if last_val(a["stats_max_health"]) >= 2800)

        off_spend = max(e_weapon_spend + e_spirit_spend, 1.0)
        e_weapon_share = e_weapon_spend / off_spend
        e_vit_share = e_vit_spend / max(e_weapon_spend + e_spirit_spend + e_vit_spend, 1.0)
        e_heal_per_min = e_total_heal / max(billy["duration_s"] / 60.0, 1.0)
        e_dmg_kill_ratio = e_bullet_kills / max(e_bullet_kills + e_ability_kills, 1.0)

        lobby_features.append([
            e_weapon_share,
            e_vit_share,
            e_heal_per_min,
            e_max_hp_sum / 6.0,
            e_dmg_kill_ratio,
            float(ally_frontline_count),
            float(ally_max_hp_avg),
        ])
        lobby_outcomes.append(1 if billy["won"] else 0)

        b_iids = billy["items_item_id"] or []
        b_times = billy["items_game_time_s"] or []
        b_solds = billy["items_sold_time_s"] or []
        seen_items_for_billy: set[int] = set()
        ability_upgrades: Counter[int] = Counter()

        for idx, iid in enumerate(b_iids):
            iid_int = int(iid)
            t_buy = int(b_times[idx]) if idx < len(b_times) and b_times[idx] is not None else 0
            sold_t = int(b_solds[idx]) if idx < len(b_solds) and b_solds[idx] is not None else 0

            if iid_int in billy_abilities and t_buy > 0:
                ability_upgrades[iid_int] += 1
                if ability_upgrades[iid_int] == 3 and not any(v >= 3 for k, v in ability_upgrades.items() if k != iid_int):
                    billy_ability_first_max[billy_abilities[iid_int]] += 1

            if iid_int not in shop_items or iid_int in seen_items_for_billy:
                continue
            seen_items_for_billy.add(iid_int)
            billy_buy_counts[iid_int] += 1

            ally_nw = sum(val_at_time(p["stats_time_stamp_s"], p["stats_net_worth"], t_buy) for p in players if p["team"] == b_team)
            enemy_nw = sum(val_at_time(p["stats_time_stamp_s"], p["stats_net_worth"], t_buy) for p in players if p["team"] != b_team)
            tot_nw = max(ally_nw + enemy_nw, 1000.0)
            nw_diff_pct = (ally_nw - enemy_nw) / tot_nw
            kept = 1 if sold_t == 0 else 0
            purchase_records.append((iid_int, float(t_buy), float(nw_diff_pct), 1 if billy["won"] else 0, kept))

    print("\n" + "=" * 72)
    print("2. EMPIRICAL PHANTOM+ ENVIRONMENT & BILLY SURVIVAL WINDOWS (TRAIN ONLY)")
    print("=" * 72)
    print("Billy Death Time-To-Kill (seconds) by game phase:")
    for phase, vals in ttk_by_phase.items():
        if vals:
            arr = np.array(vals)
            print(
                f"  {phase:<6} (n={len(arr):<5}): "
                f"p25={np.percentile(arr, 25):.2f}s | median={np.median(arr):.2f}s | p75={np.percentile(arr, 75):.2f}s"
            )

    print("\nEnemy damage investment share across Phantom+ lobbies:")
    X = np.array(lobby_features)
    print(f"  Enemy Weapon/(Weapon+Spirit) spend : p25={np.percentile(X[:, 0], 25):.1%} | median={np.median(X[:, 0]):.1%} | p75={np.percentile(X[:, 0], 75):.1%}")
    print(f"  Enemy Vitality spend share         : median={np.median(X[:, 1]):.1%}")
    print(f"  Enemy healing/min                  : p25={np.percentile(X[:, 2], 25):.0f} | median={np.median(X[:, 2]):.0f} | p75={np.percentile(X[:, 2], 75):.0f}")

    print("\nEnemy Counter-Item Presence (% of Phantom+ Billy matches with >=1 enemy buying):")
    for kw, cnt in enemy_counter_presence.most_common(12):
        print(f"  {kw:<20}: {cnt / n_matches:5.1%} ({cnt}/{n_matches})")

    print("\nTop 10 Most Frequent Enemies vs Billy (with Billy WR vs them):")
    for hid, cnt in enemy_hero_freq.most_common(10):
        hname = heroes.get(hid, {}).get("name", f"Hero {hid}")
        billy_wr_vs = 1.0 - (enemy_hero_wins_vs_billy[hid] / cnt)
        print(f"  {hname:<18}: seen in {cnt / n_matches:5.1%} of games | Billy WR: {billy_wr_vs:5.1%}")

    print("\nTop 10 Heroes Killing Billy Most Often:")
    tot_deaths = max(sum(killer_hero_counts.values()), 1)
    for hid, cnt in killer_hero_counts.most_common(10):
        hname = heroes.get(hid, {}).get("name", f"Hero {hid}")
        print(f"  {hname:<18}: {cnt / tot_deaths:5.1%} of Billy deaths ({cnt})")

    print("\n" + "=" * 72)
    print("3. DATA-DRIVEN ENEMY/ALLY LOBBY CLUSTERING (K-Means, TRAIN ONLY)")
    print("=" * 72)
    if len(X) >= 50:
        scaler = StandardScaler()
        Xs = scaler.fit_transform(X)
        y_out = np.array(lobby_outcomes)
        best_k, best_sil = 2, -1.0
        for k in (2, 3, 4):
            km = KMeans(n_clusters=k, n_init=20, random_state=42)
            labels = km.fit_predict(Xs)
            sil = silhouette_score(Xs, labels)
            print(f"  k={k} -> silhouette={sil:.3f}")
            if sil > best_sil:
                best_k, best_sil = k, sil

        print(f"\nCluster breakdown for best k={best_k} (silhouette={best_sil:.3f}):")
        km = KMeans(n_clusters=best_k, n_init=20, random_state=42)
        labels = km.fit_predict(Xs)
        for c in range(best_k):
            mask = labels == c
            sub = X[mask]
            wr = y_out[mask].mean()
            print(
                f"  Cluster {c} (n={mask.sum():<4}, {mask.mean():4.1%}): "
                f"Billy WR={wr:5.1%} | eWeapon={sub[:, 0].mean():4.1%} | "
                f"eHeal/m={sub[:, 2].mean():4.0f} | eAvgHP={sub[:, 3].mean():4.0f} | "
                f"allyFront={sub[:, 5].mean():.2f}"
            )

    print("\n" + "=" * 72)
    print("4. PHANTOM+ BILLY ITEM AUDIT (Local State-Conditioned WPA, TRAIN ONLY)")
    print("=" * 72)
    if purchase_records:
        rec_arr = np.array(purchase_records)
        t_min = rec_arr[:, 1] / 60.0
        nw_d = rec_arr[:, 2]
        y_buy = rec_arr[:, 3].astype(int)
        X_reg = np.column_stack([nw_d, t_min, nw_d * t_min])
        lr = LogisticRegression(max_iter=500)
        lr.fit(X_reg, y_buy)
        expected_p = lr.predict_proba(X_reg)[:, 1]
        residuals = y_buy - expected_p

        min_buys = max(25, int(n_matches * 0.015))
        rows_out = []
        by_item: dict[int, list[int]] = defaultdict(list)
        for idx, rec in enumerate(purchase_records):
            by_item[int(rec[0])].append(idx)

        for iid, idxs in by_item.items():
            if len(idxs) < min_buys:
                continue
            sub_y = y_buy[idxs]
            sub_res = residuals[idxs]
            sub_exp = expected_p[idxs]
            sub_t = t_min[idxs]
            sub_kept = rec_arr[idxs, 4]
            even_mask = (sub_exp >= 0.40) & (sub_exp <= 0.60)
            even_lift = float(sub_res[even_mask].mean()) if even_mask.sum() >= 15 else float("nan")
            se = float(sub_res.std(ddof=1) / np.sqrt(len(idxs)))
            it = shop_items[iid]
            rows_out.append({
                "name": it.get("name", str(iid)),
                "tier": int(it.get("item_tier", 0)),
                "slot": str(it.get("item_slot_type", ""))[:3],
                "n": len(idxs),
                "pick": len(idxs) / n_matches,
                "t_med": float(np.median(sub_t)),
                "keep": float(sub_kept.mean()),
                "raw_wr": float(sub_y.mean()),
                "exp_wr": float(sub_exp.mean()),
                "wpa": float(sub_res.mean()),
                "se": se,
                "even_wpa": even_lift,
            })

        rows_out.sort(key=lambda r: r["wpa"], reverse=True)
        header = f"{'Item':<24} {'T':>1} {'Cat':>3} {'Pick':>6} {'tMed':>5} {'Keep':>5} {'RawWR':>6} {'ExpWR':>6} {'WPA':>7} {'±SE':>5} {'EvenWPA':>8}"
        print(f"(Minimum sample: n >= {min_buys} buys across {n_matches} Train matches)\n")
        print("TOP 20 BY STATE-CONDITIONED WPA:")
        print(header)
        print("-" * len(header))
        for r in rows_out[:20]:
            ev = f"{r['even_wpa']:+7.2%}" if not np.isnan(r["even_wpa"]) else "    n/a"
            print(
                f"{r['name'][:24]:<24} {r['tier']:>1} {r['slot']:>3} {r['pick']:>5.1%} "
                f"{r['t_med']:>4.1f}m {r['keep']:>4.0%} {r['raw_wr']:>5.1%} {r['exp_wr']:>5.1%} "
                f"{r['wpa']:>+6.2%} {r['se']:>4.2%} {ev:>8}"
            )

        print("\nBOTTOM 15 BY STATE-CONDITIONED WPA (Potential Traps / Situational Deficits):")
        print(header)
        print("-" * len(header))
        for r in rows_out[-15:]:
            ev = f"{r['even_wpa']:+7.2%}" if not np.isnan(r["even_wpa"]) else "    n/a"
            print(
                f"{r['name'][:24]:<24} {r['tier']:>1} {r['slot']:>3} {r['pick']:>5.1%} "
                f"{r['t_med']:>4.1f}m {r['keep']:>4.0%} {r['raw_wr']:>5.1%} {r['exp_wr']:>5.1%} "
                f"{r['wpa']:>+6.2%} {r['se']:>4.2%} {ev:>8}"
            )

    if billy_ability_first_max:
        print("\nBilly First Ability Taken to Tier 3 (Maxed First):")
        tot_ab = sum(billy_ability_first_max.values())
        for name, cnt in billy_ability_first_max.most_common():
            print(f"  {name:<16}: {cnt / tot_ab:5.1%} ({cnt})")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--use-cache", action="store_true", help="Reuse cached data/phantom_billy_matches.parquet")
    parser.add_argument("--extract-only", action="store_true", help="Extract parquet and report Train/Vault counts & UTC bounds only")
    parser.add_argument("--max-partitions", type=int, default=60, help="Max data-lake partitions to scan")
    parser.add_argument("--target-matches", type=int, default=3000, help="Stop early if hash-partitioned")
    parser.add_argument("--train-cutoff-utc", type=str, default=DEFAULT_TRAIN_CUTOFF_UTC, help="Strict UTC Train/Vault boundary (Train < cutoff)")
    args = parser.parse_args()

    heroes, items = load_assets()
    if args.use_cache and CACHE_PATH.exists():
        print(f"Loading cached matches from {CACHE_PATH} ...")
        df = pl.read_parquet(CACHE_PATH)
    else:
        df = extract_phantom_billy_matches(
            max_partitions=args.max_partitions,
            target_matches=args.target_matches,
        )

    train_df = partition_train_and_report_vault_bounds(df, args.train_cutoff_utc)
    if args.extract_only:
        return
    analyze_dataset(train_df, heroes, items, args.train_cutoff_utc)


if __name__ == "__main__":
    main()
