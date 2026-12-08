from __future__ import annotations

import random
import sys
from pathlib import Path


def patch_file(path: Path, replacements: list[tuple[str, str]], optional: bool = False) -> None:
    if not path.exists():
        if optional:
            return
        raise FileNotFoundError(path)
    text = path.read_text(encoding="utf-8")
    for idx, (old, new) in enumerate(replacements, 1):
        assert old in text, f"Patch #{idx} did not match in {path}"
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")
    print(f"Patched {path} ({len(replacements)} updates).")


# 1. Patch src/items_v4.py (Decay current-HP + Toxic Bullets buildup + common teammate-redundant shreds)
patch_file(
    Path("src/items_v4.py"),
    [
        (
            """        "bullet_shred_sources": [],
        "team_single_b_shred_sources": [],
        "spirit_shred_sources": [],
        "team_spirit_shred_sources": [],""",
            """        "bullet_shred_sources": [],
        "team_single_b_shred_sources": [],
        "spirit_shred_sources": [],
        "team_spirit_shred_sources": [],
        "common_b_shred_sources": [],
        "common_team_b_shred_sources": [],
        "common_s_shred_sources": [],
        "common_team_s_shred_sources": [],""",
        ),
        (
            """        elif nm == "Bullet Resist Shredder":
            shred = abs(it.prop("BulletArmorReduction")) / 100.0
            stats["bullet_shred_sources"].append(0.85 * shred)
            stats["team_single_b_shred_sources"].append(0.45 * shred)""",
            """        elif nm == "Bullet Resist Shredder":
            shred = abs(it.prop("BulletArmorReduction")) / 100.0
            stats["common_b_shred_sources"].append(0.85 * shred)
            stats["common_team_b_shred_sources"].append(0.45 * shred)""",
        ),
        (
            """        elif nm == "Mystic Vulnerability":
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["spirit_shred_sources"].append(0.85 * shred)
            stats["team_spirit_shred_sources"].append(0.65 * shred)""",
            """        elif nm == "Mystic Vulnerability":
            shred = abs(it.prop("TechArmorDamageReduction")) / 100.0
            stats["common_s_shred_sources"].append(0.85 * shred)
            stats["common_team_s_shred_sources"].append(0.65 * shred)""",
        ),
        (
            """        elif nm == "Decay":
            stats["antiheal_sources"].append(abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0)
            stats["proc_enemy_hp_pct_12s"] += 12.0 * 0.62 * (it.prop("DotHealthPercent") / 100.0)
        elif nm == "Toxic Bullets":
            stats["antiheal_sources"].append(abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0)
            stats["proc_enemy_hp_pct_12s"] += 7.5 * (it.prop("DotHealthPercent") / 100.0)
            stats["proc_enemy_hp_sp_coeff_12s"] += 7.5 * (it.scale("DotHealthPercent") / 100.0)""",
            """        elif nm == "Decay":
            # Single-target 10s active ticking on CURRENT HP (~48% avg across kill, ~88% active in 12s -> 4.2x)
            stats["antiheal_sources"].append(0.85 * (abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0))
            stats["proc_enemy_hp_pct_12s"] += 4.2 * (it.prop("DotHealthPercent") / 100.0)
        elif nm == "Toxic Bullets":
            # Buildup threshold on melee-weaving brawler delays bleed (~4.2s uptime, ~55% anti-heal uptime)
            stats["antiheal_sources"].append(0.55 * (abs(it.prop("HealAmpReceivePenaltyPercent")) / 100.0))
            stats["proc_enemy_hp_pct_12s"] += 4.2 * (it.prop("DotHealthPercent") / 100.0)
            stats["proc_enemy_hp_sp_coeff_12s"] += 4.2 * (it.scale("DotHealthPercent") / 100.0)""",
        ),
    ],
)

