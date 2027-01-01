# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L45 trains: show only customer skills, ask with "input required", and send no tool traffic."""
from shopkit.checks import check, equal

WORKS_NOW = "Your repair agent takes orders through an A2A door and keeps its kitchen closed."
KITCHEN = ("look_in_stock", "ask_city", "find_visit", "van 2", "4 dollars")


@check("The sign shows book_repair and estimate_price, and no tool", hint="TODO 1: two skills, made with skill(...).")
def sign(task):
    equal(task.knock()["skills"], ["book_repair", "estimate_price"], "the skills on the sign")


@check("No tool name and no tool result crosses the street", hint="TODO 2: the last line has the answer, if it is a say.")
def closed(task):
    raw = task.knock()["raw"]
    equal([word for word in KITCHEN if word in raw], [], "words from the kitchen that crossed")
    equal(task.outside([("say", "One moment."), ("result", "3 cables in van 2")]), "A colleague will answer you.")


@check("The task goes from input required to completed under the same ID",
       hint="TODO 3: a question needs requires_input, not an artifact.")
def question(task):
    seen = task.knock()
    equal(seen["states"], ["input required", "completed"], "the states")
    equal(len(set(seen["ids"])), 1, "the number of task IDs")


@check("Stella gets the visit for Porto", hint="TODO 2 and 3: keep the task open until the city is known.")
def visit(task):
    assert "Tuesday, 10 o'clock, Porto" in task.knock()["lines"][-1], "there is no visit for Porto"
