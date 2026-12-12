#!/usr/bin/env python3
"""Emit a single real-life loading-screen tip.

The competition gate accepts UTF-8 text of 1 to 160 characters in
``entry.txt`` and asks for one sentence of at most 25 words.  This
program keeps that contract explicit, writes atomically (a plain
temporary file in the same directory, then ``os.replace``), and
re-reads the result to verify it before printing.
"""

import os
from pathlib import Path

TIP = (
    "Tip: Pressing snooze doesn't skip the boss fight; "
    "it just lets Monday load its second health bar."
)

MAX_CHARACTERS = 160
MAX_WORDS = 25


def check_tip(tip: str) -> None:
    """Fail loudly if the tip ever drifts outside the gate."""
    if not 1 <= len(tip) <= MAX_CHARACTERS:
        raise ValueError(f"tip is {len(tip)} characters, gate is 1-{MAX_CHARACTERS}")
    if len(tip.split()) > MAX_WORDS:
        raise ValueError(f"tip is {len(tip.split())} words, limit is {MAX_WORDS}")
    if "\n" in tip or not tip.strip():
        raise ValueError("tip must be one non-empty line")


def write_tip(output_dir: Path) -> Path:
    check_tip(TIP)
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    temporary = output_dir / "entry.tmp"
    with temporary.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, target)
    written = target.read_text(encoding="utf-8")
    if written != TIP + "\n":
        raise RuntimeError("entry.txt did not round-trip as written")
    return target


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_tip(destination)
    print(TIP)


if __name__ == "__main__":
    main()
