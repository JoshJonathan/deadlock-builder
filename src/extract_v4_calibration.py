from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
CACHE_PATH = DATA_DIR / "phantom_billy_matches.parquet"
OUT_CAL = DATA_DIR / "v4_calibration.json"
BILLY_HERO_ID = 72
TAG_RE = re.compile(r"<[^>]+>")

REMAINING_ITEMS = [
    "Colossus",
    "Spirit Snatch",
    "Spirit Strike",
    "Extra Health",
    "Grit",
    "Melee Lifesteal",
    "Extra Charge",
    "Mystic Expansion",
    "Superior Cooldown",
    "Transcendent Cooldown",
    "Duration Extender",
    "Superior Duration",
    "Extra Stamina",
    "Kinetic Dash",
    "Active Reload",
    "Hollow Point",
    "Weakening Headshot",
    "Weighted Shots",
    "Slowing Hex",
    "Knockdown",
    "Curse",
    "Silencer",
    "Divine Barrier",
    "Refresher",
    "Scourge",
    "Tankbuster",
    "Toxic Bullets",
    "Fortitude",
    "Warp Stone",
    "Majestic Leap",
    "Veil Walker",
    "Sprint Boots",
    "Blood Tribute",
    "Fury Trance",
    "Glass Cannon",
    "Metal Skin",
    "Counterspell",
    "Debuff Reducer",
    "Cold Front",
    "Titanic Magazine",
    "Extended Magazine",
    "Rapid Rounds",
]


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
    shop_by_name = {
        str(i["name"]): i
        for i in items_raw
        if isinstance(i, dict) and i.get("type") == "upgrade" and int(i.get("item_tier") or 99) <= 4
    }
    kit_by_id = {
        int(i["id"]): str(i["name"])
        for i in items_raw
        if isinstance(i, dict) and i.get("hero") == BILLY_HERO_ID
    }
    shop_by_id = {int(v["id"]): str(v["name"]) for v in shop_by_name.values()}

    # Add any stamina-named items dynamically
    stamina_names = [n for n in shop_by_name if "stamina" in n.lower()]
    inspect_list = list(dict.fromkeys(REMAINING_ITEMS + stamina_names))

    print("=" * 92)
    print("1. EXACT UNITS (postfix) & SCALE FUNCTIONS FOR CRITICAL/REMAINING ITEMS")
    print("=" * 92)
    for nm in inspect_list:
        it = shop_by_name.get(nm)
        if not it:
            print(f"  [MISSING] {nm}")
            continue
        rich_props = {}
        for k, v in (it.get("properties") or {}).items():
            if k in ("AbilityUnitTargetLimit", "AbilityCooldownBetweenCharge", "ChannelMoveSpeed"):
                continue
            if isinstance(v, dict):
                val = v.get("value", v.get("raw_value"))
                if val in (None, "", "0", 0, 0.0, "-1", "-1.0"):
                    continue
                pf = v.get("postfix") or ""
                sf = v.get("scale_function")
                sf_str = ""
                if isinstance(sf, dict) and sf.get("stat_scale"):
                    sf_str = f" (+{sf.get('stat_scale')}*{sf.get('specific_stat_scale_type', 'SP')})"
                rich_props[k] = f"{val}{pf}{sf_str}"
            elif v not in (None, "", "0", 0, 0.0, "-1", "-1.0"):
                rich_props[k] = str(v)

        sec_tags = []
        for sec in it.get("tooltip_sections") or []:
            st = sec.get("section_type", "?")
            keys = []
            txt = []
            for a in sec.get("section_attributes") or []:
                if a.get("loc_string"):
                    txt.append(clean_html(a["loc_string"]))
                for kp in ("properties", "important_properties", "elevated_properties"):
                    for p in a.get(kp) or []:
                        keys.append(p.get("important_property") if isinstance(p, dict) else str(p))
            sec_tags.append(f"{st}:{keys}" + (f" ({txt[0][:95]})" if txt else ""))
        print(f"\n[{nm}] T{it.get('item_tier')} {it.get('item_slot_type')} cost={it.get('cost')} act={it.get('is_active_item')} comp={it.get('component_items')}")
        print(f"  props: {rich_props}")
        print(f"  secs : {' | '.join(sec_tags)}")

    # 2. Extract real empirical telemetry from the 8,414 cached Phantom+ matches
    print("\n" + "=" * 92)
    print("2. EMPIRICAL PHANTOM+ COMBAT TELEMETRY (8,414 MATCHES)")
    print("=" * 92)
    df = pl.read_parquet(CACHE_PATH)
    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in df.iter_rows(named=True):
        match_groups[int(row["match_id"])].append(row)

    # Checkpoints in game seconds (~6m, 14m, 23m, 32m corresponding to 4.8k, 14.4k, 25.6k, 38.4k)
    cp_times = {"early_4.8k": 360, "mid_14.4k": 840, "late_25.6k": 1380, "end_38.4k": 1920}
    enemy_hp_by_cp: dict[str, list[float]] = defaultdict(list)
    enemy_hps_by_cp: dict[str, list[float]] = defaultdict(list)
    enemy_sp_by_cp: dict[str, list[float]] = defaultdict(list)
    enemy_wp_by_cp: dict[str, list[float]] = defaultdict(list)
    billy_ttk_by_phase: dict[str, list[float]] = defaultdict(list)
    imbue_counts: dict[str, Counter[str]] = defaultdict(Counter)
    lobby_gun_kill_shares: list[float] = []
    billy_mitigated_shares: list[float] = []

    for mid, players in match_groups.items():
        billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
        if not billy:
            continue
        b_team = billy["team"]
        enemies = [p for p in players if p["team"] != b_team]

        # Billy death TTK by match phase
        d_times = billy.get("death_game_time_s") or []
        d_ttks = billy.get("death_ttk_s") or []
        for dt, ttk in zip(d_times, d_ttks):
            if dt is None or ttk is None or ttk <= 0 or ttk > 60:
                continue
            if dt < 600:
                billy_ttk_by_phase["early_4.8k"].append(float(ttk))
            elif dt < 1200:
                billy_ttk_by_phase["mid_14.4k"].append(float(ttk))
            elif dt < 1800:
                billy_ttk_by_phase["late_25.6k"].append(float(ttk))
            else:
                billy_ttk_by_phase["end_38.4k"].append(float(ttk))

        # Billy imbued ability targets
        iids = billy.get("items_item_id") or []
        imbs = billy.get("items_imbued_ability_id") or []
        for iid, imb in zip(iids, imbs):
            if imb and int(imb) in kit_by_id and int(iid) in shop_by_id:
                imbue_counts[shop_by_id[int(iid)]][kit_by_id[int(imb)]] += 1

        # Enemy telemetry at each checkpoint
        for cp_name, t_s in cp_times.items():
            if int(billy["duration_s"]) < t_s:
                continue
            for e in enemies:
                ts = e.get("stats_time_stamp_s")
                hp = val_at_time(ts, e.get("stats_max_health"), t_s)
                if hp and hp > 400:
                    enemy_hp_by_cp[cp_name].append(hp)
                sp = val_at_time(ts, e.get("stats_tech_power"), t_s)
                if sp is not None:
                    enemy_sp_by_cp[cp_name].append(sp)
                wp = val_at_time(ts, e.get("stats_weapon_power"), t_s)
                if wp is not None:
                    enemy_wp_by_cp[cp_name].append(wp)
                # Instantaneous healing rate over previous 300s window
                h_now = val_at_time(ts, e.get("stats_player_healing"), t_s)
                h_prev = val_at_time(ts, e.get("stats_player_healing"), max(60, t_s - 300))
                if h_now is not None and h_prev is not None and h_now >= h_prev:
                    enemy_hps_by_cp[cp_name].append((h_now - h_prev) / 300.0)

        # Enemy kill-source ratio (bullet vs ability kills across enemy team)
        tot_bk, tot_ak = 0.0, 0.0
        for e in enemies:
            bk = e.get("stats_bullet_kills") or []
            ak = e.get("stats_ability_kills") or []
            if bk:
                tot_bk += float(bk[-1] or 0)
            if ak:
                tot_ak += float(ak[-1] or 0)
        if tot_bk + tot_ak >= 12:
            lobby_gun_kill_shares.append(tot_bk / (tot_bk + tot_ak))

    cal: dict[str, Any] = {"checkpoints": {}, "imbues": {}}
    print("\nMeasured Enemy Stats & Billy Death TTK by Checkpoint:")
    for cp_name in cp_times:
        hps = enemy_hp_by_cp[cp_name]
        heals = enemy_hps_by_cp[cp_name]
        sps = enemy_sp_by_cp[cp_name]
        wps = enemy_wp_by_cp[cp_name]
        ttks = billy_ttk_by_phase[cp_name]
        row = {
            "enemy_hp_p50": round(float(np.median(hps)), 0) if hps else 0,
            "enemy_hp_p75": round(float(np.percentile(hps, 75)), 0) if hps else 0,
            "enemy_sp_p50": round(float(np.median(sps)), 1) if sps else 0,
            "enemy_sp_p75": round(float(np.percentile(sps, 75)), 1) if sps else 0,
            "enemy_wp_p50": round(float(np.median(wps)), 1) if wps else 0,
            "enemy_hps_p50": round(float(np.median(heals)), 1) if heals else 0,
            "enemy_hps_p75": round(float(np.percentile(heals, 75)), 1) if heals else 0,
            "billy_ttk_p25": round(float(np.percentile(ttks, 25)), 2) if ttks else 0,
            "billy_ttk_p50": round(float(np.median(ttks)), 2) if ttks else 0,
            "billy_ttk_p75": round(float(np.percentile(ttks, 75)), 2) if ttks else 0,
        }
        cal["checkpoints"][cp_name] = row
        print(
            f"  {cp_name:<10} | EnemyHP p50={row['enemy_hp_p50']:4.0f} (p75={row['enemy_hp_p75']:4.0f}) | "
            f"EnemySP p50={row['enemy_sp_p50']:5.1f} (p75={row['enemy_sp_p75']:5.1f}) | "
            f"EnemyWP p50={row['enemy_wp_p50']:5.1f} | "
            f"PerHeroHPS p50={row['enemy_hps_p50']:4.1f} (p75={row['enemy_hps_p75']:4.1f}) | "
            f"BillyTTK p25/50/75={row['billy_ttk_p25']:.2f}/{row['billy_ttk_p50']:.2f}/{row['billy_ttk_p75']:.2f}s"
        )

    gk = np.array(lobby_gun_kill_shares)
    cal["enemy_gun_kill_share"] = {
        "p10": round(float(np.percentile(gk, 10)), 3),
        "p25": round(float(np.percentile(gk, 25)), 3),
        "p50": round(float(np.percentile(gk, 50)), 3),
        "p75": round(float(np.percentile(gk, 75)), 3),
        "p90": round(float(np.percentile(gk, 90)), 3),
    }
    print(f"\nEnemy Gun-Kill Share (Bullet / [Bullet+Ability], n={len(gk)} lobbies):")
    print(" ", cal["enemy_gun_kill_share"])

    print("\nBilly Most-Imbued Abilities in Phantom+:")
    for item_nm, ctr in sorted(imbue_counts.items(), key=lambda kv: sum(kv[1].values()), reverse=True)[:12]:
        tot = sum(ctr.values())
        top = ", ".join(f"{ab}:{cnt/tot:.0%}" for ab, cnt in ctr.most_common(3))
        cal["imbues"][item_nm] = {ab: round(cnt / tot, 3) for ab, cnt in ctr.most_common(4)}
        print(f"  {item_nm:<22} (n={tot:>4}): {top}")

    OUT_CAL.write_text(json.dumps(cal, indent=2), encoding="utf-8")
    print(f"\nSaved v4 empirical calibration to {OUT_CAL}")


if __name__ == "__main__":
    main()