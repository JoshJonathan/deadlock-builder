from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
import polars as pl

DATA_DIR = Path("data")
ASSETS_DIR = DATA_DIR / "assets"
CACHE_PATH = DATA_DIR / "phantom_billy_matches.parquet"
BILLY_HERO_ID = 72

AUDIT_ITEMS = [
    "Spirit Snatch",
    "Enchanter's Emblem",
    "Weapon Shielding",
    "Spirit Shielding",
    "Battle Vest",
    "Guardian Ward",
    "Bullet Resilience",
    "Spirit Resilience",
    "Colossus",
    "Juggernaut",
    "Plated Armor",
    "Spellbreaker",
    "Lifestrike",
    "Crushing Fists",
    "Melee Charge",
    "Hunter's Aura",
    "Bullet Resist Shredder",
    "Stalker",
    "Close Quarters",
    "Point Blank",
    "Berserker",
    "Swift Striker",
    "Cultist Sacrifice",
    "Rapid Recharge",
    "Compress Cooldown",
    "Greater Expansion",
    "Mystic Slow",
    "Enduring Speed",
    "Dispel Magic",
    "Healbane",
    "Decay",
    "Inhibitor",
    "Phantom Strike",
    "Ethereal Shift",
    "Unstoppable",
]

TAG_RE = re.compile(r"<[^>]+>")


def clean_html(s: str | None) -> str:
    if not s:
        return ""
    return " ".join(TAG_RE.sub("", s).split())


