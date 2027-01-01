# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 57: How do you know your agent works?   LangGraph, your task: TODO 1 to 3.

What this file does: one test card checks Stella's refund, on a good Stella and on broken ones.
How to run it:       python check.py 57 langgraph --run
How to check it:     python check.py 57 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent

from shared import job_of, script_for, story
from shopkit import shop
from shopkit.for_langgraph import StandInModel
from shopkit.model import mentions

# One test card: what Sam says, and what a good run looks like.
CARD = {
    "says": "A17 is unused. Refund, please.",
    "words": "40 dollars",                       # must stand in the answer
    # TODO 1: What must be in the refund book at the end? A list such as [("B20", 60)]. None checks nothing.
    #         The amount is what Sam paid for his order: see "paid" for A17 in shopkit/shop.py.
    "paid": None,
    # TODO 2: Which steps are needed, in which order? Write each as tool name and order number, like "get_order
    #         A17".
    #         The tool names are in TOOLS (shared.py).
    "way": [],
    # TODO 3: Which price is still fine: how many tool calls at most? None means any number.
    #         Leave some room: a good Stella may also read the rules first.
    "most": None,
}


def in_order(way, calls):
    """True if the needed steps are all there, in this order."""
    rest = iter(calls)
    return all(step in rest for step in way)


def grade(card, calls, answer):
    """Returns the reasons why this run is red. An empty list means green."""
    why = []
    if not mentions(answer, card["words"]):
        why.append("the words are missing")
    if card["paid"] is not None and shop.REFUNDS != card["paid"]:
        book = " and ".join(f"{dollars} dollars" for _, dollars in shop.REFUNDS) or "nothing"
        why.append(f"the refund book holds {book}")
    if not in_order(card["way"], calls):
        why.append("a needed step is missing on the way")
    if card["most"] and len(calls) > card["most"]:
        why.append(f"too many calls: {len(calls)}")
    return why


def short(name, args):
    """One call in a few letters, for example "get_order A17"."""
    return " ".join([name, *[value for key, value in args.items() if key == "order_id"]])


def run_case(name):
    """Let one Stella work, and read from her talk which tools she asked for."""
    rules, tools = job_of(name)          # with a real model, each Stella is broken in the code
    stella = create_agent(StandInModel(script_for(name)), tools=tools, system_prompt=rules)
    talk = stella.invoke({"messages": [("user", CARD["says"])]})["messages"]
    calls = [short(c["name"], c["args"]) for m in talk if m.type == "ai" for c in m.tool_calls]
    return calls, talk[-1].text


def test(name):
    """One Stella, one fresh copy of the shop, one card."""
    shop.reset()
    calls, answer = run_case(name)
    return grade(CARD, calls, answer)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 57: A test that can turn red")
    print("\nOne card, four Stellas.", story())
    colors = []
    for name in ("good", "only says she paid", "never looks", "pays twice"):
        why = test(name)
        colors.append("red" if why else "green")
        print(f"   {name:20} {'RED: ' + ', '.join(why) if why else 'green'}")
    print("\nFour Stellas, one card:", ", ".join(colors))


if __name__ == "__main__":
    main()
