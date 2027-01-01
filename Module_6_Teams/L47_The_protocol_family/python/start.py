# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 47: The protocol family.   Python, your task: TODO 1 to 2.

What this file does: A decision page for six protocols, and a small program that finds choices without a partner.
How to run it:       python check.py 47 --run
How to check it:     python check.py 47
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # the facts of the shop: shared.py
from shared import PARTNERS, RIGHT_PARTNER, SHOP

# Emily's page. For each protocol three boxes:
#   who stands on the other side (one of PARTNERS), does that side exist today (True or False),
#   and take it: "today", or "when ..." with the event that would change your answer.
# TODO 1: Fill in the three boxes of all six rows. Box 1: a text from PARTNERS. Box 2 (now None): True or False,
#         does this partner exist in the shop today (see SHOP in shared.py)? Box 3: "today" or "when ...".
PAGE = {
    "MCP":   ("?", None, "?"),
    "A2A":   ("?", None, "?"),
    "AG-UI": ("?", None, "?"),
    "A2UI":  ("?", None, "?"),
    "UCP":   ("?", None, "?"),
    "AP2":   ("?", None, "?"),
}

# The same page for your own work or your own day: at least two rows. Your partners, in your own words.
# TODO 2: Add at least two rows, such as "MCP": ("my calendar", True, "today"). Use the names of PAGE.
MY_PAGE = {}


def no_partner(page: dict) -> list:
    """The protocols that are taken today although nobody stands on the other side."""
    return [name for name, (partner, exists, take) in page.items() if take == "today" and exists is not True]


def against_the_facts(page: dict) -> list:
    """What on Emily's page does not fit the shop."""
    problems = []
    for name, (partner, exists, take) in page.items():
        if partner != RIGHT_PARTNER[name]:
            problems.append(f"{name}: who stands on the other side? Choose one of {', '.join(PARTNERS)}.")
        elif exists is not SHOP[partner]:
            problems.append(f"{name}: look again. Does {partner} exist in the shop today?")
        elif take != "today" and not take.startswith("when "):
            problems.append(f'{name}: write "today", or "when ..." with the event.')
        elif take != "today" and exists:
            problems.append(f"{name}: the other side is there. What are you waiting for?")
    return problems + [f"{name}: taken, but no partner yet." for name in no_partner(page)]


def show(title: str, page: dict):
    """Prints one page."""
    print(f"\n{title}")
    for name, (partner, exists, take) in page.items():
        there = {True: "there", False: "not there", None: "?"}[exists]
        print(f"   {name:6} {partner:22} {there:10} {take}")


def main():
    """Prints both pages and what the program finds."""
    print("Lesson 47: Six protocols, one decision page")
    show("Emily's page:", PAGE)
    problems = against_the_facts(PAGE)
    print(f"   Taken today: {sum(take == 'today' for _, _, take in PAGE.values())} of {len(PAGE)}")
    for line in problems or ["Everything fits the facts of the shop."]:
        print("  ", line)
    show("My page:", MY_PAGE)
    print("   Choices without a partner:", ", ".join(no_partner(MY_PAGE)) or "none")


if __name__ == "__main__":
    main()
