# Polymath Architect Skill

An open-source, cross-platform Agent Skill that orchestrates multi-disciplinary projects across **deep research**, **viral storytelling/visual direction**, and **zero-cost automation architecture** using strict phase checkpoints, persistent state memory, and deterministic validation.

## Why Polymath Architect?

Most multi-domain AI workflows drift in long sessions: research turns into generic filler, image/video prompts lose character continuity across cuts, and architecture specs drift into expensive cloud stacks. `polymath-architect` prevents all three with three structural controls:

1. **Lazy Pillar Routing:** Loads only the reference rules needed for the active domain, one pillar at a time.
2. **OS-Agnostic Checkpoint Memory:** Persists locked decisions in `.polymath_cache/STATE.md` inside the current workspace so interrupted sessions resume cleanly across Windows, macOS, and Linux.
3. **Deterministic Validation Gate:** Validates every Phase 2 and Phase 3 draft written to `.polymath_cache/stage_draft.md` using `scripts/verify_gate.py` (`python3` with automatic fallback to `python`).

## The 3-Pillar Architecture

| Pillar | Name | Reference File | Core Output Contract |
| :--- | :--- | :--- | :--- |
| **A** | **Research & Gap Hunter** | `references/01-research-and-gap-hunter.md` | First-Principles Truth vs. Common Myth, Cross-Domain Unfair Gap, Feasibility & Leverage Matrix (`PRIMARY` verdict) |
| **B** | **Story & Visual Director** | `references/02-story-and-visual-director.md` | Asset Consistency Lock (`C1`, `C2`, `BG1`, `BG2`), 5-Second Audio-First Beat Sheet (`VO`, `S1..`, `V1..`, `SFX`), High-CTR Packaging Suite |
| **C** | **System & Automation Architect** | `references/03-system-and-automation-arch.md` | Free-Tier ASCII Data Flow, Modular Implementation Specs, Cross-Platform Verification & Recovery Commands |

### 3-Phase Execution Loop

- **Phase 1 — Triage & Skill-Stack Blueprint:** Selects the minimal combination of Pillars (`A`, `B`, `C`), maps data handoffs, writes initial `.polymath_cache/STATE.md`, and stops at `[CHECKPOINT 1]`.
- **Phase 2 — Sequential Domain Execution:** Loads only selected reference files one at a time, validates `.polymath_cache/stage_draft.md` via `verify_gate.py --phase 2 --pillars <selected>`, locks approved decisions, and stops at `[CHECKPOINT 2]`.
- **Phase 3 — Cross-Domain Synthesis & Master Action Pack:** Reconciles all locked artifacts into Immediate Next Actions, Guardrails & Failure Modes, and Reusable Assets & Templates, validates with `verify_gate.py --phase 3`, and marks state `COMPLETE`.

Each checkpoint requires explicit approval (`"GO"` or `"NEXT"`) before advancing.

## Installation

### One-Command Install (`npx skills`)

Replace `<GITHUB_USERNAME>` with the GitHub owner hosting your fork or repository:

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
│       │   └── 03-system-and-automation-arch.md
│       └── scripts/
│           └── verify_gate.py
├── LICENSE
└── README.md
```

## Example Trigger Prompts

- *"Plan an end-to-end faceless technical explainer pipeline: find an underserved angle, lock character/background prompts into a 60-second 5-second beat sheet, and design a zero-cost automated rendering workflow."* (Activates Pillars `A`, `B`, `C`)
- *"Use polymath-architect to audit our developer onboarding video series and create a locked visual identity card plus 12 five-second beats."* (Activates Pillar `B`)
- *"Architect a free-tier GitHub Actions pipeline that turns validated Markdown briefs into weekly release assets with idempotency and rollback commands."* (Activates Pillar `C`)
- *"Resume from `.polymath_cache/STATE.md` and run the next checkpoint."* (Resumes an interrupted session)

## Running the Validation Gate Directly

```bash
PY_BIN=$(command -v python3 || command -v python)
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 2 --file .polymath_cache/stage_draft.md --pillars A,B
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 3 --file .polymath_cache/stage_draft.md
```

`verify_gate.py` uses only the Python 3 standard library (`pathlib`, `argparse`, `re`, `sys`) and checks:

- Minimum length of 300 characters
- Zero banned placeholders (`TODO`, `TBD`, `[insert ...]`, `[your ...]`)
- Balanced Markdown code fences (even count of triple backticks)
- Mandatory Pillar heading matches in Phase 2 (`First-Principles Truth`, `Asset Consistency Lock`, `Architecture & Data Flow`)
- Mandatory synthesis sections in Phase 3 (`Immediate Next`, `Guardrails`, `Reusable`)

Exits `0` on pass and `1` with bulleted diagnostics on failure.

## License

MIT License — see [LICENSE](LICENSE).
