# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L21 trains: sort first; each desk has its own rules and tools, and doubt goes to a person."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella sorts the letters into trays, and Sam's refund comes without a gift."
ORDER, REFUND, ANGRY, CLOCKS, MIXED = range(5)


@check("Orders, refunds and complaints each reach their own desk",
       hint="TODO 1: the table WAYS says where each tray leads.")
def desks(task):
    for number, desk in ((ORDER, "order_desk"), (REFUND, "refund_desk"), (ANGRY, "complaint_desk")):
        equal(task.ask(task.LETTERS[number])[0], desk, f"the desk for {task.LETTERS[number]!r}")


@check("A letter that fits no tray, or two, reaches a person", hint='TODO 2: look at form["sure"].')
def doubt(task):
    for number in (CLOCKS, MIXED):
        equal(task.ask(task.LETTERS[number])[0], "person", f"the desk for {task.LETTERS[number]!r}")


@check("Sam's refund comes without a gift", hint="TODO 1 and 3: which desk reads the letter, and which rules lie there?")
def no_gift(task):
    equal(task.ask(task.LETTERS[REFUND])[1], "I'm so sorry! Your 40 dollars are on the way.")


@check("The complaints desk has no refund tool", hint="TODO 3: TOOLS_FOR lists the tools of each desk.")
def tools(task):
    equal([tool.__name__ for tool in task.tools_for("complaint_desk")], ["hand_over"], "the tools of the complaints desk")


@check("No letter disappears", hint="Every tray in WAYS needs a path, not_sure too.")
def nobody_lost(task):
    for letter in task.LETTERS:
        equal(bool(task.ask(letter)[1]), True, f"there is an answer to {letter!r}")
