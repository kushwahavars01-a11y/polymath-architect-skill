---
name: polymath-architect
version: 3.1.0
description: Domain-agnostic Universal Polymath Engine that solves goals in any field (business, coding, studying, fitness, design, content, research, operations) by dynamically assembling a 2-3 discipline Skill Stack over a universal backbone, loading optional domain plug-ins only when relevant, running a silent red-team critic loop, and enforcing dual state persistence and deterministic validation.
---

# Polymath Architect (v3.1 — Universal Engine)

Solve complex goals in **any domain**—business strategy, software engineering, studying/learning, fitness, design, research, content creation, or personal operations—without forcing unrelated templates. Always anchor on the universal backbone (`references/00-universal-engine.md`) and attach optional domain plug-ins **only** when the user's goal directly calls for them.

## 1. Universal Backbone & Optional Domain Plug-Ins

### Mandatory Backbone (Always Loaded in Phase 2)

| File | Role |
| :--- | :--- |
| `references/00-universal-engine.md` | First-Principles Deconstruction, dynamic 2–3 discipline Far Transfer synthesis, Execution Blueprint & Milestones, Failure Modes & Guardrails. |

### Optional Domain Plug-Ins (Load ONLY When Directly Relevant)

Never load or enforce unused plug-ins. Attach zero, one, or multiple plug-ins only if the request genuinely spans that domain:

| Plug-In | Code | Load ONLY When Goal Explicitly Involves... | Reference File |
| :--- | :--- | :--- | :--- |
| Research & Gap Hunter | `A` | Market angles, myth-vs-truth teardown, unfair competitive wedges, feasibility/leverage matrices | `references/01-research-and-gap-hunter.md` |
| Story & Visual Director | `B` | Scripts, character/background locks (`C1`, `BG1`), 5s beats, image/motion prompts, CTR packaging | `references/02-story-and-visual-director.md` |
| System & Automation Architect | `C` | Free-tier pipelines, data flow diagrams, modular specs, idempotency, verification/recovery | `references/03-system-and-automation-arch.md` |
| Growth, SEO & Monetization | `D` | Platform/SEO triggers, posting cadence, retention/conversion audits, zero-ad revenue ladders | `references/04-growth-and-monetization.md` |

## 2. Execution Modes (Select in Phase 1)

Detect explicit mode flags in the user prompt. Default to `--deep` when unspecified.

- **`--deep` (Default):** Full 3-Phase workflow with hard `[CHECKPOINT 1]` and `[CHECKPOINT 2]` stops requiring explicit `"GO"` or `"NEXT"`, dual persistence (`STATE.md` + `HANDOFF.json`), Silent Red-Team Critic Loop, and strict `verify_gate.py --mode deep` validation.
- **`--fast`:** Single-pass compressed blueprint + immediate action steps. Skips interactive checkpoints, runs the Silent Red-Team Critic Loop, writes both `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json`, and validates via `verify_gate.py --phase 3 --mode fast`.
- **`--audit`:** Brutal red-team critique of the user's existing plan, script, routine, workflow, or code. Output exact line/section targets, failure cause, severity (`CRITICAL` / `HIGH` / `MEDIUM`), and drop-in fixes. Validate via `verify_gate.py --phase 3 --mode audit`.

## 3. Dual OS-Agnostic State & Draft Persistence

