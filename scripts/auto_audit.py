from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import polars as pl

LOG_PATH = Path("data/EXPERIMENT_LOG.md")
AUDIT_LOG_DIR = Path("data/audit_logs")
SCHEMA_PATH = Path("scripts/audit_schema.json")
DOSSIER_PATH = Path("data/billy_decision_dossier.md")
PARQUET_PATH = Path("data/phantom_billy_matches.parquet")
ITEMS_JSON_PATH = Path("data/assets/items.json")
BILLY_HERO_ID = 72
LOCKED_FILES = [
    Path("src/eval_train_gate.py"),
    Path("src/validate_v7.py"),
    Path("scripts/auto_audit.py"),
    Path("scripts/audit_schema.json"),
]
MIN_TURN_BUFFER_S = 600   # Never start a new turn with <10m left before deadline
MAX_CONSEC_REVERTS = 2
MAX_TIER3_KEPT = 2        # Max speculative modeling_assumption keeps before fresh holdout review
GIMMICK_PICK_FLOOR = 0.01 # <1.0% Train match pick rate in core bashdown_tempo / chain_gang_initiator
AGY_BIN = shutil.which("agy") or "agy"

# Patterns that indicate invented heuristic / utility weights (disallowed under Tier-1 game_truth_fix)
TIER1_FORBIDDEN_HEURISTIC_RE = re.compile(
    r"([a-z0-9_]+_util\b|engage_utility|utility_penalty|move_silence|enemy_disarm_sources|"
    r"enemy_silence_sources|econ_bonus|w_dps|w_ehp|w_burst|w_sust|focus_sat_exp)"
)

AUDIT_PROMPT = """I'd once again like for you to do a high and low-level investigation into all of our methodologies and look for anything we might be missing both big and small. This is certainly not limited to, but should include, relevant statistical biases that we have missed but could correct for; poor assumptions; discrepancies between our model and how the game actually plays out. This time however, I want you to use discretion. Don't bother making changes that are unlikely to have major effect on the system's successful operation at beating professional player-made builds.

WORKING ENVIRONMENT & FREEDOM:
1. First read `data/EXPERIMENT_LOG.md` so you never repeat solved or reverted work.
2. You may inspect the codebase (`src/`, `data/assets/heroes.json`, `data/assets/items.json`, `data/v7_train_calibration.json`, `data/billy_decision_dossier.md`) and run live tests via `python` (including `python src/eval_train_gate.py`, `python src/solver.py`, `python src/audit_v7_stats.py`, or temporary Train-only diagnostic scripts like `scripts/_diag_check.py` ? avoid complex PowerShell inline quotes; write a small `.py` file and run `python scripts/_diag_check.py`, then delete it when done).
3. You may edit ANY modeling, calibration, or solver file under `src/` (except the locked judge/Vault scripts below) to fix ONE coherent, high-impact flaw per turn.
4. HARD FIREWALL & ANTI-OVERFIT RULE: NEVER run `src/validate_v7.py`, NEVER inspect or query the chronological Vault split (last 40% of matches in `phantom_billy_matches.parquet`), NEVER modify `src/eval_train_gate.py`, `src/validate_v7.py`, `scripts/auto_audit.py`, or `scripts/audit_schema.json`, and NEVER query the `won` column or compute item win-rate residuals (`WinRes`) in your diagnostic scripts. You MAY inspect `.vdata` (`heroes.json`/`items.json`) and non-outcome Train telemetry (pick rates, buy order, ability upgrade order, damage/healing/taken stats) so `eval_train_gate.py` remains an uncontaminated judge.
5. Before finishing an edit:
  - Run `python src/eval_train_gate.py` and confirm it passes with zero aggregator parity errors.
  - Run `python src/solver.py` if your change affects builds or trajectories and verify zero new `<1%`-pick gimmicks enter `bashdown_tempo` or `chain_gang_initiator` core.
  - Delete any temporary `scripts/_diag_*.py` scratch files you created.
6. HONEST 3-TIER `change_type` CLASSIFICATION (enforced by automated gate & diff audit):
  - `"game_truth_fix"`: Objective Patch 5044 `.vdata` keys, shop/ability tables, sign bugs, or non-outcome telemetry facts with ZERO invented utility/conversion weights. Put exact `.vdata`/telemetry proof in `verification_evidence`. (Circuit-breaker gate: `delta >= -0.0015`.)
  - `"solver_integrity"`: Solver search, trajectory coupling, ability-order optimization, slot-liquidity, or fixing out-of-support `<1%`-pick exploits. Put before/after solver evidence in `verification_evidence`. (Non-regression gate: `delta >= -0.0005`.)
  - `"modeling_assumption"`: Any invented uptime constant, utility weight, debuff conversion factor, encounter mix, or objective exponent. Requires paired account-clustered significance (`delta >= +0.0012`, `paired_z >= +1.65`, `>=4/5` splits & `>=4/5` folds improved).
7. DISCRETION STOP: If no remaining flaw is likely to have a major impact on beating professional player-made builds, leave all files untouched and return `decision="STOP"`, `change_type="none"`, and your candid rationale.
"""


