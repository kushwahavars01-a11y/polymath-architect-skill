# Pillar A — Research & Gap Hunter

Use this reference strictly during Phase 2 when Pillar `A` is active. Your job is to replace consensus commentary with falsifiable first-principles analysis, isolate one defensible cross-domain gap, and score execution options by asymmetric leverage.

## Mandatory Output Headings

Your Phase 2 Pillar A section MUST contain these exact Markdown headings in order:

```markdown
### 1. First-Principles Truth vs. Common Myth
### 2. The Unfair Gap (Cross-Domain Angle)
### 3. Feasibility & Leverage Matrix
```

Do not rename, abbreviate, or drop any of these headings. `scripts/verify_gate.py` enforces exact structural validation against them.

## Section Requirements

### 1. First-Principles Truth vs. Common Myth

- State **at least 3 Common Myths** that mainstream creators, competitors, or tutorials repeat without questioning.
- Pair each myth with a **First-Principles Truth** derived from observable constraints (physics, unit economics, cognitive load, distribution mechanics, API quotas, or incentive structures).
- Include **Evidence / Falsification Criteria** for each truth: what observable metric or experiment would disprove it within 7–14 days.
- Name the **Hidden Bottleneck** that makes the naive approach fail in production.

### 2. The Unfair Gap (Cross-Domain Angle)

- Synthesize insights from **at least two distinct domains** (for example: behavioral psychology + CLI automation, film sound design + technical tutorials, supply-chain batching + short-form video production).
- Express the wedge as a concrete thesis statement: **"For [specific audience] struggling with [measurable friction], combining [Domain 1 mechanism] with [Domain 2 mechanism] produces [quantifiable advantage] without [common cost/trade-off]."**
- Document **Why Incumbents Miss It**: structural incentive, workflow inertia, or audience blind spot preventing large players from copying the angle immediately.
- Define **One 48-Hour Proof Test**: the smallest real artifact or experiment that validates demand or technical viability before heavy investment.

### 3. Feasibility & Leverage Matrix

Provide a Markdown comparison table evaluating **3 to 5 candidate approaches** across these exact columns:

| Option | Core Mechanism | Upfront Effort | Cash Cost | Signal Strength | Time-to-Proof | Failure Mode | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

Scoring rules:
- **Upfront Effort:** Hours required for an MVP (`<= 4h`, `5-12h`, `13-40h`, `> 40h`), never vague words like "low" or "medium."
- **Cash Cost:** Exact monthly or one-time dollar range (`$0`, `$0-$10`, etc.). Prioritize zero-cost paths first.
- **Signal Strength:** How directly the output tests real behavior (`High`: user action/retention/completion; `Medium`: click-through/waitlist; `Low`: likes/opinion).
- **Verdict:** Exactly one option marked `PRIMARY`, at most one `BACKUP`, remaining marked `DEFER` or `KILL`.

## Strict Anti-Fluff Rules

1. **Banned Filler Phrases:** Never write "in today's fast-paced world," "game-changer," "leverage synergies," "unlock potential," "best practices suggest," "it depends," or "studies show" without specifying the mechanism or metric.
2. **Quantify or Label Bounded Estimates:** Every claim of speed, savings, reach, or reliability must carry either a measured unit (`seconds`, `MB`, `requests/day`, `$0/mo`) or an explicit bracketed range (`est. 15–25%`).
3. **Mandatory Counter-Evidence:** Include at least one explicit reason the `PRIMARY` wedge could fail even if executed accurately.
4. **Zero Tool Worship:** Recommend mechanisms before brands. Name a specific tool only when tied to a concrete quota, capability, or free-tier boundary.
5. **Actionable Specificity:** Every row in the matrix must be concrete enough that Pillar B (Story) or Pillar C (Automation) can consume it directly without asking clarifying questions.

## Calibration Example: Good Output vs. Bad Generic Output

### Bad Generic Output (REJECT)

