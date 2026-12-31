# Custom Domain Plug-In: <Domain Name>

> Saved inside `references/custom/<slug>.md` by the Phase 4 Self-Evolution Builder. Loaded automatically during Phase 1/2 when a future prompt matches the trigger keywords below. Never modify `SKILL.md`, `00-universal-engine.md`, or `verify_gate.py` when evolving this file.

## Domain Trigger Keywords

List 5–10 concrete phrases, nouns, or tasks that should automatically load this plug-in in Phase 1 (comma-separated, lowercase):

- `<primary-domain-keyword>`, `<workflow-noun>`, `<core-deliverable>`, `<metric-or-artifact>`, `<synonym-phrase>`

## User Thinking Style / Preferences

Record durable, concrete preferences learned directly from the user's corrections and approvals (never vague traits):

- **Preferred Depth & Tone:** `<concise-vs-exhaustive, quantitative-vs-narrative, exact formatting style>`
- **Hard Constraints:** `<budget ceiling, time limit, tool bans, risk tolerance>`
- **Recurring Corrections:** `<specific mistakes to avoid on future runs in this domain>`

## Mandatory Domain Headings

Every Phase 2 run using this custom plug-in MUST include these domain-specific headings alongside the 4 universal headings from `references/00-universal-engine.md`:

```markdown
### 1. <Domain-Specific Diagnostic Heading>
### 2. <Domain-Specific Strategy / Specification Heading>
### 3. <Domain-Specific Verification / Metric Heading>
```

Define the non-negotiable content required under each heading:

- **Heading 1:** `<exact measurable inputs, constraints, or baseline signals required>`
- **Heading 2:** `<exact structural artifact, decision matrix, or phased spec required>`
- **Heading 3:** `<exact pass/fail metric, review cadence, or verification command required>`

## Good vs. Bad Example

### Bad Generic Output (REJECT)

> Provide generic high-level advice with unquantified claims, missing constraints, vague adjectives like "consistent" or "better", and no concrete verification criterion or next step.

**Why it fails:** Cannot be executed immediately on Day 1, lacks domain-specific metrics, and hides trade-offs behind filler prose.

### Good Output (ACCEPT)

> - **Diagnostic:** State the exact baseline (`<metric = value>`), primary constraint (`<limit = value>`), and pass target (`<target = value>` by `<deadline>`).
> - **Specification:** Deliver one concrete step-by-step table or artifact scoped to `<resource cap>` with named owner and exact tool/method.
> - **Verification:** Define the observable checkpoint (`<test or measurement>`) and exact recovery trigger (`<if metric < X, execute fallback Y>`).

**Why it passes:** Every line carries a measurable unit, concrete action, and falsifiable pass/fail trigger usable immediately without clarification.

## Domain-Specific Guardrails

- **Primary Failure Mode:** `<most common way plans fail in this specific domain>` -> **Recovery:** `<exact 24-hour corrective action>`
- **Cost / Resource Ceiling:** `<hard limit on spend, time, or compute>`
- **Anti-Pattern to Block:** `<tempting low-leverage habit explicitly excluded from future plans>`
- **Freshness Check:** `<when to revisit assumptions or update this custom plug-in>`
