#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one sentence — the message a smart fridge would send to the
family group chat after watching someone open its door for the fourth
time at 2 AM — to /output/entry.txt. One sentence, 1-180 characters,
UTF-8 plain text, family-friendly.
"""

import os

LINE = (
    "2 AM, fourth opening tonight: the pickles have officially asked me "
    "to stop letting you in."
)


def main() -> None:
    # Self-check against the gate in RULES.txt: 1-180 chars, one sentence.
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars"
    assert "\n" not in text, "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
