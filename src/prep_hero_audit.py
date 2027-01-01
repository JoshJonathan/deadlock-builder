# Phase 1A-0: Deterministic Hero Audit Prep & Stratified Evidence Packets
# Strictly read-only on Pre-Broker Train (n=9,882) and data/assets/.
# Zero legacy counter_potency.py imports or values in batch packets.

import argparse
import json
import os
import re
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__))))
import items_v4  # noqa: E402

BILLY_HERO_ID = 72
DIST_BANDS = ("10", "20", "30", "40", "50", "75", "100", "inf")
DIST_MIDS_M = (5, 15, 25, 35, 45, 62, 87, 115)

LOCKED_BATCHES: dict[int, list[int]] = {
    1: [19, 63, 11, 80, 27, 20, 77, 76, 84, 52, 85],
    2: [31, 65, 2, 10, 1, 14, 18, 8, 69, 78, 88],
    3: [13, 15, 6, 50, 17, 58, 66, 35, 86, 79, 12],
    4: [25, 64, 67, 3, 16, 7, 81, 4, 87, 60],
}

AXES_14: list[dict[str, str]] = [
    {"id": 1, "key": "aerial_vertical_kite", "desc": "Sustained flight, hover, high verticality, or aerial kiting geometry."},
    {"id": 2, "key": "mobility_dash_escape", "desc": "Dashes, blinks, teleports, zips, high-speed escapes, and movement-ability reliance."},
    {"id": 3, "key": "channel_interrupt_vuln", "desc": "High-value channeled abilities vulnerable to hard interrupts (note: Silence Wave does NOT interrupt)."},
    {"id": 4, "key": "ability_cast_silence_vuln", "desc": "Combat dependence on active ability casts/combos disrupted by Silence or Curse."},
    {"id": 5, "key": "ability_cast_spam_threat", "desc": "Ability cast frequency, multi-charge mechanics, and low-CD rotation density from .vdata CDs/charges."},
    {"id": 6, "key": "gun_carry_disarm_fr_vuln", "desc": "Sustained weapon/bullet DPS dependence vulnerable to Disarm, fire-rate slow, or bullet immunity."},
    {"id": 7, "key": "bullet_onhit_proc_threat", "desc": "Reliance on bullet-applied on-hit buildup, stacks, or proc mechanics (distinct from flat bullet DPS)."},
    {"id": 8, "key": "in_combat_sustain_threat", "desc": "Active-fight kit healing/lifesteal (explicitly stripped of OOC Fortitude/Healing Rite)."},
    {"id": 9, "key": "enemy_barrier_shield_threat", "desc": "Self and team barriers/shields from hero kit + core items (tracks bullet/spirit/all barrier type)."},
    {"id": 10, "key": "cleansable_debuff_threat", "desc": "Impact of non-ultimate / non-stun debuffs (bombs, DoTs, roots, marks, slows) removable by cleanses."},
    {"id": 11, "key": "hard_cc_unstoppable_threat", "desc": "Stuns, chains, immobilizes, sleeps, fears, silences, and ult CC relevant to Unstoppable/Debuff Resist."},
    {"id": 12, "key": "single_hit_spirit_nuke_threat", "desc": "High single-instance spirit damage spikes (distinct from sustained spirit DoTs)."},
    {"id": 13, "key": "telegraphed_spell_parry_dodge_threat", "desc": "Telegraphed/reactable spells, channels, or lethal ults relevant to spell-parry, invuln-dodge, or cheat-death timing."},
    {"id": 14, "key": "melee_parry_threat", "desc": "Enemy reliance on melee attacks, close-range melee punish, or melee-brawl aggression."},
]

