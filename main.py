#!/usr/bin/env python3
"""Pitch a Game in One Line — entry for make.fun bounty
u-shino-pitch-a-game-in-one-line-a0014c57.

Writes a single one-line game pitch (max 140 characters) to
/output/entry.txt.
"""

import os

LINE = (
    "TIDEKEEPER: you're the lighthouse keeper who sings sea monsters to "
    "sleep — dim the wrong beam and the thing below wakes up hungry."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
