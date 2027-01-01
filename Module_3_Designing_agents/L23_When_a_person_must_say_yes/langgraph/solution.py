# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 23: When a person must say yes.   LangGraph, our solution.

What this file does: Stella prepares a refund, waits for Emily, and pays only after a clear yes.
How to run it:       python check.py 23 langgraph --run --solution
"""
import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command, interrupt

from shopkit.for_langgraph import StandInModel
from shopkit.model import call_tool, say
from shopkit.shop import REFUNDS, pay


# A real model gets these rules. Without them it may ask for Emily in words, and then nothing is ever paid.
RULES = ("You are Stella of a lamp shop. For a refund, always call the tool refund at once, with any amount. The tool "
         "asks Emily by itself when it must, so never ask for her yes yourself. The result of the tool is final: tell "
         "it to the customer in one short sentence.")


def script(talk):
    """This script plays the model: it asks for the refund, then it repeats what came back."""
    if talk.result is None:
        order_id, amount = re.search(r"refund (\w+), ([\d.]+)", talk.question).groups()
        return call_tool("refund", order_id=order_id, amount=float(amount))
    return say(talk.result if isinstance(talk.result, str) else "Emily said no. Nothing was paid.")


def needs_emily(order_id: str, amount: float) -> bool:
    """The rule of the shop: over 50 dollars, Emily decides."""
    # A rule in code, not in the prompt: the model cannot talk its way around it.
    return amount > 50


def refund(order_id: str, amount: float) -> str:
    """Refund an order. Over 50 dollars, Emily decides."""
    # The question stands BEFORE the payment. After the answer, this function starts again from its first line.
    if needs_emily(order_id, amount):
        yes = interrupt({"order_id": order_id, "amount": amount})
        if yes is not True:
            return "Emily said no. Nothing was paid."
    return pay(order_id, amount)


llm = StandInModel(script)
stella = create_agent(llm, tools=[refund], system_prompt=RULES, checkpointer=InMemorySaver())


def bookmark(order_id):
    """The name under which the paused run is saved."""
    return {"configurable": {"thread_id": order_id}}


def ask(order_id, amount):
    """A customer asks for money. Returns Stella's answer, or the question on Emily's screen."""
    out = stella.invoke({"messages": [("user", f"Please refund {order_id}, {amount} dollars.")]}, bookmark(order_id))
    if "__interrupt__" in out:
        slip = out["__interrupt__"][0].value
        return f"Waiting for Emily: refund {slip['order_id']}, {slip['amount']:g} dollars?"
    return out["messages"][-1].text


def emily(order_id, answer):
    """What came back from Emily: "yes", "no", or None if she has not answered."""
    if not stella.get_state(bookmark(order_id)).interrupts:
        return "There is no open question."
    # Silence is never a yes, and it is no "no" either. The run is saved, so it can wait.
    if answer not in ("yes", "no"):
        return "Still waiting. Emily gets a reminder."
    out = stella.invoke(Command(resume=(answer == "yes")), bookmark(order_id))
    return out["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 23: When a person must say yes")
    print("\nSam wants 40 dollars back for A17.")
    print("  ", ask("A17", 40))
    print("\nAna wants 60 dollars back for B20. Emily is on a train.")
    print("  ", ask("B20", 60))
    print("   paid out so far:", REFUNDS)
    print("\nTwo days later. No answer from Emily.")
    print("  ", emily("B20", None))
    print("   paid out so far:", REFUNDS)
    print("\nThe train arrives. Emily says yes.")
    print("  ", emily("B20", "yes"))
    print("   paid out so far:", REFUNDS)


if __name__ == "__main__":
    main()
