from __future__ import annotations

import argparse
import re
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import duckdb
import httpx
import polars as pl

DATA_BASE = "https://data.deadlock-api.com"
API_BASE = "https://api.deadlock-api.com"
MANIFEST_V2_URL = f"{DATA_BASE}/v2/manifest.json"

BILLY_HERO_ID = 72
PHANTOM_I_BADGE = 91

DEFAULT_TRAIN_START_UTC = "2026-11-30T03:00:00Z"
DEFAULT_TRAIN_END_UTC = "2026-12-10T00:00:00Z"
DEFAULT_VIRGIN_START_UTC = "2026-12-16T02:02:53Z"
DEFAULT_VAULT_END_UTC = "2026-12-22T21:00:00Z"

OUT_TRAIN_NAME = "v11_prebroker_train.parquet"
OUT_VAULT_DEC10_15_NAME = "v11_prebroker_vault_dec10_15.parquet"
OUT_VAULT_VIRGIN_NAME = "v11_prebroker_vault_virgin_dec16_22.parquet"

# Mapping: (output_column_name, source_v2_column_name)
DIRECT_EXTRA_COLS: list[tuple[str, str]] = [
    ("items_flags", "items.flags"),
    ("items_upgrade_id", "items.upgrade_id"),
    ("game_mode_version", "game_mode_version"),
    ("objectives_mask_team0", "objectives_mask_team0"),
    ("objectives_mask_team1", "objectives_mask_team1"),
    ("objectives_destroyed_time_s", "objectives.destroyed_time_s"),
    ("objectives_creep_damage", "objectives.creep_damage"),
    ("objectives_creep_damage_mitigated", "objectives.creep_damage_mitigated"),
    ("objectives_player_damage", "objectives.player_damage"),
    ("objectives_player_damage_mitigated", "objectives.player_damage_mitigated"),
    ("objectives_first_damage_time_s", "objectives.first_damage_time_s"),
    ("objectives_team_objective", "objectives.team_objective"),
    ("objectives_team", "objectives.team"),
    ("objectives_player_spirit_damage", "objectives.player_spirit_damage"),
    ("mid_boss_team_killed", "mid_boss.team_killed"),
    ("mid_boss_team_claimed", "mid_boss.team_claimed"),
    ("mid_boss_destroyed_time_s", "mid_boss.destroyed_time_s"),
    ("death_pos", "death_details.death_pos"),
    ("death_killer_pos", "death_details.killer_pos"),
    ("death_duration_s", "death_details.death_duration_s"),
    ("ability_stats", "ability_stats"),
    ("stats_gold_lane_creep", "stats.gold_lane_creep"),
    ("stats_gold_lane_creep_orbs", "stats.gold_lane_creep_orbs"),
    ("stats_gold_neutral_creep", "stats.gold_neutral_creep"),
    ("stats_gold_neutral_creep_orbs", "stats.gold_neutral_creep_orbs"),
    ("stats_gold_denied", "stats.gold_denied"),
    ("stats_possible_creeps", "stats.possible_creeps"),
    ("stats_creep_kills", "stats.creep_kills"),
    ("stats_neutral_kills", "stats.neutral_kills"),
    ("stats_denies", "stats.denies"),
    ("stats_creep_damage", "stats.creep_damage"),
    ("stats_neutral_damage", "stats.neutral_damage"),
    ("stats_boss_damage", "stats.boss_damage"),
    ("stats_self_damage", "stats.self_damage"),
    ("stats_gold_source_breakable_gold", "stats.gold_source_breakable_gold"),
    ("stats_gold_source_item_cultist_sacrifice_gold", "stats.gold_source_item_cultist_sacrifice_gold"),
    ("stats_gold_source_item_trophy_collector_gold", "stats.gold_source_item_trophy_collector_gold"),
    ("stats_gold_source_item_goose_egg_gold", "stats.gold_source_item_goose_egg_gold"),
    ("stats_hero_bullets_hit", "stats.hero_bullets_hit"),
    ("stats_hero_bullets_hit_crit", "stats.hero_bullets_hit_crit"),
    ("stats_shots_hit", "stats.shots_hit"),
    ("stats_shots_missed", "stats.shots_missed"),
    ("stats_teammate_healing", "stats.teammate_healing"),
    ("stats_heal_lost", "stats.heal_lost"),
    ("stats_player_barriering", "stats.player_barriering"),
    ("stats_teammate_barriering", "stats.teammate_barriering"),
    ("stats_absorption_provided", "stats.absorption_provided"),
]

