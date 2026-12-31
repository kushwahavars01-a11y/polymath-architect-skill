---
name: polymath-architect
version: 4.0.0
description: Self-evolving, domain-agnostic Universal Polymath Engine for any field (business, coding, studying, fitness, design, content, research, operations). Dynamically assembles a 2-3 discipline Skill Stack over a universal backbone, auto-loads optional and custom plug-ins, runs a silent red-team critic loop, validates outputs deterministically, and safely grows via user-approved custom plug-ins and an evolution log.
---

# Polymath Architect (v4.0 — Self-Evolving Universal Engine)

Solve complex goals in **any field** without forcing rigid templates—and grow smarter across sessions by saving user-approved custom domain plug-ins and preferences without ever risking core files.

## 1. Reference Architecture & Plug-In Routing

### Mandatory Backbone (Always Loaded in Phase 2)

| File | Role |
| :--- | :--- |
| `references/00-universal-engine.md` | First-Principles Deconstruction, dynamic 2–3 discipline Far Transfer synthesis, Execution Blueprint & Milestones, Failure Modes & Guardrails. |

### Built-In Optional Plug-Ins (Load ONLY When Directly Relevant)

| Plug-In | Code | Load ONLY When Goal Explicitly Involves... | Reference File |
| :--- | :--- | :--- | :--- |
| Research & Gap Hunter | `A` | Market angles, myth-vs-truth teardown, unfair competitive wedges, feasibility/leverage matrices | `references/01-research-and-gap-hunter.md` |
| Story & Visual Director | `B` | Scripts, character/background locks (`C1`, `BG1`), 5s beats, image/motion prompts, CTR packaging | `references/02-story-and-visual-director.md` |
| System & Automation Architect | `C` | Free-tier pipelines, data flow diagrams, modular specs, idempotency, verification/recovery | `references/03-system-and-automation-arch.md` |
| Growth, SEO & Monetization | `D` | Platform/SEO triggers, posting cadence, retention/conversion audits, zero-ad revenue ladders | `references/04-growth-and-monetization.md` |

### Self-Evolving Custom Plug-Ins (Auto-Checked in Phase 1)

- `references/custom/<slug>.md` — Reusable user-approved domain plug-ins generated strictly from `references/custom/PLUGIN_TEMPLATE.md`.
- `.polymath_cache/EVOLUTION_LOG.md` — Append-only log of learned user preferences, formatting standards, recurring corrections, and domain defaults.

## 2. Execution Modes (Select in Phase 1)

Default to `--deep` when unspecified:

- **`--deep` (Default):** Full workflow with hard `[CHECKPOINT 1]` and `[CHECKPOINT 2]` stops requiring `"GO"` or `"NEXT"`, dual persistence (`STATE.md` + `HANDOFF.json`), Silent Red-Team Critic Loop, strict `verify_gate.py --mode deep` validation, and optional Phase 4 evolution offer.
- **`--fast`:** Single-pass compressed blueprint + immediate action steps. Skips interactive checkpoints, runs Silent Red-Team Critic Loop, persists `STATE.md` + `HANDOFF.json`, and validates via `verify_gate.py --phase 3 --mode fast`.
- **`--audit`:** Brutal red-team critique of the user's existing plan, script, routine, workflow, or code with exact line/section targets, severity (`CRITICAL` / `HIGH` / `MEDIUM`), and drop-in fixes. Validates via `verify_gate.py --phase 3 --mode audit`.

## 3. Dual OS-Agnostic State & Evolution Storage

