#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one sentence — the message a smart fridge would send to the
family group chat after watching someone open its door for the fourth
time at 2 AM — to /output/entry.txt. One sentence, 1-180 characters,
UTF-8 plain text, family-friendly.
"""

import os

# Gate from RULES.txt: the entry must be exactly one sentence of plain
# UTF-8 text, between MIN_CHARS and MAX_CHARS characters long, and
# family-friendly.
MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "2 AM, fourth opening tonight: the pickles have officially asked me "
    "to stop letting you in."
)


def validate_line(text: str) -> str:
    """Return the stripped sentence if it passes the RULES.txt gate.

    The entry must be a single sentence of 1-180 characters: no
    newline inside the text and no leading/trailing whitespace in
    the file. Raises AssertionError with the offending length when
    it fails.
    """
    cleaned = text.strip()
    assert MIN_CHARS <= len(cleaned) <= MAX_CHARS, (
        f"line is {len(cleaned)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert "\n" not in cleaned, "must be one sentence"
    return cleaned


def main() -> None:
    text = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
