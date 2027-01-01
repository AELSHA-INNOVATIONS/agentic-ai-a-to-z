# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 16: The model proposes, the harness decides.   LangGraph, your task: TODO 1 to 3.

What this file does: A guard in code stands before the refund tool, refuses bad slips, and checks what Stella claims.
How to run it:       python check.py 16 langgraph --run
How to check it:     python check.py 16 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain_core.messages import ToolMessage

from shared import BAD, SLIP, message, refund, script
from shopkit.for_langgraph import StandInModel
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


@wrap_tool_call
def gate(request, handler):
    """Runs before each tool. handler(request) is what really runs the tool."""
    call = request.tool_call
    # TODO 2: call["args"] holds "order_id" and "amount". Read them with .get(), a model can leave one out. Give
    #         both to check_refund. A reason? Then don't run the tool: return ToolMessage(reason,
    #         tool_call_id=call["id"]).
    pass
    return handler(request)


stella = create_agent(llm, tools=[refund], middleware=[gate])


def run_stella() -> str:
    """One run: the model writes the slip in SLIP."""
    return stella.invoke({"messages": [("user", message())]})["messages"][-1].text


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
