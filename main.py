#!/usr/bin/env python3
"""Cat's Out-of-Office: write the cat's auto-reply to /output/entry.txt.

Deterministic, stdlib only. The line was selected from 30 candidates by
pairwise scoring (fit / funny / cat voice / punch / freshness); see the
tournament notes kept outside the entry tree.
"""

import os

LINE = (
    "Auto-reply: My owner is on vacation until Sunday. "
    "I ate at 6:00, begged at 6:04, and told the neighbor "
    "I've never been fed. If she asks, please corroborate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
