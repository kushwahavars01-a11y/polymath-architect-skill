# Polymath Architect Skill (v3.1 — Universal Engine)

A **domain-agnostic Universal Polymath Agent Skill** for **any field**—business strategy, software engineering, studying, fitness, product design, research, content creation, or personal operations. Instead of forcing every user into rigid coding or video templates, it always runs on a universal first-principles backbone (`00-universal-engine.md`) and dynamically assembles a custom 2–3 discipline Skill Stack tailored to your exact goal, loading optional domain plug-ins only when relevant.

## Core Design (v3.1)

- **Universal Backbone (Always Active):** `references/00-universal-engine.md` structures *any* goal into First-Principles Deconstruction, dynamic Cross-Domain Synthesis (Far Transfer), Execution Blueprint & Milestones, and Failure Modes & Guardrails.
- **Dynamic Custom Skill Stack:** In Phase 1, the skill detects your actual domain and picks 2–3 relevant disciplines (for example: *exam prep* -> Cognitive Science + Pareto QA + Athletic Taper; *fitness cut* -> Exercise Physiology + Behavioral Habit Design + Meal-Prep Logistics).
- **Optional Domain Plug-Ins (Never Forced):** Specialized references load *only* when your request directly involves them (`A` Research/Wedges, `B` Story/Visuals, `C` Systems/Automation, `D` Growth/Monetization).
- **3 Execution Modes:**
  - `--deep` *(default)*: Full 3-Phase workflow with hard `[CHECKPOINT 1]` and `[CHECKPOINT 2]` stops.
  - `--fast`: Single-pass compressed blueprint + immediate action steps (skips checkpoints, still runs `verify_gate.py`).
  - `--audit`: Brutal red-team critique of an existing plan, routine, script, or codebase with exact line-by-line fixes.
- **Silent Red-Team Critic Loop:** Scores every Phase 2 and Phase 3 draft out of 10 on **Specificity**, **Zero-Fluff**, and **Actionability**, silently rewriting anything below `9/10`.
- **Dual Persistence in `.polymath_cache/`:** Human-readable `STATE.md` + machine-readable `HANDOFF.json` (`schema_version: "3.1"`).
- **Universal Validation Gate (`verify_gate.py` v3.1):** `--pillars` is completely optional; validates Universal Engine headings by default (or `UNIVERSAL`), verifies optional plug-in headings when passed, blocks banned placeholders and AI clichés, checks balanced code fences, validates `HANDOFF.json`, and enforces `STATE.md` in `--deep` mode.

## Reference Architecture

### Universal Core (Always Loaded in Phase 2)

| File | Purpose |
| :--- | :--- |
| `references/00-universal-engine.md` | Domain-agnostic framework: First-Principles Deconstruction, dynamic 2–3 discipline Far Transfer, Execution Blueprint & Milestones, Failure Modes & Guardrails. |

### Optional Domain Plug-Ins (Loaded ONLY When Relevant)

| Code | Plug-In | Reference File | Loaded When Goal Involves... |
| :--- | :--- | :--- | :--- |
| `A` | Research & Gap Hunter | `references/01-research-and-gap-hunter.md` | Market angles, myth-vs-truth analysis, unfair competitive wedges, feasibility/leverage matrices |
| `B` | Story & Visual Director | `references/02-story-and-visual-director.md` | Scripts, character/background locks (`C1`, `BG1`), 5s beats, image/motion prompts, CTR packaging |
| `C` | System & Automation Architect | `references/03-system-and-automation-arch.md` | Free-tier pipelines, ASCII data flow, modular specs, idempotency, verification/recovery commands |
| `D` | Growth, SEO & Monetization | `references/04-growth-and-monetization.md` | Platform/SEO triggers, posting cadence, retention/conversion fixes, zero-ad revenue ladders |

## Installation

### One-Command Install (`npx skills`)

```bash
npx skills add kushwahavars01-a11y/polymath-architect-skill
```

### Manual Copy Installation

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
- **Windows PowerShell:**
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
│       │   ├── 00-universal-engine.md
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

## Example Trigger Prompts (Across Any Field)

- **Studying & Exam Prep (Universal Only):** *"`--deep` Build an 8-week study system to pass a hard engineering certification while working 45 hours/week with $0 extra course spend."*
- **Fitness & Habit Design (Universal Only):** *"`--fast` Design a 12-week fat-loss and strength maintenance schedule around 4 mornings/week and home dumbbells."*
- **Startup Launch (Universal + Plug-Ins A, D):** *"`--deep` Plan a zero-ad beta launch for a niche B2B scheduling tool—find an unfair positioning wedge and a 45-day monetization ladder."*
- **Coding & Automation Pipeline (Universal + Plug-In C):** *"`--deep` Architect an idempotent, free-tier GitHub Actions pipeline that validates Markdown specs and generates weekly release bundles."*
- **Content Production (Universal + Plug-Ins B, D):** *"`--deep` Build a 60-second explainer script using locked 5-second visual beats plus a high-CTR YouTube packaging and retention plan."*
- **Brutal Critique (Any Domain):** *"`--audit` Red-team this product roadmap / workout split / Python pipeline and give exact line-by-line fixes."*
- **Resume Interrupted Work:** *"Resume from `.polymath_cache/STATE.md` and `.polymath_cache/HANDOFF.json`."*

## Running the Validation Gate Directly

```bash
PY_BIN=$(command -v python3 || command -v python)

# Universal domain-agnostic run (--pillars omitted or set to UNIVERSAL)
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 2 --mode deep --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json

# With optional plug-ins (example: A,C)
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 2 --mode deep --file .polymath_cache/stage_draft.md --pillars A,C --handoff .polymath_cache/HANDOFF.json

# Phase 3 Master Action Pack
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 3 --mode deep --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json
```

`verify_gate.py` uses only the Python 3 standard library (`pathlib`, `argparse`, `re`, `json`, `sys`) and checks:

- Minimum length of 300 characters
- Zero banned placeholders (`TODO`, `TBD`, `[insert ...]`, `[your ...]`)
- Anti-Fluff Detector blocking generic AI clichés (`in today's fast-paced world`, `delve into`, `game-changer`, `unlock the power of`, `tapestry of`)
- Balanced Markdown code fences (even count of triple backticks)
- Universal Phase 2 headings (`First-Principles`, `Execution Blueprint`, `Guardrails`) by default
- Optional plug-in Phase 2 headings (`First-Principles Truth`, `Asset Consistency Lock`, `Architecture & Data Flow`, `Distribution & Platform Mechanics`) only when requested via `--pillars`
- Mandatory Phase 3 synthesis headings (`Immediate Next`, `Guardrails`, `Reusable`)
- Valid top-level JSON object when `--handoff` is provided
- Strict `.polymath_cache/STATE.md` presence in `--mode deep` (warns otherwise)

## License

MIT License — see [LICENSE](LICENSE).