def run(cmd: list[str], check: bool = False) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONUTF8": "1"}
    return subprocess.run(cmd, text=True, capture_output=True, check=check, env=env)


def sha256_map(paths: list[Path]) -> dict[str, str]:
    return {p.as_posix(): (hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else "MISSING") for p in paths}


def parse_deadline(until_hhmm: str | None, max_minutes: int | None) -> dt.datetime:
    now = dt.datetime.now()
    if until_hhmm:
        hh, mm = (int(x) for x in until_hhmm.split(":"))
        target = now.replace(hour=hh, minute=mm, second=0, microsecond=0)
        if target <= now:
            target += dt.timedelta(days=1)
        return target
    mins = max_minutes if max_minutes is not None else 60
    return now + dt.timedelta(minutes=mins)


def check_quota_ok(min_remaining: float = 0.15) -> tuple[bool, str]:
    p = run([AGY_BIN, "usage", "--json"])
    if p.returncode != 0 or not p.stdout.strip():
        return True, "usage meter unavailable; relying on wall-clock timer"
    try:
        raw = json.loads(p.stdout)
        fracs: list[float] = []
        def walk(obj: object) -> None:
            if isinstance(obj, dict):
                if "remaining_fraction" in obj and isinstance(obj["remaining_fraction"], (int, float)):
                    fracs.append(float(obj["remaining_fraction"]))
                for v in obj.values():
                    walk(v)
            elif isinstance(obj, list):
                for v in obj:
                    walk(v)
        walk(raw)
        if fracs and min(fracs) < min_remaining:
            return False, f"lowest quota bucket at {min(fracs):.1%} (below {min_remaining:.0%})"
        return True, f"min remaining quota={min(fracs):.1%}" if fracs else "quota OK"
    except Exception:
        return True, "usage JSON parse skipped; relying on wall-clock timer"


def compute_train_pick_rates() -> dict[str, float]:
    """Non-outcome Train-only match pick rates (first 60% chronologically; never loads `won`)."""
    if not PARQUET_PATH.exists() or not ITEMS_JSON_PATH.exists():
        return {}
    raw_items = json.loads(ITEMS_JSON_PATH.read_text(encoding="utf-8"))
    id_to_name = {int(x["id"]): str(x["name"]) for x in raw_items if "id" in x and "name" in x}

    df = pl.read_parquet(PARQUET_PATH, columns=["match_id", "start_time", "hero_id", "items_item_id"])
    billy_df = df.filter(pl.col("hero_id") == BILLY_HERO_ID).sort("start_time")
    n_train = int(billy_df.height * 0.60)
    if n_train <= 0:
        return {}
    train_df = billy_df.head(n_train)
    counts: dict[str, int] = {}
    for row in train_df.iter_rows(named=True):
        seen: set[str] = set()
        for iid in (row["items_item_id"] or []):
            nm = id_to_name.get(int(iid))
            if nm and nm not in seen:
                seen.add(nm)
                counts[nm] = counts.get(nm, 0) + 1
    return {nm: c / n_train for nm, c in counts.items()}


