#!/usr/bin/env python3
"""Deterministic cross-platform validation gate for polymath-architect drafts.

Uses only the Python standard library and pathlib so it runs identically on
Windows, macOS, and Linux under Python 3.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

MIN_CHAR_COUNT = 300

PILLAR_HEADINGS: dict[str, tuple[str, str]] = {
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


def parse_pillars(raw: str | None) -> tuple[list[str], list[str]]:
    """Parse and validate a comma-separated list of pillar codes."""
    if not raw:
        return [], []

    seen: set[str] = set()
    valid: list[str] = []
    errors: list[str] = []

    for token in raw.split(","):
        code = token.strip().upper()
        if not code:
            continue
        if code not in PILLAR_HEADINGS:
            errors.append(
                f"Invalid pillar code '{token.strip()}'. Expected comma-separated values from: A, B, C."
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


def find_placeholder_errors(content: str) -> list[str]:
    """Detect banned placeholder markers with line numbers."""
    errors: list[str] = []

    for line_num, line in enumerate(content.splitlines(), start=1):
        for label, pattern in PLACEHOLDER_PATTERNS:
            for match in pattern.finditer(line):
                snippet = match.group(0)
                errors.append(
                    f"Banned placeholder '{snippet}' ({label}) found on line {line_num}."
                )

    return errors


def validate_draft(phase: int, file_path: Path, pillars_raw: str | None) -> list[str]:
    """Run all deterministic validation checks and return error messages."""
    errors: list[str] = []

    if not file_path.exists():
        return [f"Draft file not found: {file_path}"]
    if not file_path.is_file():
        return [f"Target path is not a regular file: {file_path}"]

    try:
        content = file_path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"Unable to read draft file '{file_path}': {exc}"]
    except UnicodeDecodeError as exc:
        return [f"Draft file '{file_path}' is not valid UTF-8: {exc}"]

    char_count = len(content.strip())
    if char_count < MIN_CHAR_COUNT:
        errors.append(
            f"Draft is too short ({char_count} characters). Minimum required length is {MIN_CHAR_COUNT} characters."
        )

    errors.extend(find_placeholder_errors(content))

    fence_count = content.count("```")
    if fence_count % 2 != 0:
        errors.append(
            f"Unbalanced Markdown code fences: found {fence_count} occurrences of ``` (must be even)."
        )

    headings = extract_headings(content)

    if phase == 2:
        pillars, pillar_errors = parse_pillars(pillars_raw)
        errors.extend(pillar_errors)
        for code in pillars:
            required_phrase, example_heading = PILLAR_HEADINGS[code]
            if not any(required_phrase in heading for heading in headings):
                errors.append(
                    f"Missing required Pillar {code} heading containing '{required_phrase}' "
                    f"(expected format like '{example_heading}')."
                )
    elif phase == 3:
        for required_phrase, example_heading in PHASE_3_SECTIONS:
            if not any(required_phrase.lower() in heading.lower() for heading in headings):
                errors.append(
                    f"Missing required Phase 3 section heading containing '{required_phrase}' "
                    f"(expected format like '{example_heading}')."
                )

    return errors


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate polymath-architect Phase 2 and Phase 3 Markdown drafts."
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
        help="Optional comma-separated active pillars for Phase 2 (e.g., A,B).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    draft_path = Path(args.file)
    errors = validate_draft(args.phase, draft_path, args.pillars)

    if errors:
        print(f"VALIDATION GATE FAILED (Phase {args.phase}):", file=sys.stderr)
        for err in errors:
            print(f"- {err}", file=sys.stderr)
        return 1

    char_count = len(draft_path.read_text(encoding="utf-8").strip())
    pillar_note = f", pillars={args.pillars.upper()}" if args.phase == 2 and args.pillars else ""
    print(f"VALIDATION GATE PASSED (Phase {args.phase}{pillar_note}, {char_count} chars).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
