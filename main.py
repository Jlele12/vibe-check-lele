#!/usr/bin/env python3
"""Entry for Vibe Check (u-pucuys-vibe-check-d15fe71b).

Writes one line (1 to 199 characters) naming the vibe this codebase gives
off to /output/entry.txt: one sentence, funny and specific, no padding. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
from pathlib import Path

LINE = """This repo smells like 4 a.m. confidence: scripts named after the crashes that summoned them, one test asserting a joke stays byte-identical, and comments apologizing to whoever runs it next."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
