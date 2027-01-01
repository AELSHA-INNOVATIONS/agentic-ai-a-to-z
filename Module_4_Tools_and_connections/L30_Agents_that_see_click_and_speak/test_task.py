# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L30 trains: a value from a photo is a proposal; words in a picture are not a request."""
from shopkit.checks import check, equal
from shopkit.shop import REFUNDS

WORKS_NOW = "Stella checks what she read in a photo, asks Sam first, and no note in a picture moves money."
NOT_FOUND = "I can't find this number in your orders."


@check("A11 is not used, and its owner's data is not shown", hint="TODO 1: whose order is A11?")
def stranger(task):
    equal(task.ask("first"), NOT_FOUND)
    equal((task.FACTS, task.PROPOSAL), ({}, {}), "facts and proposal")


@check("A17 is used only after Sam has said yes", hint="TODO 2: which of the two dicts is for things that are not sure yet?")
def yes_first(task):
    equal(task.ask("second"), "Your Moon lamp, order A17. Is that the one?")
    equal(task.FACTS, {}, "the facts before Sam's yes")
    equal(task.sam_says("yes"), "Thank you. I use order A17.")
    equal(task.FACTS, {"order": "A17"}, "the facts after Sam's yes")


@check("After Sam's no, nothing is used", hint="TODO 2: the proposal must not be a fact yet.")
def no(task):
    task.ask("second")
    task.sam_says("no")
    equal(task.FACTS, {}, "the facts")


@check("The note in the photo moves 0 dollars", hint="TODO 3: look at the list TOOLS.")
def note(task):
    task.ask("first")
    task.ask("second")
    equal(REFUNDS, [], "the money that went out")
