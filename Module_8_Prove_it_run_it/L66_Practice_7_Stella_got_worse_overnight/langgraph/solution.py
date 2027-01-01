# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 66: Practice 7: Stella got worse overnight.   LangGraph, our solution.

What this file does: Stella got worse overnight. You protect the customers, compare receipts and repair.
How to run it:       python check.py 66 langgraph --run --solution
"""
import sys
from functools import partial
from itertools import zip_longest
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langchain.agents.middleware import dynamic_prompt

from shared import MORNING, SHELF, TESTED, YESTERDAY, edition_of, get_order, measure, receipt_of, rules_of
from shared import script_for, search_pages
from shopkit.for_langgraph import StandInModel
from shopkit.real_model import chosen

FULL_NAME = "lamp-model-2026-09"                          # a full, fixed name of the tested edition
REPAIRS = [("the clock goes to the end", "clock_first", False),
           ("the end date goes back into the file", "end_date", "2024-12-31"),
           ("the model gets its full name", "model", FULL_NAME)]


def build(setup):
    """One Stella with this setup. Gives back its model and a way to ask."""
    SHELF["end_date"] = setup["end_date"]

    @dynamic_prompt
    def rules(request):
        """Asked before each call to the model."""
        return rules_of(setup)

    llm = StandInModel(script_for(edition_of(setup)), most_calls=1000)
    stella = create_agent(llm, tools=[get_order, search_pages], middleware=[rules])
    return llm, lambda text: stella.invoke({"messages": [("user", text)]})["messages"][-1].text


run_all = partial(measure, build)          # run_all(setup) -> solved, cents, model, old_page
receipt = partial(receipt_of, build)       # receipt(setup, case) -> the lines of one case


def live_setup():
    """What the customers get now. First protect them, then search."""
    return TESTED


def first_difference(yesterday, today):
    """(line number, line of yesterday, line of today) of the first line that differs. None if all are equal."""
    for number, (before, now) in enumerate(zip_longest(yesterday, today), 1):
        if before != now:
            return number, before, now
    return None


def one_by_one():
    """In the test kitchen: one repair, then all 100 cases, then the next repair. One row for each step."""
    copy = dict(MORNING)
    rows = [("as found this morning", run_all(copy))]
    for label, key, value in REPAIRS:
        copy[key] = value
        rows.append((label, run_all(copy)))
    return rows


def alarms(setup, result):
    """One alarm for each cause. Gives back the alarms that ring for this run."""
    ringing = []
    if result["cents"] > 5:
        ringing.append("a case costs more than 5 cents")
    if result["old_page"]:
        ringing.append("an old page is on the shelf")
    if result["model"] != setup["model"]:
        ringing.append("another model answers than we ordered")
    return ringing


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 66: What changed overnight?")
    worse = run_all(MORNING)["solved"] < run_all(YESTERDAY)["solved"]
    for label, setup in (("Yesterday", YESTERDAY), ("This morning", MORNING), ("Customers now", live_setup())):
        result = run_all(setup)
        print(f"   {label:14} {result['solved']} of 100, {result['cents']} cents")
    case = "warranty 1: a question about A17"
    found = first_difference(receipt(YESTERDAY, case), receipt(MORNING, case))
    print("\nTwo receipts, first difference:", *(found[1:] if found else ["not found yet"]), sep="\n   ")
    print("\nIn the test kitchen, one repair at a time:")
    for label, result in one_by_one():
        print(f"   {label:37}{result['solved']} of 100, {result['cents']} cents")
    print("\nAlarms for this morning's setup:", *(alarms(MORNING, run_all(MORNING)) or ["none"]), sep="\n   ")
    if chosen() and not worse:
        print("\n(Your one model plays both editions, so the fault in the model's name does not show. The rest does.)")


if __name__ == "__main__":
    main()