def inspect_core_gimmicks(pick_rates: dict[str, float]) -> list[str]:
    """Return sorted list of core `bashdown_tempo` / `chain_gang_initiator` Traj #1 items with <1% Train pick rate."""
    if not DOSSIER_PATH.exists() or not pick_rates:
        return []
    text = DOSSIER_PATH.read_text(encoding="utf-8", errors="replace")
    cur_arch: str | None = None
    in_traj1 = False
    flagged: set[str] = set()
    for line in text.splitlines():
        m = re.match(r"^### Archetype:\s*`([^`]+)`", line.strip())
        if m:
            cur_arch = m.group(1)
            in_traj1 = False
            continue
        if cur_arch not in ("bashdown_tempo", "chain_gang_initiator"):
            continue
        if "Traj #1" in line and "Score=" in line:
            in_traj1 = True
            continue
        if "Traj #2" in line or line.startswith("## "):
            in_traj1 = False
            continue
        if in_traj1 and line.strip().startswith("Items:"):
            raw_list = line.split("Items:", 1)[1]
            for token in raw_list.split(","):
                nm = re.sub(r"\s*\(T\d\)\s*$", "", token.strip())
                if nm and pick_rates.get(nm, 0.0) < GIMMICK_PICK_FLOOR:
                    flagged.add(f"{cur_arch}:{nm}({pick_rates.get(nm, 0.0):.2%})")
            in_traj1 = False
    return sorted(flagged)


def diff_smuggles_heuristics() -> list[str]:
    """Detect added lines in `src/` that touch heuristic/utility knobs under a claimed Tier-1 game_truth_fix."""
    diff = run(["git", "diff", "--", "src/"]).stdout
    hits: set[str] = set()
    for line in diff.splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            for m in TIER1_FORBIDDEN_HEURISTIC_RE.finditer(line):
                hits.add(m.group(1))
    return sorted(hits)


def list_untracked() -> set[str]:
    p = run(["git", "ls-files", "--others", "--exclude-standard"])
    return {line.strip() for line in p.stdout.splitlines() if line.strip()}


def safe_revert(pre_untracked: set[str], save_patch_path: Path | None = None) -> None:
    """Revert tracked edits and remove ONLY untracked files created during this turn (never touches data/*.parquet)."""
    if save_patch_path is not None:
        diff = run(["git", "diff"]).stdout
        if diff.strip():
            save_patch_path.parent.mkdir(parents=True, exist_ok=True)
            save_patch_path.write_text(diff, encoding="utf-8")
    run(["git", "checkout", "--", "."])
    new_untracked = list_untracked() - pre_untracked
    for rel in new_untracked:
        p = Path(rel)
        if p.exists() and p.is_file() and not rel.startswith("data/audit_logs"):
            p.unlink(missing_ok=True)


def run_locked_gate(
    save_baseline: Path | None = None,
    compare_baseline: Path | None = None,
) -> tuple[bool, float, dict[str, dict[str, float]], dict[str, Any] | None, str]:
    cmd = [sys.executable, "src/eval_train_gate.py"]
    if save_baseline is not None:
        cmd += ["--save-baseline", str(save_baseline)]
    if compare_baseline is not None:
        cmd += ["--compare-baseline", str(compare_baseline)]
    p = run(cmd)
    if p.returncode != 0:
        return False, -1.0, {}, None, f"gate crashed: {(p.stderr or p.stdout)[-350:]}"
    try:
        data = json.loads(p.stdout.strip().splitlines()[-1])
        return (
            bool(data["passed"]),
            float(data["mean_cv_pcorr"]),
            dict(data["metrics"]),
            data.get("paired"),
            str(data["summary"]),
        )
    except Exception as exc:
        return False, -1.0, {}, None, f"invalid gate JSON: {exc}"


