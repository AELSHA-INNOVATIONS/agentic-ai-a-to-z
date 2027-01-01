# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 43: Who is the boss?   Google ADK, our solution.

What this file does: Three desks pass a case around, and a rule gives it one owner.
How to run it:       python check.py 43 adk --run --solution
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # desks and script: shared.py
from google.adk.agents import Agent
from shared import INVOICE, REFUND, RULES, script

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.real_model import no_mistake

FUSE = 50                      # model calls. It protects the exercise, it is not the repair.
WISH = []                      # the desk that the last desk wants to give the case to


def give_to(desk: str) -> str:
    """Give this customer to another desk: stella, orders or refunds."""
    WISH.append(desk)
    return "noted"


llm = StandInModel(script, most_calls=1000)
DESKS = {name: new_runner(Agent(name=name, model=llm, tools=[give_to], instruction=rules))
         for name, rules in RULES.items()}


def work(desk: str, question: str) -> str:
    """One desk looks at the question, in a new session."""
    return final_text(run(DESKS[desk], question, session_id=str(uuid4())))


def write_down(desk: str, asked: list):
    """The case remembers which desks had it."""
    asked.append(desk)


def next_desk(wish: str, asked: list) -> str:
    """Where the case goes now."""
    # Both stops matter: the first ends a circle, the second ends a long chain.
    if wish in asked or len(asked) > 2:
        return "stella"
    return wish


def handle(question: str) -> dict:
    """One case from start to end. Returns the answer, the way of the case and the number of model calls."""
    desk, asked, way, first = "stella", [], [], len(llm.seen)
    while len(llm.seen) - first < FUSE:
        way.append(desk)
        # The case came back to Stella: a person takes over.
        if desk == "stella" and "stella" in asked:
            answer = "A colleague will write your invoice, Sam. I stay your contact."
            return {"answer": answer, "way": way + ["a person"], "asked": asked, "calls": len(llm.seen) - first}
        write_down(desk, asked)
        WISH.clear()
        reply = work(desk, question)
        if not WISH:
            return {"answer": reply, "way": way, "asked": asked, "calls": len(llm.seen) - first}
        if WISH[-1] not in DESKS:                  # a model can name a desk that does not exist
            answer = "I can't find the right desk. A colleague will help you."
            return {"answer": answer, "way": way + ["a person"], "asked": asked, "calls": len(llm.seen) - first}
        desk = next_desk(WISH[-1], asked)
    return {"answer": "Stopped by the fuse.", "way": way, "asked": asked, "calls": len(llm.seen) - first}


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 43: One owner for each case")
    circle = False
    for question in (INVOICE, REFUND):
        case = handle(question)
        way = case["way"] if len(case["way"]) < 8 else case["way"][:6] + ["..."]
        print("\nSam:", question)
        print("   way of the case:", ", ".join(way))
        print("   model calls:", case["calls"])
        print("  ", case["answer"])
        circle = circle or len(set(case["way"])) < len(case["way"])
    no_mistake(circle)                          # for a real model: did a case go in a circle?


if __name__ == "__main__":
    main()
