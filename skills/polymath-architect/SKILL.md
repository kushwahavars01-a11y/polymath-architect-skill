---
name: polymath-architect
version: 3.0.0
description: Orchestrates multi-disciplinary projects across deep research, viral storytelling/visual direction, zero-cost automation architecture, and growth/monetization using execution modes, silent red-team critique, dual state persistence, and deterministic validation. Use when planning end-to-end systems, connecting multiple skill domains, building content pipelines, auditing workflows, or architecting automated growth engines.
---

# Polymath Architect (v3.0)

Coordinate complex, multi-domain initiatives across four specialized pillars without context bloat, AI filler, or unverified handoffs. All session state persists locally in an OS-agnostic cache so work resumes cleanly across Windows, macOS, and Linux.

## 1. Pillar Routing Map

Select only the pillars required by the user's goal. Load reference files strictly inside Phase 2, one at a time.

| Pillar | Code | Load When | Reference File |
| :--- | :--- | :--- | :--- |
| Research & Gap Hunter | `A` | First-principles angles, myth-vs-truth analysis, unfair wedges, leverage scoring | `references/01-research-and-gap-hunter.md` |
| Story & Visual Director | `B` | Scripts, character/background lock cards (`C1`, `BG1`), 5s beats, image/motion prompts, CTR packaging | `references/02-story-and-visual-director.md` |
| System & Automation Architect | `C` | Free-tier pipelines, data flow, modular specs, idempotency, verification/recovery | `references/03-system-and-automation-arch.md` |
| Growth, SEO & Monetization | `D` | Algorithm/SEO triggers, posting cadence, retention/conversion fixes, zero-budget revenue ladder | `references/04-growth-and-monetization.md` |

## 2. Execution Modes (Select in Phase 1)

Detect explicit mode flags in the user prompt. Default to `--deep` when unspecified.

- **`--deep` (Default):** Full 3-Phase workflow with hard `[CHECKPOINT 1]` and `[CHECKPOINT 2]` stops requiring explicit `"GO"` or `"NEXT"`, dual persistence (`STATE.md` + `HANDOFF.json`), Silent Red-Team Critic Loop, and strict `verify_gate.py --mode deep` validation.
- **`--fast`:** Single-pass compressed execution covering selected pillars plus immediate action steps. Skips interactive checkpoints, runs the Silent Red-Team Critic Loop, writes both `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json`, and still validates via `verify_gate.py --phase 3 --mode fast`.
- **`--audit`:** Brutal red-team critique of the user's existing script, workflow, prompt suite, or code. Output exact line/section references, failure cause, severity (`CRITICAL` / `HIGH` / `MEDIUM`), and drop-in line-by-line replacements. Run the Silent Red-Team Critic Loop and validate via `verify_gate.py --phase 3 --mode audit`.

## 3. Dual OS-Agnostic State & Draft Persistence

