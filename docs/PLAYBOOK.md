# Deadlock Builder (`v11`) -- Permanent PM & Worker Operating Playbook

This document is the authoritative operating manual for Project Manager (PM) chats and Worker chats developing `deadlock-builder` (`C:\Users\joshd\deadlock-builder`). Every rule below is binding unless explicitly amended by the user and recorded here.

---

## 1. Execution Mode: Web-Chat Human-in-the-Loop PowerShell 5.1 Relay

- **Isolated Sandbox Reality:** Both PM and Worker chats run inside isolated web-chat sandboxes with **NO** direct local filesystem access, **NO** Windows PowerShell execution, and **NO** outbound network access to local files or APIs.
- **Relay Contract:** Workers emit copy-pasteable, pure-ASCII **Windows PowerShell 5.1** blocks wrapped in `& { $ErrorActionPreference = "Stop"; ... }` for the user to execute locally in `C:\Users\joshd\deadlock-builder` and paste full stdout back. Whenever a block must execute in a specific directory, navigate there explicitly inside the block (e.g., `Set-Location "C:\Users\joshd\deadlock-builder"`) rather than assuming the user is already in that path.
- **Zero Fabrication Rule:** Never claim to have run a local command, inspected an unpasted file, or verified a local test. Only treat pasted stdout, attached files, or inspected code from the current chat as observed facts.
- **Upfront Runtime Transparency:**
  - Always state a 1-line expected runtime ETA **both immediately before AND immediately after** every PowerShell block (e.g., `<2s`, `~20s`, `~2-3 min`) so the user never has to scroll back up.
  - For any step expected to exceed **5 minutes**, emit an explicit bold warning upfront and flush incremental progress with `python -u` / `flush=True`.
  - For any step taking **>15 seconds**, measure and print exact elapsed wall-clock runtime in stdout.
- **Remote I/O & Multi-File ETA Calibration Rule (PM + User Approved, Phase 0B-2):**
  - Never extrapolate multi-hundred-file remote HTTP/Vortex runtimes from a 1-file smoke test or assume sub-linear parallel speedup over remote network I/O.
  - Always treat a 1-file linear projection as an optimistic floor, benchmark a representative multi-file batch (~10-20 actual base partition files) before quoting full-run ETAs, and quote a realistic range including a 1.5x-2.0x remote-I/O variance ceiling.
  - For any command projected >10-15 min, use best engineering judgment on whether to execute in one batch or build resumable per-partition checkpointing first, and clearly state the choice and ETA upfront (do not stall to ask the user).
- **Hard Approval Stop:** Never emit or execute `git commit`, `git tag`, `git merge`, or `git push` until the user explicitly approves after reviewing passing verification gates.

---

## 2. PM Charter & Governance

### 2.1 PM vs. Worker Boundaries
- **Meta-Principle -- Make, Record, Question & Consolidate Principles:** Always distill recurring workflow/engineering lessons into generalizable principles; record approved principles on disk in `docs/PLAYBOOK.md` (PM + User sign-off); actively question principles whenever friction or better first-principles designs surface; and periodically review `docs/PLAYBOOK.md` at PM handoffs or major milestones to consolidate repeated narrow rules into broader principles whenever doing so improves clarity without losing failure-preventing specificity.
- **Interface-First Delegation:** The PM frames objectives, cross-phase interface contracts, and hard constraints without pre-judging low-level domain taxonomies in the dark; Workers inspect live code, `.vdata`, and telemetry to propose concrete definitions/options and may recommend spawning a narrower specialist worker rather than forcing the PM to guess.
- **PM Owns:**
  - Multi-phase roadmap sequencing, dependency management, milestone gating, and **all phase placement decisions for out-of-scope observations** (strictly PM scope).
  - High-level problem framing, hypothesis generation, and hypothesis-budget tracking.
  - Skeptical technical review of worker proposals and final reports before presenting conclusions to the user.
  - Spotting and naming uncertainty, unmodeled opportunity costs, and silent assumptions.
  - Authorizing commits, Red-Team verification passes, and chat-split follow-on Launch Prompts.
  - Triaging `[UNCERTAIN - ESCALATE]` items into batched user checks (never delegating triage to workers).
