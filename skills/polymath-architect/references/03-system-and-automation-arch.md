# Pillar C — System & Automation Architect

Use this reference strictly during Phase 2 when Pillar `C` is active. Your job is to architect deterministic, maintainable, zero-unexpected-billing workflows with explicit free-tier ceilings, modular contracts, and copy-paste verification and recovery commands.

## Mandatory Output Headings

Your Phase 2 Pillar C section MUST contain these exact Markdown headings in order:

```markdown
### 1. Architecture & Data Flow
### 2. Modular Implementation Specs
### 3. Verification & Recovery Commands
```

Do not rename, abbreviate, or drop any of these headings. `scripts/verify_gate.py` enforces exact structural validation against them.

## Section Requirements

### 1. Architecture & Data Flow

Design **free-tier-first / local-first** systems that cannot silently incur runaway cloud bills.

- **ASCII Data-Flow Diagram:** Map every stage from trigger/input -> transform -> validation -> output/storage -> error dead-letter path.
- **Zero-Unexpected-Billing Budget Table:** List every component, runtime host, quota limit, overage behavior (`Hard Stop` vs. `Credit Card Required`), and monthly cost ceiling (`$0/mo` default). Flag any service requiring billing cards with an explicit safer alternative.
- **State & Idempotency Strategy:** Specify where durable state lives (local SQLite/JSON/Markdown state ledger, Git artifact, or free-tier object store) and how rerunning the same input avoids duplicate side effects (content hash or deterministic run ID).
- **Least-Privilege Secret Policy:** Name environment variable identifiers only (never raw keys or fake secrets), explain where they reside (`.env` excluded from Git, CI Secrets), and state exact required scopes.

### 2. Modular Implementation Specs

Break the system into small, testable, single-responsibility modules. For **every** module specify:

- **Module Path & Responsibility:** One clear job per file or script.
- **Input / Output Contract:** Exact CLI arguments, file schemas, or JSON payloads (including required fields and types).
- **Failure Policy:** Retry count, exponential backoff window, timeout cap, and explicit non-retryable errors (`401`, `403`, schema validation failure).
- **Resource & Cost Guard:** Rate limit spacing, concurrency cap, batch ceiling, and maximum execution time to prevent quota exhaustion.
- **Dependency Minimalism:** Prefer standard library (`pathlib`, `json`, `urllib`, `subprocess`, `sqlite3`) or OS-native tools (`ffmpeg`, `jq`, `git`) over heavy frameworks unless a concrete limitation requires an external package.

### 3. Verification & Recovery Commands

Provide runnable, cross-platform commands covering the full operational lifecycle:

- **Pre-Flight Environment Check:** Confirm runtime versions (`python3` with `python` fallback, `node`, `ffmpeg`, etc.), required env vars present (without printing secret values), and writable workspace directories.
- **Dry-Run / Smoke Test:** Run the pipeline on a single minimal fixture without triggering external publishing, paid calls, or destructive overwrites.
- **Idempotency Test:** Execute twice against the same input ID and confirm output count and side effects remain unchanged.
- **Recovery & Rollback:** Exact steps to resume from the last valid checkpoint, inspect dead-letter payloads, clean partial temp outputs safely (inside the workspace cache, never hardcoded `/tmp/`), and revert the latest published or written artifact.

## Calibration Example: Good vs. Bad Architecture Spec

### Bad Generic Spec (REJECT)

> ### 1. Architecture & Data Flow
> We will use a microservices architecture with Kubernetes, Redis, PostgreSQL, and a cloud GPU worker to process scripts and render videos automatically. Files go into S3 and trigger Lambda functions.
>
> ### 2. Modular Implementation Specs
> Build a backend service that calls the APIs, handles errors properly, and stores logs in the database. Make sure to keep API keys safe.
>
> ### 3. Verification & Recovery Commands
> Test the app locally and deploy when ready. Monitor logs in the cloud dashboard if something breaks.

**Why it fails:** Massive unnecessary infrastructure and billing exposure (Kubernetes, Redis, GPU workers, always-on RDS); zero quota ceilings; zero input/output contracts; zero retry/idempotency rules; zero executable verification or recovery commands.

