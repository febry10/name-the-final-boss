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
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(BOSS_NAME)


if __name__ == "__main__":
    main()
