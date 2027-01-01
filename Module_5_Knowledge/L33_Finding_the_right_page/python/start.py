# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 33: Finding the right page.   Python, your task: TODO 1 to 2.

What this file does: Stella joins the search by meaning and the search by words into one list.
How to run it:       python check.py 33 --run
How to check it:     python check.py 33
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # the pages: shared.py
from shared import MEANING, PAGES, QUESTION, WORDS, top, valid


def join(by_meaning: list, by_words: list) -> list:
    """One list out of two. Each list holds page names, the best first."""
    # TODO 1: Do not add values. For each list add 1 / (60 + place) to the page, then sort by this sum.
    names = dict.fromkeys(by_meaning + by_words)
    return sorted(names, key=lambda name: -(MEANING[name] + WORDS[name]))


def shortlist(values: dict) -> list:
    """The five best pages of one search that may be used today."""
    # TODO 2: Filter by date INSIDE the search: give top(values, names) only the valid pages as names.
    #         top(...) returns the best five of these names.
    found = top(values, PAGES)
    return [name for name in found if valid(name)]


def stella_finds() -> list:
    """Both searches, then one joined list."""
    return join(shortlist(MEANING), shortlist(WORDS))[:5]


def main():
    """Shows the three lists side by side."""
    print("Lesson 33: Two lists become one")
    print("\nSam:", QUESTION)
    columns = {"by meaning": shortlist(MEANING), "by words": shortlist(WORDS), "joined": stella_finds()}
    for title, names in columns.items():
        print(f"\n{title}:")
        for place, name in enumerate(names, 1):
            print(f"   {place}. {name}")
    print("\nStella reads first:", stella_finds()[0])


if __name__ == "__main__":
    main()
