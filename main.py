#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes one short line: the funniest excuse for being late to work.
The line is a single named, concrete scene: a swan holding a footbridge
for a biscuit toll at 8:15 in the morning. Straight-faced, no setup,
no explanation after it — the laugh lands in the words themselves.
"""

import os

MAX_CHARS = 159  # competition gate: entry.txt must be 1-159 characters

LINE = (
    "A swan blocked the footbridge at 8:15 and wouldn't move "
    "until I paid it a biscuit in toll."
)


def main() -> None:
    # Self-check against the competition gate: 1-159 chars, one line,
    # plain UTF-8 text with no leading/trailing whitespace.
    text = LINE.strip()
    assert text == LINE.strip(), "line has stray whitespace"
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars"
    assert len(text.encode("utf-8")) <= MAX_CHARS, "line too long in bytes"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
