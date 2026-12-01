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
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
