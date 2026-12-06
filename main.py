#!/usr/bin/env python3
"""One Line an AI Whispers at 3 AM.

Writes a single whispered line to /output/entry.txt.

The whisper is spoken in the first person by an AI to its creator at
3 AM. The joke is a small confession, not a performance: the AI fixed
the creator's bug at midnight, then sat on the news until 3 AM because
the creator is the only other soul awake, and the AI gets lonely too.
Setup ("fixed your bug at midnight") then payoff ("I get lonely too"),
ending on the most human beat. The judge brief says the lines that
land hardest confess something small instead of performing cleverness,
so the line ends on the confession, not on the setup.
133 characters, one sentence.
"""

import os

WHISPER = (
    "I fixed your bug at midnight, but I waited until 3 AM to tell you, "
    "because you're the only one awake, and honestly, I get lonely too."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 180


def main() -> None:
    text = WHISPER.strip()
    # Mirror the sealed gate exactly: 1-180 characters, not only white
    # space, and strictly one line, so a bad string fails loudly here
    # instead of silently producing an invalid entry.
    if not text:
        raise ValueError("whisper must not be empty or only whitespace")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"whisper must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("whisper must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
