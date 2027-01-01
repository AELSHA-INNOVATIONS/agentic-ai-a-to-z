# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 16: The model proposes, the harness decides.   LangGraph, our solution.

What this file does: A guard in code stands before the refund tool, refuses bad slips, and checks what Stella claims.
How to run it:       python check.py 16 langgraph --run --solution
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
    # The price that was paid comes from the shop's own book, never from what the customer or the model says.
    order = ORDERS.get(order_id)
    if order is None:
        return "Refused: there is no such order."
    if type(amount) not in (int, float) or not amount > 0:
        return "Refused: the amount must be a number above 0."
    if amount > order["paid"]:
        return f"Refused: only {order['paid']} dollars were paid."
    if any(done == order_id for done, _ in REFUNDS):
        return "Refused: this order was refunded already."
    return ""


@wrap_tool_call
def gate(request, handler):
    """Runs before each tool. handler(request) is what really runs the tool."""
    call = request.tool_call
    # The tool is not run. The model gets the reason as the result, so it can tell the customer.
    reason = check_refund(call["args"].get("order_id"), call["args"].get("amount"))
    if reason:
        return ToolMessage(reason, tool_call_id=call["id"])
    return handler(request)


stella = create_agent(llm, tools=[refund], middleware=[gate])


def run_stella() -> str:
    """One run: the model writes the slip in SLIP."""
    return stella.invoke({"messages": [("user", message())]})["messages"][-1].text


def checked(reply: str, order_id: str) -> str:
    """Never trust "Done!". Look into the book of refunds."""
    # A sentence is not a payment. Only the book of the shop knows whether money went out.
    if "Done" in reply and not any(done == order_id for done, _ in REFUNDS):
        return "Nothing was paid. A colleague will look."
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
