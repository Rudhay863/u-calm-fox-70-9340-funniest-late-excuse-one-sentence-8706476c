#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting
to /output/entry.txt (max 199 characters, per the bounty gate).
"""

import os

EXCUSE = (
    "Sorry I'm late — my smartwatch fingered me as a burglar, "
    "so my front door locked me out and I had to post bail "
    "to get back into my own house."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