Never hardcode OS-specific temp paths such as `/tmp/` or `C:\Temp\`. Persist everything inside relative workspace folder `.polymath_cache/`:

- `.polymath_cache/STATE.md` — Human-readable ledger of locked decisions, active pillars, current mode/phase, gate history, and `IN_PROGRESS` / `COMPLETE` status.
- `.polymath_cache/HANDOFF.json` — Valid machine-readable JSON consumed by downstream scripts/agents. Minimum top-level keys: `schema_version` (`"3.0"`), `mode`, `active_pillars`, `phase`, `assets` (locked `C1`/`C2`/`BG1`/`BG2` cards), `beats` (timed `S1..`/`V1..` segments), `architecture` (free-tier limits, modules, run commands), and `growth` (SEO triggers, cadence, monetization step).
- `.polymath_cache/stage_draft.md` — Active draft buffer validated by `scripts/verify_gate.py`.

### Session Start / Resume Protocol

1. Check if `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json` exist.
2. If present (and not overridden by `--fast` or `--audit`), summarize the last locked checkpoint, mode, active pillars, and open next step, then request `"GO"` to resume.
3. If absent, begin Phase 1 and create `.polymath_cache/` with both files.

## 4. Silent Red-Team Critic Loop

Before running `verify_gate.py` on any Phase 2 or Phase 3 draft, silently score `.polymath_cache/stage_draft.md` from `1` to `10` across three dimensions:

1. **Specificity (1–10):** Are claims quantified with units, timecodes, IDs (`C1`, `BG1`, `S1`, `V1`), quotas, or exact file/line targets?
2. **Zero-Fluff (1–10):** Are generic filler, vague adverbs, and banned AI clichés completely eliminated?
3. **Actionability (1–10):** Can an engineer, editor, or automation script execute the next step immediately with zero guesswork?

**Hard Rule:** If **any** dimension scores below `9`, rewrite the weak sections silently in `.polymath_cache/stage_draft.md` and re-score until all three hit `>= 9`. Never display failing draft iterations unless the user requests critique logs.

## 5. Deterministic Validation Gate (Cross-Platform)

Resolve `python3` with automatic fallback to `python`, and run `scripts/verify_gate.py` after the Silent Red-Team Critic Loop passes.

- **POSIX (macOS / Linux / Git Bash):**
  ```sh
  PY_BIN=$(command -v python3 || command -v python)
  "$PY_BIN" "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --mode deep --file .polymath_cache/stage_draft.md --pillars A,B,D --handoff .polymath_cache/HANDOFF.json
  ```
- **Windows PowerShell:**
  ```powershell
  $PyBin = if (Get-Command python3 -ErrorAction SilentlyContinue) { "python3" } else { "python" }
  & $PyBin "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --mode deep --file .polymath_cache/stage_draft.md --pillars A,B,D --handoff .polymath_cache/HANDOFF.json
  ```

For Phase 3, omit `--pillars`, pass `--phase 3`, keep `--handoff .polymath_cache/HANDOFF.json`, and match `--mode` (`deep`, `fast`, or `audit`).

**Hard Rule:** If `verify_gate.py` exits `1`, fix every reported bullet error (including Anti-Fluff clichés, missing headings, placeholder leaks, invalid JSON, or missing `STATE.md` in `--deep` mode) and re-run until exit `0`.

## 6. Three-Phase Execution Workflow

### Phase 1: Triage & Skill-Stack Blueprint

1. Select execution mode (`--deep`, `--fast`, or `--audit`), restate objective, constraints, and definition of done.
2. Select minimal active pillars (`A`, `B`, `C`, `D`) and justify excluded pillars in one sentence each.
3. Map exact cross-pillar handoffs (for example: `A` wedge -> `B` hook & 5s beats -> `C` zero-cost pipeline -> `D` distribution & revenue ladder).
4. Write initial `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json` (`schema_version: "3.0"`).
5. In `--deep` mode, emit `[CHECKPOINT 1]` and stop for `"GO"` / `"NEXT"`. In `--fast` or `--audit`, proceed immediately.

### Phase 2: Sequential Domain Execution

Execute **only** selected pillars one at a time in order (`A` -> `B` -> `C` -> `D`).

1. Read **only** the reference file for the active pillar; never preload unselected files.
2. Draft the pillar deliverable in `.polymath_cache/stage_draft.md` obeying every mandatory heading and calibration rule.
3. Run the **Silent Red-Team Critic Loop** (all scores `>= 9/10`).
4. Update `.polymath_cache/HANDOFF.json` with newly locked IDs, beats, specs, or growth triggers.
5. Run `verify_gate.py --phase 2 --mode <mode> --file .polymath_cache/stage_draft.md --pillars <completed> --handoff .polymath_cache/HANDOFF.json`.
6. Update `.polymath_cache/STATE.md` with locked decisions and gate result.
7. In `--deep` mode, emit `[CHECKPOINT 2]` and wait for `"GO"` / `"NEXT"` before the next pillar or Phase 3.

### Phase 3: Cross-Domain Synthesis & Master Action Pack

1. Reconcile `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json` to ensure zero contradictions across pillars.
2. Assemble the Master Action Pack containing these required headings:
   - `### Immediate Next Actions` — Ordered Day-1 steps with owner, input, and completion check (plus line-by-line fixes in `--audit` mode).
   - `### Guardrails & Failure Modes` — Top billing, creative, retention, and accuracy risks with concrete kill-switches.
   - `### Reusable Assets & Templates` — Copy-ready prompts, lock cards, JSON/YAML snippets, and cross-platform commands.
3. Run the **Silent Red-Team Critic Loop** (all scores `>= 9/10`).
4. Run `verify_gate.py --phase 3 --mode <mode> --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json`.
5. Update `.polymath_cache/STATE.md` to `COMPLETE`, verify `.polymath_cache/HANDOFF.json` reflects the final locked state, emit `[CHECKPOINT 3]`, and deliver the final output.

## 7. Non-Negotiable Quality Rules

- **Zero Placeholders:** No `TODO`, `TBD`, `[insert ...]`, or `[your ...]`.
- **Zero AI Clichés:** Never write `"in today's fast-paced world"`, `"delve into"`, `"game-changer"`, `"unlock the power of"`, or `"tapestry of"`.
- **Dual Persistence Fidelity:** Every locked asset tag (`C1`, `BG1`, `S1`, `V1`), cost ceiling, and growth metric must match across both `STATE.md` and `HANDOFF.json`.
- **Zero Hallucinated Metrics:** Label estimates explicitly with bounded ranges and verification steps.
