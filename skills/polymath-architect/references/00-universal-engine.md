# Universal Polymath Engine (Core Backbone)

Always load this reference during Phase 2 regardless of the user's field—business, engineering, studying, fitness, product design, writing, personal operations, or scientific research. It converts vague goals into rigorously deconstructed, cross-disciplinary, execution-ready plans without forcing unrelated content or software templates.

## Mandatory Universal Headings

Your Phase 2 deliverable MUST contain these exact Markdown headings in order:

```markdown
### 1. First-Principles Deconstruction
### 2. Cross-Domain Synthesis (Far Transfer)
### 3. Execution Blueprint & Milestones
### 4. Failure Modes & Guardrails
```

Do not rename, abbreviate, or drop any of these headings. `scripts/verify_gate.py` validates them by default on every Phase 2 run.

## Section Requirements

### 1. First-Principles Deconstruction

Strip away industry habits and expose the governing physics of the goal:

- **Core Variables (3–5 Measurable Levers):** Define the exact inputs that control the outcome (for example: time budget/week, baseline skill or metric, resource/cash ceiling, feedback latency, recovery window). Never list unmeasurable nouns like "mindset" or "quality" without a proxy metric.
- **Verified Facts vs. Common Traps:** Contrast **at least 3 Common Traps** people default to in this field against **First-Principles Reality** grounded in observable constraints (biology, unit economics, cognitive load, probability, or queuing theory).
- **Primary Binding Constraint:** Isolate the *single* bottleneck limiting progress right now. Solving non-binding constraints wastes effort.
- **Definition of Success (Pass/Fail):** One objective outcome tied to a numeric target and deadline.

### 2. Cross-Domain Synthesis (Far Transfer)

Borrow proven mechanisms from **2–3 dynamically chosen disciplines** tailored directly to the user's exact goal—never reuse the same canned trio across unrelated requests.

For each chosen discipline, state:
1. **Discipline Name & Source Principle:** The concrete mechanism (for example: *aviation pre-flight checklists*, *strength-training progressive overload*, *Toyota kanban WIP limits*, *spaced repetition retrieval*, *double-entry bookkeeping*).
2. **Exact Translation:** How that mechanism solves the user's **Primary Binding Constraint** in concrete operational terms.
3. **Why Naive Single-Domain Advice Fails:** What the standard playbook misses that this cross-domain transfer fixes.

Conclude with a **One-Sentence Thesis** binding the 2–3 transfers into a single coherent strategy.

### 3. Execution Blueprint & Milestones

Translate the synthesis into a concrete, sequenced plan usable on Day 1:

- **Immediate Baseline / Setup (First 24–48 Hours):** Exact prerequisite action, baseline measurement, and workspace/environment preparation.
- **Ordered Milestone Table:** Break execution into 3–5 concrete checkpoints using these columns:

| Milestone | Target Window | Concrete Action Steps | Deliverable / Output | Pass Criterion (Measurable) |
| :--- | :--- | :--- | :--- | :--- |

- **Resource & Cost Budget:** Exact weekly time allocation, tools/materials required, and cash ceiling (default to lowest-friction / `$0` option where viable).
- **Feedback Cadence:** When and how to inspect real progress (for example: weekly 15-minute review against 2 leading indicators + 1 lagging metric).

### 4. Failure Modes & Guardrails

Prevent predictable collapse before execution begins:

- **Top 3 Failure Modes:** Diagnose the most realistic ways this specific plan breaks in real life (behavioral fatigue, edge-case variance, hidden dependency, over-scoping).
- **Early Warning Signal:** Observable trigger detected *before* total failure (for example: two skipped sessions inside 7 days, error rate `> 5%`, budget utilization `> 80%`).
- **Recovery Protocol / Kill-Switch:** Exact fallback move to restore momentum within 24 hours without restarting from zero.
- **Scope Guardrail ("Explicitly Not Doing"):** List 2–3 tempting distractions deliberately excluded so effort stays locked on the binding constraint.

## Strict Anti-Fluff Rules

1. **Zero Domain-Locking:** Never insert video prompts, SEO keywords, or software pipelines unless the user's goal actually calls for them (and the corresponding optional plug-in is loaded).
2. **Quantify Every Target:** Use units (`hours/week`, `reps`, `pages`, `%`, `$`, `days`), never vague words like "consistent," "regularly," "optimize," or "balance."
3. **Banned AI Clichés:** Never write `"in today's fast-paced world"`, `"delve into"`, `"game-changer"`, `"unlock the power of"`, or `"tapestry of"`.
4. **Immediate Actionability:** Every milestone must specify what a reader does first, what artifact proves completion, and how they know it worked.

## Calibration Example: Good Output vs. Bad Generic Output

*Example Goal:* Pass a difficult professional certification exam in 8 weeks while working 45 hours/week with `$0` extra course spend.

### Bad Generic Output (REJECT)

> ### 1. First-Principles Deconstruction
> In today's fast-paced world, passing an exam requires dedication and good time management. Avoid cramming and study regularly every day.
>
> ### 2. Cross-Domain Synthesis (Far Transfer)
> Combine productivity techniques with healthy habits to unlock the power of focused learning. This balanced approach will be a game-changer for your preparation.
>
> ### 3. Execution Blueprint & Milestones
> Week 1–4: Read the syllabus and take notes. Week 5–7: Practice questions. Week 8: Review weak areas and rest before the exam.
>
> ### 4. Failure Modes & Guardrails
> Don't procrastinate or burn out. Stay motivated and adjust your schedule if you fall behind.

