#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner.

Writes one line to /output/entry.txt: the funniest text a grandpa would
send. The joke is genuine grandpa logic -- birthday money put in a card,
the card put somewhere safe years ago, and the lost-card hunt rebranded
as the real gift, signed off with love. Warm, specific, and every word
earns its place. Gate: at most 200 characters, exactly one line.
Drafted with a hearing-aid-and-gossip joke, then switched to the safe
place because it sounds like a text a real grandpa would proudly send.
Final line: 120 characters. Standard library only.
"""

import os

LINE = (
    "I put your birthday money in a card, then put the card somewhere "
    "safe in 2019. The hunt is your real gift. Love, Grandpa"
)
MAX_CHARS = 200


def validate(line):
    """Fail loudly if the line breaks the competition gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