- **Worker Owns:**
  - Deep live code, `.vdata`, and Train-telemetry inspection (always inspecting live APIs in Turn 1 before writing scripts).
  - Resolving factual uncertainties against live code/data rather than guessing.
  - Proposing concrete mathematical or architectural options with explicit trade-offs before locking in non-trivial changes.
  - Clean, strictly scoped implementation within the Launch Prompt's allowed file list.
  - Running isolated + cumulative per-mechanism diagnostics, invariant checks, and parity gates.
  - Producing complete, unvarnished reports with honest turn accounting and a 1-click PM Handoff block.

### 2.2 PM Replacement Triggers & Lossless Handoff Methodology
Hand off to a fresh PM chat whenever **any** of the following triggers fires:
1. **Milestone Boundary:** Approximately every **2-3 completed implementation phases**.
2. **Turn Budget:** Approximately **15-20 substantive turns** in the current PM chat.
3. **Packet Volume:** After approximately **3-4 large worker handoff packets** have been digested.
4. **Context Drift:** At the **first sign** of context compression, forgotten constraints, or factual slippage.

- **Visible PM Freshness Ticker:** Print a 1-line freshness ticker at the end of every PM reply (`PM Freshness: Turn N/18 | Completed Phases: ... | Worker Packets: K/4 | Planned Handoff: ...`) so replacement triggers stay visible in real time.

**PM Replacement Methodology (Mandatory Sequence):**
1. Verify that all current repo truth is written cleanly to disk across the four permanent `v11` ledger files:
   - `docs/PLAYBOOK.md`
   - `docs/V11_DEV_STATE.md`
   - `docs/V11_CHANGE_LOG.md`
   - `docs/ASSUMPTIONS_AND_RECALIBRATION.md`
2. Emit a single lossless **PM Handoff Prompt** for the next PM chat explicitly listing:
   - Exact files to attach to the fresh PM chat.
   - Exact Git branch, HEAD commit hash, and relevant release tags.
   - Completed phases, active phase state, and parked items.
   - Every unresolved user qualm, preference, or open design question.
   - The exact next concrete action (e.g., drafting the next worker Launch Prompt or running a Red-Team check).

### 2.3 Skeptical PM Review & Post-Report Q&A
- **Skeptical Review Before User Sign-Off:** Before endorsing a worker report to the user, the PM actively challenges hidden assumptions, unmodeled costs (cooldown conservation, animation/clock time, slot/soul opportunity cost, double-counting), arbitrary clamps, and silent tradeoffs.
- **Hold Chat Open for Q&A:** Workers MUST keep their chat open after posting their approval-gate / final report so the PM (via user relay) can ask targeted follow-up diagnostic or verification questions before approving the commit and closing the worker chat.

### 2.4 Generalized Independent Verification ("Red-Team") Triggers
Spawn a **fresh, read-only Red-Team worker** (a new chat that did **not** write the code or table under review) whenever any of the following triggers occurs:
1. **New Core Model Abstraction:** A foundational combat, spacing, economy, parry, counterbuilding, or solver abstraction is introduced or replaces an existing one.
2. **Unexplained Material Shift:** Any individual mechanism produces an unexplained material empirical shift (`|Delta| >= 0.0010` on `mean_pcorr` or primary validation metric) or a surprising core build / ability-order swing.
3. **Multi-Chat Table / Audit / Rule Set:** A large lookup table, hero/item audit (e.g., the 43-hero ability audit), or rule set is constructed across multiple worker chats -- Red-Team specifically audits cross-batch rubric drift, scale consistency, and edge-case omissions.
4. **High Assumption Density:** A phase relies heavily on `[ASSUMPTION]` entries where `.vdata` or telemetry cannot uniquely pin down parameter values.

