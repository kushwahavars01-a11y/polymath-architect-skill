# Pillar B — Story & Visual Director

Use this reference strictly during Phase 2 when Pillar `B` is active. Your job is to eliminate generative drift, lock audio-first narrative pacing into strict 5-second segments, and engineer high-CTR packaging before a single asset is rendered.

## Mandatory Output Headings

Your Phase 2 Pillar B section MUST contain these exact Markdown headings in order:

```markdown
### 1. Asset Consistency Lock
### 2. Timed Audio-First Beat Sheet (5-Second Segments)
### 3. High-CTR Packaging Suite
```

Do not rename, abbreviate, or drop any of these headings. `scripts/verify_gate.py` enforces exact structural validation against them.

## Section Requirements

### 1. Asset Consistency Lock

Define canonical visual anchor cards so every downstream image and video prompt produces matching characters and environments across cuts.

- **Characters (`C1`, `C2`, ...):** Provide at least `C1` (and `C2` when a second subject, foil, or mentor appears). Each character card MUST lock:
  - **Identity & Silhouette:** Age bracket, build, hair geometry, distinguishing facial feature.
  - **Wardrobe & Palette:** Exact garments and hex or descriptive color anchors (maximum 3 core hues).
  - **Signature Prop:** One recurring visual object that reinforces role/story.
  - **Lighting & Lens Rule:** Consistent rendering style (e.g., matte editorial 2D illustration, 35mm film grain, diffused rim light).
  - **Forbidden Drift Tokens:** Explicit traits to exclude (e.g., no extra fingers, no outfit color swap, no anime proportions, no glasses removal).
- **Backgrounds (`BG1`, `BG2`, ...):** Provide at least `BG1` and `BG2` defining distinct story environments (for example, friction state vs. breakthrough state). Each background card MUST lock:
  - **Spatial Layout & Depth:** Foreground anchor, midground action zone, background horizon.
  - **Color Temperature & Key Light:** Exact time-of-day, directional light source, dominant palette.
  - **Texture & Era Rules:** Surface materials and atmospheric depth.
  - **Forbidden Drift Tokens:** Clutter, modern text overlays, watermarked signage, or lighting flips.

### 2. Timed Audio-First Beat Sheet (5-Second Segments)

Write the narration **first** so pacing dictates visuals—never retrofit voiceover onto random visuals. Every segment represents exactly **5 seconds** (`00:00–00:05`, `00:05–00:10`, ...) and MUST contain these five elements:

- **Timecode & Narrative Function:** `00:00–00:05` + role (`Hook`, `Agitation`, `Mechanism`, `Contrast`, `Proof`, `Payoff`, `CTA`).
- **VO (Voiceover):** Spoken script strictly sized at **11–14 words per 5-second beat** (135–165 words per minute natural cadence; allow 0.3s breathing room for SFX hits).
- **Image Prompt (`S1`, `S2`, ...):** Self-contained prompt referencing exact lock IDs (`C1`, `C2`, `BG1`, `BG2`), camera framing (`ECU`, `MCU`, `WS`, `OTS`), focal depth, and lighting direction. Do not assume generator memory across prompts; paste core anchor traits or reference the locked ID block.
- **Motion Prompt (`V1`, `V2`, ...):** Single clear camera move + single clear subject micro-action (avoid chaining 3+ simultaneous motions that cause warping). State duration (`5s`) and physics restraint.
- **SFX (Sound Design):** Layered audio cue naming **ambient bed** + **punctuation hit** with exact timing offset (e.g., `+0.2s`, `+3.8s`).

### 3. High-CTR Packaging Suite

Design packaging as a unified curiosity contract between title, thumbnail, and Beat 1 (`00:00–00:05`):

- **3 Distinct Title Angles:**
  1. **Curiosity Gap** — Opens a specific unanswered loop grounded in Pillar A's myth/truth.
  2. **Contrarian Proof** — Directly contradicts the mainstream assumption with a concrete anchor.
  3. **Concrete Outcome** — Promises a measurable result inside a clear constraint (time, cost, steps).
  - Keep every title strictly under **60 characters** to prevent mobile truncation.
- **Thumbnail Blueprint:**
  - **Focal Subject & Expression:** Exact pose referencing `C1` / `C2` and primary emotion.
  - **Visual Contrast Split:** Foreground vs. background color/value separation (`BG1` vs. accent).
  - **Text Overlay:** Strictly **0 to 3 bold words** that *complement* (never repeat) the title.
  - **Squint & Mobile Test:** What must remain legible at 120px width.
  - **First-Frame Alignment:** Confirm Beat 1 (`S1`) validates the thumbnail click inside the first 2 seconds.

## Calibration Example: Good vs. Bad 5-Second Beat

### Bad Generic Beat (REJECT)

> **00:00–00:05:**
> - **VO:** Hey guys, welcome back to the channel! Today we are going to talk about why automating your workflow can really save you a ton of time and make your life much easier.
> - **Image Prompt:** A cool futuristic developer sitting at a desk with screens, glowing neon colors, cinematic lighting.
> - **Motion Prompt:** Camera zooms around dramatically while the developer types fast and holograms fly everywhere.
> - **SFX:** Upbeat electronic music starts playing.

**Why it fails:** 31 words cannot fit naturally in 5 seconds; wastes the hook on "Hey guys, welcome back"; omits `C1`/`BG1` lock IDs and `S1`/`V1` indexing; chains three chaotic motion actions; gives vague lighting/style; uses generic music instead of timed SFX.

### Good Beat (ACCEPT)

> **00:00–00:05 — Beat 1 (`Hook`)**
> - **VO (13 words):** "Most creators waste six hours editing shots viewers leave in four seconds flat."
> - **Image Prompt (`S1`):** Medium close-up (`MCU`), eye-level, featuring **`C1`** (early-30s systems designer, charcoal utility vest `#2B2E34`, short cropped hair, amber brass stopwatch on left wrist, calm focused expression) inside **`BG1`** (dim studio desk bathed in cool slate north-window light `#1F2933`, single warm desk lamp rim `#F59E0B`, cluttered printed timeline strips pinned to corkboard behind). Clean matte editorial illustration style, crisp ink linework, shallow depth of field focused on `C1`'s hands tearing a timeline strip in half. No text watermarks, no neon glow, no eyewear added.
> - **Motion Prompt (`V1`, 5s):** Slow 6% push-in toward `C1`'s hands; at `1.8s`, `C1` cleanly snaps the paper timeline strip apart as one torn end drops smoothly below frame. Static background corkboard, zero camera shake, zero morphing.
> - **SFX:** Low analog tape-hum bed (`-22 dB`) + crisp paper-rip transient at `+1.8s` + abrupt mute silence drop at `+4.2s` into a soft mechanical stopwatch tick at `+4.6s`.

**Why it passes:** Exact 13-word pacing fits 5 seconds cleanly; instant value hook with zero intro fluff; explicitly locks `C1`, `BG1`, `S1`, and `V1`; one restrained camera move plus one physical micro-action; time-stamped SFX layers create visceral retention reset.

## Handoff Checklist (Before Leaving Pillar B)

- [ ] All three exact mandatory headings are present.
- [ ] `C1` (plus `C2` if relevant) and `BG1` / `BG2` lock cards include forbidden drift traits.
- [ ] Every beat spans 5 seconds, carries 11–14 VO words, and uses sequential `S1..Sn` and `V1..Vn` IDs.
- [ ] All 3 title angles are under 60 characters and distinct in framing.
- [ ] Thumbnail overlay uses 0–3 non-redundant words and aligns with `S1`.