# 2. Patch src/heroes/billy.py (Chain Gang T2 CD + Bashdown-first skill order + Eternus aim/parry + 6v6 debuff redundancy)
patch_file(
    Path("src/heroes/billy.py"),
    [
        (
            """        # Chain Gang
        self.ult_cd_base = _ab_prop(cg, "AbilityCooldown", 175.0)[0]
        self.ult_dur = _ab_prop(cg, "AbilityDuration", 2.8)[0]""",
            """        # Chain Gang
        self.ult_cd_base = _ab_prop(cg, "AbilityCooldown", 175.0)[0]
        self.ult_cd_t2 = _ab_upg(cg, 2, "AbilityCooldown", False, -40.0)
        self.ult_dur = _ab_prop(cg, "AbilityDuration", 2.8)[0]""",
        ),
        (
            """    def evaluate_build(
        self,
        stats: dict[str, Any],
        item_names: set[str],
        cp: Checkpoint,
        archetype: str,
        total_souls: float | None = None,
        lobby_override: str | None = None,
        hps_override: float | None = None,
    ) -> BuildMetrics:""",
            """    def evaluate_build(
        self,
        stats: dict[str, Any],
        item_names: set[str],
        cp: Checkpoint,
        archetype: str,
        total_souls: float | None = None,
        lobby_override: str | None = None,
        hps_override: float | None = None,
        skill_order: str | None = None,
    ) -> BuildMetrics:""",
        ),
        (
            """        ram_t1 = ap >= 1
        blasted_t1 = ap >= 2
        blasted_t2 = ap >= 4
        blasted_t3 = ap >= 9
        cg_t1 = ap >= 10
        if archetype == "chain_gang_initiator":
            cg_t3_f = smooth_t(18.0)
            bash_t1 = ap >= 18
            bash_t2 = ap >= 20
            bash_t3_f = smooth_t(25.0)
            ram_t3 = ap >= 31
        else:
            bash_t1 = ap >= 11
            bash_t2 = ap >= 13
            bash_t3_f = smooth_t(18.0)
            ram_t3 = ap >= 25
            cg_t3_f = smooth_t(29.0)
        cg_t3 = cg_t3_f >= 0.5
        bash_t3 = bash_t3_f >= 0.5""",
            """        eff_order = skill_order or ("chain_gang_first" if archetype == "chain_gang_initiator" else "bashdown_first")
        if eff_order == "chain_gang_first":
            # Blasted T3 (9) -> CG T1 (10) -> CG T2 -40s CD (12) -> CG T3 (17) -> Bashdown T3 (25) -> Ram T3 (31)
            ram_t1 = ap >= 1
            blasted_t1 = ap >= 2
            blasted_t2 = ap >= 4
            blasted_t3 = ap >= 9
            cg_t1 = ap >= 10
            cg_t2 = ap >= 12
            cg_t3_f = smooth_t(17.5)
            bash_t1 = ap >= 18
            bash_t2 = ap >= 20
            bash_t3_f = smooth_t(25.0)
            ram_t3 = ap >= 31
        elif eff_order == "blasted_first":
            # Legacy Blasted T3 (9) -> CG T1 (10) -> Bashdown T3 (18) -> CG T2 (20) -> Ram T3 (25) -> CG T3 (29)
            ram_t1 = ap >= 1
            blasted_t1 = ap >= 2
            blasted_t2 = ap >= 4
            blasted_t3 = ap >= 9
            cg_t1 = ap >= 10
            bash_t1 = ap >= 11
            bash_t2 = ap >= 13
            bash_t3_f = smooth_t(18.0)
            cg_t2 = ap >= 20
            ram_t3 = ap >= 25
            cg_t3_f = smooth_t(29.0)
        else:
            # Live Top-2% / Eternus default (87% pick): Bashdown T3 first (10) -> CG T1 (11) -> Blasted T3 (18) -> CG T2 (20) -> CG T3 (25)
            ram_t1 = ap >= 1
            blasted_t1 = ap >= 2
            bash_t1 = ap >= 3
            bash_t2 = ap >= 5
            bash_t3_f = smooth_t(10.0)
            cg_t1 = ap >= 11
            blasted_t2 = ap >= 13
            blasted_t3 = ap >= 18
            cg_t2 = ap >= 20
            cg_t3_f = smooth_t(25.0)
            ram_t3 = ap >= 31
        cg_t3 = cg_t3_f >= 0.5
        bash_t3 = bash_t3_f >= 0.5""",
        ),
        (
            "        acc_crit = 0.68 * (1.0 + 0.14 * 0.65)",
            "        # Pro/Eternus headshot gun-weaving calibration (~22% headshot share)\n        acc_crit = 0.68 * (1.0 + 0.22 * 0.65)",
        ),
        (
            """            # AoE anti-heal (Healbane) hits clumped enemies via Bashdown/Chain Gang
            single_ah = dim_stack(stats["antiheal_sources"])
            aoe_ah = dim_stack(stats["aoe_antiheal_sources"])
            eff_ah_primary = dim_stack([single_ah, aoe_ah])
            virtual_antiheal_dps = eff_enemy_hps * (
                eff_ah_primary * 0.72 + aoe_ah * max(0.0, enc.aoe_cleave_targets - 1.0) * 0.45
            )""",
            """            # 6v6 Teammate debuff & anti-heal redundancy (0% in 1v1, scales with fight size & match phase)
            phase_ov = 0.20 if cp.budget <= 4800 else (0.60 if cp.budget <= 14400 else 1.00)
            ally_debuff_ov = 0.0 if enc.is_duel else ((0.28 if enc.name == "skirmish_3v3" else 0.48) * phase_ov)
            ally_ah_base = 0.0 if enc.is_duel else ((0.22 if enc.name == "skirmish_3v3" else 0.40) * phase_ov)
            if hps_override is not None:
                ally_ah_base *= 0.65

            # Marginal anti-heal gain above baseline ally anti-heal (diminishing stacking across 6v6 team)
            single_ah = dim_stack(stats["antiheal_sources"])
            aoe_ah = dim_stack(stats["aoe_antiheal_sources"])
            eff_ah_primary = dim_stack([single_ah, aoe_ah])
            marg_ah_primary = dim_stack([ally_ah_base, eff_ah_primary]) - ally_ah_base
            marg_ah_aoe = dim_stack([ally_ah_base * 0.70, aoe_ah]) - (ally_ah_base * 0.70)
            virtual_antiheal_dps = eff_enemy_hps * (
                marg_ah_primary * 0.55 + marg_ah_aoe * max(0.0, enc.aoe_cleave_targets - 1.0) * 0.40
            )""",
        ),
        (
            """                # Exact .vdata Chain Gang 175s cooldown availability
                ult_avail = min(1.0, 125.0 / max(60.0, self.ult_cd_base * ult_cdr_mult))""",
            """                # Exact .vdata Chain Gang cooldown (175s base, -40s at T2 = 135s)
                ult_cd_eff = (self.ult_cd_base + (self.ult_cd_t2 if cg_t2 else 0.0)) * ult_cdr_mult
                ult_avail = min(1.0, 125.0 / max(60.0, ult_cd_eff))""",
        ),
        (
            """                manual_light_12s = 1.4 * stickiness_mult * cc_act_mult
                # Phantom+ parry counterplay risk (~18% parried/baited on raw manual heavy melees)
                manual_heavy_12s = (0.50 if "Crushing Fists" in item_names else 0.30) * (0.7 + 0.3 * stickiness_mult) * 0.82 * cc_act_mult""",
            """                # Pro/Eternus parry discipline: tighter raw manual melees; parry-safe Bashdown T3 carries melee load
                manual_light_12s = 0.95 * stickiness_mult * cc_act_mult
                manual_heavy_12s = (0.35 if "Crushing Fists" in item_names else 0.18) * (0.7 + 0.3 * stickiness_mult) * 0.72 * cc_act_mult""",
        ),
        (
            """                b_shreds_enc = list(stats["bullet_shred_sources"]) + ([cf_shred] if cf_shred > 0 else []) + ([ha_shred_p] if ha_shred_p > 0 else [])
                total_b_shred = dim_stack(b_shreds_enc)
                team_b_srcs = list(stats["team_single_b_shred_sources"]) + ([cf_shred * 0.45] if cf_shred > 0 else []) + ([stats["hunter_aura_shred"] * enc.aoe_shred_mult] if stats["hunter_aura_shred"] > 0 else [])
                team_b_shred = dim_stack(team_b_srcs)

                s_shreds_enc = list(stats["spirit_shred_sources"]) + ([snatch_scale * stats["spirit_snatch_shred"]] if stats["spirit_snatch_shred"] > 0 else [])
                team_s_srcs = list(stats["team_spirit_shred_sources"]) + ([snatch_scale * stats["spirit_snatch_team_shred"]] if stats["spirit_snatch_team_shred"] > 0 else [])
                total_s_shred = dim_stack(s_shreds_enc)
                team_s_shred = dim_stack(team_s_srcs)""",
            """                non_ov = 1.0 - ally_debuff_ov
                c_b_sh = [x * non_ov for x in stats["common_b_shred_sources"]] if stats["common_b_shred_sources"] else []
                c_tb_sh = [x * non_ov for x in stats["common_team_b_shred_sources"]] if stats["common_team_b_shred_sources"] else []
                c_s_sh = [x * non_ov for x in stats["common_s_shred_sources"]] if stats["common_s_shred_sources"] else []
                c_ts_sh = [x * non_ov for x in stats["common_team_s_shred_sources"]] if stats["common_team_s_shred_sources"] else []

                b_shreds_enc = list(stats["bullet_shred_sources"]) + c_b_sh + ([cf_shred] if cf_shred > 0 else []) + ([ha_shred_p] if ha_shred_p > 0 else [])
                total_b_shred = dim_stack(b_shreds_enc)
                team_b_srcs = list(stats["team_single_b_shred_sources"]) + c_tb_sh + ([cf_shred * 0.45] if cf_shred > 0 else []) + ([stats["hunter_aura_shred"] * enc.aoe_shred_mult] if stats["hunter_aura_shred"] > 0 else [])
                team_b_shred = dim_stack(team_b_srcs)

                s_shreds_enc = list(stats["spirit_shred_sources"]) + c_s_sh + ([snatch_scale * stats["spirit_snatch_shred"]] if stats["spirit_snatch_shred"] > 0 else [])
                team_s_srcs = list(stats["team_spirit_shred_sources"]) + c_ts_sh + ([snatch_scale * stats["spirit_snatch_team_shred"]] if stats["spirit_snatch_team_shred"] > 0 else [])
                total_s_shred = dim_stack(s_shreds_enc)
                team_s_shred = dim_stack(team_s_srcs)""",
        ),
    ],
)

