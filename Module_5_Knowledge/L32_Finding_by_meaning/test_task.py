# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L32 trains: find the page by meaning, name it, and say so when the near page has no answer."""
import sys
from pathlib import Path

from shopkit.checks import check, equal

sys.path.append(str(Path(__file__).resolve().parent))
from shared import BULB, PAGES, SHADE

WORKS_NOW = "Stella finds the warranty page by meaning and names it."


@check("For the dead bulb, the warranty page comes first",
       hint="TODO 1: sorted(...) with a key that gives the nearness, and the biggest value first.")
def first_page(task):
    equal(task.ranking(BULB), ["warranty, page 7", "returns, page 4", "delivery, page 2"], "the order of the pages")


@check("The search brings the text together with its page name",
       hint="TODO 2: a dict with the two keys page and text.")
def name_travels(task):
    found = task.search_rules(BULB)
    equal(found.get("text"), PAGES.get(found.get("page"), "no page name"), "the text of the named page")


@check("Sam gets 2 years, and the page", hint="TODO 1 and 2: the right page first, and it must reach the model.")
def answer(task):
    equal(task.ask(BULB), "2 years. Source: warranty, page 7.")


@check("A near page without the answer: no source, nothing invented",
       hint='TODO 3: look at the reply before you add the source. What does "NOT ON THE PAGE" mean?')
def honest(task):
    equal(task.ask(SHADE), "No page says that.")