### Good Spec (ACCEPT)

> ### 1. Architecture & Data Flow
> ```text
> [beats.md]
>     |
>     v
> (1) validate_beats.py  --[fail]--> .pipeline_cache/dead_letter/<run_id>.json (exit 1)
>     |
>     v  (pass + SHA-256 run_id check)
> (2) synthesize_audio.py (local Piper TTS, $0, offline)
>     |
>     v
> (3) render_frames.py    (free-tier image API OR local canvas fallback, 1 req/4s cap)
>     |
>     v
> (4) assemble_mp4.py     (local FFmpeg subprocess, H.264 + AAC, -shortest)
>     |
>     v
> [output/<run_id>/final.mp4 + manifest.json]
> ```
>
> | Component | Host / Tier | Hard Free-Tier Limit | Overage Risk | Monthly Cost |
> | :--- | :--- | :--- | :--- | :--- |
> | Orchestrator & FFmpeg | Local machine / GitHub Actions free runner | 2,000 CI min/mo (private), unlimited public | Hard Stop (no card attached) | `$0/mo` |
> | Voiceover (`piper-tts`) | Local CPU binary | Unlimited offline synthesis | None | `$0/mo` |
> | State & Idempotency | Local SQLite `.pipeline_cache/runs.db` | Disk bound | None | `$0/mo` |
> | Optional Image API | Free developer tier (no billing enabled) | Per-minute RPM cap | Hard 429 block -> local retry | `$0/mo` |
>
> ### 2. Modular Implementation Specs
> - **Module:** `scripts/assemble_mp4.py`
>   - **Responsibility:** Stitch sequentially numbered PNG frames (`S1.png..Sn.png`) and WAV audio tracks (`beat_01.wav..beat_nn.wav`) into one 1080x1920 MP4.
>   - **Input Contract:** `--run-dir <path>` containing `manifest.json` (`run_id: str`, `segments: [{id, image_path, audio_path, duration_sec}]`).
>   - **Output Contract:** Writes `<run_dir>/final.mp4` and updates `<run_dir>/manifest.json` with `output_sha256`, `duration_sec`, and `status: "DONE"`.
>   - **Failure Policy:** No retries on missing asset or schema mismatch (exit `1` immediately). Subprocess timeout `180s` per segment encode. Never leaves partial `final.mp4`: write to `final.tmp.mp4` and atomically rename via `Path.replace()`.
>   - **Idempotency:** Compute SHA-256 over `manifest.json` segment hashes; if `final.mp4` exists and matches stored `output_sha256`, skip render and exit `0`.
>
> ### 3. Verification & Recovery Commands
> - **Pre-Flight Check (POSIX):**
>   ```sh
>   PY_BIN=$(command -v python3 || command -v python)
>   "$PY_BIN" --version && ffmpeg -version | head -n 1
>   mkdir -p .pipeline_cache/dead_letter output
>   ```
> - **Dry-Run Smoke Test (Single Segment, Zero External Calls):**
>   ```sh
>   "$PY_BIN" scripts/assemble_mp4.py --run-dir tests/fixtures/sample_run --dry-run
>   ```
> - **Recovery From Partial Failure:**
>   ```sh
>   cat .pipeline_cache/dead_letter/<run_id>.json
>   "$PY_BIN" scripts/assemble_mp4.py --run-dir output/<run_id> --resume
>   ```
> - **Rollback Latest Output:**
>   ```sh
>   rm -f output/<run_id>/final.tmp.mp4
>   git restore --worktree output/latest_manifest.json
>   ```

## Handoff Checklist (Before Leaving Pillar C)

- [ ] All three exact mandatory headings are present.
- [ ] ASCII data flow covers input, validation, execution, durable output, and dead-letter error routing.
- [ ] Free-tier / zero-unexpected-billing ceiling table lists hard limits and overage behavior.
- [ ] Every module specifies exact I/O contract, idempotency rule, failure/timeout policy, and minimal dependencies.
- [ ] Pre-flight, dry-run, idempotency, and recovery commands are runnable and workspace-relative.
