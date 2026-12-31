# Polymath Architect Skill (v4.1 — Self-Evolving Universal Engine)

A **self-evolving, domain-agnostic Universal Polymath Agent Skill** built for **any field**—business strategy, software engineering, studying, fitness, product design, research, content creation, or personal operations. It opens with a clean, jargon-free creative showcase, keeps all plug-ins strictly silent until genuinely needed, always runs on a universal first-principles backbone (`00-universal-engine.md`), dynamically assembles a custom 2–3 discipline Skill Stack tailored to your exact goal, and safely learns your unique thinking style over time.

## What's New in v4.1

- **Phase 0 Creative Onboarding:** Greeting the skill or asking what it can do never dumps dry file lists or technical menus—it opens with 5 creative, diverse possibilities, a 1-line explanation of how it adapts, self-corrects, and evolves, and an open prompt to tackle your first idea.
- **Silent Opt-In Plug-Ins:** Pre-built plug-ins (`01`–`05`) and saved `references/custom/` skills stay completely invisible by default. Nothing old is ever listed or forced onto you—plug-ins load *only* when explicitly requested or unmistakably required, otherwise every run starts fresh on `00-universal-engine.md`.

## Core Self-Evolving Architecture (v4.0+)

- **Phase 4 Auto-Plug-In Builder (Opt-In):** After finishing a task in a brand-new domain, the skill asks whether to save your tailored framework as a reusable plug-in inside `references/custom/<slug>.md` (following `references/custom/PLUGIN_TEMPLATE.md`).
- **Persistent Learning Log (`.polymath_cache/EVOLUTION_LOG.md`):** Records your approved preferences, constraints, tone, and recurring corrections—quietly checked and applied during future runs.
- **Self-Evolution Safety Lock:** Core files (`SKILL.md`, `00-universal-engine.md`, built-in `01`–`05` plug-ins, `PLUGIN_TEMPLATE.md`, and `verify_gate.py`) can **never** be overwritten by self-evolution.
- **Custom Plug-In Gate (`--validate-plugin`):** `verify_gate.py` validates every auto-generated plug-in for Trigger Keywords, Mandatory Domain Headings, a Good vs. Bad Example, Guardrails, zero placeholders, and zero AI clichés before saving.
- **Full v3.1 Backbone Retained:** Execution modes (`--deep`, `--fast`, `--audit`), Silent Red-Team Critic Loop (`>= 9/10`), dual persistence (`STATE.md` + `HANDOFF.json`), and optional `--pillars` validation.

## Reference Architecture

### Universal Core (Always Loaded in Phase 2)

| File | Purpose |
| :--- | :--- |
| `references/00-universal-engine.md` | First-Principles Deconstruction, dynamic 2–3 discipline Far Transfer synthesis, Execution Blueprint & Milestones, Failure Modes & Guardrails. |

### Built-In Optional Plug-Ins (Loaded ONLY When Relevant)

| Code | Plug-In | Reference File | Loaded When Goal Involves... |
| :--- | :--- | :--- | :--- |
| `A` | Research & Gap Hunter | `references/01-research-and-gap-hunter.md` | Market angles, myth-vs-truth analysis, unfair competitive wedges, feasibility/leverage matrices |
| `B` | Story & Visual Director | `references/02-story-and-visual-director.md` | Scripts, character/background locks (`C1`, `BG1`), 5s beats, image/motion prompts, CTR packaging |
| `C` | System & Automation Architect | `references/03-system-and-automation-arch.md` | Free-tier pipelines, ASCII data flow, modular specs, idempotency, verification/recovery commands |
| `D` | Growth, SEO & Monetization | `references/04-growth-and-monetization.md` | Platform/SEO triggers, posting cadence, retention/conversion fixes, zero-ad revenue ladders |
| `E` | 2027 Earning & Autopilot Engine | `references/05-earning-and-autopilot-2027.md` | 2027 online earning methods, exact global payout math, and build-once Lazy Mode autopilot workflows |

### Custom Self-Evolving Plug-Ins

| Path | Purpose |
| :--- | :--- |
| `references/custom/PLUGIN_TEMPLATE.md` | Strict blueprint required for every auto-generated or community-contributed custom domain plug-in. |
| `references/custom/<slug>.md` | User-saved domain plug-ins auto-discovered via Trigger Keywords in Phase 1. |
| `.polymath_cache/EVOLUTION_LOG.md` | Append-only log of user preferences and corrections applied automatically on future runs. |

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
│       │   ├── 04-growth-and-monetization.md
│       │   ├── 05-earning-and-autopilot-2027.md
│       │   └── custom/
│       │       └── PLUGIN_TEMPLATE.md
│       └── scripts/
│           └── verify_gate.py
├── LICENSE
├── package.json
└── README.md
```

## Example Trigger Prompts

- **Studying & Exam Prep (Universal + Auto-Save Option):** *"`--deep` Build an 8-week study system to pass a hard engineering certification while working 45 hours/week with $0 extra course spend."*
- **Fitness & Habit Design (Universal Only):** *"`--fast` Design a 12-week fat-loss and strength maintenance schedule around 4 mornings/week and home dumbbells."*
- **Startup Launch (Universal + Plug-Ins A, D):** *"`--deep` Plan a zero-ad beta launch for a niche B2B scheduling tool—find an unfair positioning wedge and a 45-day monetization ladder."*
- **Coding & Automation Pipeline (Universal + Plug-In C):** *"`--deep` Architect an idempotent, free-tier GitHub Actions pipeline that validates Markdown specs and generates weekly release bundles."*
- **Content Production (Universal + Plug-Ins B, D):** *"`--deep` Build a 60-second explainer script using locked 5-second visual beats plus a high-CTR YouTube packaging and retention plan."*
- **2027 Online Earning / Lazy Mode (Universal + Plug-In E):** *"`--deep` Find 2027 zero-upfront online earning paths targeting $500/mo net and design a build-once autopilot workflow with global payout math."*
- **Brutal Critique (Any Domain):** *"`--audit` Red-team this product roadmap / workout split / Python pipeline with exact line-by-line fixes."*

## Running the Validation Gate Directly

```bash
PY_BIN=$(command -v python3 || command -v python)

# Universal domain-agnostic Phase 2 run
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 2 --mode deep --file .polymath_cache/stage_draft.md --handoff .polymath_cache/HANDOFF.json

# With optional built-in plug-ins (example: A,C)
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --phase 2 --mode deep --file .polymath_cache/stage_draft.md --pillars A,C --handoff .polymath_cache/HANDOFF.json

# Validate a newly generated or community custom plug-in
"$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --validate-plugin skills/polymath-architect/references/custom/<slug>.md
```

## Contributing New Custom Plug-Ins (Community PRs)

Want to share a reusable domain plug-in (for example: *legal contract review*, *academic literature synthesis*, *marathon tapering*, or *hardware prototyping*)?

1. Copy `skills/polymath-architect/references/custom/PLUGIN_TEMPLATE.md` to `skills/polymath-architect/references/custom/<your-slug>.md` (lowercase kebab-case).
2. Fill every section with concrete trigger keywords, measurable headings, a real Good vs. Bad example, and domain-specific guardrails.
3. Validate locally:
   ```bash
   PY_BIN=$(command -v python3 || command -v python)
   "$PY_BIN" skills/polymath-architect/scripts/verify_gate.py --validate-plugin skills/polymath-architect/references/custom/<your-slug>.md
   ```
4. Open a pull request adding **only** your validated file inside `references/custom/` (do not modify core files).

## License

MIT License — see [LICENSE](LICENSE).
