"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes a single one-line text from a houseplant that has not been
watered for a week to ``entry.txt`` in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "day seven dry. you watered the plastic plant yesterday. "
    "the PLASTIC one. i'd cry, but that's kind of the problem."
)


def output_path() -> Path:
    """Resolve the entry file path from MAKEFUN_OUTPUT (default /output)."""
    raw = os.environ.get("MAKEFUN_OUTPUT", "").strip()
    target = Path(raw) if raw else Path("/output")
    if target.suffix == ".txt":
        return target
    return target / "entry.txt"


def validate(line: str) -> None:
    """Reject anything that is not exactly one non-empty line of 1-160 chars.

    Explicit checks instead of ``assert`` so validation still runs
    under ``python -O``.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line without newlines")


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
