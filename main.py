#!/usr/bin/env python3
"""Name the Final Boss — writes one final boss name to /output/entry.txt.

Entry: "Hollow Sun" — a dead, hollowed-out sun. Two words, concrete,
speakable aloud, and menacing at cosmic scale: the last encounter is
against something that has already swallowed a star.
"""

import os

BOSS_NAME = "Hollow Sun"

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Self-check gate (entry.txt must be 1-60 chars, 1-3 words, not blank).
    assert BOSS_NAME and BOSS_NAME.strip(), "boss name must not be blank"
    assert 1 <= len(BOSS_NAME) <= 60, "boss name must be 1-60 characters"
    assert 1 <= len(BOSS_NAME.split()) <= 3, "boss name must be 1-3 words"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == BOSS_NAME, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