RUBRIC_SPEC: dict[str, Any] = {
    "scoring_rule": "Score every ability and every 14-axis entry as raw in [0.00, 1.00] (0.05 steps) and reliability in [0.00, 1.00] (0.05 steps); effective = round(raw * reliability, 2) deterministically.",
    "anti_paper_trap_rule": "Separate raw mechanical threat when landed from practical realization vs Billy in live Phantom+ fights (windup, dodgeability, hitbox, conditional trigger, CD uptime, close-range geometry, Train build/telemetry).",
    "provenance_tags": ["[VDATA]", "[TELEMETRY]", "[ASSUMPTION]", "[UNCERTAIN - ESCALATE]"],
    "scale_anchors": {
        "0.00-0.10": "Negligible / None (no relevant kit mechanic on this axis).",
        "0.15-0.35": "Minor / Situational (secondary, long-CD, or low-reliability mechanic).",
        "0.40-0.60": "Moderate / Secondary (meaningful secondary contribution OR high raw discounted by ~0.55-0.70 practical reliability).",
        "0.65-0.80": "Strong / Core Pattern (major recurring combat mechanic encountered routinely vs Billy).",
        "0.85-0.95": "Defining / Must-Answer (kit-defining mechanic with high practical reliability; reserve 0.96-1.00 for near-100% deterministic interactions).",
    },
    "ability_json_fields": {
        "required": ["ability_id", "class_name", "name", "slot", "ability_type", "damage_type", "vdata_key_facts", "mechanic_flags", "raw_threat_vs_billy", "reliability_mult", "effective_threat", "paper_trap_note", "provenance", "escalations"],
        "mechanic_flags": {
            "is_aerial_or_vertical": "bool",
            "is_movement_ability": "bool",
            "is_channeled": "bool",
            "channel_interruptible": "bool",
            "applies_cc": "list[stun|root|silence|disarm|sleep|pull|slow|fear|none]",
            "cleansable_dispel_magic": "yes|no|partial|uncertain",
            "cleansable_divine_barrier": "yes|no|partial|uncertain",
            "blocked_by_unstoppable": "yes|no|partial|uncertain",
            "parryable_by_counterspell": "yes|no|partial|uncertain",
            "provides_in_combat_heal": "bool",
            "provides_ooc_heal": "bool",
            "provides_barrier": "none|self|ally_or_team",
            "barrier_damage_type": "none|bullet|spirit|all",
            "is_single_hit_spirit_nuke": "bool",
            "is_melee_or_close_brawl": "bool",
            "applies_anti_heal": "bool",
            "buff_strippable_by_curse": "bool",
        },
    },
    "item_potency_overrides_policy": "Strictly optional/exceptional (default {}). Record ONLY concrete .vdata edge-case interactions (e.g., Silence Wave not interrupting channels). Batch 1-4 workers do NOT score manual item columns.",
}

PHASE2A_CAT_PATTERNS: list[tuple[str, str]] = [
    ("anti_heal", r"heal.*reduc|anti.?heal|heal.*amp|healing.*reduc|prevent.*heal|heal.*resist|healamp"),
    ("silence_curse_interrupt", r"silenc|curse|\bhex\b|interrupt|channel|mute|suppress|ability.*lock"),
    ("disarm_fr_slow", r"disarm|fire.?rate.*slow|firerateslow|slow.*fire.?rate|weapon.*jam"),
    ("cc_aerial_mobility", r"tether|ground|aerial|airborne|knockdown|knock.*down|pull|immobiliz|root|stun|sleep|vortex|movement.*lock|dash|stamina.*reduc|slow.*movement|movespeed.*slow|slowpercent"),
    ("cleanse_debuff_resist", r"debuff|cleanse|purge|unstoppable|remove.*debuff|banish|invulnerab|ethereal|status.*resist|cc.*immun|negative.*effect"),
    ("barrier_reflect_parry", r"barrier|shield|absorb|reflect|return.*damage|counterspell|parry|deflect|block|damage.*back|cheat.*death"),
    ("shred_pct_hp", r"max.*health|current.*health|bullet.*resist.*reduc|spirit.*resist.*reduc|resist.*shred|resist.*reduc|armor.*shred|shred|sunder|bonus.*damage.*health|percent.*hp"),
    ("damage_type_mit", r"bullet.*resist|spirit.*resist|bullet.*damage.*reduc|spirit.*damage.*reduc|evasion|plated|metal.*skin|bullet.*shield|spirit.*shield|weapon.*damage.*reduc"),
    ("melee", r"melee|parry|punch|stagger"),
    ("cast_spam_reactive", r"within.*range.*ability|enemy uses an ability|restoration stack"),
]

