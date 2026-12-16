# Phase 2B: Build Divergence, Physics & Timeline Coupling Audit (Billy, v9.1 -> v10)

**Branch:** `docs/phase2b-build-and-coupling-audit`  
**Data Cutoff:** Train-only (`< 2026-12-10T00:00:00Z`, `n_train = 13,908`, `baseline_badge = 96.16`, `baseline_wr = 50.12%`; Vault strictly excluded).  
**Scope:** Read-only code, `.vdata`, decision-dossier, and empirical audit of the 3 surviving v9.0/v9.1 spines (`bashdown_tempo`, `spirit_skew`, `gun_skew`) prior to Phase 3 isolated physics/timeline ablations. Zero edits to `src/` or `data/`.

---

## 1. Empirical Estimator Hygiene (`src/bias_audit.py`)

Before comparing solver trajectories against `data/billy_empirical_audit.json`, two estimator properties must be separated:

1. **`ctrl_wpa` (`src/bias_audit.py` L161?163, L245):** Mean residual `y - p_hat` conditioned at each item's exact `t_buy` on `[team_nw_diff, billy_nw_share, t_min, team_nw_diff * t_min, badge, player_loo_wr, log_games]`. Primary Train diagnostic signal (still subject to mild reactive-buy and gold-banking selection on late T4s).
2. **`within_delta` (`src/bias_audit.py` L209?237) has immortal-time / post-`t_bucket` bias:** L222 checks `iid in match_bought_items[m_i]` (bought *at any point* in the match) against match win residuals evaluated at `t_bucket = round(t_med_s / 120) * 120`. Items bought *after* `t_med_s` accumulate upward survival/winning-game bias. Direct proof in Train data: `Extra Health` (`t_med = 22.9m`, `ctrl_wpa = -0.07% ? 0.97%`, `z = -0.1`) displays `within_delta = +6.67% ? 1.58%` (`z = +4.2`).
3. **Phase 3 Gate Discipline:** Do **not** fit physics parameters to pick rates or `within_delta`. Every Phase 3 fix must be derived from first-principles `.vdata`/match mechanics and gated strictly on **`src/eval_train_gate.py`** (5-fold Train OOF `mean_pcorr`, Phase 1 baseline `+0.0342`, paired bootstrap `z`).

---

## 2. Core Spine vs. Train Empirical Cross-Check (`n_train = 13,908`)

### 2.1 Solver Wins Validated by Train `ctrl_wpa` (Preserve in v10)

| Item | v9.0 Spine(s) | Train Pick % (`n`) | `t_med` | `keep` | `ctrl_wpa ? SE` (`z`) | Verdict |
|---|---|---:|---:|---:|---:|---|
| **Bullet Resilience** | BAL, SPI, GUN | 9.1% (1,260) | 25.1m | 0.95 | **+2.63% ? 1.19% (+2.2)** | #1 overall `ctrl_wpa`; major meta-inertia miss. |
| **Juggernaut** | BAL, GUN | 13.4% (1,860) | 29.1m | 0.98 | **+2.26% ? 0.96% (+2.3)** | #3 overall `ctrl_wpa`; clean `Sprint Boots -> Enduring Speed` upgrade. |
| **Greater Expansion** | BAL, SPI, GUN | 29.2% (4,068) | 27.6m | 0.98 | **+2.14% ? 0.64% (+3.4)** | #4 overall `ctrl_wpa`; global Chain Gang / Bashdown / Ram radius leverage. |
| **Sprint Boots** | BAL, SPI, GUN | 14.6% (2,024) | 17.9m | 0.03 | +1.22% ? 1.01% (+1.2) | Zero-loss mobility stepping stone. |
| **Spellbreaker** | BAL, SPI | 11.5% (1,598) | 30.6m | 0.99 | +1.13% ? 1.07% (+1.1) | Strong late anti-burst T4. |
| **Hunter's Aura** | BAL, SPI, GUN | 5.5% (766) | 19.3m | 0.98 | +0.96% ? 1.60% (+0.6) | Positive signal; check team-shred weighting vs. `Crushing Fists`. |
| **Stalker / Spirit Snatch** | BAL, SPI, GUN | 72.2% / 91.8% | 6.7m / 16.1m | 0.79 / 1.00 | +0.60% / +0.45% | Core consensus validated by both physics and Train. |

