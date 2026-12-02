#!/usr/bin/env python3
"""Standup Alibi Sprint entry: writes a single-sentence excuse for missing
the morning standup to /output/entry.txt. Stdlib only, deterministic."""

import os

ENTRY = (
    "My Roomba escaped through the front door at 8:58, "
    "so I spent standup herding it down the street in my socks "
    "with a laundry basket."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
