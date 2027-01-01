# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 2: What can the model really do?   Our solution.

What this file does: a tiny toy model picks tokens by chance, and our code checks the forms it fills in.
How to run it:       python check.py 2 --run --solution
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
    # A token with a chance of 0.50 owns half of all tickets, so it wins half of the time.
    # Nothing in here asks whether the token is TRUE. That is the point of this lesson.
    total = 0.0
    for token, chance in chances.items():
        total += chance
        if ticket < total:
            return token
    return token                 # rounding can leave a tiny gap at the very end


def can_exist(day: str) -> bool:
    """Is this a real day? The pattern can be right while the day is not in any calendar."""
    try:
        date.fromisoformat(day)
    except ValueError:
        return False
    return True


def check_form(form: dict) -> str:
    """Three questions to every form. The order matters: from cheap to expensive."""
    # 1. Is it complete? "unknown" is an honest answer, so we ask the customer.
    if "unknown" in form.values():
        return "ask Sam: something is missing"
    # 2. Can it exist? A calendar is enough for this, no shop system needed.
    if not can_exist(form["bought_on"]):
        return "ask Sam: there is no such day"
    # 3. Is it true here? Only the real system knows.
    if form["order"] not in ORDERS:
        return "ask Sam: there is no such order"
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
