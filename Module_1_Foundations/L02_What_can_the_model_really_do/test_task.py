# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L02 trains: a model picks what fits; whether it is true, only our own code can check."""
import random

from shopkit.checks import check, equal

WORKS_NOW = "Your code catches order Z99 before anybody pays for it."
GOOD = {"order": "A17", "bought_on": "2027-03-01", "wish": "refund"}


@check("One ticket draws one token",
       hint="TODO 1: start with a sum of 0. For each token, add its chance, then compare the sum with the ticket.")
def ticket(task):
    for number, token in ((0.0, "30"), (0.49, "30"), (0.51, "14"), (0.84, "14"), (0.86, "60"), (0.99, "90")):
        equal(task.pick({"30": 0.50, "14": 0.35, "60": 0.10, "90": 0.05}, number), token, f"the token for ticket {number}")


@check("In many chats, each token comes about as often as its chance says",
       hint="TODO 1: always taking the likeliest token gives one answer only. Use the ticket.")
def many_chats(task):
    hat = random.Random(1)
    drawn = [task.pick({"yes": 0.7, "no": 0.3}, hat.random()) for _ in range(2000)]
    share = drawn.count("no") / len(drawn)
    assert 0.25 < share < 0.35, f'"no" has a chance of 30%, but it came in {share:.0%} of the chats'


@check("The 31st of April is stopped",
       hint="TODO 2: put date.fromisoformat(day) into try, and return False in except ValueError.")
def calendar(task):
    equal(task.check_form({**GOOD, "bought_on": "2027-04-31"}), "ask Sam: there is no such day")
    equal(task.can_exist("2028-02-29"), True, "can_exist for the 29th of February 2028")


@check("A form with an empty box goes back to Sam",
       hint='TODO 3: form.values() gives you all boxes. Is "unknown" one of them?')
def complete(task):
    equal(task.check_form({**GOOD, "order": "unknown"}), "ask Sam: something is missing")
    equal(task.check_form({**GOOD, "wish": "unknown"}), "ask Sam: something is missing")


@check("Order Z99 is stopped, order A17 goes on",
       hint="TODO 4: ORDERS is the order book. `in` tells you whether a number is in it.")
def true_here(task):
    equal(task.check_form({**GOOD, "order": "Z99"}), "ask Sam: there is no such order")
    equal(task.check_form(GOOD), "go on")