**Meta Traps Correctly Rejected by v9.0:** `Counterspell` (`-4.84%`, `z=-4.7`, 12.1% pick), `Return Fire` (`-5.20%`, 2.6%), `Rebuttal` (`-4.14%`, 6.3%), `Metal Skin` (`-3.61%`, 6.1%), `Extra Regen` (`-3.14%`, 13.2%), `Warp Stone` (`-2.79%`, 9.3%), `Restorative Shot` (`-2.51%`, 17.4%), `Slowing Bullets` (`-1.98%`, 11.4%), `Point Blank` (`-0.91%`, 30.0%), `Berserker` (`-0.85%`, 16.1%), `Weakening Headshot` (`-1.28%`, 15.5%), `Weighted Shots` (`-1.20%`, 15.1%).

### 2.2 Sharp Divergences Requiring Mechanical Audit

| Item | v9.0 Spine(s) | Train Pick % (`n`) | `t_med` | `keep` | `ctrl_wpa ? SE` (`z`) | Primary Root Cause |
|---|---|---:|---:|---:|---:|---|
| **Escalating Resilience** | BAL, SPI, GUN (V09?V11) | 5.5% (758) | 23.0m | 0.97 | **-3.04% ? 1.59% (-1.9)** | **C2:** Instant focus-window stack ramp + `Extended Mag` V01 pull. |
| **Scourge** | BAL, SPI, GUN (V12?V15) | 9.9% (1,373) | 30.2m | 0.98 | +0.12% ? 1.12% (+0.1) | **C1:** Inflated active uptime (`0.65`/`0.48` vs `28.6%` duty) + `7.5s` AoE %HP dwell. |
| **Enchanter's Emblem** | BAL, SPI (V06?V07) | 11.5% (1,606) | 11.8m | 0.84 | -1.22% ? 1.17% (-1.0) | Within `1 SE`; benefits from `ooc_regen`-only lane sustain + 4.8k Vit snap. |
| **Crushing Fists** | **Absent** | 51.2% (7,115) | 26.7m | 0.99 | **+2.38% ? 0.49% (+4.9)** | **C5 + C1 + C2:** Unread `LightMeleeAmmo=15`, weak `Melee Charge` bridge, displaced by `Scourge`/`ER`. |
| **Rapid Recharge / Extra Charge** | **Absent** | 62.6% / 49.0% | 22.1m / 19.7m | 0.99 / 0.08 | +0.44% / +0.74% | **C3:** Hard Bashdown `3.7` cap + between-charge clamp (`Extra Charge` = `+0.00` casts). |
| **Cultist Sacrifice** | **Absent** (sells MR) | 74.4% (10,354) | 9.1m | 0.90 | +0.45% ? 0.47% (+0.9) | **C4:** Double-counted econ with sign inversion (`MR=0.30` -> `Cultist=0.10`). |
| **Melee Lifesteal / Lifestrike** | **Absent** | 88.0% / 73.3% | 3.0m / 14.0m | 0.10 / 0.99 | -0.13% / +0.26% | **C5:** `0.0` lane trooper-heal credit + `early_dps_floor=100` cliff penalty. |
| **Close Quarters** | GUN V16@34m only (sold V17@36m!) | 91.3% (12,692) | 4.0m | 0.37 | -0.28% ? 0.44% (-0.6) | **C2 + C6:** Beaten by `Extended Mag` at V01; V16->V17 is a local-search churn bug. |
| **Dispel Magic** | Flex only | 23.3% (3,244) | 20.5m | 0.98 | +1.24% ? 0.78% (+1.6) | Orthogonal binary utility (keep in Flex tree, not core). |

---

## 3. Root-Cause Mechanical Breakdown & Verified Counterfactuals

### C1. `Scourge` Uptime & AoE Dwell Inflation (`src/items_v4.py` L911?917; `src/heroes/billy.py` L1136)
- **`.vdata` Ground Truth:** `AbilityDuration = 10s`, `AbilityCooldown = 35s` (`28.6%` max duty cycle), `AuraRadius = 10m`, `TechResist = 40%`, `StatusResistancePercent = 20%`, `MaxHealthPercentAsDPS = 2.3% (+0.0055%/SP)`.
- **Current Modeling:** Credits `0.65` focus / `0.48` sustained Spirit Resist (`26.0%` / `19.2%`) and `0.55 * 20% = 11%` Status Resist with **zero kite/disengage penalty** (contrast `Colossus` at L851?860: `7s/37s` gets `0.40`/`0.24` plus a `+4.0%`/`+2.4%` bullet-hitbox penalty). Simultaneously credits `7.5s` of full `10m` aura dwell (`17.25% + 0.0004125 * SP` enemy max HP) multiplied by `eff_aoe9_mult` (`bashdown_tempo` weighted mean `1.35`).
- **Measured Impact:**
  - Raw AoE spirit damage before enemy SRes: **`60.6` DPS @ `late_25.6k`** (`eHP=2,654`, `SP=75`) and **`81.0` DPS @ `end_38.4k`** (`eHP=3,314`, `SP=110`).
  - At `late_25.6k` (Slot 9 on v9.0 BAL base): `Scourge` scores **`1.8952`** (`359.5 DPS`, `9,090 FEHP`), beating `Colossus` (`1.7934`, `286.4 DPS`, `9,688 FEHP`), `Spellbreaker` (`1.7851`), and `Crushing Fists` (`1.7271`, `338.4 DPS`, `7,758 FEHP`).
  - This dual DPS+EHP windfall causes all 3 spines to hoard **`6,000g?6,400g`** raw cash (5-minute power drought `16m -> 21m` in Balanced) and dominates Section 5 swaps (`-16.3%` to `-25.6%` DPS whenever Scourge is swapped out at `25.6k`).

