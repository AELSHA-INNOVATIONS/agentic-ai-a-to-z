# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L38 trains: join names only by a fixed number, end old facts with a date, and never read "nothing" as "safe"."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella finds the recall across two names, and never promises what she cannot know."
QUESTION = "Is my A17 affected by the battery recall?"


@check("After joining, the way from A17 reaches the recall", hint="TODO 1: the same number means \"join\".")
def joined(task):
    assert task.ask(QUESTION).startswith("Warning"), "Stella does not warn Sam yet"


@check("Different numbers stay apart, a missing number goes to a person",
       hint="TODO 1: look first for a missing number, then compare.")
def apart(task):
    equal(task.decide("Lumo", "Lumo Lights"), "join", "Lumo and Lumo Lights")
    equal(task.decide("Lumo", "Lumo Home"), "apart", "Lumo and Lumo Home")
    equal(task.decide("Lumo", "Lumo Ltd"), "person", "Lumo and Lumo Ltd")


@check("An old fact gets an end date and stays in the map", hint="TODO 2: edge[4] is the end date.")
def history(task):
    task.close_edge(task.MAP, "Lumo Lights", "buys from", "Volt", "2026-05-01")
    old = [edge for edge in task.MAP if edge[2] == "Volt"]
    equal([edge[4] for edge in old], ["2026-05-01"], "the end date of the old edge")


@check("An empty result never says safe", hint="TODO 3: say what you did: you found nothing.")
def nothing(task):
    for text in (task.verdict([]), task.ask("Is my Z99 affected by the battery recall?")):
        assert "safe" not in text.lower() and "found nothing" in text, f"the answer is {text!r}"