# Mapping: (output_column_name, custom_user_stats field key)
CUS_FIELDS: list[tuple[str, str]] = [
    ("cus_parry_success", "Parry Success"),
    ("cus_parry_miss", "Parry Miss"),
    ("cus_bullet_stun_hit_rate", "Bullet Stats##StunHitRate"),
    ("cus_bullet_stun_headshot_hit_rate", "Bullet Stats##StunHeadshotHitRate"),
    ("cus_bullet_hero_hit_rate", "Bullet Stats##HeroHitRate"),
    ("cus_bullet_headshot_rate", "Bullet Stats##HeadshotRate"),
    ("cus_bullet_lucky_shot_rate", "Bullet Stats##LuckyShotRate"),
    ("cus_bullet_in_hit_rate", "Bullet Stats - Incoming##HitRate"),
    ("cus_bullet_in_headshot_rate", "Bullet Stats - Incoming##HeadshotRate"),
    ("cus_acc_hits", "Enemy Hero Accuracy##Hits"),
    ("cus_acc_headshots", "Enemy Hero Accuracy##Headshots"),
    ("cus_acc_shots", "Enemy Hero Accuracy##Shots"),
    ("cus_acc_lucky_shots", "Enemy Hero Accuracy##LuckyShots"),
    ("cus_acc_immobile_hits", "Enemy Hero Accuracy##Immobile Hits"),
    ("cus_acc_immobile_headshots", "Enemy Hero Accuracy##Immobile Headshots"),
    ("cus_acc_in_hits", "Enemy Hero Accuracy - Incoming##Hits"),
    ("cus_acc_in_headshots", "Enemy Hero Accuracy - Incoming##Headshots"),
    ("cus_acc_in_shots", "Enemy Hero Accuracy - Incoming##Shots"),
    ("cus_falloff_no", "Enemy Hero Falloff##No Falloff"),
    ("cus_falloff_partial", "Enemy Hero Falloff##Partial Falloff"),
    ("cus_falloff_max", "Enemy Hero Falloff##Max Falloff"),
    ("cus_falloff_in_no", "Enemy Hero Falloff - Incoming##No Falloff"),
    ("cus_falloff_in_partial", "Enemy Hero Falloff - Incoming##Partial Falloff"),
    ("cus_falloff_in_max", "Enemy Hero Falloff - Incoming##Max Falloff"),
    ("cus_in_bullet_dist_10", "Incoming Bullet Dist##10"),
    ("cus_in_bullet_dist_20", "Incoming Bullet Dist##20"),
    ("cus_in_bullet_dist_30", "Incoming Bullet Dist##30"),
    ("cus_in_bullet_dist_40", "Incoming Bullet Dist##40"),
    ("cus_in_bullet_dist_50", "Incoming Bullet Dist##50"),
    ("cus_in_bullet_dist_75", "Incoming Bullet Dist##75"),
    ("cus_in_bullet_dist_100", "Incoming Bullet Dist##100"),
    ("cus_in_bullet_dist_inf", "Incoming Bullet Dist##Infinite"),
    ("cus_out_bullet_dist_10", "Outgoing Bullet Dist##10"),
    ("cus_out_bullet_dist_20", "Outgoing Bullet Dist##20"),
    ("cus_out_bullet_dist_30", "Outgoing Bullet Dist##30"),
    ("cus_out_bullet_dist_40", "Outgoing Bullet Dist##40"),
    ("cus_out_bullet_dist_50", "Outgoing Bullet Dist##50"),
    ("cus_out_bullet_dist_75", "Outgoing Bullet Dist##75"),
    ("cus_out_bullet_dist_100", "Outgoing Bullet Dist##100"),
    ("cus_out_bullet_dist_inf", "Outgoing Bullet Dist##Infinite"),
    ("cus_in_ability_dist_10", "Incoming Ability Dist##10"),
    ("cus_in_ability_dist_20", "Incoming Ability Dist##20"),
    ("cus_in_ability_dist_30", "Incoming Ability Dist##30"),
    ("cus_in_ability_dist_40", "Incoming Ability Dist##40"),
    ("cus_in_ability_dist_50", "Incoming Ability Dist##50"),
    ("cus_in_ability_dist_75", "Incoming Ability Dist##75"),
    ("cus_in_ability_dist_100", "Incoming Ability Dist##100"),
    ("cus_in_ability_dist_inf", "Incoming Ability Dist##Infinite"),
    ("cus_out_ability_dist_10", "Outgoing Ability Dist##10"),
    ("cus_out_ability_dist_20", "Outgoing Ability Dist##20"),
    ("cus_out_ability_dist_30", "Outgoing Ability Dist##30"),
    ("cus_out_ability_dist_40", "Outgoing Ability Dist##40"),
    ("cus_out_ability_dist_50", "Outgoing Ability Dist##50"),
    ("cus_out_ability_dist_75", "Outgoing Ability Dist##75"),
    ("cus_out_ability_dist_100", "Outgoing Ability Dist##100"),
    ("cus_out_ability_dist_inf", "Outgoing Ability Dist##Infinite"),
    ("cus_unspent_gold_min", "Unspent Gold Minutes"),
    ("cus_unspent_ap_min", "Unspent AP Minutes"),
    ("cus_comeback_gold", "Comeback Gold"),
    ("cus_comeback_gold_urn", "Comeback Gold Urn"),
    ("cus_trooper_kill_excluded", "Trooper Kill Excluded"),
]