### C2. `Escalating Resilience` Instant Ramp & `Extended Magazine` V01 Pull (`src/heroes/billy.py` L503?511, L826, L1531?1541, L1757)
- **`.vdata` Ground Truth:** Billy's base gun has `base_rps = 11.76`, `base_clip = 30`, `base_reload = 2.9s` (full clip empties in `2.55s`). `Escalating Resilience` grants `+2%` Bullet Resist per hero shot (`24s` duration, `30%` max = 15 shots), `+18%` WD, `+35%` clip, `+75` HP.
- **Current Modeling:**
  1. At `V01` (`1,200g` solo, `ab=(0,1,0,0)`), `Extended Magazine` (`+30%` clip) beats `Close Quarters` (`0.2307` vs `0.2277`, `64.3` vs `62.4` DPS); at `early_4.8k` Slot 5, it widens to `0.4347` vs `0.4073` because `early_dps_floor = 100.0` amplifies small DPS gaps with exponent `1.8`.
  2. In `evaluate_build` L1531?1541, `shots_f = rps_5 * firing_5s * 0.65 * 0.68` (`13.0?15.0` hero hits) and `shots_s = rps_12 * firing_12s * 0.68` (`52.0?59.9` hero hits). This awards **`13.0%?15.0%` focus Bullet Resist** and **`25.7%?26.2%` sustained Bullet Resist** on a Weapon item.
- **Physical Blind Spot:** Billy initiates with `Rising Ram -> Bashdown -> Chain Gang` animation locks (`2.0?2.5s`), taking peak enemy focus burst *before* firing 15?30 shots into heroes. Furthermore, `0.68` hero-hit accuracy during close-quarters ability weaving overstates stack-generation velocity. At `end_38.4k`, replacing `Escalating Resilience -> Crushing Fists` **already gains `+3.8%` score (`2.8680` vs `2.7638`, `+10.0%` DPS, `-1.7%` FEHP)** even before fixing C5?proving `ER` is largely locked in by its early `Extended Magazine` ramp artifact.

### C3. Bashdown Charge Cap Bottlenecking `Extra Charge` & `Rapid Recharge` (`src/heroes/billy.py` L778?780, L903?910)
- **Analytic Trace (Bashdown T3 + Blasted T2, `between_cd = 5.0s`, `recharge_cd = 25.0s`):**
  - `None`: `start = 2.76` | `12s = min(3.24, 3.20, 3.7) = 3.20` | `5s = min(2.94, 1.90, 2.6) = 1.90`.
  - `Extra Charge` (`+1` charge): `start = 3.31` | `12s = min(3.79, 3.20, 3.7) = 3.20` (**`+0.00` casts!**) | `5s = min(3.49, 1.90, 2.6) = 1.90` (**`+0.00` casts!**).
  - `Rapid Recharge` (`+2` charges, `-30%` between-charge CD, `-14%` recharge CD): `between_cd = 3.50s` | `12s = min(4.42, 4.14, 3.7) = 3.70` (**capped by hardcoded `3.7` ceiling, losing `0.44` casts**) | `5s = min(4.07, 2.29, 2.6) = 2.29`.
- **Measured Impact:** `Rapid Recharge` (`62.6%` pick) loses `-6.0%` to `Escalating Resilience` at `mid_14.4k` (`1.2101` vs `1.2876`) and `-2.0%` to `-3.5%` at `end_38.4k`. It also receives zero credit for multi-skirmish charge banking (entering consecutive fights at full charges) or Blasted-uptime extension once `blasted_uptime` hits its `0.96` cap (`billy.py` L1381).

