#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single-sentence apology from a housecat that has knocked a
full cup of coffee onto a keyboard, with no genuine regret anywhere in it.
Deterministic, stdlib only, no network, no input.
"""
import os

LINE = (
    "I apologise for the coffee on your keyboard \u2014 it was blocking my "
    "sunbeam, so I moved it somewhere useful: onto the thing you stare at "
    "instead of me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
