#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes a single line, the funniest excuse for skipping a meeting, to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "My laptop staged a protest this morning and locked me out of the "
    "meeting \u2014 I'm honoring the picket line."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    # Gate self-check: 1 to 140 characters, not only whitespace, one line.
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate failed: entry is {len(text)} chars")
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