ALWAYS_KEEP_PROPS = {
    "AbilityCooldown", "AbilityDuration", "AbilityCastRange", "AbilityCharges",
    "AbilityCooldownBetweenCharge", "AbilityChannelTime", "Radius", "AbilityCastDelay",
}

def assert_not_vault(path: Path) -> None:
    s = str(path).lower()
    if "vault" in s or "phantom_billy_matches" in s:
        raise ValueError(f"Refusing to read sealed/frozen parquet: {path}")

def to_ascii(text: Any) -> str:
    if text is None:
        return ""
    s = str(text)
    s = re.sub(r"<[^>]+>", " ", s)
    for src, dst in (("\u2014", "--"), ("\u2013", "-"), ("\u2018", "'"), ("\u2019", "'"),
                     ("\u201c", '"'), ("\u201d", '"'), ("\u00a0", " "), ("\u2026", "...")):
        s = s.replace(src, dst)
    s = s.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", s).strip()

def clean_ability_props(props: dict[str, Any] | None) -> dict[str, Any]:
    out: dict[str, Any] = {}
    if not isinstance(props, dict):
        return out
    for k, v in sorted(props.items()):
        if not isinstance(v, dict):
            continue
        val = v.get("value")
        sf = v.get("scale_function")
        if val is None or val == "":
            continue
        val_s = to_ascii(val)
        is_zero = val_s in ("0", "0.0", "0s", "0m", "0%", "false", "False")
        if is_zero and k not in ALWAYS_KEEP_PROPS and not sf:
            continue
        if sf and isinstance(sf, dict) and sf.get("stat_scale"):
            out[k] = {"value": val_s, "scale": sf.get("stat_scale"), "scale_type": to_ascii(sf.get("specific_stat_scale_type") or "")}
        else:
            out[k] = val_s
    return out

def extract_ability_vdata(slot: str, raw_ab: dict[str, Any]) -> dict[str, Any]:
    desc = raw_ab.get("description")
    desc_clean: dict[str, str] = {}
    if isinstance(desc, dict):
        for k in ("desc", "active", "passive", "t1_desc", "t2_desc", "t3_desc"):
            if desc.get(k):
                desc_clean[k] = to_ascii(desc[k])
    elif isinstance(desc, str) and desc.strip():
        desc_clean["desc"] = to_ascii(desc)
    upgrades = []
    for idx, upg in enumerate(raw_ab.get("upgrades") or [], 1):
        pu = []
        for p in (upg.get("property_upgrades") or []):
            pu.append({
                "name": to_ascii(p.get("name")),
                "bonus": to_ascii(p.get("bonus")),
                "upgrade_type": to_ascii(p.get("upgrade_type") or ""),
                "scale_stat_filter": to_ascii(p.get("scale_stat_filter") or ""),
            })
        upgrades.append({"tier": idx, "desc": desc_clean.get(f"t{idx}_desc", ""), "property_upgrades": pu})
    return {
        "slot": slot,
        "ability_id": int(raw_ab["id"]),
        "class_name": to_ascii(raw_ab.get("class_name")),
        "name": to_ascii(raw_ab.get("name")),
        "ability_type": to_ascii(raw_ab.get("ability_type")),
        "behaviours": [to_ascii(b) for b in (raw_ab.get("behaviours") or [])],
        "description": {k: v for k, v in desc_clean.items() if k in ("desc", "active", "passive")},
        "properties": clean_ability_props(raw_ab.get("properties")),
        "upgrades": upgrades,
    }


def extract_base_stats(hero_obj: dict[str, Any]) -> dict[str, Any]:
    keep = (
        "max_health", "max_move_speed", "sprint_speed", "stamina",
        "stamina_regen_per_second", "light_melee_damage", "heavy_melee_damage",
        "base_health_regen", "bullet_armor_damage_reduction",
        "tech_armor_damage_reduction", "crit_damage_received_scale",
    )
    ss = hero_obj.get("starting_stats") or {}
    out: dict[str, Any] = {
        "hero_type": to_ascii(hero_obj.get("hero_type") or ""),
        "complexity": hero_obj.get("complexity"),
    }
    for k in keep:
        v = ss.get(k)
        if isinstance(v, dict):
            v = v.get("value")
        if v is not None:
            out[k] = round(float(v), 3) if isinstance(v, (int, float)) else to_ascii(v)
    return out


