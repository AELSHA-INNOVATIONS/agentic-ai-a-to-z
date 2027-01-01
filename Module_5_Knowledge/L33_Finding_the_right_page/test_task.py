# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L33 trains: join two result lists by place, and filter inside the search."""
import sys
from pathlib import Path

from shopkit.checks import check, equal

sys.path.append(str(Path(__file__).resolve().parent))
from shared import MEANING, WORDS, valid

WORKS_NOW = "Stella finds the X200 by joining meaning and words."
PLACES = "TODO 1: enumerate(found, 1) gives you the place of each page. A page in both lists collects twice."


@check("A page that is good in both lists beats a page that is first in only one", hint=PLACES)
def both_beats_one(task):
    got = task.join(["Warm light at home", "Bulb X200, data page"], ["Bulb X200, box label", "Bulb X200, data page"])
    equal(got[0], "Bulb X200, data page", "the first page")


@check("An old page never takes a place on a shortlist",
       hint="TODO 2: look at what top(...) gets. Which names should it search?")
def filter_first(task):
    for values in (MEANING, WORDS):
        found = task.shortlist(values)
        equal([name for name in found if not valid(name)], [], "the old pages on the shortlist")
        equal(len(found), 5, "the number of pages on the shortlist")


@check("The page of the X200 is in place 1", hint=PLACES + " TODO 2: and filter before the search.")
def x200_first(task):
    equal(task.stella_finds()[0], "Bulb X200, data page", "the first page")