def parse_agent_verdict(stdout: str) -> dict[str, object]:
    text = stdout.strip()
    if not text:
        return {}
    try:
        env = json.loads(text)
    except json.JSONDecodeError:
        for line in reversed(text.splitlines()):
            line = line.strip()
            if line.startswith("{") and line.endswith("}"):
                try:
                    env = json.loads(line)
                    break
                except json.JSONDecodeError:
                    continue
        else:
            return {}
    if isinstance(env, dict):
        if isinstance(env.get("structured_output"), dict):
            return env["structured_output"]
        if "decision" in env:
            return env
        for k in ("response", "result", "output"):
            val = env.get(k)
            if isinstance(val, str) and val.strip().startswith("{"):
                try:
                    inner = json.loads(val.strip())
                    if isinstance(inner, dict) and "decision" in inner:
                        return inner
                except json.JSONDecodeError:
                    pass
    return {}


def main() -> None:
    ap = argparse.ArgumentParser(description="Checkpoint-backed recursive Antigravity audit loop (3-tier gated)")
    ap.add_argument("--until", type=str, default=None, help="Hard stop before local 24h time HH:MM (e.g. 14:45)")
    ap.add_argument("--max-minutes", type=int, default=None, help="Alternative to --until: hard runtime cap in minutes")
    ap.add_argument("--max-iters", type=int, default=4, help="Maximum audit iterations (default: 4)")
    ap.add_argument("--min-quota", type=float, default=0.15, help="Stop if remaining quota falls below this fraction")
    ap.add_argument("--focus", choices=["full", "high", "low"], default="full", help="Audit scope: high, low, or full")
    args = ap.parse_args()

    status_out = run(["git", "status", "--porcelain"]).stdout.strip()
    if status_out:
        sys.exit(f"Working tree is dirty. Commit or stash changes before running auto_audit:\n{status_out}")

    deadline = parse_deadline(args.until, args.max_minutes)
    run_id = dt.datetime.now().strftime("%Y%m%d_%H%M")
    orig_branch = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], check=True).stdout.strip()
    audit_branch = f"auto-audit/{run_id}"
    init_tag = f"ckpt/{run_id}_00_initial"
    base_npz = AUDIT_LOG_DIR / f"{run_id}_baseline_oof.npz"

    run(["git", "tag", init_tag], check=True)
    run(["git", "checkout", "-b", audit_branch], check=True)
    checkpoints: list[tuple[str, str]] = [(init_tag, f"Initial baseline (from {orig_branch})")]

    locked_hashes = sha256_map(LOCKED_FILES)
    train_pick_rates = compute_train_pick_rates()
    base_gimmicks = inspect_core_gimmicks(train_pick_rates)

    focus_addons = {
        "full": "",
        "high": (
            "\n\nFOCUS MODE -- HIGH-LEVEL SYSTEMIC INVESTIGATION ONLY:\n"
            "- Do NOT spend this turn auditing individual item .vdata key typos or tweaking single-item passives.\n"
            "- Focus strictly on macro-level architecture, modeling methodology, ability-order/item joint optimization, "
            "objective structure, solver trajectory coupling, or systemic statistical biases.\n"
            "- Implement ONE coherent systemic improvement (or return decision=\"STOP\" if none remain)."
        ),
        "low": (
            "\n\nFOCUS MODE -- LOW-LEVEL PRECISION AUDIT ONLY:\n"
            "- Keep the high-level objective and solver architecture intact.\n"
            "- Focus strictly on concrete .vdata property/scaling discrepancies, shop/ability tables, specific item mechanics, and precision bugs."
        ),
    }
    active_prompt = AUDIT_PROMPT + focus_addons[args.focus]
    print(f"Created isolated branch '{audit_branch}' & baseline checkpoint '{init_tag}'")
    print(f"Hard deadline: {deadline:%Y-%m-%d %H:%M:%S} | Max iters: {args.max_iters} | Focus: {args.focus}")
    print(f"Baseline core <1%-pick items: {base_gimmicks if base_gimmicks else 'none'}")

    ok, best_score, best_metrics, _, base_summary = run_locked_gate(save_baseline=base_npz)
    if not ok:
        sys.exit(f"Baseline gate failed: {base_summary}")
    print(f"Baseline Train 5-Fold OOF: {base_summary}")

    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(
            f"\n### Run `{run_id}` (branch `{audit_branch}`, initial tag `{init_tag}`, focus=`{args.focus}`)\n"
            f"- Baseline: `{base_summary}`\n"
        )
    run(["git", "add", str(LOG_PATH)])
    run(["git", "commit", "-m", f"audit-{run_id}: record baseline gate metrics"])

    consec_reverts = 0
    tier3_kept = 0
    for i in range(1, args.max_iters + 1):
        rem_s = int((deadline - dt.datetime.now()).total_seconds())
        if rem_s < MIN_TURN_BUFFER_S:
            print(f"\n[Stop] Only {rem_s}s left before deadline ({deadline:%H:%M}). Stopping cleanly.")
            break

        q_ok, q_msg = check_quota_ok(args.min_quota)
        print(f"\n=== Iteration {i}/{args.max_iters} | {rem_s // 60}m left | {q_msg} ===")
        if not q_ok:
            print(f"[Stop] Quota safety floor reached: {q_msg}")
            break

        pre_untracked = list_untracked()
        turn_timeout_s = max(120, min(1500, rem_s - 60))

        res = run([
            AGY_BIN, "-p", active_prompt,
            "--effort", "high",
            "--output-format", "json",
            "--json-schema", str(SCHEMA_PATH),
            "--print-timeout", f"{turn_timeout_s}s",
        ])

        if sha256_map(LOCKED_FILES) != locked_hashes:
            safe_revert(pre_untracked, AUDIT_LOG_DIR / f"{run_id}_iter{i:02d}_firewall_violation.patch")
            msg = "REVERTED (firewall violation: modified locked judge/Vault/harness file)"
            print(f"[Iter {i}] {msg}")
            with LOG_PATH.open("a", encoding="utf-8") as f:
                f.write(f"\n#### Iter {i} ? {msg}\n")
            run(["git", "add", str(LOG_PATH)])
            run(["git", "commit", "-m", f"audit-{run_id}: log iter {i} firewall revert"])
            consec_reverts += 1
            if consec_reverts >= MAX_CONSEC_REVERTS:
                break
            continue

        if res.returncode != 0:
            err_patch = AUDIT_LOG_DIR / f"{run_id}_iter{i:02d}_error.patch"
            safe_revert(pre_untracked, err_patch)
            err_tail = (res.stderr or res.stdout)[-400:].strip()
            msg = f"ABORTED (agy exit={res.returncode}, saved={err_patch.name if err_patch.exists() else 'none'})"
            with LOG_PATH.open("a", encoding="utf-8") as f:
                f.write(f"\n#### Iter {i} ? {msg}\n```\n{err_tail}\n```\n")
            run(["git", "add", str(LOG_PATH)])
            run(["git", "commit", "-m", f"audit-{run_id} iter-{i}: log agy error exit"])
            print(f"[Iter {i}] {msg}\n  {err_tail}")
            break

        verdict = parse_agent_verdict(res.stdout)
        decision = str(verdict.get("decision", "STOP"))
        change_type = str(verdict.get("change_type", "modeling_assumption"))
        summary = str(verdict.get("summary", "(no summary)")).strip()
        evidence = str(verdict.get("verification_evidence", "")).strip()
        rationale = str(verdict.get("rationale", "")).strip()

        if decision == "STOP":
            safe_revert(pre_untracked)
            with LOG_PATH.open("a", encoding="utf-8") as f:
                f.write(
                    f"\n#### Iter {i} ? AGENT STOPPED (Discretion)\n"
                    f"- **Summary:** {summary}\n"
                    f"- **Rationale:** {rationale}\n"
                )
            run(["git", "add", str(LOG_PATH)])
            run(["git", "commit", "-m", f"audit-{run_id}: iter {i} discretion stop"])
            print(f"[Stop] Agent exercised discretion and stopped: {summary}")
            break

        changed_tracked = [f for f in run(["git", "diff", "--name-only"]).stdout.splitlines() if f.strip()]
        new_src_files = sorted(f for f in (list_untracked() - pre_untracked) if f.startswith("src/"))
        all_changed = sorted(set(changed_tracked) | set(new_src_files))

        if not all_changed:
            safe_revert(pre_untracked)
            status_line = "REVERTED (agent returned CHANGED but made no file edits)"
            consec_reverts += 1
        else:
            effective_tier = change_type
            smuggle_note = ""
            if effective_tier == "game_truth_fix":
                smuggled = diff_smuggles_heuristics()
                if smuggled:
                    effective_tier = "modeling_assumption"
                    smuggle_note = f" [downgraded from game_truth_fix: touched {','.join(smuggled)}]"

            passed, score, metrics, paired, detail = run_locked_gate(compare_baseline=base_npz)
            delta = score - best_score
            min_cp_delta = min((metrics[k]["pcorr"] - best_metrics[k]["pcorr"]) for k in best_metrics if k in metrics) if passed else -1.0

            p_aligned = bool(paired and paired.get("aligned"))
            p_z = float(paired["paired_z"]) if p_aligned else 0.0
            p_splits = int(paired["splits_improved"]) if p_aligned else 0
            p_folds = int(paired["folds_improved"]) if p_aligned else 0
            paired_tag = f"z={p_z:+.2f}, splits={p_splits}/5, folds={p_folds}/5" if p_aligned else "unpaired"

            gate_reason = ""
            if not passed:
                metric_ok = False
                gate_reason = "parity/sanity failed"
            elif effective_tier == "game_truth_fix":
                metric_ok = (delta >= -0.0015) and (min_cp_delta >= -0.0035)
                if not metric_ok:
                    gate_reason = "tripped Tier-1 circuit breaker"
            elif effective_tier == "solver_integrity":
                metric_ok = (delta >= -0.0005) and (min_cp_delta >= -0.0015)
                if not metric_ok:
                    gate_reason = "tripped Tier-2 non-regression gate"
            else:
                # Tier 3: modeling_assumption
                if tier3_kept >= MAX_TIER3_KEPT:
                    metric_ok = False
                    gate_reason = f"reached Tier-3 cap ({MAX_TIER3_KEPT}) before holdout review"
                else:
                    metric_ok = (
                        (delta >= 0.0012)
                        and (min_cp_delta >= -0.0020)
                        and ((not p_aligned) or (p_z >= 1.65 and p_splits >= 4 and p_folds >= 4))
                    )
                    if not metric_ok:
                        gate_reason = f"failed Tier-3 hurdle (need ?>=+0.0012, z>=+1.65, >=4/5 splits & folds; got {paired_tag})"

            solver_ok = True
            solver_note = ""
            cand_gimmicks = base_gimmicks
            if metric_ok:
                print(f"[Iter {i}] {effective_tier} gate passed ({delta:+.4f}, {paired_tag}). Running solver.py (~50s)...")
                sp = run([sys.executable, "src/solver.py"])
                if sp.returncode != 0:
                    solver_ok = False
                    solver_note = f" | solver.py FAILED: {(sp.stderr or sp.stdout)[-200:]}"
                else:
                    cand_gimmicks = inspect_core_gimmicks(train_pick_rates)
                    if len(cand_gimmicks) > len(base_gimmicks):
                        solver_ok = False
                        new_g = sorted(set(cand_gimmicks) - set(base_gimmicks))
                        solver_note = f" | gimmick guard REJECTED new <1%-pick core items: {', '.join(new_g)}"

            if metric_ok and solver_ok:
                best_score = score
                best_metrics = metrics
                base_gimmicks = cand_gimmicks
                consec_reverts = 0
                if effective_tier == "modeling_assumption":
                    tier3_kept += 1
                # Refresh paired baseline cache to the new accepted state
                run_locked_gate(save_baseline=base_npz)

                ckpt_tag = f"ckpt/{run_id}_{i:02d}_kept"
                status_line = (
                    f"KEPT [{ckpt_tag}] ({effective_tier}{smuggle_note}, delta={delta:+.4f}, "
                    f"min_split={min_cp_delta:+.4f}, {paired_tag}) | {detail}"
                )
                with LOG_PATH.open("a", encoding="utf-8") as f:
                    f.write(
                        f"\n#### Iter {i} ? {status_line}\n"
                        f"- **Files:** `{', '.join(all_changed)}`\n"
                        f"- **Change:** {summary}\n"
                        f"- **Evidence:** {evidence}\n"
                        f"- **Rationale:** {rationale}\n"
                    )
                run(["git", "add", *all_changed, str(LOG_PATH), str(DOSSIER_PATH)])
                run(["git", "commit", "-m", f"audit-{run_id} iter-{i} [{effective_tier}]: {summary[:55]} ({delta:+.4f})"])
                run(["git", "tag", ckpt_tag], check=True)
                checkpoints.append((ckpt_tag, f"[{effective_tier}] score={score:+.4f} ({delta:+.4f}, {paired_tag}) | {summary[:55]}"))
            else:
                patch_file = AUDIT_LOG_DIR / f"{run_id}_iter{i:02d}_reverted.patch"
                safe_revert(pre_untracked, patch_file)
                consec_reverts += 1
                reason_str = f" | {gate_reason}" if gate_reason else ""
                status_line = (
                    f"REVERTED ({effective_tier}{smuggle_note}, passed={passed}, delta={delta:+.4f}, "
                    f"min_split={min_cp_delta:+.4f}, {paired_tag}{reason_str}{solver_note}) "
                    f"| saved diff: `{patch_file.as_posix()}`"
                )
                with LOG_PATH.open("a", encoding="utf-8") as f:
                    f.write(
                        f"\n#### Iter {i} ? {status_line}\n"
                        f"- **Attempted:** {summary}\n"
                        f"- **Evidence:** {evidence}\n"
                        f"- **Rationale:** {rationale}\n"
                    )
                run(["git", "add", str(LOG_PATH)])
                run(["git", "commit", "-m", f"audit-{run_id} iter-{i}: log reverted attempt"])

        print(f"[Iter {i}] {status_line}")
        if consec_reverts >= MAX_CONSEC_REVERTS:
            print(f"\n[Stop] Hit {MAX_CONSEC_REVERTS} consecutive reverts ? halting early.")
            break

    print("\n" + "=" * 86)
    print(f"RUN COMPLETE | Branch: {audit_branch} | Original untouched branch: {orig_branch}")
    print("=" * 86)
    print("Saved Checkpoints:")
    for tag, desc in checkpoints:
        print(f"  {tag:<30} -> {desc}")
    print("\nQuick Commands:")
    print(f"  Inspect full diff vs initial : git diff {init_tag}..HEAD")
    print(f"  Test winner on Vault (1x)    : python src\\validate_v7.py")
    print(f"  Roll back to initial state   : git checkout {orig_branch}")
    print(f"  Jump to any checkpoint       : git checkout <ckpt_tag>")
    print("=" * 86)


if __name__ == "__main__":
    main()