def main() -> None:
    items_raw = json.loads((ASSETS_DIR / "items.json").read_text(encoding="utf-8"))
    shop_by_name = {
        str(i["name"]): i
        for i in items_raw
        if isinstance(i, dict) and i.get("type") == "upgrade" and int(i.get("item_tier") or 99) <= 4
    }
    shop_by_id = {int(v["id"]): v for v in shop_by_name.values()}

    print("=" * 92)
    print("A. EXACT PATCH 5044 .VDATA PROPERTIES & TOOLTIP CONDITIONS FOR ALL KEY BILLY ITEMS")
    print("=" * 92)
    for name in AUDIT_ITEMS:
        it = shop_by_name.get(name)
        if not it:
            print(f"\n[MISSING] {name}")
            continue
        props = {}
        for k, v in (it.get("properties") or {}).items():
            val = v.get("value", v.get("raw_value")) if isinstance(v, dict) else v
            if val not in (None, "", "0", 0, 0.0, "-1", "-1.0", "1") or k in ("AbilityCharges", "BonusAbilityCharges", "Stamina"):
                if k not in ("AbilityUnitTargetLimit", "AbilityCooldownBetweenCharge", "ChannelMoveSpeed"):
                    props[k] = val

        print(f"\n[{name}] T{it.get('item_tier')} {it.get('item_slot_type')} | cost={it.get('cost')} | active={it.get('is_active_item')} | comp={it.get('component_items')}")
        print(f"  props: {props}")
        for sec in it.get("tooltip_sections") or []:
            stype = sec.get("section_type", "unknown")
            for attr in sec.get("section_attributes") or []:
                loc = clean_html(attr.get("loc_string"))
                p_list = []
                for key in ("properties", "important_properties", "elevated_properties"):
                    for p in attr.get(key) or []:
                        p_list.append(p.get("important_property") if isinstance(p, dict) else str(p))
                loc_str = f" | text: {loc}" if loc else ""
                print(f"  [{stype}] keys={p_list}{loc_str}")

    print("\n" + "=" * 92)
    print("B. PARQUET SCHEMA & EMPIRICAL PHANTOM+ ENEMY LOBBY DISTRIBUTION")
    print("=" * 92)
    df = pl.read_parquet(CACHE_PATH)
    print("Parquet columns:", df.columns)

    # Group by match and measure enemy team shop spend split (W/V/S) and key enemy threat items
    match_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in df.iter_rows(named=True):
        match_groups[int(row["match_id"])].append(row)

    w_shares, s_shares, v_shares = [], [], []
    gun_heavy, spirit_heavy, balanced = 0, 0, 0
    enemy_antiheal_counts = []
    enemy_silence_cc_counts = []
    enemy_dmg_gun_shares = []

    antiheal_names = {"Healbane", "Toxic Bullets", "Decay", "Inhibitor"}
    cc_silence_names = {"Curse", "Silencer", "Silence Wave", "Slowing Hex", "Knockdown", "Focus Lens"}

    has_dmg_cols = "player_damage" in df.columns or "stats_player_damage" in df.columns
    print(f"Total matches in cache: {len(match_groups)} | Has damage columns: {has_dmg_cols}")

    for mid, players in match_groups.items():
        billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
        if not billy:
            continue
        b_team = billy["team"]
        enemies = [p for p in players if p["team"] != b_team]
        if not enemies:
            continue

        e_spend = {"weapon": 0, "vitality": 0, "spirit": 0}
        ah_cnt = 0
        cc_cnt = 0
        for e in enemies:
            iids = e["items_item_id"] or []
            solds = e["items_sold_time_s"] or []
            seen_e = set()
            for idx, iid in enumerate(iids):
                iid_int = int(iid)
                sold_t = int(solds[idx]) if idx < len(solds) and solds[idx] is not None else 0
                if sold_t != 0 or iid_int not in shop_by_id or iid_int in seen_e:
                    continue
                seen_e.add(iid_int)
                it = shop_by_id[iid_int]
                e_spend[it["item_slot_type"]] += int(it.get("cost") or 0)
                if it["name"] in antiheal_names:
                    ah_cnt += 1
                if it["name"] in cc_silence_names:
                    cc_cnt += 1

        tot = max(1, e_spend["weapon"] + e_spend["vitality"] + e_spend["spirit"])
        ws = e_spend["weapon"] / tot
        ss = e_spend["spirit"] / tot
        vs = e_spend["vitality"] / tot
        w_shares.append(ws)
        s_shares.append(ss)
        v_shares.append(vs)
        enemy_antiheal_counts.append(ah_cnt)
        enemy_silence_cc_counts.append(cc_cnt)

        # Offensive spend ratio W / (W + S)
        off_tot = max(1, e_spend["weapon"] + e_spend["spirit"])
        w_off = e_spend["weapon"] / off_tot
        enemy_dmg_gun_shares.append(w_off)
        if w_off >= 0.56:
            gun_heavy += 1
        elif w_off <= 0.44:
            spirit_heavy += 1
        else:
            balanced += 1

    n = len(w_shares)
    print(f"Enemy Shop Spend Shares (n={n} lobbies):")
    print(f"  Weapon   : p10={np.percentile(w_shares,10):.1%}, p25={np.percentile(w_shares,25):.1%}, p50={np.percentile(w_shares,50):.1%}, p75={np.percentile(w_shares,75):.1%}, p90={np.percentile(w_shares,90):.1%}")
    print(f"  Vitality : p10={np.percentile(v_shares,10):.1%}, p25={np.percentile(v_shares,25):.1%}, p50={np.percentile(v_shares,50):.1%}, p75={np.percentile(v_shares,75):.1%}, p90={np.percentile(v_shares,90):.1%}")
    print(f"  Spirit   : p10={np.percentile(s_shares,10):.1%}, p25={np.percentile(s_shares,25):.1%}, p50={np.percentile(s_shares,50):.1%}, p75={np.percentile(s_shares,75):.1%}, p90={np.percentile(s_shares,90):.1%}")
    print(f"Enemy Offensive Ratio W/(W+S): p10={np.percentile(enemy_dmg_gun_shares,10):.1%}, p25={np.percentile(enemy_dmg_gun_shares,25):.1%}, p50={np.percentile(enemy_dmg_gun_shares,50):.1%}, p75={np.percentile(enemy_dmg_gun_shares,75):.1%}, p90={np.percentile(enemy_dmg_gun_shares,90):.1%}")
    print(f"Lobby Threat Archetype Split: Gun-Heavy (>56% W)={gun_heavy/n:.1%} | Balanced={balanced/n:.1%} | Spirit-Heavy (<44% W)={spirit_heavy/n:.1%}")
    print(f"Enemy Anti-Heal items/lobby: mean={np.mean(enemy_antiheal_counts):.2f}, p50={np.median(enemy_antiheal_counts):.0f}, p90={np.percentile(enemy_antiheal_counts,90):.0f}")
    print(f"Enemy Silence/CC items/lobby: mean={np.mean(enemy_silence_cc_counts):.2f}, >=2 items in {np.mean(np.array(enemy_silence_cc_counts)>=2):.1%} of lobbies")


if __name__ == "__main__":
    main()