def parse_utc_iso(ts_str: str) -> datetime:
    dt = datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def fmt_utc(dt: datetime | None) -> str:
    if dt is None:
        return "n/a"
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sql_ts(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S+00")


def sql_url_list(urls: list[str]) -> str:
    escaped = [u.replace("'", "''") for u in urls]
    return "[" + ", ".join(f"'{u}'" for u in escaped) + "]"


def utc_timestamp_expr(df: pl.DataFrame, col: str) -> pl.Expr:
    dtype = df.schema[col]
    if isinstance(dtype, pl.Datetime):
        if dtype.time_zone is None:
            return pl.col(col).dt.replace_time_zone("UTC")
        return pl.col(col).dt.convert_time_zone("UTC")
    return pl.from_epoch(pl.col(col), time_unit="s").dt.replace_time_zone("UTC")


def connect_duckdb(threads: int = 0) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    con.execute("SET TimeZone = 'UTC';")
    if threads > 0:
        con.execute(f"SET threads TO {int(threads)};")
    con.execute("INSTALL httpfs; LOAD httpfs;")
    con.execute("INSTALL vortex; LOAD vortex;")
    return con


def fetch_v2_manifest(client: httpx.Client) -> dict[str, Any]:
    resp = client.get(MANIFEST_V2_URL, follow_redirects=True)
    resp.raise_for_status()
    return resp.json()


def fetch_broker_item_ids(client: httpx.Client) -> set[int]:
    r_pre = client.get(f"{API_BASE}/v1/assets/items?client_version=6916", follow_redirects=True)
    r_pre.raise_for_status()
    r_post = client.get(f"{API_BASE}/v1/assets/items?client_version=6938", follow_redirects=True)
    r_post.raise_for_status()
    ids_pre = {int(x["id"]) for x in r_pre.json() if isinstance(x, dict) and "id" in x}
    ids_post = {int(x["id"]) for x in r_post.json() if isinstance(x, dict) and "id" in x}
    return ids_post - ids_pre


def collect_manifest_files(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    mp_node = manifest["tables"]["match_player"]
    out: list[dict[str, Any]] = []

    def walk(obj: Any) -> None:
        if isinstance(obj, dict):
            if isinstance(obj.get("key"), str) and obj["key"].endswith(".vortex"):
                out.append(obj)
                return
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for x in obj:
                walk(x)

    walk(mp_node)
    return out


def url_of(entry: dict[str, Any]) -> str:
    return f"{DATA_BASE}/{entry['key'].lstrip('/')}"


def prune_manifest_files(
    entries: list[dict[str, Any]],
    start_dt: datetime,
    end_dt: datetime,
) -> dict[str, Any]:
    start_s = int(start_dt.timestamp())
    end_s = int(end_dt.timestamp())

    base_all = [e for e in entries if e.get("kind") == "base"]
    res_all = [e for e in entries if e.get("kind") == "residual"]
    del_all = [e for e in entries if e.get("kind") == "delta"]

    pruned_base = [
        e for e in base_all
        if int(e["max_start_time"]) >= start_s and int(e["min_start_time"]) < end_s
    ]
    pruned_base.sort(key=lambda e: (int(e.get("partition", -1)), int(e["min_start_time"]), e["key"]))

    target_parts = sorted({int(e["partition"]) for e in pruned_base})
    target_part_strs = {str(p) for p in target_parts}

    pruned_res = [
        e for e in res_all
        if set((e.get("rows_by_partition") or {}).keys()) & target_part_strs
    ]
    pruned_res.sort(key=lambda e: (int(e.get("lo") or 0), e["key"]))

    pruned_del = [
        e for e in del_all
        if set((e.get("rows_by_partition") or {}).keys()) & target_part_strs
    ]
    pruned_del.sort(key=lambda e: (int(e.get("lo") or 0), e["key"]))

    base_by_part: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for e in pruned_base:
        base_by_part[int(e["partition"])].append(e)

    return {
        "total_vortex_files": len(entries),
        "base_total": len(base_all),
        "res_total": len(res_all),
        "del_total": len(del_all),
        "base_files": pruned_base,
        "base_by_part": dict(sorted(base_by_part.items())),
        "target_parts": target_parts,
        "residual_files": pruned_res,
        "delta_files": pruned_del,
    }


def build_select_expressions(schema_map: dict[str, str]) -> list[str]:
    """Build exact 47 baseline + v2 extra + normalized custom_user_stats projections."""
    avg_badge_expr = (
        'COALESCE(average_badge, CAST((average_badge_team0 + average_badge_team1) / 2 AS UINTEGER))'
        if "average_badge" in schema_map
        else 'CAST((average_badge_team0 + average_badge_team1) / 2 AS UINTEGER)'
    )

    exprs: list[str] = [
        "match_id",
        "start_time",
        "duration_s",
        "match_mode",
        "game_mode",
        f"{avg_badge_expr} AS avg_badge",
        "average_badge_team0",
        "average_badge_team1",
        "winning_team",
        "match_outcome",
        "account_id",
        "player_slot",
        "team",
        "hero_id",
        "won",
        "kills",
        "deaths",
        "assists",
        "net_worth",
        "last_hits",
        "denies",
        "assigned_lane",
        "player_level",
        "abandon_match_time_s",
        "created_at",
        '"items.game_time_s" AS items_game_time_s',
        '"items.item_id" AS items_item_id',
        '"items.sold_time_s" AS items_sold_time_s',
        '"items.imbued_ability_id" AS items_imbued_ability_id',
        '"stats.time_stamp_s" AS stats_time_stamp_s',
        '"stats.net_worth" AS stats_net_worth',
        '"stats.player_damage" AS stats_player_damage',
        '"stats.player_damage_taken" AS stats_player_damage_taken',
        '"stats.damage_mitigated" AS stats_damage_mitigated',
        '"stats.damage_absorbed" AS stats_damage_absorbed',
        '"stats.player_healing" AS stats_player_healing',
        '"stats.self_healing" AS stats_self_healing',
        '"stats.heal_prevented" AS stats_heal_prevented',
        '"stats.max_health" AS stats_max_health',
        '"stats.weapon_power" AS stats_weapon_power',
        '"stats.tech_power" AS stats_tech_power',
        '"stats.bullet_kills" AS stats_bullet_kills',
        '"stats.melee_kills" AS stats_melee_kills',
        '"stats.ability_kills" AS stats_ability_kills',
        '"death_details.game_time_s" AS death_game_time_s',
        '"death_details.killer_player_slot" AS death_killer_slot',
        '"death_details.time_to_kill_s" AS death_ttk_s',
    ]

    for alias, src_col in DIRECT_EXTRA_COLS:
        if src_col in schema_map:
            exprs.append(f'"{src_col}" AS {alias}')
        else:
            exprs.append(f"NULL AS {alias}")

    cus_type = schema_map.get("custom_user_stats", "")
    is_g4_struct = cus_type.startswith("STRUCT(") and not cus_type.endswith("[]")
    if is_g4_struct:
        for alias, key in CUS_FIELDS:
            quoted_key = f'"{key}"'
            if quoted_key in cus_type:
                exprs.append(f'custom_user_stats.{quoted_key} AS {alias}')
            else:
                exprs.append(f"CAST(NULL AS INTEGER[]) AS {alias}")
    elif "custom_user_stats" in schema_map and cus_type.endswith("[]"):
        key_attr = "name" if '"name"' in cus_type or "name VARCHAR" in cus_type else "key"
        for alias, key in CUS_FIELDS:
            esc_key = key.replace("'", "''")
            exprs.append(
                f"list_extract(list_filter(COALESCE(custom_user_stats, []), "
                f"lambda x: x.{key_attr} = '{esc_key}'), 1).value AS {alias}"
            )
    else:
        for alias, _ in CUS_FIELDS:
            exprs.append(f"CAST(NULL AS INTEGER[]) AS {alias}")

    return exprs


def base_where_clause(start_dt: datetime, end_dt: datetime, has_average_badge: bool) -> str:
    badge_expr = (
        "COALESCE(average_badge, CAST((average_badge_team0 + average_badge_team1) / 2 AS UINTEGER))"
        if has_average_badge
        else "CAST((average_badge_team0 + average_badge_team1) / 2 AS UINTEGER)"
    )
    return (
        f"start_time >= TIMESTAMPTZ '{sql_ts(start_dt)}' "
        f"AND start_time < TIMESTAMPTZ '{sql_ts(end_dt)}' "
        f"AND game_mode = 'Normal' "
        f"AND match_mode IN ('Ranked', 'Unranked') "
        f"AND match_outcome = 'TeamWin' "
        f"AND COALESCE(not_scored, false) = false "
        f"AND COALESCE(low_pri_pool, false) = false "
        f"AND COALESCE(new_player_pool, false) = false "
        f"AND {badge_expr} >= {PHANTOM_I_BADGE}"
    )


def describe_vortex_schema(con: duckdb.DuckDBPyConnection, sample_url: str) -> dict[str, str]:
    rows = con.execute(f"DESCRIBE SELECT * FROM read_vortex('{sample_url}')").fetchall()
    return {str(r[0]): str(r[1]) for r in rows}


def extract_file_batch(
    con: duckdb.DuckDBPyConnection,
    urls: list[str],
    start_dt: datetime,
    end_dt: datetime,
    schema_cache: dict[int, dict[str, str]],
    gen_key: int,
    extra_match_ids: set[int] | None = None,
) -> tuple[pl.DataFrame, set[int]]:
    """Two-step Vortex batch extractor: lightweight scalar ID discovery -> targeted wide fetch."""
    if not urls:
        return pl.DataFrame(), set()

    if gen_key not in schema_cache:
        schema_cache[gen_key] = describe_vortex_schema(con, urls[0])
    schema_map = schema_cache[gen_key]
    where_sql = base_where_clause(start_dt, end_dt, "average_badge" in schema_map)
    url_sql = sql_url_list(urls)

    # Step 1: lightweight scalar-only scan to identify clean Phantom+ Billy match_ids
    id_rows = con.execute(
        f"""
        SELECT DISTINCT match_id
        FROM read_vortex({url_sql})
        WHERE {where_sql}
          AND hero_id = {BILLY_HERO_ID}
        """
    ).fetchall()
    found_ids = {int(r[0]) for r in id_rows}
    target_ids = set(found_ids)
    if extra_match_ids:
        target_ids.update(extra_match_ids)

    if not target_ids:
        return pl.DataFrame(), set()

    # Step 2: targeted wide column fetch for target_ids only (with partition-level dedup)
    ids_df = pl.DataFrame({"match_id": pl.Series(sorted(target_ids), dtype=pl.UInt64)})
    con.register("_batch_target_ids", ids_df)
    try:
        select_sql = ",\n            ".join(build_select_expressions(schema_map))
        wide_query = f"""
        SELECT
            {select_sql}
        FROM read_vortex({url_sql}) src
        SEMI JOIN _batch_target_ids tid ON src.match_id = tid.match_id
        WHERE {where_sql}
        QUALIFY ROW_NUMBER() OVER (PARTITION BY src.match_id, src.player_slot ORDER BY src.created_at DESC) = 1
        """
        chunk = con.sql(wide_query).pl()
    finally:
        con.unregister("_batch_target_ids")

    return chunk, found_ids


def finalize_and_filter_clean_matches(
    chunks: list[pl.DataFrame],
    broker_ids: set[int] | None = None,
) -> tuple[pl.DataFrame, dict[str, int]]:
    """Global dedup + strict 12-player / 0-abandon / 12-unique-hero / 6v6 / Billy / 0-Broker checks."""
    if not chunks:
        raise RuntimeError("Zero matching rows extracted across all batches.")

    full_df = pl.concat(chunks, how="vertical_relaxed")
    full_df = full_df.with_columns(
        utc_timestamp_expr(full_df, "start_time").alias("start_time"),
        utc_timestamp_expr(full_df, "created_at").alias("created_at"),
    )
    raw_rows = full_df.height
    full_df = (
        full_df.sort(["match_id", "player_slot", "created_at"], descending=[False, False, True])
        .unique(subset=["match_id", "player_slot"], keep="first")
    )
    dedup_rows = full_df.height

    # Match-level integrity aggregation (metadata-only; zero gameplay outcome inspection)
    team_counts = (
        full_df.group_by(["match_id", "team"])
        .agg(pl.len().alias("team_n"))
        .group_by("match_id")
        .agg(
            pl.len().alias("n_teams"),
            pl.col("team_n").min().alias("min_team_n"),
            pl.col("team_n").max().alias("max_team_n"),
        )
    )
    m_agg = (
        full_df.group_by("match_id")
        .agg(
            pl.len().alias("n_rows"),
            pl.col("abandon_match_time_s").fill_null(0).max().alias("max_abandon"),
            pl.col("hero_id").n_unique().alias("n_unique_heroes"),
            (pl.col("hero_id") == BILLY_HERO_ID).sum().alias("n_billy"),
            pl.col("account_id").null_count().alias("null_acct"),
            pl.col("start_time").null_count().alias("null_st"),
            pl.col("start_time").min().alias("m_start_min"),
            pl.col("start_time").max().alias("m_start_max"),
        )
        .join(team_counts, on="match_id", how="left")
    )

    valid_mask = (
        (pl.col("n_rows") == 12)
        & (pl.col("max_abandon") == 0)
        & (pl.col("n_unique_heroes") == 12)
        & (pl.col("n_billy") == 1)
        & (pl.col("n_teams") == 2)
        & (pl.col("min_team_n") == 6)
        & (pl.col("max_team_n") == 6)
        & (pl.col("null_acct") == 0)
        & (pl.col("null_st") == 0)
    )
    valid_m = m_agg.filter(valid_mask)
    ts_mismatch = valid_m.filter(pl.col("m_start_min") != pl.col("m_start_max")).height

    stats = {
        "raw_rows_concat": raw_rows,
        "dedup_rows": dedup_rows,
        "candidate_matches": m_agg.height,
        "valid_matches": valid_m.height,
        "dropped_matches": m_agg.height - valid_m.height,
        "drop_not_12_rows": m_agg.filter(pl.col("n_rows") != 12).height,
        "drop_abandon": m_agg.filter(pl.col("max_abandon") > 0).height,
        "drop_not_12_heroes": m_agg.filter(pl.col("n_unique_heroes") != 12).height,
        "drop_not_1_billy": m_agg.filter(pl.col("n_billy") != 1).height,
        "drop_not_6v6": m_agg.filter((pl.col("n_teams") != 2) | (pl.col("min_team_n") != 6) | (pl.col("max_team_n") != 6)).height,
        "valid_start_time_mismatch": ts_mismatch,
    }

    clean_df = (
        full_df.join(valid_m.select(["match_id", "m_start_min"]), on="match_id", how="inner")
        .with_columns(pl.col("m_start_min").alias("start_time"))
        .drop("m_start_min")
        .sort(["start_time", "match_id", "player_slot"])
    )

    if clean_df.height != valid_m.height * 12:
        raise RuntimeError(f"Row integrity failure: {clean_df.height} != {valid_m.height} * 12")

    if broker_ids:
        broker_list = sorted(broker_ids)
        broker_hits = (
            clean_df.select(
                pl.col("items_item_id")
                .list.eval(pl.element().is_in(broker_list))
                .list.any()
                .fill_null(False)
                .sum()
                .alias("n_rows_with_broker")
            ).item()
        )
        stats["broker_item_rows"] = int(broker_hits)
        if broker_hits > 0:
            raise RuntimeError(f"CONTAMINATION FAILURE: {broker_hits} rows contain Broker (6916->6938) item_ids!")
    else:
        stats["broker_item_rows"] = -1

    return clean_df, stats


def print_dry_run_summary(
    plan: dict[str, Any],
    manifest: dict[str, Any],
    start_dt: datetime,
    train_end_dt: datetime,
    virgin_start_dt: datetime,
    end_dt: datetime,
    schema_map: dict[str, str],
) -> None:
    base_files = plan["base_files"]
    res_files = plan["residual_files"]
    del_files = plan["delta_files"]
    base_gb = sum(int(e.get("bytes") or 0) for e in base_files) / 1e9
    res_gb = sum(int(e.get("bytes") or 0) for e in res_files) / 1e9
    del_gb = sum(int(e.get("bytes") or 0) for e in del_files) / 1e9
    total_selected = len(base_files) + len(res_files) + len(del_files)
    pruned_pct = 100.0 * (1.0 - total_selected / max(plan["total_vortex_files"], 1))

    exprs = build_select_expressions(schema_map)
    gens_seen = sorted({int(e.get("generation", -1)) for e in base_files + res_files + del_files})

    print("=== V2 PRE-BROKER EXTRACTION PLAN (DRY-RUN) ===", flush=True)
    print(f"Manifest version      : {manifest.get('version')} (generated_at={manifest.get('generated_at')})", flush=True)
    print(f"Partition cutoffs UTC :", flush=True)
    print(f"  1. Pure-Patch Train : [{fmt_utc(start_dt)}, {fmt_utc(train_end_dt)}) -> {OUT_TRAIN_NAME}", flush=True)
    print(f"  2. Vault Dec 10-15  : [{fmt_utc(train_end_dt)}, {fmt_utc(virgin_start_dt)}) -> {OUT_VAULT_DEC10_15_NAME}", flush=True)
    print(f"  3. Virgin Vault     : [{fmt_utc(virgin_start_dt)}, {fmt_utc(end_dt)}) -> {OUT_VAULT_VIRGIN_NAME}", flush=True)
    print(f"Manifest pruning      : {total_selected}/{plan['total_vortex_files']} files selected ({pruned_pct:.1f}% zero-HTTP pruned)", flush=True)
    print(f"  base                : {len(base_files)}/{plan['base_total']} files | parts={plan['target_parts'][0]}..{plan['target_parts'][-1]} ({len(plan['target_parts'])} parts) | {base_gb:.2f} GB raw", flush=True)
    print(f"  residual            : {len(res_files)}/{plan['res_total']} files overlapping parts {plan['target_parts'][0]}..{plan['target_parts'][-1]} | {res_gb:.2f} GB raw", flush=True)
    print(f"  delta               : {len(del_files)}/{plan['del_total']} files overlapping parts {plan['target_parts'][0]}..{plan['target_parts'][-1]} | {del_gb:.2f} GB raw", flush=True)
    print(f"Generations covered   : {gens_seen} | source cols={len(schema_map)} | output cols={len(exprs)}", flush=True)
    for part, pfiles in plan["base_by_part"].items():
        pmin = datetime.fromtimestamp(min(int(x["min_start_time"]) for x in pfiles), tz=timezone.utc)
        pmax = datetime.fromtimestamp(max(int(x["max_start_time"]) for x in pfiles), tz=timezone.utc)
        pgb = sum(int(x.get("bytes") or 0) for x in pfiles) / 1e9
        print(f"  part-{part:<3}: {len(pfiles):>2} files | {fmt_utc(pmin)} .. {fmt_utc(pmax)} | {pgb:5.2f} GB raw", flush=True)


def run_extraction(args: argparse.Namespace) -> None:
    t0 = time.perf_counter()
    start_dt = parse_utc_iso(args.train_start_utc)
    train_end_dt = parse_utc_iso(args.train_end_utc)
    virgin_start_dt = parse_utc_iso(args.virgin_start_utc)
    end_dt = parse_utc_iso(args.vault_end_utc)

    if not (start_dt < train_end_dt < virgin_start_dt < end_dt):
        raise ValueError("Cutoffs must strictly satisfy train_start < train_end < virgin_start < vault_end.")

    with httpx.Client(timeout=45.0, headers={"User-Agent": "deadlock-personal-builder/0.11"}) as client:
        manifest = fetch_v2_manifest(client)
        broker_ids = None if args.skip_broker_check else fetch_broker_item_ids(client)

    entries = collect_manifest_files(manifest)
    plan = prune_manifest_files(entries, start_dt, end_dt)
    con = connect_duckdb(threads=args.threads)
    schema_cache: dict[int, dict[str, str]] = {}

    sample_entry = plan["base_files"][0]
    sample_gen = int(sample_entry.get("generation", 4))
    schema_cache[sample_gen] = describe_vortex_schema(con, url_of(sample_entry))

    if args.dry_run:
        print_dry_run_summary(plan, manifest, start_dt, train_end_dt, virgin_start_dt, end_dt, schema_cache[sample_gen])
        if broker_ids is not None:
            print(f"Broker guard active   : {len(broker_ids)} 6916->6938 added item_ids verified", flush=True)
        print(f"Dry-run completed in {time.perf_counter() - t0:.2f}s.", flush=True)
        return

    print_dry_run_summary(plan, manifest, start_dt, train_end_dt, virgin_start_dt, end_dt, schema_cache[sample_gen])
    if broker_ids is not None:
        print(f"Broker guard active   : {len(broker_ids)} 6916->6938 added item_ids loaded", flush=True)

    chunks: list[pl.DataFrame] = []
    seen_billy_ids: set[int] = set()

    # 1. Stream base partitions one part-N at a time
    parts_list = list(plan["base_by_part"].items())
    print(f"\n=== EXTRACTING {len(parts_list)} BASE PARTITIONS + RESIDUAL + DELTA ===", flush=True)
    for idx, (part_num, pfiles) in enumerate(parts_list, start=1):
        bt0 = time.perf_counter()
        by_gen: dict[int, list[str]] = defaultdict(list)
        for e in pfiles:
            by_gen[int(e.get("generation", 4))].append(url_of(e))
        batch_new = 0
        batch_rows = 0
        for g, g_urls in sorted(by_gen.items()):
            df_chunk, found_ids = extract_file_batch(con, g_urls, start_dt, end_dt, schema_cache, g)
            if df_chunk.height > 0:
                chunks.append(df_chunk)
                batch_rows += df_chunk.height
            batch_new += len(found_ids - seen_billy_ids)
            seen_billy_ids.update(found_ids)
        print(
            f"[{idx:>2}/{len(parts_list)}] base part-{part_num:<3} ({len(pfiles):>2} files) -> "
            f"+{batch_new:>5} Billy matches ({batch_rows:>6} rows) | total={len(seen_billy_ids):>6} | "
            f"batch={time.perf_counter() - bt0:5.1f}s | elapsed={time.perf_counter() - t0:6.1f}s",
            flush=True,
        )

    # 2. Lossless two-step residual + delta pass (captures both new Billy matches and late rows for existing matches)
    for lbl, flist in (("residual", plan["residual_files"]), ("delta", plan["delta_files"])):
        if not flist:
            continue
        bt0 = time.perf_counter()
        by_gen = defaultdict(list)
        for e in flist:
            by_gen[int(e.get("generation", 4))].append(url_of(e))
        batch_new = 0
        batch_rows = 0
        for g, g_urls in sorted(by_gen.items()):
            df_chunk, found_ids = extract_file_batch(
                con, g_urls, start_dt, end_dt, schema_cache, g, extra_match_ids=seen_billy_ids
            )
            if df_chunk.height > 0:
                chunks.append(df_chunk)
                batch_rows += df_chunk.height
            batch_new += len(found_ids - seen_billy_ids)
            seen_billy_ids.update(found_ids)
        print(
            f"[++ ] {lbl:<13} ({len(flist):>2} files) -> "
            f"+{batch_new:>5} new Billy matches ({batch_rows:>6} rows fetched) | total={len(seen_billy_ids):>6} | "
            f"batch={time.perf_counter() - bt0:5.1f}s | elapsed={time.perf_counter() - t0:6.1f}s",
            flush=True,
        )

    print("\n=== FINALIZING, DEDUPLICATING & PARTITIONING ===", flush=True)
    clean_df, stats = finalize_and_filter_clean_matches(chunks, broker_ids=broker_ids)
    print(
        f"Global integrity: raw_rows={stats['raw_rows_concat']:,} | dedup_rows={stats['dedup_rows']:,} | "
        f"candidate_matches={stats['candidate_matches']:,} | valid_matches={stats['valid_matches']:,} | "
        f"dropped={stats['dropped_matches']:,} (not12={stats['drop_not_12_rows']}, abandon={stats['drop_abandon']}, "
        f"not12heroes={stats['drop_not_12_heroes']}, not1billy={stats['drop_not_1_billy']}, "
        f"not6v6={stats['drop_not_6v6']}) | ts_mismatch={stats['valid_start_time_mismatch']} | "
        f"broker_item_rows={stats['broker_item_rows']}",
        flush=True,
    )

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    slices = [
        ("Pure-Patch Train", out_dir / OUT_TRAIN_NAME, start_dt, train_end_dt, "TRAIN"),
        ("Vault Dec 10-15", out_dir / OUT_VAULT_DEC10_15_NAME, train_end_dt, virgin_start_dt, "SEALED - METADATA ONLY"),
        ("Virgin Vault Dec 16-22", out_dir / OUT_VAULT_VIRGIN_NAME, virgin_start_dt, end_dt, "SEALED - METADATA ONLY"),
    ]

    total_written_matches = 0
    id_sets: list[tuple[str, set[int]]] = []
    for label, path, lo_dt, hi_dt, tag in slices:
        sub = clean_df.filter((pl.col("start_time") >= pl.lit(lo_dt)) & (pl.col("start_time") < pl.lit(hi_dt)))
        n_m = sub["match_id"].n_unique()
        if sub.height != n_m * 12:
            raise RuntimeError(f"{label}: row count {sub.height} != 12 * {n_m}")
        sub.write_parquet(path, compression="zstd")
        sz_mb = path.stat().st_size / (1024 * 1024)
        min_ts = sub["start_time"].min() if sub.height > 0 else None
        max_ts = sub["start_time"].max() if sub.height > 0 else None
        id_sets.append((label, set(sub["match_id"].unique().to_list())))
        total_written_matches += n_m
        print(
            f"  Wrote {path} [{tag}]: {n_m:,} matches ({sub.height:,} rows, {sub.width} cols, {sz_mb:.1f} MB) | "
            f"{fmt_utc(min_ts)} .. {fmt_utc(max_ts)}",
            flush=True,
        )

    # Verify strict pairwise disjointness and completeness
    for i in range(len(id_sets)):
        for j in range(i + 1, len(id_sets)):
            ov = len(id_sets[i][1] & id_sets[j][1])
            if ov != 0:
                raise RuntimeError(f"Partition overlap detected between {id_sets[i][0]} and {id_sets[j][0]}: {ov}")
    if total_written_matches != stats["valid_matches"]:
        raise RuntimeError(f"Written match count {total_written_matches} != valid_matches {stats['valid_matches']}")

    print(
        f"\nAll 3 partitions written cleanly (0 overlaps, {total_written_matches:,} total matches) "
        f"in {time.perf_counter() - t0:.2f}s.",
        flush=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Standalone v2 Vortex Pre-Broker + Sealed Vault extractor for v11")
    parser.add_argument("--dry-run", action="store_true", help="Inspect pruned manifest plan and schema without extracting")
    parser.add_argument("--train-start-utc", type=str, default=DEFAULT_TRAIN_START_UTC)
    parser.add_argument("--train-end-utc", type=str, default=DEFAULT_TRAIN_END_UTC)
    parser.add_argument("--virgin-start-utc", type=str, default=DEFAULT_VIRGIN_START_UTC)
    parser.add_argument("--vault-end-utc", type=str, default=DEFAULT_VAULT_END_UTC)
    parser.add_argument("--out-dir", type=str, default="data")
    parser.add_argument("--threads", type=int, default=0, help="DuckDB threads (0 = auto / unthrottled)")
    parser.add_argument("--skip-broker-check", action="store_true", help="Skip live 6916->6938 Broker item_id assertion")
    args = parser.parse_args()
    run_extraction(args)


if __name__ == "__main__":
    main()