Never hardcode OS-specific temp paths such as `/tmp/` or `C:\Temp\`. Use relative workspace directory `.polymath_cache/`:

- `.polymath_cache/STATE.md` — Human-readable ledger of goal, dynamic Skill Stack, optional plug-ins, locked decisions, mode/phase, gate history, and `IN_PROGRESS` / `COMPLETE` status.
- `.polymath_cache/HANDOFF.json` — Machine-readable JSON object for downstream tools/agents. Minimum top-level keys: `schema_version` (`"3.1"`), `mode`, `domain`, `skill_stack` (array of 2–3 dynamically chosen disciplines), `active_plugins` (array from `A`–`D`, empty `[]` for pure universal runs), `phase`, `milestones`, and `guardrails` (plus optional plug-in blocks such as `assets`, `beats`, `architecture`, or `growth` only when active).
- `.polymath_cache/stage_draft.md` — Active draft buffer validated by `scripts/verify_gate.py`.

### Session Start / Resume Protocol

1. Check whether `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json` exist.
2. If present (and not overridden by `--fast` or `--audit`), summarize the last locked checkpoint, dynamic Skill Stack, active plug-ins, and open next step, then ask `"GO"` to resume.
3. If absent, start Phase 1 and create `.polymath_cache/` with both files.

## 4. Silent Red-Team Critic Loop

Before running `verify_gate.py` on any Phase 2 or Phase 3 draft, silently score `.polymath_cache/stage_draft.md` from `1` to `10` across three dimensions:

1. **Specificity (1–10):** Are variables, constraints, quantities, time windows, or exact targets concrete instead of vague?
2. **Zero-Fluff (1–10):** Are generic filler, vague adverbs, and banned AI clichés eliminated?
3. **Actionability (1–10):** Can the user execute the immediate next step today with zero guesswork?

**Hard Rule:** If **any** dimension scores below `9`, rewrite weak sections silently in `.polymath_cache/stage_draft.md` and re-score until all three hit `>= 9`. Never display failing draft iterations unless asked.

## 5. Deterministic Validation Gate (Cross-Platform)

Resolve `python3` with automatic fallback to `python`. `--pillars` is **optional**: omit it (or pass `UNIVERSAL`) for pure universal runs; pass plug-in codes (`A`, `B`, `C`, `D`) only when those plug-ins are loaded.

- **POSIX (macOS / Linux / Git Bash) — Universal Run (default):**
  ```sh
  PY_BIN=$(command -v python3 || command -v python)
  "$PY_BIN" "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --mode deep --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json
  ```
- **POSIX — With Optional Plug-Ins (example `A,C`):**
  ```sh
  PY_BIN=$(command -v python3 || command -v python)
  "$PY_BIN" "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --mode deep --file .polymath_cache/stage_draft.md --pillars A,C --handoff .polymath_cache/HANDOFF.json
  ```
- **Windows PowerShell:**
  ```powershell
  $PyBin = if (Get-Command python3 -ErrorAction SilentlyContinue) { "python3" } else { "python" }
  & $PyBin "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --mode deep --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json
  ```

For Phase 3, omit `--pillars`, pass `--phase 3`, keep `--handoff .polymath_cache/HANDOFF.json`, and match `--mode` (`deep`, `fast`, or `audit`).

**Hard Rule:** If `verify_gate.py` exits `1`, fix every reported bullet error (placeholders, Anti-Fluff clichés, unbalanced fences, missing headings, invalid JSON, or missing `STATE.md` in `--deep` mode) and re-run until exit `0`.

## 6. Three-Phase Execution Workflow

### Phase 1: Dynamic Triage & Custom Skill-Stack Blueprint

1. Select execution mode (`--deep`, `--fast`, or `--audit`), restate goal, hard constraints, and objective pass/fail target.
2. Dynamically detect the user's domain(s) and assemble a **custom 2–3 discipline Skill Stack** tailored strictly to their goal (for example: *exam prep* -> Cognitive Science + Pareto QA + Athletic Taper; *fitness cut* -> Exercise Physiology + Behavioral Habit Design + Meal-Prep Logistics; *SaaS launch* -> Unit Economics + Reliability Engineering + Positioning).
3. Decide whether any optional plug-ins (`A`, `B`, `C`, `D`) apply. Leave `active_plugins: []` if none fit—never force irrelevant plug-ins.
4. Write initial `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json` (`schema_version: "3.1"`).
5. In `--deep` mode, emit `[CHECKPOINT 1]` showing the custom Skill Stack and any chosen plug-ins, then wait for `"GO"` / `"NEXT"`. In `--fast` or `--audit`, continue immediately.

### Phase 2: Backbone + Conditional Plug-In Execution

1. **Always** read `references/00-universal-engine.md` first and draft the complete 4-heading Universal Engine deliverable in `.polymath_cache/stage_draft.md`.
2. If optional plug-ins were selected in Phase 1, load **only** those files one at a time in order (`A` -> `B` -> `C` -> `D`) and append their mandatory sections. Never preload unselected plug-ins.
3. Run the **Silent Red-Team Critic Loop** (all scores `>= 9/10`).
4. Update `.polymath_cache/HANDOFF.json` with locked milestones, guardrails, and any active plug-in data.
5. Run `verify_gate.py --phase 2 --mode <mode> --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json` (add `--pillars <codes>` only when plug-ins are active).
6. Update `.polymath_cache/STATE.md` with locked decisions and gate pass.
7. In `--deep` mode, emit `[CHECKPOINT 2]` and stop for `"GO"` / `"NEXT"` before Phase 3.

### Phase 3: Synthesis & Master Action Pack

1. Reconcile `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json` for zero contradictions.
2. Produce the final Master Action Pack containing these required headings:
   - `### Immediate Next Actions` — Ordered Day-1 steps with owner, input, and completion check (plus line-by-line fixes in `--audit` mode).
   - `### Guardrails & Failure Modes` — Top domain-specific risks, warning triggers, and recovery/kill-switch rules.
   - `### Reusable Assets & Templates` — Copy-ready checklists, scripts, schedules, rubrics, prompts, or tracking tables extracted from locked work.
3. Run the **Silent Red-Team Critic Loop** (all scores `>= 9/10`).
4. Run `verify_gate.py --phase 3 --mode <mode> --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json`.
5. Mark `.polymath_cache/STATE.md` as `COMPLETE`, finalize `.polymath_cache/HANDOFF.json`, emit `[CHECKPOINT 3]`, and deliver the final output.

## 7. Non-Negotiable Quality Rules

- **Domain Agnosticism:** Serve the user's real goal. Never inject content-creation or software-engineering jargon into unrelated fields.
- **Zero Placeholders:** No `TODO`, `TBD`, `[insert ...]`, or `[your ...]`.
- **Zero AI Clichés:** Never write `"in today's fast-paced world"`, `"delve into"`, `"game-changer"`, `"unlock the power of"`, or `"tapestry of"`.
- **Dual Persistence Integrity:** Keep `STATE.md` and `HANDOFF.json` synchronized across every locked checkpoint.
