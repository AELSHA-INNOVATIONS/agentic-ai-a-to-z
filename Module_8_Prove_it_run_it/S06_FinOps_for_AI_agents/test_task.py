# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""S06 trains: label every case, price every kind of token, add up by label, and hold money before the call."""
from shopkit.checks import check, equal

WORKS_NOW = "Every dollar has a name beside it, and a purse closes in time."


@check("Every record carries customer, feature and environment", hint="TODO 1: a dict with three keys.")
def labels(task):
    for record in task.december():
        assert {"customer", "feature", "environment"} <= set(record), "a record has no label"


@check("One order case costs 4.4 cents and one card 8 cents",
       hint="TODO 2: cached tokens are part of the input, and thinking is part of what you pay.")
def prices(task):
    order = {"input": 30_000, "cached": 20_000, "written": 2_000, "thinking": 0}
    card = {"input": 5_000, "cached": 0, "written": 500, "thinking": 6_500}
    equal((round(task.price(order), 3), round(task.price(card), 3)), (0.044, 0.08), "the two prices")


@check("The bill adds up to 564 dollars, and our own tests eat 396",
       hint="TODO 3 (and 1, 2): one entry for each value of the label.")
def total(task):
    by = task.bill(task.december(), "customer")
    equal(by, {"lamps": 44.0, "bikes": 22.0, "flowers": 102.0, "our own tests": 396.0}, "the bill by customer")
    equal(round(sum(by.values()), 2), 564.0, "the total")


@check("Twenty calls at once: five start, and the budget holds",
       hint="TODO 4: what you hold counts like money that is spent.")
def purse(task):
    equal(task.rush(), 5, "the calls that started")
    equal(round(task.PURSES["card texts"].spent, 2), 499.9, "spent")


@check("An empty card purse gives the honest sentence, and orders go on",
       hint="TODO 4: each feature has its own purse.")
def honest(task):
    task.new_month()
    task.PURSES["card texts"].spent = 500
    equal(task.ask("flowers", "card texts"), "No more card texts today. Your orders still work.")
    equal(task.ask("flowers", "orders"), "Your order comes on Monday.")
