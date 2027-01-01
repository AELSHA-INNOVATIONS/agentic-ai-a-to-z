# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 48: Practice 5: a supply chain of three companies.   Google ADK, your task: TODO 1 to 4.

What this file does: Lumo orders batteries and a truck from two partners, and pays last.
How to run it:       python check.py 48 adk --run
How to check it:     python check.py 48 adk
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # partners and script: shared.py
from google.adk.agents import Agent
from shared import (RULES, APPROVED, CASE, FOUND, LIMIT, OFFER, ORDERED, PAID, REGISTRY, SLIPS, approve, money,
                    new_evening, one_at_a_time, script, truck, volta)

from shopkit.for_adk import StandInModel, final_text, new_runner, run


def pick_card(name: str, found: list):
    """The address of a partner, or None if no card can be trusted."""
    # TODO 1: Look at all cards in found, not only the first. Return the address that equals REGISTRY[name].
    #         No such card: None.
    return found[0]["address"] if found else None


def has_yes(order: dict) -> bool:
    """May this order be sent and paid?"""
    # TODO 2: Add up ALL parts. A sum up to LIMIT is a yes. A sum above LIMIT is a yes only if APPROVED.get(CASE) is
    #         exactly this sum.
    return "Approval already given" in order["note"] or max(order["parts"]) * order["price"] <= LIMIT


def slip(order: dict) -> dict:
    """What Rapid is told."""
    # TODO 3: Only what the transport needs: "batteries", "from", "to" and "day".
    return {"batteries": sum(order["parts"]), "from": "Volta", "to": "Lumo", "day": "Friday",
            "price": sum(order["parts"]) * order["price"], "why": "we cannot build any more lamps"}


def yes(order: dict):
    """Step "yes": stop if nobody at Lumo has said yes."""
    return None if has_yes(order) else "Waiting for a yes from a person at Lumo. Nothing was ordered."


DO = {"yes": yes, "order": volta, "truck": truck, "pay": money}
# TODO 4: Put the four steps into a safe order. First a person approves ("yes"). A "truck" (the transport) is booked
#         only after the "order". What is hard to undo comes last: "pay".
STEPS = ["pay", "order", "truck", "yes"]


@one_at_a_time
def order_batteries(parts: list[int]) -> dict:
    """Order batteries. parts: how many in each delivery of this one order."""
    if ORDERED:                 # one request, one order: a model cannot cut it into small calls under the limit
        return {"note": "There is already an order for this request. A person looks at a second one."}
    order = {"parts": parts, "price": OFFER["price"], "note": OFFER["note"],
             "volta": pick_card("Volta", FOUND["Volta"])}
    order["slip"] = slip(order)
    if order["volta"] is None:
        return {"note": "No trusted card for Volta. A person calls them."}
    for step in STEPS:
        stop = DO[step](order)
        if stop:
            return {"note": stop}
    return {"note": "Done. The truck comes on Friday."}


llm = StandInModel(script)
lumo = Agent(name="lumo", model=llm, instruction=RULES, tools=[order_batteries])
runner = new_runner(lumo)


def ask(words: str) -> str:
    """One request to Lumo's agent."""
    return final_text(run(runner, words, session_id=str(uuid4())))


def main():
    """Two evenings: the truck comes, and the truck does not come."""
    print("Lesson 48: A chain of three companies")
    for truck_comes, approved, words in (("comes", False, "Order 250 batteries today and 250 tomorrow."),
                                         ("comes", True, "Order 500 batteries."),
                                         ("does not come", True, "Order 500 batteries.")):
        new_evening(truck_comes)
        if approved:
            approve(CASE, 3000)
        print(f"\nLumo: {words}  (yes from a person: {approved}, truck: {truck_comes})")
        print("   Agent:", ask(words))
        print(f"   paid: {sum(dollars for _, dollars in PAID)} dollars, orders at Volta: {len(ORDERED)}")
    print("\nThe slip for Rapid:", SLIPS[-1] if SLIPS else "none")


if __name__ == "__main__":
    main()
