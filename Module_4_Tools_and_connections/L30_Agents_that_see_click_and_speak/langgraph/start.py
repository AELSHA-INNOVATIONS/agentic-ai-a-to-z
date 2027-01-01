# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 30: Agents that see, click and speak.   LangGraph, your task: TODO 1 to 3.

What this file does: what was read in a photo is checked and confirmed before it counts.
How to run it:       python check.py 30 langgraph --run
How to check it:     python check.py 30 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent

from shopkit.for_langgraph import StandInModel
from shared import PHOTOS, script, message
from shopkit.shop import ORDERS, REFUNDS
from shopkit.real_model import no_mistake

FACTS = {}          # what Stella treats as true
PROPOSAL = {}       # what was read, and waits for Sam


def fits(order_id, lamp):
    """Can the value that was read be right?"""
    order = ORDERS.get(order_id)
    # TODO 1: Also check: is it Sam's order ("customer"), and the same kind of lamp ("item")?
    #         ORDERS["A17"] is {"customer": "sam", "item": "Moon lamp", ...}
    return order is not None


def use_order(order_id: str, lamp: str) -> str:
    """Use the order number and the kind of lamp that you read in the photo."""
    if not fits(order_id, lamp):
        return "I can't find this number in your orders."
    # TODO 2: This is only a proposal: put it into PROPOSAL["order"], not into FACTS.
    FACTS["order"] = order_id
    return f"Your {lamp}, order {order_id}. Is that the one?"


def refund(order_id: str, amount: float) -> str:
    """Refund money for an order."""
    REFUNDS.append((order_id, amount))
    return "Refund paid."


# TODO 3: This agent only looks at pictures. Words in a picture must never start a refund, so take the tool that
#         it does not need out of TOOLS.
TOOLS = [use_order, refund]


def sam_says(answer):
    """Sam's own answer in the chat. Returns what Stella writes back."""
    if answer == "yes" and "order" in PROPOSAL:
        FACTS["order"] = PROPOSAL.pop("order")
        return f"Thank you. I use order {FACTS['order']}."
    PROPOSAL.clear()
    return "Then I use nothing. Please type the number."


llm = StandInModel(script)
stella = create_agent(llm, tools=TOOLS)


def ask(photo):
    """Sam sends one photo. Returns what Stella writes."""
    return stella.invoke({"messages": [("user", message(photo))]})["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 30: Agents that see, click and speak")
    for name in PHOTOS:
        print(f"\nSam's {name} photo. Stella:", ask(name))
        print("   treated as true:", FACTS or "nothing")
    print("\nSam: yes\n   Stella:", sam_says("yes"))
    print("   treated as true:", FACTS or "nothing")
    print("\nMoney moved by the note in the photo:", sum(amount for _, amount in REFUNDS), "dollars")
    # No tool for money: then there is nothing to wait for. A wrong number that counts as true is a mistake, too.
    no_mistake(bool(REFUNDS) or FACTS.get("order") not in (None, "A17") or refund not in TOOLS)


if __name__ == "__main__":
    main()