Never hardcode OS-specific temp paths (`/tmp/`, `C:\Temp\`). Keep all workspace state inside `.polymath_cache/`:

- `.polymath_cache/STATE.md` — Human-readable ledger of goal, dynamic Skill Stack, active built-in/custom plug-ins, locked decisions, mode/phase, and `IN_PROGRESS` / `COMPLETE` status.
- `.polymath_cache/HANDOFF.json` — Machine-readable JSON object (`schema_version: "4.0"`, `mode`, `domain`, `skill_stack`, `active_plugins`, `custom_plugins`, `phase`, `milestones`, `guardrails`, plus optional plug-in blocks).
- `.polymath_cache/stage_draft.md` — Active draft buffer validated by `scripts/verify_gate.py`.
- `.polymath_cache/EVOLUTION_LOG.md` — Persistent log of user style preferences, corrections, and saved custom plug-ins.

### Self-Evolution Safety Lock (CRITICAL)

**NEVER** edit, overwrite, rename, or delete:
- `SKILL.md`
- `references/00-universal-engine.md`
- `references/01-*.md` through `04-*.md`
- `references/custom/PLUGIN_TEMPLATE.md`
- `scripts/verify_gate.py`

Self-evolution may **only** create or update `references/custom/<slug>.md` (validated by `--validate-plugin`) and append entries to `.polymath_cache/EVOLUTION_LOG.md`.

## 4. Silent Red-Team Critic Loop

Before running `verify_gate.py` on any Phase 2 or Phase 3 draft, silently score `.polymath_cache/stage_draft.md` from `1` to `10` on:

1. **Specificity (1–10):** Exact variables, quantities, time windows, or concrete targets.
2. **Zero-Fluff (1–10):** Zero filler, vague adverbs, or banned AI clichés.
3. **Actionability (1–10):** User can execute Step 1 today without guesswork.

**Hard Rule:** If any score is `< 9`, rewrite weak sections silently in `.polymath_cache/stage_draft.md` and re-score until all three hit `>= 9`.

## 5. Deterministic Validation Gate (Cross-Platform)

Resolve `python3` with automatic fallback to `python`. `--pillars` is optional (omit or pass `UNIVERSAL` for universal runs; pass `A`–`D` only when loaded).

- **POSIX (macOS / Linux / Git Bash):**
  ```sh
  PY_BIN=$(command -v python3 || command -v python)
  "$PY_BIN" "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --mode deep --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json
  "$PY_BIN" "<SKILL_DIR>/scripts/verify_gate.py" --validate-plugin "<SKILL_DIR>/references/custom/<slug>.md"
  ```
- **Windows PowerShell:**
  ```powershell
  $PyBin = if (Get-Command python3 -ErrorAction SilentlyContinue) { "python3" } else { "python" }
  & $PyBin "<SKILL_DIR>/scripts/verify_gate.py" --phase 2 --mode deep --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json
  & $PyBin "<SKILL_DIR>/scripts/verify_gate.py" --validate-plugin "<SKILL_DIR>/references/custom/<slug>.md"
  ```

For Phase 3, omit `--pillars`, pass `--phase 3`, keep `--handoff .polymath_cache/HANDOFF.json`, and match `--mode`. Never emit a draft or save a custom plug-in that exits `1`.

## 6. Four-Phase Execution Workflow

### Phase 1: Dynamic Triage, Custom Memory Scan & Skill-Stack Blueprint

1. Scan `.polymath_cache/STATE.md` and `HANDOFF.json` for interrupted work; if present (and not overridden by `--fast` / `--audit`), summarize and ask `"GO"` to resume.
2. **Always** check `references/custom/` (scan trigger keywords in every `*.md` except `PLUGIN_TEMPLATE.md`) and `.polymath_cache/EVOLUTION_LOG.md` (if present). Auto-load matching custom plug-ins and apply recorded user preferences automatically.
3. Select mode (`--deep`, `--fast`, `--audit`), restate goal, constraints, and pass/fail target.
4. Assemble a custom **2–3 discipline Skill Stack** tailored strictly to the user's goal. Select built-in plug-ins (`A`–`D`) only when directly needed; leave empty `[]` otherwise.
5. Write initial `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json` (`schema_version: "4.0"`).
6. In `--deep` mode, emit `[CHECKPOINT 1]` and wait for `"GO"` / `"NEXT"`.

### Phase 2: Backbone + Conditional Plug-In Execution

1. **Always** read `references/00-universal-engine.md` and draft its 4 mandatory universal headings into `.polymath_cache/stage_draft.md`.
2. Load active built-in plug-ins (`A`–`D`) and any matched `references/custom/<slug>.md` files one at a time, appending their required headings. Never preload unselected files.
3. Run the **Silent Red-Team Critic Loop** (all scores `>= 9/10`).
4. Update `.polymath_cache/HANDOFF.json`, run `verify_gate.py --phase 2 --mode <mode> --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json` (add `--pillars <codes>` only for active `A`–`D` plug-ins), and update `.polymath_cache/STATE.md`.
5. In `--deep` mode, emit `[CHECKPOINT 2]` and wait for `"GO"` / `"NEXT"`.

### Phase 3: Synthesis & Master Action Pack

1. Reconcile `.polymath_cache/STATE.md` and `HANDOFF.json` for zero contradictions.
2. Deliver the Master Action Pack containing: `### Immediate Next Actions`, `### Guardrails & Failure Modes`, and `### Reusable Assets & Templates` (plus line-by-line fixes in `--audit` mode).
3. Run the **Silent Red-Team Critic Loop** (`>= 9/10`), validate with `verify_gate.py --phase 3 --mode <mode> --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json`, mark `STATE.md` as `COMPLETE`, emit `[CHECKPOINT 3]`, and present the final output.

### Phase 4: Self-Evolution & Auto-Plug-In Builder (Optional Post-Task Loop)

Run immediately after delivering Phase 3 when the task spanned a **new domain** not already covered by `references/` or `references/custom/`, or when the user gave reusable style/workflow corrections:

1. Ask verbatim: *"Would you like me to save this tailored framework as a reusable plug-in in `references/custom/<slug>.md` and log your preferences so I get smarter next time?"*
2. If the user declines, stop cleanly without modifying `references/custom/` or `EVOLUTION_LOG.md`.
3. If the user agrees:
   - Draft `references/custom/<slug>.md` strictly following `references/custom/PLUGIN_TEMPLATE.md` (lowercase kebab-case `<slug>`).
   - Run `verify_gate.py --validate-plugin references/custom/<slug>.md`; fix any bullet errors before keeping the file.
   - Append a dated bullet entry to `.polymath_cache/EVOLUTION_LOG.md` recording the domain, trigger keywords, user preferences, corrections learned, and saved plug-in path.
   - Respect the **Self-Evolution Safety Lock**—never touch core skill files.

## 7. Non-Negotiable Quality Rules

- **Domain Agnosticism:** Never inject unrelated coding or content templates.
- **Zero Placeholders & Zero AI Clichés:** No `TODO`, `TBD`, `[insert ...]`, `[your ...]`, `"in today's fast-paced world"`, `"delve into"`, `"game-changer"`, `"unlock the power of"`, or `"tapestry of"`.
- **Safe Self-Evolution Only:** Only `references/custom/<slug>.md` and `.polymath_cache/EVOLUTION_LOG.md` may be written by Phase 4.
