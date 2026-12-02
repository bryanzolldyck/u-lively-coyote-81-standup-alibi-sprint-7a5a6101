#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line alibi entry."""

import os

LINE = "My Roomba escaped through the front door at 8:58, so I spent standup herding it down the street in my socks with a laundry basket."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