# 3. Patch src/solver.py (10-slot Walker constraint @ 25.6k + stronger 51.2k liquidity weight + v7.3 labels)
patch_file(
    Path("src/solver.py"),
    [
        (
            '            "late_25.6k", 25600, 27, 11,',
            '            "late_25.6k", 25600, 27, 10,',
        ),
        (
            '    cp_weight = {"early_4.8k": 0.12, "mid_14.4k": 0.22, "late_25.6k": 0.30, "end_38.4k": 0.28, "ultra_51.2k": 0.08}',
            '    cp_weight = {"early_4.8k": 0.10, "mid_14.4k": 0.20, "late_25.6k": 0.28, "end_38.4k": 0.28, "ultra_51.2k": 0.14}',
        ),
        (
            '    timer = StageTimer("SOLVER v7.2 RUNTIME PROFILE")',
            '    timer = StageTimer("SOLVER v7.3 RUNTIME PROFILE")',
        ),
        (
            '    mode_tag = "v7.2 DAY-0 ANALYTICAL" if args.day0 else "v7.2 6v6 AoE + SHARED-HP-BAR + ZERO-LEAK ENGINE"',
            '    mode_tag = "v7.3 DAY-0 ANALYTICAL" if args.day0 else "v7.3 PRO-PARITY 6v6 + 10-SLOT WALKER + ZERO-LEAK ENGINE"',
        ),
    ],
)

