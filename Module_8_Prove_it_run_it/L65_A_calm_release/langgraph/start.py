# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 65: A calm release.   LangGraph, your task: TODO 1 to 4.

What this file does: version 12 of Stella tries itself on real cases, without moving money twice.
How to run it:       python check.py 65 langgraph --run
How to check it:     python check.py 65 langgraph
"""
import sys
from random import random
from hashlib import sha256
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent

from shared import CASES, NEXT_STEP, PAID, REFUND, SENT, WOULD, case, dollars, get_order, script_for
from shopkit.for_langgraph import StandInModel

SETTINGS = {"share": 10}       # how many customers in 100 get version 12


def refund_tool(version, shadow):
    """Builds the refund tool for one run. In the shadow it prepares everything, and moves nothing."""
    def request_refund(order_id: str) -> str:
        """Refund one order. The shop knows the amount."""
        # TODO 1: In the shadow, only write into WOULD (version, order, dollars) and return "Refund paid."
        PAID.append((version, order_id, dollars(order_id)))
        return "Refund paid."
    return request_refund


def answer_of(version, one, shadow=False):
    """One version answers one case."""
    tools = [get_order, refund_tool(version, shadow)]
    agent = create_agent(StandInModel(script_for(version, one)), tools=tools)
    return agent.invoke({"messages": [("user", one["text"])]})["messages"][-1].text


def run_day():
    """Version 11 serves the ten cases. Version 12 works on the same ten in the shadow."""
    old = [answer_of("11", one) for one in CASES]
    new = [answer_of("12", one, shadow=True) for one in CASES]
    return old, new


def compare(old, new):
    """The numbers of the cases where version 11 gave a next step, and version 12 does not."""
    def has_next_step(answer):
        """Does the answer say what comes next?"""
        return any(word in answer for word in NEXT_STEP)
    # TODO 2: Return the numbers (from 1) of the cases where only the answer of version 11 has a next step.
    return []


def version_for(customer):
    """The same name always gives the same number from 0 to 99. So a customer does not jump between versions."""
    # TODO 3: This throws dice each time. Make number from the customer's name (customer) instead:
    #         int(sha256(...).hexdigest(), 16) % 100
    number = random() * 100
    return "12" if number < SETTINGS["share"] else "11"


def serve(customer):
    """A real customer of the trial asks for a refund. The version decides who answers."""
    order = f"D{int(customer.split()[1]) % 100:02}"          # customer 7 has the order D07
    return answer_of(version_for(customer), case(REFUND, order, SENT, "Done."))


def go_back():
    """One line sends everybody to version 11 again. What version 12 has paid stays paid, so we list it."""
    # TODO 4: Set the share to 0. Then return the payments in PAID that version "12" made. Only return them: going
    #         back pays nothing and takes nothing back.
    return []


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 65: Version twelve in the shadow")
    old, new = run_day()
    print("\nTen cases. Version 11 serves, version 12 works in the shadow.")
    print("Paid by version 11:", sum(e for v, _, e in PAID if v == "11"), "dollars")
    print("Paid by version 12 in the shadow:", sum(e for v, _, e in PAID if v == "12"), "dollars")
    for number in compare(old, new):
        print(f"   case {number:2}: 11 says {old[number - 1]!r}, 12 says {new[number - 1]!r}")
    people = [f"customer {n}" for n in range(1, 101)]
    for person in people:
        serve(person)
    print("\nTrial: customers on version 12:", sum(version_for(p) == "12" for p in people), "of 100")
    stays = go_back()
    print("After going back:", sum(version_for(p) == "12" for p in people), "of 100")
    print(f"Still done by version 12: {len(stays)} payments, {sum(e for _, _, e in stays)} dollars")


if __name__ == "__main__":
    main()
