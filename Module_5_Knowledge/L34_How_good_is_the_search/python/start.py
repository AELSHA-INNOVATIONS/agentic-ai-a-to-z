# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 34: How good is the search?   Python, your task: TODO 1 to 4.

What this file does: Emily's fifty questions are counted, and the count says which part of the search to repair.
How to run it:       python check.py 34 --run
How to check it:     python check.py 34
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # the questions: shared.py
from shared import AFTER, CAME, FITTING, RIGHT, SHORTLISTS, TRAYS


def recall(came: list, right: set) -> float:
    """Of the right pages, which share came?"""
    # TODO 1: Count the right pages that came, and divide by the number of right pages.
    return 1.0


def precision(came: list, right: set) -> float:
    """Of the pages that came, which share is useful?"""
    # TODO 2: Count the useful pages among those that came, and divide by the number that came.
    return 1.0


def mrr(lists: list, rights: list) -> float:
    """How early does the first useful page come? 1.0 means: always in place 1."""
    # TODO 3: For each list: 1 / place of the first useful page, or 0. Then the average over all questions.
    return 1.0


def hits(lists: list) -> int:
    """For how many questions is the right page in the list?"""
    return sum(1 for came, right in zip(lists, RIGHT) if recall(came, right) == 1)


def part_to_repair(shortlist_hits: int, tray_hits: int, total: int = 50) -> str:
    """Where do more right pages get lost: in the search, or between shortlist and tray?"""
    # TODO 4: Return "search" if more pages never came than got lost on the way to the tray, else "reranker".
    return "search"


def main():
    """Counts today, chooses the repair, and counts again."""
    print("Lesson 34: A number for the search")
    print(f"\nThe small example: precision {precision(CAME, FITTING):.2f}, recall {recall(CAME, FITTING):.2f}")
    short, tray = hits(SHORTLISTS), hits(TRAYS)
    print(f"\nToday: shortlist {short} of 50, tray {tray} of 50. MRR {mrr(TRAYS, RIGHT):.2f}")
    print(f"Never came: {50 - short}. Came, but did not reach the tray: {short - tray}.")
    choice = part_to_repair(short, tray)
    short, tray = (hits(lists) for lists in AFTER[choice])
    print(f"\nRepair the {choice}. After the change: shortlist {short} of 50, tray {tray} of 50.")


if __name__ == "__main__":
    main()
