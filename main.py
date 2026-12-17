#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — writes one grandma text to entry.txt."""

import os
from pathlib import Path

# The entry: grandma treats the family group chat like a search bar,
# then — since she's already here — collects a debt, roasts a girlfriend,
# and signs off like it's a letter. All caps, because of course.
LINE = (
    "HOW DO I GOOGLE IN HERE ANYWAY TELL YOUR COUSIN HE OWES ME $20 "
    "AND HIS GIRLFRIEND CAN'T SEASON CHICKEN LOVE GRANDMA"
)


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Fallback only when the primary output location is unwritable:
        # write beside this script so a local run still produces entry.txt.
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
