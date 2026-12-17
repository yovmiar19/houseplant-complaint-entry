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
    target = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    if target.suffix == ".txt":
        return target
    return target / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be whitespace only"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
