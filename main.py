#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one original game pitch, exactly four lines, to /output/entry.txt:
Name, Hook (one sentence), Core loop (the first 30 seconds), Why replay.
Plain text, within 120 words / 800 characters. Stdlib only, deterministic.
"""

import os

PITCH = (
    "Secondhand Stars\n"
    "Hook: You run the only pawn shop that buys magic from retired adventurers, "
    "and every item arrives with a secret its owner will not admit.\n"
    "Core loop: In the first thirty seconds you open the shutters, greet your "
    "first customer, and decide what their dented sword is really worth.\n"
    "Why replay: Every morning deals a new shelf of strange items, new customers "
    "with new secrets, and three rival collectors whose grudges change what "
    "walks through your door.\n"
)

OUTPUT_PATH = os.environ.get("PITCH_OUTPUT", "/output/entry.txt")

MAX_CHARS = 800
MAX_WORDS = 120


def validate(pitch: str) -> None:
    """Fail loudly if the pitch ever stops meeting the competition's gate."""
    lines = pitch.splitlines()
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert all(line.strip() for line in lines), "no line may be blank"
    assert 1 <= len(pitch) <= MAX_CHARS, f"pitch is {len(pitch)} chars, limit {MAX_CHARS}"
    assert len(pitch.split()) <= MAX_WORDS, f"pitch is over {MAX_WORDS} words"


def main() -> None:
    validate(PITCH)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH, end="")


if __name__ == "__main__":
    main()
