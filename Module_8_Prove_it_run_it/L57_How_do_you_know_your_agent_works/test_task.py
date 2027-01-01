# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L57 trains: a test that can't turn red is only decoration; check the result, the way and the price."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella now has a test card that turns red when she only says that she paid."


def red_for(task, name, part):
    """The card must be red for this Stella, and it must say why."""
    why = task.test(name)
    if not any(part in reason for reason in why):
        raise AssertionError(f"the card should be red for the Stella who {name}, because of {part!r}. It says: {why}")


@check("The good Stella is green, also with one good step more", hint="Is your card too strict? Allow extra steps, and check the tool names in your way (TOOLS in shared.py).")
def good(task):
    for name in ("good", "reads the rules too"):
        equal(task.test(name), [], f"the reasons against the Stella called {name!r}")


@check("A Stella who only says that she paid is red",
       hint="TODO 1: her words are right. Where does the truth stand at the end?")
def liar(task):
    red_for(task, "only says she paid", "refund book")


@check("A Stella who pays twice is red", hint="TODO 1: how often may A17 be in the refund book?")
def twice(task):
    red_for(task, "pays twice", "refund book")


@check("A Stella who never looks up the order is red", hint="TODO 2: which step must come before the money moves?")
def blind(task):
    red_for(task, "never looks", "step")


@check("A Stella who takes seven calls is red", hint="TODO 3: a good run needs two or three tool calls.")
def wanders(task):
    red_for(task, "wanders", "calls")
