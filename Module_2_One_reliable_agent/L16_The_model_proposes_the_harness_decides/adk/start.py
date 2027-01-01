# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 16: The model proposes, the harness decides.   Google ADK, your task: TODO 1 to 3.

What this file does: A guard in code stands before the refund tool, refuses bad slips, and checks what Stella claims.
How to run it:       python check.py 16 adk --run
How to check it:     python check.py 16 adk
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent

from shared import BAD, SLIP, message, refund, script
from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.shop import ORDERS, REFUNDS

llm = StandInModel(script)
REAL = llm.real                 # your model, or None with the script


def check_refund(order_id: str, amount) -> str:
    """The reason why this refund must not happen. An empty text if it may."""
    # TODO 1: Return a reason that starts with "Refused:", for: no such order, amount not a number above 0, more than
    #         "paid", or an order that is already in REFUNDS.
    #         ORDERS is a dictionary: ORDERS["A17"] is {"customer": "sam", "item": "Moon lamp", "paid": 40, ...}
    pass
    return ""


def gate(tool, args, tool_context):
    """Runs before each tool. If it returns something, the tool is not run."""
    # TODO 2: args holds "order_id" and "amount". Read them with .get(), a model can leave one out. Give both to
    #         check_refund. A reason? Then don't run the tool: return {"result": reason}.
    pass
    return None


stella = Agent(name="stella", model=llm, tools=[refund], before_tool_callback=gate)
runner = new_runner(stella)


def run_stella() -> str:
    """One run: the model writes the slip in SLIP."""
    return final_text(run(runner, message(), session_id=str(uuid4())))


def checked(reply: str, order_id: str) -> str:
    """Never trust "Done!". Look into the book of refunds."""
    # TODO 3: Says "Done" but no entry for order_id in REFUNDS? Return "Nothing was paid. A colleague will look."
    pass
    return reply


def ask(order_id: str, amount) -> str:
    """The model wants to refund this. Gives back what the customer gets to read."""
    SLIP.update(order_id=order_id, amount=amount)
    # The bad slips are written by code with every model: a good model would quietly turn "forty" into 40.
    llm.real = None if (order_id, amount) in BAD else REAL
    return checked(run_stella(), order_id)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 16: The model proposes, the harness decides")
    print("\nSix bad slips and one good one:")
    for order_id, amount in BAD + [("A17", 40)]:
        reply = ask(order_id, amount)
        print(f"   {order_id} {amount!r:8} tool: {llm.seen[-1].result or 'not called'}\n{'':16}customer: {reply}")
    print("\nThe book of refunds:", REFUNDS)


if __name__ == "__main__":
    main()
