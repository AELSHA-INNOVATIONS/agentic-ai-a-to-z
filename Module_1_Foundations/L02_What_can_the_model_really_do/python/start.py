# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 2: What can the model really do?   Your task: TODO 1 to 4.

What this file does: a tiny toy model picks tokens by chance, and our code checks the forms it fills in.
How to run it:       python check.py 2 --run
How to check it:     python check.py 2
"""
import random
import sys
from datetime import date
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from shopkit.shop import ORDERS

# A tiny toy model: for each place in the text, the tokens that fit there, with their chances.
# It knows what order numbers LOOK like. It has never seen the order book of the shop.
AFTER_WITHIN = {"30": 0.50, "14": 0.35, "60": 0.10, "90": 0.05}
FIRST_HALF = {"A": 0.40, "B": 0.30, "Z": 0.30}
SECOND_HALF = {"17": 0.40, "20": 0.30, "99": 0.30}


def pick(chances: dict, ticket: float) -> str:
    """Draw one token. ticket is a number from 0 up to 1, like a ticket from a hat."""
    # TODO 1: Add up the chances, one token after the other. Return the first token where the sum is above the ticket.
    return max(chances, key=chances.get)      # for now: always the likeliest token


def can_exist(day: str) -> bool:
    """Is this a real day? The pattern can be right while the day is not in any calendar."""
    # TODO 2: Return False if date.fromisoformat(day) raises a ValueError.
    return True


def check_form(form: dict) -> str:
    """Three questions to every form."""
    # 1. Is it complete?
    # TODO 3: If one of the values is "unknown", return "ask Sam: something is missing".

    # 2. Can it exist?
    if not can_exist(form["bought_on"]):
        return "ask Sam: there is no such day"
    # 3. Is it true here?
    # TODO 4: If form["order"] is not in ORDERS, return "ask Sam: there is no such order".

    return "go on"


def invent_order(hat) -> str:
    """The form demands an order number, but Sam gave none. The model fills the box anyway."""
    return pick(FIRST_HALF, hat.random()) + pick(SECOND_HALF, hat.random())


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 2: What can the model really do?")
    hat = random.Random(269)       # a fixed start, so that you see the same tickets as we do
    print("\nSam asks the same question in ten new chats. Yes, within ... days:")
    print("  ", *[pick(AFTER_WITHIN, hat.random()) for _ in range(10)])

    print("\nThe model fills in forms. What does our code say?")
    forms = [{"order": "A17", "bought_on": "2027-03-01", "wish": "refund"},
             {"order": "unknown", "bought_on": "2027-03-01", "wish": "refund"},
             {"order": "A17", "bought_on": "2027-04-31", "wish": "refund"},
             {"order": "Z99", "bought_on": "2027-03-01", "wish": "refund"}]
    for form in forms:
        print(f"   order {form['order']:8} bought on {form['bought_on']}  ->  {check_form(form)}")

    made_up = [invent_order(hat) for _ in range(8)]
    print("\nEight order numbers that the toy model made up. All of them look right:")
    print("  ", *made_up)
    print("   really in the order book:", sum(order in ORDERS for order in made_up), "of 8")


if __name__ == "__main__":
    main()