### C4. Double-Counted Econ & Sign Inversion on `Monster Rounds -> Cultist Sacrifice` (`src/items_v4.py` L566?568; `src/heroes/billy.py` L594?596; `src/timeline.py` L270?292, L554?568)
- **Exact Conflict:**
  - `timeline.py` explicitly models both PvE wave/camp SPM (`_item_pve_clear_equiv`: `0.25` Monster Rounds, `0.30` Cultist Sacrifice) **and** Cultist Sacrifice's active net soul dividend (`cultist_rate_at_m`: `46.2?53.5 g/min` during `8m?16m`, summing to **`+620g` by 22m / `+836g` by 32m / `+935g` by 42m**).
  - Simultaneously, `BillyCombatModel` *still* multiplies every minute's combat score by `econ_n ** econ_w` (`econ_w = 0.55` up to `15k`, `0.45` above) driven by `items_v4.py`'s `econ_bonus`: **`Monster Rounds = 0.30`**, **`Cultist Sacrifice = 0.10`**.
- **Measured Impact:** Upgrading `Monster Rounds -> Cultist Sacrifice` applies an immediate `-0.20` `econ_bonus` drop (`Econ: 0.640 -> 0.440`, `mid_14.4k` score `1.2876 -> 1.1788` = `-8.5%`). In the continuous timeline counterfactual (`BAL: Enchanter's -> Cultist@V07`), `J_42m` drops from `0.9861` to `0.9108` (`-7.6%`) despite generating `+836g` net souls and cutting sell loss by `400g`.
- **Empirical Caution:** Because Train `ctrl_wpa` for `Cultist Sacrifice` is modest (`+0.45% ? 0.47%`, `z = +0.9`), Phase 3 should **remove the double-counted PvE `econ_bonus` inside `timeline.py` evaluations** cleanly?and let the fixed physics + OOF gate decide whether Cultist belongs in core or remains optional.

### C5. `Crushing Fists` / `Melee Charge` & `Melee Lifesteal` / `Lifestrike` Blind Spots (`src/items_v4.py` L598?607; `src/heroes/billy.py` L486, L589?593, L786, L826, L1424)
1. **Bashdown T3 `.vdata` Verified Clean (False Alarm Ruled Out):** Raw `kit_items` confirms `Bashdown T3` genuinely sets `HeavyMeleeDamage` scale to `0.5` (`CountsAsHeavyMelee = 1`, `AbilityCooldownBetweenCharge = -3.0`). No parser bug.
2. **`Crushing Fists` (`#2 ctrl_wpa = +2.38%`, `z = +4.9`, `51.2%` pick):**
   - `.vdata` defines `LightMeleeAmmo = 15` (and `HeavyMeleeMultiplier = 2`), which is **never parsed** in `items_v4.py`; `billy.py` L786 hardcodes a flat `+0.25` reloads avoided (`7.5` bullets total per 12s).
   - `Melee Charge` (`1,600g` stepping stone) scores `1.1685` vs `1.2876` (`-9.2%`) at `mid_14.4k` because `BonusHeavyMeleeDamage` (`25%`) is discounted `0.55x` (`13.75%`), `MeleeDistanceScale` (`+50%` heavy melee lunge) contributes only `0.06 * 0.28 = +0.017` stickiness (`billy.py` L486), and `team_b_shred` on `Crushing Fists` is discounted `0.35x` (`billy.py` L1424) while `Hunter's Aura` receives `1.20x?1.50x` AoE shred.
   - Timeline counterfactual `BAL: EM/ER/HA -> CQ/MC/Crushing Fists` loses `J_42m` (`0.9035` vs `0.9861`) primarily during `2m?25m` where `Close Quarters + Melee Charge` trail `Extended Magazine + Escalating Resilience`.
3. **Lane Poke Sustain Asymmetry (`Melee Lifesteal` 88.0% / `Lifestrike` 73.3%):**
   - `billy.py` L589?593 computes `lane_ooc_sustain = min(0.22, 0.03 * ooc_regen)`, giving `Battle Vest` (`3` OOC regen) and `Enchanter's Emblem` (`2`) lane sustain while giving **`0.0` credit** to `Melee Lifesteal` (`30%` non-hero heal = `30 HP / 8s = 3.75 HP/s` on troopers) or `Lifestrike` (`40%` non-hero heal).
   - At `early_4.8k` Slot 5, `+Melee Lifesteal` yields `DPS = 85.6 < early_dps_floor (100.0)`, incurring a `(85.6/100)^1.8 = -24.4%` cliff (`Score = 0.3493` vs `0.4347`). At `mid_14.4k`, `Lifestrike` is already within **`-1.0%`** of `Escalating Resilience` (`1.2744` vs `1.2876`).