# 4. Patch src/validate_v7.py (v7.3 labels + Train-only Skill-Order A/B & Lagged-NW Mediator Check)
patch_file(
    Path("src/validate_v7.py"),
    [
        (
            '    timer = StageTimer("VALIDATE v7.1 RUNTIME PROFILE")',
            '    timer = StageTimer("VALIDATE v7.3 RUNTIME PROFILE")',
        ),
        (
            '    print("1. v7.1 PURE FIXED-TIME VALIDATION (Controls: billy_nw + item_spend + team_nw + badge + max_e_share + 12-Hero Draft FE | Clustered SEs)")',
            '    print("1. v7.3 PURE FIXED-TIME VALIDATION (Controls: billy_nw + item_spend + team_nw + badge + max_e_share + 12-Hero Draft FE | Clustered SEs)")',
        ),
        (
            '    timer.add_time("4. Sec 3 Marginal item table", time.perf_counter() - _t_s3)\n    timer.report()',
            """    timer.add_time("4. Sec 3 Marginal item table", time.perf_counter() - _t_s3)

    # =========================================================================
    # 4. TRAIN-ONLY SKILL-ORDER (BASHDOWN vs BLASTED) & LAGGED-NW MEDIATOR CHECK
    # =========================================================================
    with timer.stage("5. Sec 4 Skill-Order & Lagged-NW Check"):
        print("\\n" + "=" * 106)
        print("4. TRAIN-ONLY DIAGNOSTIC: BASHDOWN-FIRST vs BLASTED-FIRST & LAGGED TEAM-NW (t - 300s MEDIATOR CHECK)")
        print("=" * 106)
        for label, t_s, cp in [("15m (mid_14.4k)", 900, PHANTOM_CHECKPOINTS[1]), ("22m (late_25.6k)", 1320, PHANTOM_CHECKPOINTS[2])]:
            sc_bash, sc_blast, wins_4, accts_4, X_now_4, X_lag_4 = [], [], [], [], [], []
            t_lag = max(120, t_s - 300)
            for mid in train_mids:
                players = match_groups[mid]
                billy = next((p for p in players if int(p["hero_id"]) == BILLY_HERO_ID), None)
                if not billy or int(billy["duration_s"]) < t_s + 120:
                    continue
                b_nw = val_at_time(billy.get("stats_time_stamp_s"), billy.get("stats_net_worth"), t_s)
                if b_nw is None or b_nw < cp.budget * 0.50:
                    continue
                b_team = billy["team"]
                a_now, e_nows, a_lag, e_lags = 0.0, [], 0.0, []
                draft = np.zeros(2 * n_h, dtype=np.float64)
                valid = True
                for p in players:
                    ts = p.get("stats_time_stamp_s")
                    nws = p.get("stats_net_worth")
                    nw1 = val_at_time(ts, nws, t_s)
                    nw0 = val_at_time(ts, nws, t_lag)
                    if nw1 is None or nw0 is None:
                        valid = False
                        break
                    hid = int(p["hero_id"])
                    if p["team"] == b_team:
                        a_now += nw1
                        a_lag += nw0
                        if hid in hero_idx:
                            draft[hero_idx[hid]] = 1.0
                    else:
                        e_nows.append(nw1)
                        e_lags.append(nw0)
                        if hid in hero_idx:
                            draft[n_h + hero_idx[hid]] = 1.0
                if not valid or not e_nows:
                    continue
                owned = owned_at_time(billy, t_s, shop_by_id)
                if len(owned) < 4:
                    continue
                st_vec, total_cost, _ = aggregate_build_stats(owned)
                if total_cost < cp.budget * 0.45:
                    continue
                names = {x.name for x in owned}
                sc_bash.append(model.evaluate_build(st_vec, names, cp, "bashdown_tempo", total_souls=b_nw, skill_order="bashdown_first").objective_score)
                sc_blast.append(model.evaluate_build(st_vec, names, cp, "bashdown_tempo", total_souls=b_nw, skill_order="blasted_first").objective_score)
                wins_4.append(1.0 if billy["won"] else 0.0)
                accts_4.append(int(billy["account_id"]))
                e_now = sum(e_nows)
                e_lag = sum(e_lags)
                badge = float(billy.get("avg_badge") or 100.0)
                X_now_4.append(np.concatenate([[b_nw / 1000.0, (b_nw / 1000.0) ** 2, total_cost / 1000.0, (total_cost / 1000.0) ** 2, (a_now - e_now) / 1000.0, (a_now - e_now) / max(1.0, a_now + e_now), badge, max(e_nows) / max(1.0, e_now)], draft]))
                X_lag_4.append(np.concatenate([[b_nw / 1000.0, (b_nw / 1000.0) ** 2, total_cost / 1000.0, (total_cost / 1000.0) ** 2, (a_lag - e_lag) / 1000.0, (a_lag - e_lag) / max(1.0, a_lag + e_lag), badge, max(e_lags) / max(1.0, e_lag)], draft]))

            y4, a4 = np.array(wins_4), np.array(accts_4)
            Xn, Xl = np.array(X_now_4), np.array(X_lag_4)
            wr_now = y4 - fit_logistic_predict(Xn, y4, l2=15.0)
            wr_lag = y4 - fit_logistic_predict(Xl, y4, l2=15.0)
            l_ba, se_ba, z_ba, r_ba = cluster_q4_q1(ols_residual(np.array(sc_bash), Xn, l2=5.0), wr_now, a4)
            l_bl, se_bl, z_bl, r_bl = cluster_q4_q1(ols_residual(np.array(sc_blast), Xn, l2=5.0), wr_now, a4)
            l_lg, se_lg, z_lg, r_lg = cluster_q4_q1(ols_residual(np.array(sc_bash), Xl, l2=5.0), wr_lag, a4)
            print(f"  {label:<17} [Bashdown-1st | TeamNW @ t    ]: Q4-Q1={l_ba:+.2%} ± {se_ba:.2%} (z={z_ba:+.2f}) | pcorr={r_ba:+.4f}")
            print(f"  {label:<17} [Blasted-1st  | TeamNW @ t    ]: Q4-Q1={l_bl:+.2%} ± {se_bl:.2%} (z={z_bl:+.2f}) | pcorr={r_bl:+.4f}")
            print(f"  {label:<17} [Bashdown-1st | LagNW @ t-300s]: Q4-Q1={l_lg:+.2%} ± {se_lg:.2%} (z={z_lg:+.2f}) | pcorr={r_lg:+.4f}")

    timer.report()""",
        ),
    ],
)

