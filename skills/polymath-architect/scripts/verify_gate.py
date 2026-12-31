#!/usr/bin/env python3
"""Deterministic cross-platform validation gate (v3.1) for polymath-architect.

Uses only the Python standard library (pathlib, argparse, re, json, sys) so it
runs identically on Windows, macOS, and Linux under Python 3.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

MIN_CHAR_COUNT = 300

UNIVERSAL_HEADINGS: tuple[tuple[str, str], ...] = (
    ("First-Principles", "### 1. First-Principles Deconstruction"),
    ("Execution Blueprint", "### 3. Execution Blueprint & Milestones"),
    ("Guardrails", "### 4. Failure Modes & Guardrails"),
)

PLUGIN_HEADINGS: dict[str, tuple[str, str]] = {
    "A": (
        "First-Principles Truth",
        "### 1. First-Principles Truth vs. Common Myth",
    ),
    "B": (
        "Asset Consistency Lock",
        "### 1. Asset Consistency Lock",
    ),
    "C": (
        "Architecture & Data Flow",
        "### 1. Architecture & Data Flow",
    ),
    "D": (
        "Distribution & Platform Mechanics",
        "### 1. Distribution & Platform Mechanics",
    ),
}

PHASE_3_SECTIONS: tuple[tuple[str, str], ...] = (
    ("Immediate Next", "### Immediate Next Actions"),
    ("Guardrails", "### Guardrails & Failure Modes"),
    ("Reusable", "### Reusable Assets & Templates"),
)

PLACEHOLDER_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("TODO", re.compile(r"\bTODO\b", re.IGNORECASE)),
    ("TBD", re.compile(r"\bTBD\b", re.IGNORECASE)),
    ("[insert ...]", re.compile(r"\[\s*insert\b[^\]]*\]", re.IGNORECASE)),
    ("[your ...]", re.compile(r"\[\s*your\b[^\]]*\]", re.IGNORECASE)),
)

ANTI_FLUFF_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "in today's fast-paced world",
        re.compile(r"\bin today['’]s fast[- ]paced world\b", re.IGNORECASE),
    ),
    (
        "delve into",
        re.compile(r"\bdelve into\b", re.IGNORECASE),
    ),
    (
        "game-changer",
        re.compile(r"\bgame[- ]changer\b", re.IGNORECASE),
    ),
    (
        "unlock the power of",
        re.compile(r"\bunlock the power of\b", re.IGNORECASE),
    ),
    (
        "tapestry of",
        re.compile(r"\btapestry of\b", re.IGNORECASE),
    ),
)


def parse_pillars(raw: str | None) -> tuple[list[str], list[str]]:
    """Parse optional plug-in codes; accepts UNIVERSAL or A, B, C, D."""
    if not raw:
        return [], []

    seen: set[str] = set()
    valid: list[str] = []
    errors: list[str] = []

    for token in raw.split(","):
        code = token.strip().upper()
        if not code or code == "UNIVERSAL":
            continue
        if code not in PLUGIN_HEADINGS:
            errors.append(
                f"Invalid optional plug-in code '{token.strip()}'. Expected UNIVERSAL or comma-separated values from: A, B, C, D."
            )
            continue
        if code not in seen:
            seen.add(code)
            valid.append(code)

    return valid, errors


def extract_headings(content: str) -> list[str]:
    """Return Markdown heading lines outside fenced code blocks."""
    headings: list[str] = []
    in_fence = False

    for line in content.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and re.match(r"^#{1,6}\s+\S", stripped):
            headings.append(stripped)

    return headings


def find_pattern_errors(
    content: str,
    patterns: tuple[tuple[str, re.Pattern[str]], ...],
    category_label: str,
) -> list[str]:
    """Detect banned markers or clichés with exact line numbers."""
    errors: list[str] = []

    for line_num, line in enumerate(content.splitlines(), start=1):
        for label, pattern in patterns:
            for match in pattern.finditer(line):
                snippet = match.group(0)
                errors.append(
                    f"{category_label} '{snippet}' ({label}) found on line {line_num}."
                )

    return errors


def validate_handoff_json(handoff_path: Path) -> list[str]:
    """Validate that HANDOFF.json exists, is UTF-8, and parses as a JSON object."""
    if not handoff_path.exists():
        return [f"Handoff JSON file not found: {handoff_path}"]
    if not handoff_path.is_file():
        return [f"Handoff path is not a regular file: {handoff_path}"]

    try:
        raw = handoff_path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"Unable to read handoff file '{handoff_path}': {exc}"]
    except UnicodeDecodeError as exc:
        return [f"Handoff file '{handoff_path}' is not valid UTF-8: {exc}"]

    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [
            f"Invalid JSON in handoff file '{handoff_path}' at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ]

    if not isinstance(parsed, dict):
        return [
            f"Handoff file '{handoff_path}' must contain a top-level JSON object ({{...}}), got {type(parsed).__name__}."
        ]

    return []


def validate_draft(
    phase: int,
    file_path: Path,
    pillars_raw: str | None = None,
    handoff_raw: str | None = None,
    mode: str | None = None,
    state_raw: str = ".polymath_cache/STATE.md",
) -> tuple[list[str], list[str]]:
    """Run all deterministic v3.1 validation checks and return (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []

    if not file_path.exists():
        return [f"Draft file not found: {file_path}"], warnings
    if not file_path.is_file():
        return [f"Target path is not a regular file: {file_path}"], warnings

    try:
        content = file_path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"Unable to read draft file '{file_path}': {exc}"], warnings
    except UnicodeDecodeError as exc:
        return [f"Draft file '{file_path}' is not valid UTF-8: {exc}"], warnings

    char_count = len(content.strip())
    if char_count < MIN_CHAR_COUNT:
        errors.append(
            f"Draft is too short ({char_count} characters). Minimum required length is {MIN_CHAR_COUNT} characters."
        )

    errors.extend(find_pattern_errors(content, PLACEHOLDER_PATTERNS, "Banned placeholder"))
    errors.extend(find_pattern_errors(content, ANTI_FLUFF_PATTERNS, "Anti-fluff cliché"))

    fence_count = content.count("```")
    if fence_count % 2 != 0:
        errors.append(
            f"Unbalanced Markdown code fences: found {fence_count} occurrences of ``` (must be even)."
        )

    headings = extract_headings(content)

    if phase == 2:
        for required_phrase, example_heading in UNIVERSAL_HEADINGS:
            if not any(required_phrase.lower() in heading.lower() for heading in headings):
                errors.append(
                    f"Missing required Universal Engine heading containing '{required_phrase}' "
                    f"(expected format like '{example_heading}')."
                )

        plugins, plugin_errors = parse_pillars(pillars_raw)
        errors.extend(plugin_errors)
        for code in plugins:
            required_phrase, example_heading = PLUGIN_HEADINGS[code]
            if not any(required_phrase in heading for heading in headings):
                errors.append(
                    f"Missing required optional plug-in {code} heading containing '{required_phrase}' "
                    f"(expected format like '{example_heading}')."
                )
    elif phase == 3:
        for required_phrase, example_heading in PHASE_3_SECTIONS:
            if not any(required_phrase.lower() in heading.lower() for heading in headings):
                errors.append(
                    f"Missing required Phase 3 section heading containing '{required_phrase}' "
                    f"(expected format like '{example_heading}')."
                )

    if handoff_raw is not None:
        errors.extend(validate_handoff_json(Path(handoff_raw)))

    state_path = Path(state_raw)
    if not state_path.exists():
        if mode == "deep":
            errors.append(
                f"Missing required persistent state file in --deep mode: {state_path}"
            )
        else:
            warnings.append(
                f"Persistent state file not found: {state_path} (recommended for session resume; enforced strictly in --deep mode)."
            )

    return errors, warnings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate polymath-architect v3.1 Universal Engine and optional plug-in drafts."
    )
    parser.add_argument(
        "--phase",
        type=int,
        required=True,
        choices=(2, 3),
        help="Workflow phase to validate (2 or 3).",
    )
    parser.add_argument(
        "--file",
        required=True,
        help="Path to the Markdown draft file (e.g., .polymath_cache/stage_draft.md).",
    )
    parser.add_argument(
        "--pillars",
        default=None,
        help="Optional plug-in codes for Phase 2 (omit or pass UNIVERSAL for domain-agnostic runs; or e.g. A,C).",
    )
    parser.add_argument(
        "--handoff",
        default=None,
        help="Optional path to HANDOFF.json to verify valid JSON object (e.g., .polymath_cache/HANDOFF.json).",
    )
    parser.add_argument(
        "--mode",
        choices=("deep", "fast", "audit"),
        default=None,
        help="Optional execution mode; enforces STATE.md presence strictly when set to 'deep'.",
    )
    parser.add_argument(
        "--state",
        default=".polymath_cache/STATE.md",
        help="Path to persistent STATE.md file (default: .polymath_cache/STATE.md).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    draft_path = Path(args.file)
    errors, warnings = validate_draft(
        phase=args.phase,
        file_path=draft_path,
        pillars_raw=args.pillars,
        handoff_raw=args.handoff,
        mode=args.mode,
        state_raw=args.state,
    )

    for warning in warnings:
        print(f"WARNING: {warning}", file=sys.stderr)

    if errors:
        print(f"VALIDATION GATE FAILED (Phase {args.phase}):", file=sys.stderr)
        for err in errors:
            print(f"- {err}", file=sys.stderr)
        return 1

    char_count = len(draft_path.read_text(encoding="utf-8").strip())
    details: list[str] = [f"Phase {args.phase}"]
    if args.mode:
        details.append(f"mode={args.mode}")
    if args.phase == 2:
        plugins, _ = parse_pillars(args.pillars)
        if plugins:
            details.append(f"scope=UNIVERSAL+{','.join(plugins)}")
        else:
            details.append("scope=UNIVERSAL")
    if args.handoff:
        details.append("handoff=OK")
    details.append(f"{char_count} chars")
    print(f"VALIDATION GATE PASSED ({', '.join(details)}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
