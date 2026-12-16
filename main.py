#!/usr/bin/env python3
"""Validator for the bed's excuse.

The bed reframes getting up as abandonment: a warm blanket fort traded
for cold tile, fluorescent lights and a chair that has never hugged
anyone back. This program keeps the line under the 280-character gate,
insists the bed speaks in the first person, and bans generic morning
phrases that would lose the concrete bed-specific detail."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 280
REQUIRED = ('I call it abandoning', 'warm blanket fort', 'cold tile', 'fluorescent lights', 'never once hugged you back')
STOCK = ('five more minutes', 'rise and shine', 'good morning', 'sleepyhead', 'time to wake up')


def audit(line: str) -> list[str]:
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("one line only")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    for phrase in REQUIRED:
        if phrase not in line:
            problems.append(f"required beat missing: {phrase}")
    for stock in STOCK:
        if stock in line.lower():
            problems.append(f"stock phrasing banned: {stock}")
    if not line.startswith("You call it getting up;"):
        problems.append("open by arguing with the owner's framing")
    problems.extend(blanket_fort_polish(line))
    return problems


def blanket_fort_polish(line: str) -> list[str]:
    """Second pass: keep the bed's argument warm, concrete and quotable."""
    notes = []
    words = line.split()
    if not 22 <= len(words) <= 34:
        notes.append("one breath of bed logic, neither terse nor sprawling")
    if line.count(";") != 1:
        notes.append("one semicolon: owner's framing, then the bed's verdict")
    if line.index("warm blanket fort") > line.index("cold tile"):
        notes.append("warmth first, cold floor second; that is the sales pitch")
    if "  " in line:
        notes.append("single spaces, sheets smoothed")
    if not line.endswith("back."):
        notes.append("land on the chair that never hugged anyone back")
    if "chair" not in line.rsplit(",", 1)[-1]:
        notes.append("the chair closes the argument, after the lights")
    if line.count("hugged") != 1:
        notes.append("one hug, withheld; the bed does not repeat itself")
    if "abandoning" not in line.split(";")[1]:
        notes.append("abandoning is the bed's word, kept in its own clause")
    if line.count("warm") != 1:
        notes.append("warmth claimed once, where the blanket fort stands")
    return notes


def main() -> int:
    line = ENTRY.read_text(encoding="utf-8")
    problems = audit(line)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(line)} chars, blanket fort undefeated -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
