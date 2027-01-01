# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""S09 trains: change one seat at a time, count the price per solved case, and send hard cases up by a rule."""
import sys

from shopkit.checks import check, equal

WORKS_NOW = "Each seat has its own model, and a rule in code calls the strong one only when it is needed."


def shared():
    """The shared.py of this lesson, as your file loaded it."""
    return sys.modules["shared"]


@check("One seat changes, and the others stay", hint="TODO 1: ALL_BIG | {...} makes a changed copy.")
def seat(task):
    equal(task.one_seat("writer", "small"), {"lead": "big", "orders": "big", "writer": "small", "strong": "big"},
          "the team")


@check("Your registry names the mixed team, with a reason for each seat", hint="TODO 2: model and reason, in pairs.")
def registry(task):
    equal(task.seats(), {"lead": "big", "orders": "small", "writer": "middle", "strong": "big"}, "the seats")
    equal([role for role, (_, why) in task.REGISTRY.items() if not why.strip()], [], "the seats without a reason")


@check("Each helper runs on its own seat, none on the leader's by accident",
       hint="TODO 2: look at the line that builds the orders helper in team().")
def own_model(task):
    mixed = {"lead": "big", "orders": "small", "writer": "middle", "strong": "big"}
    equal(shared().wrong_seats(task.ask, mixed), [], "the wrong seats")


@check("The rule sees a forgotten order", hint="TODO 3: <= asks if one set is inside another.")
def rule(task):
    equal(task.complete("Where are A17 and A03?", {"A17"}), False, "complete with A03 missing")
    equal(task.complete("Where are A17 and A03?", {"A17", "A03"}), True, "complete with both")


@check("Your team solves all 20 cases", hint="TODO 2: orders small, writer middle, the leader stays big.")
def mixed(task):
    row = shared().score(lambda q: task.ask(q, task.seats()))
    equal((row["solved"], round(row["bill"], 2)), (20, 1.03), "(solved, bill)")


@check("Small leader first: all 20 solved, and the bill is below 30 cents",
       hint="TODO 3 and 4: ask the strong model only when the rule says no.")
def cascade(task):
    models = {"lead": "small", "orders": "small", "writer": "middle", "strong": "big"}
    row = shared().score(lambda q: task.ask(q, models, cascade=True))
    equal((row["solved"], row["went_up"]), (20, 6), "(solved, cases that went up)")
    equal(row["bill"] < 0.30, True, f"a bill below 30 cents (it is {row['bill']:.2f} dollars)")
