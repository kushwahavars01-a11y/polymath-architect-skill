---
name: polymath-architect
description: Orchestrates multi-disciplinary projects across deep research, viral storytelling/visual direction, and zero-cost automation architecture using strict phase checkpoints, persistent state memory, and deterministic validation. Use when the user asks to plan end-to-end systems, connect multiple skill domains, build content pipelines, or architect automated workflows.
---

# Polymath Architect

Coordinate complex, multi-domain initiatives across three specialized pillars without context bloat, hallucinated progress, or skipped verification. Every phase ends at a hard checkpoint and persists locked decisions locally so work survives interruptions across sessions and operating systems.

## 1. Pillar Routing Map

Select only the pillars required by the user's goal. Load reference files strictly inside Phase 2, one at a time.

| Pillar | Code | Load When | Reference File |
| :--- | :--- | :--- | :--- |
| Research & Gap Hunter | `A` | Market angles, first-principles decomposition, feasibility validation, unfair wedges | `references/01-research-and-gap-hunter.md` |
| Story & Visual Director | `B` | Scripts, character/background continuity, 5-second beat sheets, image/motion prompts, CTR packaging | `references/02-story-and-visual-director.md` |
| System & Automation Architect | `C` | Free-tier pipelines, data flow, modular specs, automation scripts, verification/recovery | `references/03-system-and-automation-arch.md` |

## 2. OS-Agnostic State & Draft Storage

Never hardcode OS-specific temp directories such as `/tmp/` or `C:\Temp\`. Use a relative workspace directory `.polymath_cache/` for all session persistence and validation drafts:

- `.polymath_cache/STATE.md` — Persistent locked-decision ledger for session resume.
- `.polymath_cache/stage_draft.md` — Active draft buffer validated by `scripts/verify_gate.py`.

### Session Start / Resume Protocol

1. Check whether `.polymath_cache/STATE.md` exists in the current workspace.
2. If present, read it first and summarize the last locked checkpoint, active pillars, and open next step. Ask the user to confirm `"GO"` to resume or name the checkpoint to revise.
3. If absent, start at Phase 1 and create `.polymath_cache/` when writing the initial state file.

### Required `.polymath_cache/STATE.md` Format

Update `.polymath_cache/STATE.md` after every approved checkpoint with these sections:

- `## Project Objective` — One-paragraph scope statement and target outcome.
- `## Active Pillars` — Comma-separated codes (`A`, `B`, `C`) and brief rationale for inclusions and exclusions.
- `## Current Phase & Status` — Exact phase (`Phase 1`, `Phase 2`, `Phase 3`), last passed gate, and `IN_PROGRESS` or `COMPLETE`.
- `## Locked Decisions` — Bulleted facts, constraints, asset IDs (`C1`, `BG1`), stack limits, and approved assumptions.
- `## Gate History` — Date, phase, pillar flags, and pass/fail result from `verify_gate.py`.

## 3. Deterministic Validation Gate (Cross-Platform)

Before presenting any Phase 2 or Phase 3 deliverable, write the complete draft to `.polymath_cache/stage_draft.md` and run `scripts/verify_gate.py` relative to this skill's folder using `python3` with automatic fallback to `python`.

- **POSIX (macOS / Linux / Git Bash):**
  ```sh
  PY_BIN=$(command -v python3 || command -v python)
  "$PY_BIN" "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --file .polymath_cache/stage_draft.md --pillars A,B
  ```
- **Windows PowerShell:**
  ```powershell
  $PyBin = if (Get-Command python3 -ErrorAction SilentlyContinue) { "python3" } else { "python" }
  & $PyBin "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --file .polymath_cache/stage_draft.md --pillars A,B
  ```

For Phase 3, omit `--pillars` and pass `--phase 3`.

**Hard Rule:** If `verify_gate.py` exits with code `1`, read every bullet error, revise `.polymath_cache/stage_draft.md`, and re-run the validator until it exits with code `0`. Never bypass the gate or present a failing draft.