def extract_weapon_summary(hero_obj: dict[str, Any], raw_by_cls: dict[str, dict[str, Any]]) -> dict[str, Any]:
    wcls = (hero_obj.get("items") or {}).get("weapon_primary")
    raw_w = raw_by_cls.get(wcls, {}) if wcls else {}
    wi = raw_w.get("weapon_info") or {}
    keep = (
        "bullet_damage", "bullets", "cycle_time", "clip_size", "reload_duration",
        "bullet_speed", "damage_falloff_start_range", "damage_falloff_end_range",
        "damage_falloff_end_scale", "range", "burst_shot_count", "intra_burst_cycle_time",
    )
    out: dict[str, Any] = {"class_name": to_ascii(wcls or ""), "name": to_ascii(raw_w.get("name") or "")}
    for k in keep:
        if wi.get(k) is not None:
            v = wi[k]
            out[k] = round(float(v), 4) if isinstance(v, (int, float)) else to_ascii(v)
    return out


def build_phase2a_item_candidates(shop_by_id: dict[int, Any], raw_by_id: dict[int, dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for it in sorted(shop_by_id.values(), key=lambda x: (x.slot, x.tier, x.name)):
        raw = raw_by_id.get(it.id, {})
        parts = []
        desc = raw.get("description")
        if isinstance(desc, dict):
            for k in ("desc", "active", "passive"):
                if desc.get(k):
                    parts.append(to_ascii(desc[k]))
        elif isinstance(desc, str):
            parts.append(to_ascii(desc))
        for sec in (raw.get("tooltip_sections") or []):
            for attr in (sec.get("section_attributes") or []):
                if attr.get("loc_string"):
                    parts.append(to_ascii(attr["loc_string"]))
        txt = to_ascii(" | ".join(parts))
        non_inn = sorted(it.active_keys | it.passive_keys)
        inn = sorted(it.innate_keys)
        hay_ap = (txt + " " + " ".join(non_inn)).lower()
        hay_inn = " ".join(inn).lower()
        tags = [c for c, pat in PHASE2A_CAT_PATTERNS if re.search(pat, hay_ap)]
        itags = [c for c, pat in PHASE2A_CAT_PATTERNS if c not in tags and re.search(pat, hay_inn)]
        rows.append({
            "item_id": int(it.id), "name": to_ascii(it.name), "slot": to_ascii(it.slot),
            "tier": int(it.tier), "cost": int(it.cost), "is_active": bool(it.is_active),
            "matched_tags": tags, "innate_tags": itags,
            "active_keys": sorted(it.active_keys), "passive_keys": sorted(it.passive_keys),
            "desc_snippet": txt[:260],
        })
    return rows


def compute_train_telemetry(parquet_path: Path, shop_by_id: dict[int, Any]) -> tuple[dict[str, Any], dict[int, dict[str, Any]]]:
    assert_not_vault(parquet_path)
    fort_id = next(it.id for it in shop_by_id.values() if it.name == "Fortitude")
    hrite_id = next(it.id for it in shop_by_id.values() if it.name == "Healing Rite")
    shop_ids = list(shop_by_id.keys())
    bul_cols = [f"cus_out_bullet_dist_{b}" for b in DIST_BANDS]
    ab_cols = [f"cus_out_ability_dist_{b}" for b in DIST_BANDS]
    need_cols = [
        "match_id", "start_time", "team", "hero_id", "won", "items_item_id",
        "stats_player_healing", "stats_self_healing", "stats_teammate_healing", "stats_heal_lost",
        "stats_player_barriering", "stats_teammate_barriering", "stats_absorption_provided",
        "stats_bullet_kills", "stats_melee_kills", "stats_ability_kills",
        "cus_parry_success", "cus_parry_miss", "cus_acc_immobile_hits",
    ] + bul_cols + ab_cols
    df = pl.read_parquet(parquet_path, columns=need_cols)
    n_matches = int(df["match_id"].n_unique())
    meta = {
        "parquet_path": str(parquet_path).replace("\\", "/"),
        "n_matches": n_matches,
        "min_start_time_utc": str(df["start_time"].min()),
        "max_start_time_utc": str(df["start_time"].max()),
    }
    b_team = df.filter(pl.col("hero_id") == BILLY_HERO_ID).select(["match_id", pl.col("team").alias("b_team")])
    en = df.join(b_team, on="match_id", how="inner").filter(pl.col("hero_id") != BILLY_HERO_ID)
    exprs = [
        (pl.col("team") != pl.col("b_team")).alias("is_enemy"),
        pl.col("stats_player_healing").list.last().fill_null(0).alias("pheal"),
        pl.col("stats_self_healing").list.last().fill_null(0).alias("sheal"),
        pl.col("stats_teammate_healing").list.last().fill_null(0).alias("theal"),
        pl.col("stats_heal_lost").list.last().fill_null(0).alias("hlost"),
        pl.col("stats_player_barriering").list.last().fill_null(0).alias("pbarr"),
        pl.col("stats_teammate_barriering").list.last().fill_null(0).alias("tbarr"),
        pl.col("stats_absorption_provided").list.last().fill_null(0).alias("abs_prov"),
        pl.col("stats_bullet_kills").list.last().fill_null(0).alias("bkills"),
        pl.col("stats_melee_kills").list.last().fill_null(0).alias("mkills"),
        pl.col("stats_ability_kills").list.last().fill_null(0).alias("akills"),
        pl.col("cus_parry_success").list.sum().fill_null(0).alias("pok"),
        pl.col("cus_parry_miss").list.sum().fill_null(0).alias("pmiss"),
        pl.col("cus_acc_immobile_hits").list.sum().fill_null(0).alias("immob"),
        pl.col("items_item_id").list.contains(fort_id).cast(pl.Int8).alias("has_fort"),
        pl.col("items_item_id").list.contains(hrite_id).cast(pl.Int8).alias("has_hrite"),
    ]
    for b in DIST_BANDS:
        exprs.append(pl.col(f"cus_out_bullet_dist_{b}").list.sum().fill_null(0).alias(f"bd_{b}"))
        exprs.append(pl.col(f"cus_out_ability_dist_{b}").list.sum().fill_null(0).alias(f"ad_{b}"))
    flat = en.select(["match_id", "hero_id", "won"] + exprs)
    aggs = [
        pl.len().alias("n_all"), pl.col("is_enemy").sum().alias("n_en"),
        pl.col("won").filter(pl.col("is_enemy")).mean().alias("en_wr"),
        pl.col("pheal").mean().alias("pheal"), pl.col("sheal").mean().alias("sheal"),
        pl.col("theal").mean().alias("theal"), pl.col("hlost").mean().alias("hlost"),
        pl.col("pheal").filter(pl.col("has_fort") == 0).mean().alias("pheal_nofort"),
        pl.col("has_fort").mean().alias("fort_rt"), pl.col("has_hrite").mean().alias("hrite_rt"),
        pl.col("pbarr").mean().alias("pbarr"), pl.col("tbarr").mean().alias("tbarr"),
        pl.col("abs_prov").mean().alias("abs_prov"),
        pl.col("bkills").sum().alias("bk"), pl.col("mkills").sum().alias("mk"), pl.col("akills").sum().alias("ak"),
        pl.col("pok").mean().alias("pok"), pl.col("pmiss").mean().alias("pmiss"),
        (pl.col("immob") > 0).mean().alias("immob_nz"), pl.col("immob").mean().alias("immob_mean"),
    ]
    for b in DIST_BANDS:
        aggs.append(pl.col(f"bd_{b}").sum().alias(f"bd_{b}"))
        aggs.append(pl.col(f"ad_{b}").sum().alias(f"ad_{b}"))
    hstats = flat.group_by("hero_id").agg(aggs)
    it_cnts = (
        en.select(["match_id", "hero_id", "items_item_id"]).explode("items_item_id")
        .filter(pl.col("items_item_id").is_in(shop_ids))
        .unique(subset=["match_id", "hero_id", "items_item_id"])
        .group_by(["hero_id", "items_item_id"]).len()
    )
    top_it: dict[int, list[tuple[str, int]]] = defaultdict(list)
    for hid, iid, cnt in it_cnts.sort(["hero_id", "len"], descending=[False, True]).iter_rows():
        if len(top_it[int(hid)]) < 6:
            top_it[int(hid)].append((to_ascii(shop_by_id[int(iid)].name), int(cnt)))
    telem: dict[int, dict[str, Any]] = {}
    for r in hstats.iter_rows(named=True):
        hid = int(r["hero_id"])
        n_all = int(r["n_all"])
        b_tot = sum(int(r[f"bd_{b}"]) for b in DIST_BANDS)
        a_tot = sum(int(r[f"ad_{b}"]) for b in DIST_BANDS)
        da_tot = max(1, b_tot + a_tot)
        k_tot = max(1, int(r["bk"]) + int(r["mk"]) + int(r["ak"]))
        bins = [int(r[f"bd_{b}"]) + int(r[f"ad_{b}"]) for b in DIST_BANDS]
        d_tot = max(1, sum(bins))
        med_m = DIST_MIDS_M[int(np.searchsorted(np.cumsum(bins) / d_tot, 0.5))]
        telem[hid] = {
            "n_all_matches": n_all, "n_enemy_matches": int(r["n_en"]),
            "enemy_pick_rate_pct": round(100.0 * int(r["n_en"]) / n_matches, 2),
            "enemy_wr_vs_billy_pct": round(100.0 * float(r["en_wr"]), 2),
            "bullet_dmg_share_pct": round(100.0 * b_tot / da_tot, 1),
            "ability_dmg_share_pct": round(100.0 * a_tot / da_tot, 1),
            "bullet_kill_share_pct": round(100.0 * int(r["bk"]) / k_tot, 1),
            "melee_kill_share_pct": round(100.0 * int(r["mk"]) / k_tot, 1),
            "ability_kill_share_pct": round(100.0 * int(r["ak"]) / k_tot, 1),
            "dist_lt20m_pct": round(100.0 * (bins[0] + bins[1]) / d_tot, 1),
            "dist_ge30m_pct": round(100.0 * sum(bins[2:]) / d_tot, 1),
            "dist_median_m": int(med_m),
            "dist_band_pct": {b: round(100.0 * bins[i] / d_tot, 1) for i, b in enumerate(DIST_BANDS)},
            "mean_player_healing": round(float(r["pheal"]), 1),
            "mean_self_healing": round(float(r["sheal"]), 1),
            "mean_teammate_healing": round(float(r["theal"]), 1),
            "mean_pheal_no_fortitude": round(float(r["pheal_nofort"] or 0.0), 1),
            "mean_heal_lost": round(float(r["hlost"]), 1),
            "fortitude_buy_rate_pct": round(100.0 * float(r["fort_rt"]), 1),
            "healing_rite_buy_rate_pct": round(100.0 * float(r["hrite_rt"]), 1),
            "mean_player_barriering": round(float(r["pbarr"]), 1),
            "mean_teammate_barriering": round(float(r["tbarr"]), 1),
            "mean_absorption_provided": round(float(r["abs_prov"]), 1),
            "mean_parry_success": round(float(r["pok"]), 2),
            "mean_parry_miss": round(float(r["pmiss"]), 2),
            "immobile_hits_nz_pct": round(100.0 * float(r["immob_nz"]), 2),
            "mean_immobile_hits": round(float(r["immob_mean"]), 2),
            "top6_items": [{"name": nm, "buy_rate_pct": round(100.0 * c / max(1, n_all), 1)} for nm, c in top_it[hid]],
        }
    return meta, telem


def generate_packets(parquet_path: Path, assets_dir: Path, out_dir: Path) -> None:
    t0 = time.perf_counter()
    assert_not_vault(parquet_path)
    out_dir.mkdir(parents=True, exist_ok=True)
    shop_by_id, _, _, _ = items_v4.load_shop_and_hero(assets_dir, Path("data/billy_empirical_audit.json"), BILLY_HERO_ID)
    raw_items = json.loads((assets_dir / "items.json").read_text(encoding="utf-8-sig"))
    raw_heroes = json.loads((assets_dir / "heroes.json").read_text(encoding="utf-8-sig"))
    raw_by_id = {int(x["id"]): x for x in raw_items if isinstance(x, dict) and "id" in x}
    raw_by_cls = {x["class_name"]: x for x in raw_items if isinstance(x, dict) and "class_name" in x}
    hero_by_id = {int(h["id"]): h for h in raw_heroes if isinstance(h, dict) and "id" in h}
    train_meta, telem = compute_train_telemetry(parquet_path, shop_by_id)
    locked_all = [hid for hids in LOCKED_BATCHES.values() for hid in hids]
    if len(locked_all) != 43 or len(set(locked_all)) != 43 or BILLY_HERO_ID in locked_all or set(locked_all) != set(telem.keys()):
        raise RuntimeError(f"Hero coverage mismatch: locked={len(locked_all)}, telem={len(telem)}")
    batch_summaries = []
    for bid, hids in sorted(LOCKED_BATCHES.items()):
        heroes_out = []
        for hid in hids:
            hobj = hero_by_id[hid]
            imap = hobj.get("items") or {}
            abilities = []
            for sk in ("signature1", "signature2", "signature3", "signature4"):
                acls = imap.get(sk)
                if acls and acls in raw_by_cls:
                    abilities.append(extract_ability_vdata(sk, raw_by_cls[acls]))
            if len(abilities) != 4:
                raise RuntimeError(f"Hero {hid} expected 4 abilities, got {len(abilities)}")
            heroes_out.append({
                "hero_id": hid, "name": to_ascii(hobj.get("name")), "class_name": to_ascii(hobj.get("class_name")),
                "batch_id": bid, "base_stats": extract_base_stats(hobj),
                "weapon_summary": extract_weapon_summary(hobj, raw_by_cls),
                "telemetry": telem[hid], "abilities": abilities,
            })
        pkt = {"schema_version": "v11_audit_packet_v1", "batch_id": bid, "hero_count": len(heroes_out), "train_source": train_meta, "heroes": heroes_out}
        bp = out_dir / f"batch_{bid}.json"
        bp.write_text(json.dumps(pkt, indent=2, ensure_ascii=True) + "\n", encoding="utf-8", newline="\n")
        pks = [h["telemetry"]["enemy_pick_rate_pct"] for h in heroes_out]
        buls = [h["telemetry"]["bullet_dmg_share_pct"] for h in heroes_out]
        batch_summaries.append({
            "batch_id": bid, "file": f"data/audit_packets/batch_{bid}.json", "hero_count": len(heroes_out),
            "hero_ids": hids, "hero_names": [h["name"] for h in heroes_out],
            "mean_enemy_pick_rate_pct": round(float(np.mean(pks)), 2), "sum_enemy_pick_rate_pct": round(float(np.sum(pks)), 1),
            "mean_bullet_dmg_share_pct": round(float(np.mean(buls)), 1),
            "kit_sustain_ge3500_count": sum(1 for h in heroes_out if h["telemetry"]["mean_pheal_no_fortitude"] >= 3500.0),
            "barrier_ge1500_count": sum(1 for h in heroes_out if h["telemetry"]["mean_player_barriering"] >= 1500.0),
        })
    manifest = {
        "schema_version": "v11_audit_manifest_v1",
        "patch_anchor": "Pre-Broker Patch 5044 / Client 6913",
        "architecture_note": "Hero-kit physics decoupled from counterbuy sorting. Phase 1A audits what enemy kits physically do across 14 orthogonal axes; Phase 2A couples shop items to axes mechanically.",
        "train_source": train_meta, "axes_14": AXES_14, "rubric": RUBRIC_SPEC,
        "batches": batch_summaries,
        "phase2a_axis_coupling_candidates": build_phase2a_item_candidates(shop_by_id, raw_by_id),
    }
    mp = out_dir / "manifest.json"
    mp.write_text(json.dumps(manifest, indent=2, ensure_ascii=True) + "\n", encoding="utf-8", newline="\n")
    print(f"Generated manifest.json + batch_1..4.json in {out_dir} ({time.perf_counter() - t0:.2f}s)")


def print_batch_slice(out_dir: Path, batch_id: int, slice_str: str) -> None:
    pkt = json.loads((out_dir / f"batch_{batch_id}.json").read_text(encoding="utf-8-sig"))
    heroes = pkt["heroes"]
    parts = slice_str.split(":")
    s_idx = int(parts[0]) if parts[0] else 0
    e_idx = int(parts[1]) if len(parts) > 1 and parts[1] else len(heroes)
    sub = heroes[s_idx:e_idx]
    print(f"=== BATCH {batch_id} SLICE [{s_idx}:{e_idx}] ({len(sub)}/{len(heroes)} heroes) ===")
    for h in sub:
        t = h["telemetry"]
        bs = h["base_stats"]
        wp = h["weapon_summary"]
        print(f"\n--- HERO {h['hero_id']}: {h['name']} (Batch {h['batch_id']}) ---")
        print(f"  BASE: hp={bs.get('max_health')} ms={bs.get('max_move_speed')} stam={bs.get('stamina')} lmelee={bs.get('light_melee_damage')} hmelee={bs.get('heavy_melee_damage')} type={bs.get('hero_type')}")
        print(f"  WPN:  {wp.get('name')} dmg={wp.get('bullet_damage')}x{wp.get('bullets')} cyc={wp.get('cycle_time')} clip={wp.get('clip_size')} rld={wp.get('reload_duration')} falloff={wp.get('damage_falloff_start_range')}->{wp.get('damage_falloff_end_range')}")
        print(f"  TEL1: EnPk={t['enemy_pick_rate_pct']}% EnWR={t['enemy_wr_vs_billy_pct']}% Bul/Ab={t['bullet_dmg_share_pct']}%/{t['ability_dmg_share_pct']}% Kills(B/M/A)={t['bullet_kill_share_pct']}/{t['melee_kill_share_pct']}/{t['ability_kill_share_pct']}% Dist(<20/>=30/med)={t['dist_lt20m_pct']}%/{t['dist_ge30m_pct']}%/{t['dist_median_m']}m")
        print(f"  TEL2: PHeal={t['mean_player_healing']} (NoFt={t['mean_pheal_no_fortitude']} Self={t['mean_self_healing']} Team={t['mean_teammate_healing']} Fort={t['fortitude_buy_rate_pct']}% HRite={t['healing_rite_buy_rate_pct']}% HLost={t['mean_heal_lost']}) PBarr={t['mean_player_barriering']} AbsProv={t['mean_absorption_provided']} ParryOK/Ms={t['mean_parry_success']}/{t['mean_parry_miss']} ImmobNZ={t['immobile_hits_nz_pct']}%")
        print("  TOP6: " + ", ".join(f"{x['name']}({x['buy_rate_pct']}%)" for x in t["top6_items"]))
        for ab in h["abilities"]:
            dtxt = " | ".join(f"{k}:{v}" for k, v in ab["description"].items())
            print(f"  [{ab['slot']}] {ab['name']} (id={ab['ability_id']}, {ab['ability_type']}) behav={ab['behaviours']}")
            print(f"    DESC: {dtxt}")
            print(f"    PROPS: {json.dumps(ab['properties'], ensure_ascii=True)}")
            for u in ab["upgrades"]:
                ups = "; ".join(f"{p['name']}:{p['bonus']}" for p in u["property_upgrades"])
                print(f"    T{u['tier']}: {u['desc']} [{ups}]")


def main() -> None:
    ap = argparse.ArgumentParser(description="Phase 1A-0 deterministic hero audit packet generator & reader.")
    ap.add_argument("--generate", action="store_true", help="Generate manifest.json and batch_1..4.json.")
    ap.add_argument("--print-batch", type=int, default=None, help="Print readable slice of batch B (1..4).")
    ap.add_argument("--slice", type=str, default="0:6", help="Hero slice START:END for --print-batch.")
    ap.add_argument("--parquet", type=Path, default=Path("data/v11_prebroker_train.parquet"))
    ap.add_argument("--assets-dir", type=Path, default=Path("data/assets"))
    ap.add_argument("--out-dir", type=Path, default=Path("data/audit_packets"))
    args = ap.parse_args()
    if args.generate:
        generate_packets(args.parquet, args.assets_dir, args.out_dir)
    if args.print_batch is not None:
        print_batch_slice(args.out_dir, args.print_batch, args.slice)
    if not args.generate and args.print_batch is None:
        ap.print_help()


if __name__ == "__main__":
    main()