**Why it fails:** Generic platitudes, banned clichés, zero binding constraint, zero cross-domain mechanisms, no numeric targets or pass criteria, and vague advice ("adjust your schedule") with zero recovery protocol.

### Good Output (ACCEPT)

> ### 1. First-Principles Deconstruction
> - **Core Variables:** Available study budget (`7.5 hrs/week` = 60 total hours), exam domain weights (Domain A `35%`, B `30%`, C `20%`, D `15%`), current baseline score (`48%` diagnostic), pass threshold (`75%`), testing window (`56 days`).
> - **Verified Reality vs. Common Traps:**
>   - *Trap:* Re-reading textbook chapters linearly until feeling familiar. *Reality:* Recognition memory creates false confidence; exam pass rate tracks active recall accuracy under timed conditions (`p < 0.05` correlation advantage over passive rereading).
>   - *Trap:* Allocating equal time to all exam domains. *Reality:* Improving a `35%`-weight domain from `45%` to `80%` yields `+12.25` exam points; the same gain on a `15%` domain yields `+5.25` points.
>   - *Trap:* Weekend 6-hour cram blocks. *Reality:* Working-memory saturation degrades retention sharply past 90 minutes without sleep consolidation.
> - **Primary Binding Constraint:** Retrieval accuracy under timed pressure on Domains A and B (`65%` of total exam weight) inside a hard `7.5 hr/week` cap.
> - **Pass/Fail Target:** Score `>= 82%` on two consecutive full-length timed mock exams (`>= 7-point` safety margin) by Day 52.
>
> ### 2. Cross-Domain Synthesis (Far Transfer)
> 1. **Cognitive Science (Spaced Retrieval Practice):** Replace passive notes with an error-log flashcard deck scheduling missed concepts at 1-day, 3-day, 7-day, and 14-day intervals. *Fixes:* Forgetting curve decay before Week 8.
> 2. **Manufacturing QA (Pareto Defect Triage):** Tag every missed practice question by root cause (`Knowledge Gap`, `Misread Constraint`, `Time Panic`) and fix only the top 2 recurring categories each Sunday. *Fixes:* Wasting hours polishing low-weight topics.
> 3. **Strength Training (Deload & Peak Week):** Hold study intensity steady Weeks 1–6, peak with full timed simulations Week 7, and drop volume by `50%` Days 53–55 so sleep-consolidated recall stays sharp. *Fixes:* Exam-day mental fatigue.
> - **Thesis:** Treating exam prep like Pareto-triaged active recall with an athletic taper converts 60 constrained hours into `>= 82%` mock reliability at `$0` extra cost.
>
> ### 3. Execution Blueprint & Milestones
> - **First 24 Hours:** Take one 60-minute untimed diagnostic using official free sample questions; log baseline percentage per domain inside `.polymath_cache/STATE.md`.
>
> | Milestone | Target Window | Concrete Action Steps | Deliverable / Output | Pass Criterion |
> | :--- | :--- | :--- | :--- | :--- |
> | M1: Baseline & Error Deck | Days 1–7 | Run diagnostic; build free Anki/Markdown deck for missed items in Domains A & B | Baseline table + 40 retrieval cards | `100%` of Domain A/B weak topics logged |
> | M2: Core Retrieval Build | Days 8–28 | Five 60-min weekday retrieval blocks + one 150-min Saturday section drill | 4 Sunday Pareto error reviews | Domain A & B section scores `>= 72%` |
> | M3: Timed Full Simulations | Days 29–49 | Run 1 full timed mock/week under strict exam rules; patch top 2 defect codes | 3 scored mock logs + refined deck | Latest 2 mocks `>= 80%` with `>= 10 min` spare |
> | M4: Peak & Taper | Days 50–56 | Final full mock Day 50; 30-min/day high-error cards Days 51–55; stop studying 18:00 prior | Exam readiness checklist | 2 consecutive mocks `>= 82%`; `>= 7.5h` sleep |
>
> ### 4. Failure Modes & Guardrails
> - **Weekday Energy Crash:** *Signal:* Missing 2 weekday sessions in one rolling week. *Recovery:* Drop to a 20-minute "minimum viable deck review" (15 flashcards) immediately after morning coffee—never stack missed sessions onto Sunday.
> - **False-Positive Mock Scores:** *Signal:* Repeating identical mock banks and memorizing answer wording. *Recovery:* Rotate to unseen official documentation scenarios or write 5 "teach-back" explanations from scratch before accepting a `>= 82%` score.
> - **Explicitly Not Doing:** Buying paid video bootcamps, re-reading already mastered `>= 85%` domains, or highlighting textbook PDFs.

## Handoff Checklist (Before Finishing Phase 2)

- [ ] All four exact universal headings are present.
- [ ] Core variables, binding constraint, and numeric pass criterion are explicit.
- [ ] Cross-domain synthesis transfers mechanisms from 2–3 disciplines tailored to the user's exact goal.
- [ ] Execution table includes target windows, concrete deliverables, and pass criteria.
- [ ] Guardrails define early warning signals, 24-hour recovery rules, and explicit exclusions.
