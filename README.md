# Polymath Architect Skill (v3.0)

An open-source, cross-platform Agent Skill that orchestrates multi-disciplinary projects across **deep research**, **viral storytelling/visual direction**, **zero-cost automation architecture**, and **growth/monetization** using selectable execution modes, silent red-team critique, dual state persistence, and deterministic validation.

## What's New in v3.0

- **3 Execution Modes:**
  - `--deep` *(default)*: Full 3-Phase workflow with hard `[CHECKPOINT 1]` and `[CHECKPOINT 2]` stops.
  - `--fast`: Single-pass compressed blueprint + immediate action steps (skips interactive checkpoints while still running `verify_gate.py`).
  - `--audit`: Brutal red-team critique of an existing script, workflow, or code with exact line-by-line fixes.
- **Pillar D — Growth, SEO & Monetization:** Adds `references/04-growth-and-monetization.md` covering platform/SEO triggers, top 3 retention & conversion killers, and a zero-ad-spend monetization ladder.
- **Silent Red-Team Critic Loop:** Scores every Phase 2 and Phase 3 draft out of 10 on **Specificity**, **Zero-Fluff**, and **Actionability**, silently rewriting anything scoring below `9` before validation.
- **Dual Persistence in `.polymath_cache/`:**
  - `STATE.md` — Human-readable ledger of locked decisions and resume point.
  - `HANDOFF.json` — Machine-readable JSON storing locked character/background IDs, timed beats, architecture specs, and growth triggers for downstream tools.
- **Anti-Fluff & State Gate (`verify_gate.py` v3.0):** Rejects banned AI clichés, validates `HANDOFF.json` via `--handoff`, checks Pillar D's mandatory heading, and strictly enforces `STATE.md` in `--deep` mode.

## The 4-Pillar Architecture

| Pillar | Name | Reference File | Core Output Contract |
| :--- | :--- | :--- | :--- |
| **A** | **Research & Gap Hunter** | `references/01-research-and-gap-hunter.md` | First-Principles Truth vs. Common Myth, Cross-Domain Unfair Gap, Feasibility & Leverage Matrix (`PRIMARY` verdict) |
| **B** | **Story & Visual Director** | `references/02-story-and-visual-director.md` | Asset Consistency Lock (`C1`, `C2`, `BG1`, `BG2`), 5-Second Audio-First Beat Sheet (`VO`, `S1..`, `V1..`, `SFX`), High-CTR Packaging Suite |
| **C** | **System & Automation Architect** | `references/03-system-and-automation-arch.md` | Free-Tier ASCII Data Flow, Modular Implementation Specs, Cross-Platform Verification & Recovery Commands |
| **D** | **Growth, SEO & Monetization** | `references/04-growth-and-monetization.md` | Distribution & Platform Mechanics, Retention & Conversion Killers, Zero-Budget Monetization & Leverage Ladder |

### 3-Phase Execution Loop

- **Phase 1 — Triage & Skill-Stack Blueprint:** Picks mode (`--deep`, `--fast`, `--audit`), selects minimal Pillars (`A`–`D`), maps handoffs, initializes `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json`, and stops at `[CHECKPOINT 1]` in `--deep` mode.
- **Phase 2 — Sequential Domain Execution:** Loads only active reference files one at a time, runs the Silent Red-Team Critic Loop, updates `HANDOFF.json`, validates via `verify_gate.py --phase 2 --mode <mode> --pillars <selected> --handoff .polymath_cache/HANDOFF.json`, updates `STATE.md`, and stops at `[CHECKPOINT 2]` in `--deep` mode.
- **Phase 3 — Cross-Domain Synthesis & Master Action Pack:** Reconciles `STATE.md` and `HANDOFF.json` into Immediate Next Actions, Guardrails & Failure Modes, and Reusable Assets & Templates, validates with `verify_gate.py --phase 3 --mode <mode> --handoff .polymath_cache/HANDOFF.json`, and marks state `COMPLETE`.

## Installation

### One-Command Install (`npx skills`)

Install directly via `npx skills`:

```bash
npx skills add kushwahavars01-a11y/polymath-architect-skill
```

### Manual Copy Installation

Copy the `skills/polymath-architect/` folder into your agent's skills directory:

- **Google Antigravity (workspace-level):**
  ```bash
  mkdir -p .agents/skills
  cp -r skills/polymath-architect .agents/skills/polymath-architect
  ```
- **Claude Code (workspace-level):**
  ```bash
  mkdir -p .claude/skills
  cp -r skills/polymath-architect .claude/skills/polymath-architect
  ```
- **Windows PowerShell (Google Antigravity / Claude Code):**
  ```powershell
  New-Item -ItemType Directory -Force -Path ".agents/skills" | Out-Null
  Copy-Item -Recurse -Force "skills/polymath-architect" ".agents/skills/polymath-architect"
  ```

## Repository Structure

```text
.
├── .github/
│   └── workflows/
│       └── validate-skill.yml
├── skills/
│   └── polymath-architect/
│       ├── SKILL.md
│       ├── references/
│       │   ├── 01-research-and-gap-hunter.md
│       │   ├── 02-story-and-visual-director.md
│       │   ├── 03-system-and-automation-arch.md
│       │   └── 04-growth-and-monetization.md
│       └── scripts/
│           └── verify_gate.py
├── LICENSE
├── package.json
└── README.md
```

## Example Trigger Prompts

- *"`--deep` Plan a faceless technical explainer pipeline: isolate an unfair research angle, lock character/background prompts into 12 five-second beats, architect a $0 rendering pipeline, and map SEO plus a zero-ad monetization ladder."* (Pillars `A`, `B`, `C`, `D`)
- *"`--fast` Build a compressed launch blueprint for a CLI developer tool using Pillars A, C, and D."* (Skips checkpoints, runs Silent Critic + `verify_gate.py`)
- *"`--audit` Red-team this 60-second video script and GitHub Actions workflow with exact line-by-line fixes."*
- *"Resume from `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json`."*

## Running the Validation Gate Directly

```bash
PY_BIN=$(command -v python3 || command -v python)
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 2 --mode deep --file .polymath_cache/stage_draft.md --pillars A,B,C,D --handoff .polymath_cache/HANDOFF.json
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 3 --mode deep --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json
```

`verify_gate.py` uses only the Python 3 standard library (`pathlib`, `argparse`, `re`, `json`, `sys`) and checks:

- Minimum length of 300 characters
- Zero banned placeholders (`TODO`, `TBD`, `[insert ...]`, `[your ...]`)
- Anti-Fluff Detector blocking generic AI clichés (`in today's fast-paced world`, `delve into`, `game-changer`, `unlock the power of`, `tapestry of`)
- Balanced Markdown code fences (even count of triple backticks)
- Mandatory Pillar headings in Phase 2 (`First-Principles Truth`, `Asset Consistency Lock`, `Architecture & Data Flow`, `Distribution & Platform Mechanics`)
- Mandatory synthesis sections in Phase 3 (`Immediate Next`, `Guardrails`, `Reusable`)
- Valid top-level JSON object when `--handoff` is passed
- Strict `.polymath_cache/STATE.md` presence in `--mode deep` (warns otherwise)

Exits `0` on pass and `1` with bulleted diagnostics on failure.

## License

MIT License — see [LICENSE](LICENSE).