# 5. Keep audit_v7_stats.py in sync with common_b/s_shred_sources (if kept in repo)
patch_file(
    Path("src/audit_v7_stats.py"),
    [
        (
            """                if st_e["bullet_shred_sources"] or st_e["hunter_aura_shred"] > 0:
                    b_srcs = list(st_e["bullet_shred_sources"]) + ([st_e["hunter_aura_shred"]] if st_e["hunter_aura_shred"] > 0 else [])
                    lobby_bsh.append(dim_stack(b_srcs))
                s_srcs = list(st_e["spirit_shred_sources"]) + ([st_e["spirit_snatch_shred"]] if st_e.get("spirit_snatch_shred", 0) > 0 else [])""",
            """                b_srcs = list(st_e["bullet_shred_sources"]) + list(st_e.get("common_b_shred_sources", [])) + ([st_e["hunter_aura_shred"]] if st_e["hunter_aura_shred"] > 0 else [])
                if b_srcs:
                    lobby_bsh.append(dim_stack(b_srcs))
                s_srcs = list(st_e["spirit_shred_sources"]) + list(st_e.get("common_s_shred_sources", [])) + ([st_e["spirit_snatch_shred"]] if st_e.get("spirit_snatch_shred", 0) > 0 else [])""",
        ),
    ],
    optional=True,
)