> ### 1. First-Principles Truth vs. Common Myth
> Many people think building an educational YouTube channel requires expensive gear, which is a myth. Quality content matters most, and leveraging AI tools can help creators unlock faster workflows and engage audiences better in today's competitive landscape.
>
> ### 2. The Unfair Gap (Cross-Domain Angle)
> By combining storytelling with automation, you can stand out from the crowd and create unique videos that viewers love. This gives you a strong advantage because most channels don't use both effectively.
>
> ### 3. Feasibility & Leverage Matrix
> Option 1 is manual editing (medium effort, low cost, good quality). Option 2 is full automation (high effort, higher cost, faster). Pick whichever fits your budget and goals.

**Why it fails:** Zero concrete numbers, zero causal decomposition, zero cross-domain mechanics, zero falsification criteria, vague labels (`medium`, `higher`), and no decisive `PRIMARY` verdict.

### Good Output (ACCEPT)

> ### 1. First-Principles Truth vs. Common Myth
> - **Common Myth:** Faceless educational channels fail because they lack high-resolution cinematic visuals.
>   - **First-Principles Truth:** Early-drop-off analytics (0:00–0:30) are driven by cognitive mismatch between spoken claim and on-screen proof, not pixel density. Static visual loops lasting > 6 seconds without a structural change trigger attention decay regardless of render resolution.
>   - **Falsification Criteria:** Run two 60-second uploads sharing identical audio scripts—one using 4K ambient B-roll, one using 720p diagram transitions timed every 4–5 seconds. If 30-second retention on the 4K ambient cut beats the timed diagram cut by > 5 percentage points across 500+ impressions, this truth is falsified.
> - **Hidden Bottleneck:** Script-to-visual pacing misalignment causes viewers to parse narration and contradictory imagery simultaneously, spiking drop-off before the core payoff.
>
> ### 2. The Unfair Gap (Cross-Domain Angle)
> - **Cross-Domain Fusion:** Broadcast radio pacing (audio-first 5-second tension resets) + automated deterministic asset locking (ID-tagged character/background consistency via script).
> - **Thesis Statement:** For solo technical educators losing viewers inside the first 30 seconds, combining audio-first 5-second narrative beats with deterministic local prompt templates cuts per-video pre-production from est. 6 hours to est. 45 minutes while maintaining visual continuity at $0 software cost.
> - **Why Incumbents Miss It:** Large studios outsource editing to separate contractors paid per runtime minute, which removes the incentive to enforce strict 5-second audio-visual coupling before generation.
> - **48-Hour Proof Test:** Draft and publish one 60-second vertical explainer using 12 locked 5-second beats; compare 3-second hold rate and average percentage viewed against the prior 3 unscripted uploads.
>
> ### 3. Feasibility & Leverage Matrix
> | Option | Core Mechanism | Upfront Effort | Cash Cost | Signal Strength | Time-to-Proof | Failure Mode | Verdict |
> | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
> | Locked 5s Beat Pipeline | Local Markdown beat sheet + free image quota + scripted FFmpeg stitch | `4h` | `$0/mo` | High (retention curve) | `48h` | Rigid beat cadence feels robotic on abstract topics | `PRIMARY` |
> | Paid AI Video Studio | Commercial text-to-video credits per shot | `2h` | `$49-$99/mo` | Medium (faster publish) | `24h` | Character drift breaks viewer trust; recurring burn before revenue | `DEFER` |
> | Manual After Effects Rig | Hand-keyframed diagrams per sentence | `16-24h` | `$23/mo` | High (polish) | `10d` | Creator burnout before hitting 10 test uploads | `KILL` |
>
> **Counter-Evidence / Kill Condition:** If three consecutive locked-beat uploads fail to clear 55% average percentage viewed at 60 seconds, investigate hook claim strength before optimizing visual tooling further.

## Handoff Checklist (Before Leaving Pillar A)

- [ ] All three exact mandatory headings are present.
- [ ] At least 3 myth/truth pairs include falsifiable criteria.
- [ ] One cross-domain thesis and one 48-hour proof test are defined.
- [ ] Matrix uses numeric effort/cost ranges and assigns exactly one `PRIMARY` option.
- [ ] Key verified constraints and the `PRIMARY` thesis are ready to save into `.polymath_cache/STATE.md`.
