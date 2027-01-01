# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Twenty short sources about two bulbs, X200 and X300, and the scripted helpers. All invented."""
from shopkit.model import call_tool, call_tools, say

TESTS = [f"test report {n}" for n in range(1, 9)]
PRICES = [f"price list {n}" for n in range(1, 7)]
SAFETY = [f"safety page {n}" for n in range(1, 7)]
SOURCES = TESTS + PRICES + SAFETY
QUESTION = "Which LED bulb should the shop sell next year?"


# A real model gets these rules for a helper: the writer can count a source only if its line names it.
RULES = ("Read every source of your work order with read_page. Then answer with one line for each source that you "
         "could read. For example: The box holds six bulbs (packing note 2, 2026-01-05). Say what the source "
         "says, then its "
         "name and date in brackets. Nothing else.")


def read_page(source: str) -> dict:
    """Open one source and give back its fact and its date."""
    if source not in SOURCES:                       # a real model can write a name wrong
        return {"error": "No source has this name. Copy the name from your work order."}
    number = int(source.split()[-1])
    if source in PRICES:
        raise ConnectionError("the price site does not answer")
    if source in TESTS:
        fact = f"{'X200' if number % 2 else 'X300'} ran {800 + 100 * number} hours without a flicker"
    else:
        fact = f"no recall notice for batch {number}"
    return {"fact": fact, "source": source, "date": f"2026-0{number}-15"}


def script(talk):
    """This script plays every helper: it reads the sources of its work order, then it lists what they say."""
    if talk.result is None:
        sources = talk.question.split(": ")[1].split("; ")
        return call_tools(*[call_tool("read_page", source=source) for source in sources])
    return say("\n".join(f"{r['fact']} ({r['source']}, {r['date']})" for r in talk.results("read_page")))


def work_order(sources: list) -> str:
    """The order for one helper, as text."""
    return "Read these sources: " + "; ".join(sources)


def covered(orders: dict) -> int:
    """How many of the sources stand on a work order?"""
    return len({source for sources in orders.values() for source in sources})