### C6. `gun_skew` V16 -> V17 Temporary Filler Churn (`src/timeline.py` `optimize_action_plan`)
- **Observed Bug:** `v9.0 GUN` buys `Close Quarters` bundled with `Greater Expansion` at `V16 @ 34m` (`SELL: Extra Health`), then sells `Close Quarters` 2 minutes later at `V17 @ 36m` (`+400g` wasted sell loss).
- **Exact Counterfactual Verification (`lobby_override="gun_skew"`):**
  - `v9.0 GUN` (with `CQ @ V16 -> sell @ V17`): `J_42m = 0.9856`, `J_32m = 0.9863`, `sell_loss = 2,000g`.
  - `v9.0 GUN` (strip `CQ` from V16 & V17): **`J_42m = 0.9867 (+0.11%)`**, `J_32m = 0.9863`, **`sell_loss = 1,600g (-400g)`** (buys `Spirit Resilience` 1 minute earlier at `m=35`: `3.4080` vs `3.2269`).
- **Cause:** `optimize_action_plan` lacks an atomic paired-cleanup move that strips a single item from a bundled `buy_ids` visit *and* removes its paired future `sell_ids` reference simultaneously.

### Minor Hygiene Catches (Non-Blocking)
- **Dead `non_innate` fallbacks in `src/items_v4.py`:** `Focus Lens` (L754?755), `Witchmail` (L782?785), and `Leech` (L797?803) call `it.non_innate(...)` on stats already parsed in Part 1 as `innate` (zero stat loss; safe dead code to clean up).
- **UTF-8 BOM in `src/heroes/billy.py`:** File begins with `U+FEFF` (breaks `ast.parse` on plain `utf-8` reads). Strip in Phase 3.

---

## 4. Prioritized Phase 3 Ablation Backlog (All Gated on `eval_train_gate.py`)

Execute **one isolated change at a time**, keeping only changes that improve or preserve Train OOF `mean_pcorr` (baseline `+0.0342`, paired bootstrap) and pass `audit_v9.py --strict-lane-float`:

1. **P3.1 ? Fix `Scourge` active duty/dwell parity (C1):** Align `Scourge` focus/sustained uptime and `10m` aura dwell to its `10s/35s` `.vdata` duty cycle consistent with `Colossus`'s kite/disengage discounting.
2. **P3.2 ? Fix `Escalating Resilience` focus-window ramp (C2):** Account for Billy's entry animation-lock delay before bullet-stack ramp (reducing focus-window `shots_f` and applying realistic close-brawl hero-hit rate).
3. **P3.3 ? Remove `BillyCombatModel` vs. `timeline.py` PvE `econ_bonus` double-count (C4):** Eliminate the `Monster Rounds (0.30) -> Cultist Sacrifice (0.10)` sign inversion inside continuous-timeline scoring so `timeline.py` is the single source of truth for PvE SPM + Cultist soul dividends.
4. **P3.4 ? Uncap `Rapid Recharge` / `Extra Charge` Bashdown ceiling & charge-banking (C3):** Replace the hardcoded `3.7` 12s Bashdown cap with physically derived between-charge + animation-budget bounds and multi-skirmish charge-start scaling.
5. **P3.5 ? Parse `Crushing Fists` `LightMeleeAmmo=15` + Trooper-Heal Lane Sustain (C5):** Read `LightMeleeAmmo` directly from `.vdata`, audit `Melee Charge` lunge stickiness & `Crushing Fists` team-shred parity, and credit `Melee Lifesteal` / `Lifestrike` non-hero trooper sustain in `lane_ooc_sustain` (checking whether `early_dps_floor = 100.0` cliff should be softened).
6. **P3.6 ? Timeline Paired Bundled-Buy/Sell Cleanup Move (C6) + BOM Cleanup:** Add an atomic bundled-filler removal move to `optimize_action_plan` to eliminate 2-minute late-game churn like `Close Quarters @ V16 -> V17`, and strip UTF-8 BOM from `src/heroes/billy.py`.
7. **P3.7 ? v10 Architecture Integration (Phase 2A Handoff):** Consolidate to 3 workers / 3 builds (Balanced + empirically calibrated Heavy Spirit & Heavy Gun/Melee pivots + orthogonal Flex tree including `Phantom Strike` & `Dispel Magic`), then run the single sealed-Vault check only after Train OOF freezes.
