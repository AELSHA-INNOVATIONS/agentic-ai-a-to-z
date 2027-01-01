# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 4: How does a word become a number?   Python only, our solution.

What this file does: Your own formula measures which words of our tiny model stand close together.
How to run it:       python check.py 4 --run --solution
"""
import json
import math
from pathlib import Path

# The learned rows of 20 words from our own tiny model: 128 numbers for each word.
ROWS = json.loads((Path(__file__).parent / "rows.json").read_text(encoding="utf-8"))


def nearness(a: list, b: list) -> float:
    """1.00 means the same direction, about 0 means nothing in common."""
    # The length of a row is the square root of its numbers multiplied with themselves.
    # We divide by both lengths, so that only the direction counts, not the size of the numbers.
    together = sum(x * y for x, y in zip(a, b))
    lengths = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return together / lengths


def neighbors(word: str) -> list:
    """All other words, the nearest one first."""
    others = [other for other in ROWS if other != word]
    return sorted(others, key=lambda other: nearness(ROWS[word], ROWS[other]), reverse=True)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 4: How does a word become a number?")
    print(f"\n{len(ROWS)} words, {len(ROWS['lamp'])} numbers for each. The first four numbers of lamp:")
    print("  ", *[f"{number:.2f}" for number in ROWS["lamp"][:4]])
    print("\nThe three nearest words:")
    for word in ("lamp", "hot", "monday", "soup", "red"):
        near = [f"{other} {nearness(ROWS[word], ROWS[other]):.2f}" for other in neighbors(word)[:3]]
        print(f"   {word:7} -> {', '.join(near)}")
    print(f"\nlamp and monday: {nearness(ROWS['lamp'], ROWS['monday']):.2f}")


if __name__ == "__main__":
    main()