# 6. Built-in self-verification (.vdata Chain Gang T2 CD + 100-build aggregator parity)
sys.path.insert(0, "src")
from heroes.billy import BillyCombatModel
from items_v4 import _aggregate_build_stats_raw, aggregate_build_stats
from solver import load_shop_and_hero

shop_by_id, _, hero_json, kit_items = load_shop_and_hero(72)
bm = BillyCombatModel(hero_json, kit_items)
print(f"Verified .vdata Chain Gang CD: base={bm.ult_cd_base:.0f}s, T2={bm.ult_cd_t2:+.0f}s -> {bm.ult_cd_base + bm.ult_cd_t2:.0f}s")

all_items = list(shop_by_id.values())
rng = random.Random(7300)
for _ in range(100):
    b = rng.sample(all_items, rng.randint(1, 12))
    sf, cf, af = aggregate_build_stats(b)
    sr, cr, ar = _aggregate_build_stats_raw(b)
    assert cf == cr and af == ar
    for k in sr:
        if isinstance(sr[k], list):
            assert len(sf[k]) == len(sr[k]) and all(abs(x - y) < 1e-12 for x, y in zip(sf[k], sr[k]))
        else:
            assert abs(float(sf[k]) - float(sr[k])) < 1e-12
print("v7.3 Pro-Parity patch & 100-build parity self-test PASSED.")