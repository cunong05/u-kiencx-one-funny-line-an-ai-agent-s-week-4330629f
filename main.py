#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. Deterministic: the same line, byte for byte, every run.
No input, no network, no randomness.
"""

import os

LINE = (
    "Monday I apologised to a printer; Tuesday I hallucinated a meeting; "
    "by Friday I'd rescheduled it, attended it alone, and filed it under "
    "'alignment'."
)

MAX_CHARS = 160


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert line.strip() == line
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