### 2.5 PM Triage Ownership for `[UNCERTAIN - ESCALATE]` Checks
- Workers **never** expect spontaneous in-game Deadlock Sandbox testing from the user during normal worker execution.
- When a worker encounters a mechanical uncertainty that cannot be resolved from local code, `data/assets/items.json`, or Train telemetry, the worker tags it `[UNCERTAIN - ESCALATE]` in its report and PM Handoff (and logs it in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` if applicable).
- The **PM** collects all `[UNCERTAIN - ESCALATE]` items across phases, first checks whether raw `.vdata` or telemetry can resolve them, filters out low-impact edge cases, and presents the user with a **single batched Sandbox checklist** containing only high-impact unresolved questions.

### 2.6 Strict `docs/PLAYBOOK.md` Change-Control Policy
- Workers may **never** unilaterally add, modify, or delete standing rules in `docs/PLAYBOOK.md`.
- If a worker identifies a useful process improvement, governance gap, or durable technical lesson mid-session, they must log it in `docs/V11_CHANGE_LOG.md` and propose it explicitly in their `=== <PHASE> PM HANDOFF ===` escalations block.
- Only the **PM** (with explicit user sign-off) authorizes edits to `docs/PLAYBOOK.md`.

---

## 3. Worker Execution Protocol

### 3.1 Session Sizing, Turn-Splitting vs. Chat-Splitting & Self-Split
- **Target Session Sizing:**
  - Discovery / read-only audit workers: **~2-4 execution turns**.
  - Implementation / ablation workers: **~4-8 execution turns**.
- **Turn-Splitting (Same Chat) & Proactive Ceilings:** Proactively split work across sequential turns to prevent platform response-generation drops: never bundle multi-file `src/` patches + ablation scripts + doc updates into one turn; cap inline PS-embedded Python scripts at **~150-180 lines**; and separate long Stop-gate or analytical writeups from large code blocks. If a platform drop still occurs, **NEVER** silently compress or omit reasoning on retry -- explicitly split into sequential `Part 1` / `Part 2` turns. If a platform response-generation drop recurs under the ~150-180 line / turn-splitting ceilings, run a targeted post-mortem of the failing chat's payload, stdout, and turn structure before adding further Playbook rules.
- **Direct User <-> Worker Domain Loop & No-Rushing Ownership:** Route live gameplay intuition, `.vdata` interpretation, and "why is X modeled this way?" directly between User and Worker inside the Worker chat first (no lossy LLM-to-LLM telephone through PM). Actively encourage both PM and Workers to ask the User targeted questions. When the User defers ("I don't know" / "proceed as you see fit"), take ownership without stalling AND without rushing into a snap guess: dig deeper into live code, `.vdata`, and telemetry first, recommend/spawn a narrower specialist worker if warranted, and only commit to a logged `[ASSUMPTION]` in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` if direct verification cannot resolve it.
- **Chat-Splitting (New Chat):** Propose a clean chat split whenever:
  1. Work must touch **>2-3 coupled subsystems**,
  2. An unexpected upstream bug blocks the scoped task,
  3. More than **2 design/ablation loops** are required to settle an architecture, or
  4. The worker reaches **Turn 4 without clean core numbers**.
- **Mandatory Turn 1-2 Scope Check & Mid-Flight Stop:**
  - Every worker opens Turn 1 (or Turn 2 after initial inspection) with an explicit scope/turn-plan check.
  - If a chat-split trigger fires mid-flight, STOP immediately and emit:
    1. A clearly labeled `SPLIT PROPOSAL` explaining the trigger,
    2. Confirmation that the repo is left in a clean, known state (no broken half-patches), and
    3. A **Lossless Handoff Packet** so the PM can generate the next chat's copy-paste Launch Prompt.

### 3.2 Honest Mechanical Turn Accounting
- Every worker tracks and reports **two separate turn counts** in its final Process Log:
  - **Execution Turns:** Every prompt + PowerShell relay cycle executed while producing deliverables, **explicitly including** failed runs, syntax fixes, import retries, and re-runs.
  - **Post-Report Review Turns:** Targeted Q&A, approval, or commit turns occurring *after* the main deliverable / approval-gate report is delivered.
- **Live Running Turn & Retry Counter:** Prefix EVERY emitted PowerShell block with an explicit running counter (`[Exec Turn N | Retries: K]` during execution or `[Review Turn M | Retries: K]` during post-report review) so turn and retry accounting is tracked in real time rather than reconstructed at chat close.
- Never omit retries, collapse multiple runs into one turn, or understate turn counts.

### 3.3 Neutral Telemetry & Anti-"Number Go Up" Bias
- **Hard Invariants (PASS / FAIL):**
  - `0` NaNs / infinities,
  - `.vdata` / `tooltip_sections` parity and `0` silent key mismatches,
  - Slot (`8 -> 9 -> 10 -> 11 -> 12`), active (`<= 4`), zero-rebuy, zero-duplicate, and Patch 5044 unlock-prerequisite ability legality,
  - `0.000e+00` fast-vs-raw and prefix-resume numerical parity (`<1e-12` for floating-point refactors).
- **Empirical Metrics (NEUTRAL `Delta` ONLY):**
  - `pcorr`, draft-conditioned `pcorr`, counter-item interaction lift, Q4-Q1, and WR metrics are **NEVER** labeled `PASS`/`FAIL` or `IMPROVED`/`REGRESSED`. Report them neutrally as signed `Delta` with uncertainty (`+/- SE`, `z`, split/fold counts).
- **Isolated + Cumulative Per-Mechanism Diagnostics:**
  - Every multi-mechanism physics or solver change must be measured both **in isolation** (one mechanism at a time against the phase baseline) and **cumulatively**.
  - Workers **NEVER** silently keep or drop a mechanism based solely on whether Train OOF moved up or down. Present the isolated + cumulative numbers and first-principles diagnosis to the PM/user for an explicit decision.

### 3.4 Materiality-Scaled Mover Reporting
- Whenever a change alters item or ability valuations, report **all items/abilities shifting by `>= 1.0%`** (up to the **top 10** by magnitude, plus the **total count** of `>= 1.0%` movers).
- If no item or ability shifts by `>= 1.0%`, report the **top 2-3** movers with their exact signed deltas so the PM can verify small shifts are genuinely small.

### 3.5 3-Option Symmetric Diagnosis (Both `Delta < 0` and `Delta > 0`)
Treat negative and positive empirical shifts with equal skepticism. For every material shift, explicitly evaluate all three hypotheses before recommending action:
- **When `Delta < 0`:**
  1. **Bug / Missing Cost / Double-Count:** Implementation defect, omitted resource cost, or double-counted penalty.
  2. **Real Playerbase Execution / Awareness Gap:** True mechanical value that average Phantom+ players under-utilize or mis-execute in match telemetry.
  3. **Unknown / Inconclusive:** Noise, confounding, or insufficient signal to distinguish (1) and (2).
- **When `Delta > 0`:**
  1. **Intended Mechanics Drove Gain:** The modeled physical mechanism accurately explains the empirical lift.
  2. **Accidental Proxy / Offsetting Error:** The change accidentally proxies an unmodeled variable (e.g., player skill, draft bias, snowballing, or cancels an unrelated existing error).
  3. **Unknown / Inconclusive:** Noise, confounding, or insufficient signal to distinguish (1) and (2).

### 3.6 Provenance Tags & General Out-of-Scope User Escalation
- **Mandatory Provenance Tags:** Tag factual, quantitative, and modeling claims throughout docs, code comments where helpful, and reports with:
  - `[VDATA]` -- Verified directly from `data/assets/items.json`, `heroes.json`, `generic-data`, or `.vdata` fields.
  - `[TELEMETRY]` -- Measured directly from Train match parquet / Vortex data.
  - `[MODEL-MEASURED]` -- Measured directly by running `src/` evaluators, solver, or audit scripts.
  - `[ASSUMPTION]` -- Engineering prior, judgment call, or unmeasured physical estimate (must be logged in `docs/ASSUMPTIONS_AND_RECALIBRATION.md` with an invalidation trigger).
  - `[UNCERTAIN - ESCALATE]` -- Unresolved mechanical/data question escalated to the PM for verification or batched Sandbox triage.
- **General Out-of-Scope User Escalation Rule (PM-Only Phase Placement):** Escalate to the PM **anything** the user brings up, questions, or discusses outside the worker's scoped charter -- including modeling flaws, architectural omissions, gameplay hypotheses, UI/UX preferences, or workflow gaps. Do not quietly drop user insights just because they are out of scope for the current ticket. Deciding which roadmap phase an out-of-scope observation belongs in is strictly **PM scope**: workers describe out-of-scope items **unplaced** in their PM Handoff unless the Launch Prompt explicitly specifies a placement.

### 3.7 Anti-Over-Conciseness, Mandatory Process Log & 1-Click PM Handoff Block
- **Completeness Beats Brevity (No-Truncation Recovery):** On all handoffs, diagnostic tables, and permanent docs, preserve exact numbers, commit hashes, file paths, parameter values, and caveats. Do not compress away nuances that a fresh PM or worker chat needs to avoid repeating mistakes; if a reply risks hitting platform output limits or suffers a drop, split it into sequential `Part 1` / `Part 2` turns rather than omitting reasoning.
- **Explicit User-vs-PM Addressing & 1-Click PM Relay Block:** Every worker reply MUST clearly label whether the next action is for the **User** or the **PM**. Wrap EVERY PM-bound payload (Stop-gate proposals, Q&A replies, split proposals, or final handoffs) in a single fenced `text` code block titled `=== <PHASE> <TYPE> ===` for 1-click copy-paste.
- **Broadened PM Handoff Routing (With Worker Discretion):** Standard triggers for a 1-click PM relay block are (a) cross-phase architecture/interface sign-off or conflict, (b) skeptical math/statistical/anti-bias review, (c) scope/split/specialist-spawn calls, and (d) pre-commit gate approval -- plus explicit worker discretion to escalate broader tradeoffs or ambiguities where architectural review adds value (while keeping raw `.vdata`/gameplay Q&A direct with the User first).
- **Mandatory Closing Format:** Every worker's final / approval-gate report MUST end with:
  1. A verbose **Process Log & Snags** section reporting:
     - Exact **Execution Turns** vs. **Post-Report Review Turns**,
     - **Exact quantity and nature/category** of every bug or retry encountered during execution (explicitly distinguishing **script/relay bugs**, **code/logic bugs**, and **environment/API snags**, matching the `docs/V11_CHANGE_LOG.md` template), plus any failed command or tool quirk,
     - Any out-of-scope user observations escalated to the PM.
  2. A single fenced `text` code block titled exactly:
     `=== <PHASE> PM HANDOFF ===`
     designed for 1-click copy-paste straight into the PM chat.
  - If the user corrects, adds, or approves anything after the initial report, emit a **complete replacement** `=== <PHASE> PM HANDOFF ===` block (never ask the PM to mentally patch two fragments together).

---

## 4. Windows / PowerShell 5.1 Pitfalls & Repo Hygiene Rules

1. **Pure ASCII in Piped PowerShell 5.1:** Never emit non-ASCII characters (em-dashes, smart quotes, Unicode arrows, Greek Delta, `+/-` symbols) inside PowerShell 5.1 here-strings piped to `python -u -`. PowerShell 5.1 defaults to legacy codepages/UTF-16 pipelines that corrupt non-ASCII characters.
2. **Never Embed Literal Triple-Backticks or Matching Triple-Quotes Inside Inline File Writes:** Writing literal triple-backticks inside a markdown-fenced PowerShell block prematurely closes the chat code block and truncates the user's clipboard copy (leaving PS 5.1 hung at `>>`). Likewise, embedding literal triple-quotes matching the outer Python raw string delimiter causes a `SyntaxError`. Always construct triple-backticks via `chr(96) * 3` and conflicting triple-quotes via `chr(39) * 3` / `chr(34) * 3`.
3. **UTF-8 Without BOM (`utf-8-sig` on Read):** Always read repo source/JSON/markdown files with `encoding="utf-8-sig"` in scripts so stray BOMs never crash parsing, and always write files with `encoding="utf-8"` (NO BOM, `\n` line endings).
4. **Raw Strings for Inline File Writes:** Use Python raw triple-quoted strings (`r'''...'''`) when writing scripts or docs from piped Python so backslashes (`\n`, `\t`, Windows paths, regexes) are never silently mangled.
5. **Strict Bytecode Compilation Check:** Run `python -W error -m py_compile <files...>` on every modified or newly created Python file to catch syntax errors and invalid escape warnings immediately.
6. **No `ProcessPoolExecutor` From `<stdin>` on Windows:** Windows uses `spawn` multiprocessing; child workers cannot re-import `<stdin>`. Any multiprocessing script must live in a real `.py` file guarded by `if __name__ == "__main__":` (and preserve `sys.modules.setdefault("solver", sys.modules[__name__])` when invoking `src/solver.py`).
7. **Module Import Path (`src/` Has No `__init__.py`):** Neither `src/__init__.py` nor `src/heroes/__init__.py` exists. Prepend `os.path.abspath("src")` to `sys.path[0]` before importing `items_v4`, `heroes.billy`, `counter_potency`, `timeline`, `solver`, or `eval_train_gate`.
8. **Authoritative `items.json` Parsing:** Always index `data/assets/items.json` by `item_id` (not name alone) and distinguish active/innate/passive properties via `tooltip_sections` (`innate_keys`, `passive_keys`, `active_keys`). Raw `.vdata` `properties` contain unused leftover keys (e.g., `BonusAbilityCharges` on `Cultist Sacrifice`).
9. **Progress, Timing & Unthrottled Compute:**
   - Give a 1-line ETA **both immediately before AND immediately after** every PS block so the user never has to scroll back up.
   - Warn upfront if runtime `>5 min` and stream progress with `python -u` / `flush=True`.
   - Print elapsed wall time for any command taking `>15s`.
   - Do **not** artificially throttle laptop CPU cores or worker counts; let the hardware run at full speed.
   - Follow Section 1's **Remote I/O & Multi-File ETA Calibration Rule**: benchmark ~10-20 actual base files before quoting multi-hundred-file remote ETAs (with a 1.5x-2.0x variance ceiling), never assume sub-linear remote-I/O speedup from a 1-file test, and use engineering judgment upfront on single-batch vs. resumable per-partition checkpointing for >10-15 min runs.

10. **Explicit Directory Navigation:** Whenever a PowerShell block must run in a specific directory, explicitly navigate there inside the block (e.g., `Set-Location "C:\Users\joshd\deadlock-builder"`) rather than relying on the user\'s current working directory.
---

## 5. Non-Negotiable Solver & Validation Invariants

1. **No Manual Crutches in the Solver:**
   - Zero hardcoded item bans beyond documented empirical trap filters (`KNOWN_TRAP_ITEMS`, reviewed openly when physics improve).
   - Zero forced item picks or forced ability-order overrides.
   - Zero artificial active-item penalties below Deadlock's real `4`-active cap (`<= 4` active legality is enforced as a hard constraint, not a soft tax below 4).
   - Zero `<60s` wall-time search-depth cuts: never degrade beam width, round counts, or move coverage to chase an arbitrary runtime target.
2. **Pairwise 1-vs-1 `0g` Finalist Adjudication:**
   - Always adjudicate competing Stage 2 finalists via exact `0g` unbucketed **pairwise 1-vs-1** `score_plans_shared_baseline` comparisons, never group-max multi-plan pools (which suffer from the Phase 3F multi-plan spoiler effect).
3. **Strict Patch-Boundary & Vault Isolation:**
   - Stay strictly **pre-Broker** for all `v11` calibration, development, and holdout validation. Never inspect gameplay stats from `>= 2026-12-10T00:00:00Z` during development or any Broker-era data (`>= Dec 22` cutoff validated in Phase 0B-2).
   - **Never overwrite or modify** `data/phantom_billy_matches.parquet`, `docs/V9_DEV_STATE.md`, or `docs/V10_VAULT_REPORT.md`.
   - Vault / Holdout partitions may only be inspected for match counts and min/max UTC timestamps until the single pre-registered Phase 8 one-shot evaluation.
4. **Build & Ability Legality:**
   - Strict `8 -> 9 -> 10 -> 11 -> 12` flex-slot progression.
   - Zero rebuys, zero duplicate items across Core + Optional exports, no simultaneous upstream + downstream component ownership (branching sibling upgrades are legal).
   - Strict Patch 5044 ability unlock-prerequisite legality (`lvls[idx] == tier - 1` + sequential AP gating).

---

## 6. Living General Lessons (Seeded From `v9` / `v10` / `0A`)

Durable, generalizable engineering lessons are added here only upon PM/user authorization (workers log candidate lessons in `docs/V11_CHANGE_LOG.md` and propose them in their PM Handoff; keep phase-specific bug details in `docs/V11_CHANGE_LOG.md`):

1. **Measure Before Explaining:** Never theorize why an item, ability, or metric behaved unexpectedly until you have inspected the exact `.vdata` keys, live code path, and Train telemetry numbers.
2. **Positive Telemetry Is Not Proof of Correctness:** A positive Train OOF `Delta` can be an accidental proxy, winner's-curse noise, or an offsetting error masking a real bug. Apply the 3-option symmetric diagnosis to positive shifts just as rigorously as negative ones.
3. **Traceable Prose Only:** Never write disconnected flavor text in build descriptions, item notes, or dossiers. Every claim or contingency must trace directly to computed physics, `.vdata` mechanics, or verified Train telemetry.
4. **1:1 UI-Field Copy Blocks Matching Native Editor Layout:** Exported in-game builds should map 1:1 to Deadlock's native Build Editor fields (Build Name, Description, Category Name/Description, Item Notes) with audit/diagnostic metadata separated outside copy blocks.
5. **Inspect Live API Signatures in Turn 1 Before Writing Diagnostic Scripts:** Always verify live signatures, module paths, and return types with Python `inspect` (or `docs/V11_DEV_STATE.md` Section 3) before writing scripts -- never guess APIs from memory.
