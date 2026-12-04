#!/usr/bin/env python3
"""The Whale in the Alley — a short story for AI animation.

A girl finds a whale stranded in a flooded alley on the last night of
the monsoon, and keeps it alive one bucket at a time until the tide
remembers the sea.
"""

import os

ENTRY = (
    "On the last night of the monsoon, twelve-year-old Sari found a whale "
    "in the flooded alley behind her grandmother's house. It was no bigger "
    "than a bus, breathing in slow, patient sighs, one eye the colour of "
    "deep water, watching her. The neighbours wanted cranes. Sari fetched a bucket "
    "instead and poured the sea back over its skin, one bucket at a time, "
    "until her arms shook. 'You came the wrong way,' she whispered. "
    "'The river took a wrong turn too.' At dawn the tide finally "
    "remembered the sea, and the alley filled with silver. The whale rose, "
    "turned once to look at her \u2014 and in its eye Sari saw every lost "
    "thing she had ever loved, swimming home. She waved until it was only "
    "a ripple. Then she went inside, ate her grandmother's cold rice, and "
    "never told anyone. Some wonders are only yours if you keep them quiet."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