## 4. Three-Phase Execution Workflow

Do not merge phases in a single response. Stop completely at every `[CHECKPOINT]` marker and wait for explicit user approval (`"GO"` or `"NEXT"`) before moving forward.

### Phase 1: Triage & Skill-Stack Blueprint

1. Restate the core objective, hard constraints (budget, timeline, tooling, audience), and definition of done.
2. Select the minimal pillar stack (`A`, `B`, `C`, or any combination). Explain in one sentence why each unselected pillar is excluded.
3. Map exact inputs passed between selected pillars (for example: `A` angle -> `B` hook & beat sheet -> `C` automated render/publish pipeline).
4. Write the initial `.polymath_cache/STATE.md` recording objective, active pillars, assumptions, and `Phase 1 — AWAITING APPROVAL`.
5. Emit `[CHECKPOINT 1]` and list what Phase 2 will execute first. Wait for `"GO"` or `"NEXT"`.

### Phase 2: Sequential Domain Execution

Execute **only** the selected pillars, one at a time, in canonical order (`A` -> `B` -> `C`).

1. Read **only** the reference file for the current active pillar. Do not preload unselected reference files.
2. Produce the full pillar deliverable following every mandatory heading, calibration rule, and anti-fluff constraint in that reference file.
3. Write the combined Phase 2 draft covering all completed selected pillars so far (or the complete multi-pillar Phase 2 draft before the final Phase 2 gate) to `.polymath_cache/stage_draft.md`.
4. Run `verify_gate.py` with `--phase 2 --file .polymath_cache/stage_draft.md --pillars <selected>` where `<selected>` matches the completed pillars (for example, `A` after Pillar A, `A,B` after Pillar B, or `A,B,C` when all three are done).
5. Resolve every validation failure until exit code `0`.
6. Update `.polymath_cache/STATE.md` with locked domain decisions, key identifiers, and gate result.
7. Emit `[CHECKPOINT 2]` with the validated output and pause for `"GO"` or `"NEXT"` before moving to the next pillar or Phase 3.

### Phase 3: Cross-Domain Synthesis & Master Action Pack

1. Read `.polymath_cache/STATE.md` and reconcile all locked Phase 2 artifacts to verify zero contradictions (for example: claims in `A` match hooks in `B`; runtime assets in `B` fit free-tier limits in `C`).
2. Assemble the Master Action Pack containing at least these three required sections:
   - `### Immediate Next Actions` — Ordered Day-1 execution steps with clear owners, inputs, and completion checks.
   - `### Guardrails & Failure Modes` — Top operational, creative, billing, and accuracy risks paired with concrete mitigations and kill-switches.
   - `### Reusable Assets & Templates` — Copy-ready prompts, character/background lock cards, JSON/YAML contracts, and script commands extracted from locked work.
3. Write the complete Phase 3 draft to `.polymath_cache/stage_draft.md`.
4. Run `verify_gate.py --phase 3 --file .polymath_cache/stage_draft.md`.
5. Resolve every validation failure until exit code `0`.
6. Update `.polymath_cache/STATE.md` status to `COMPLETE` and log the final gate pass.
7. Emit `[CHECKPOINT 3]` and deliver the finalized Master Action Pack.

## 5. Non-Negotiable Quality Rules

- **Zero Placeholders:** Never emit `TODO`, `TBD`, `[insert ...]`, `[your ...]`, or truncated ellipses representing omitted work.
- **Zero Hallucinated Metrics:** Separate verified facts from bounded estimates and state how to verify every estimate.
- **Zero Context Drift:** Every claim, asset tag (`C1`, `C2`, `BG1`, `BG2`), and architecture limit must match `.polymath_cache/STATE.md`.
- **Single-Step Respect:** Never advance past `[CHECKPOINT 1]` or `[CHECKPOINT 2]` without explicit `"GO"` or `"NEXT"` from the user. If the user requests edits, apply them, re-run `verify_gate.py`, update `STATE.md`, and re-present the checkpoint.
