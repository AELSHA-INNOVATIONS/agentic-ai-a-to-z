# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L37 trains: walk from connection to connection, stop at a limit and say so, and name each page."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella walks from page to page and shows each step with its page."


@check("Four steps from A17 reach the recall of Nord", hint="TODO 1: the loop must run `limit` times.")
def four(task):
    lines = task.walk("A17", 4)
    assert len(lines) == 4 and lines[-1].startswith("Nord has recalled its batteries"), f"the way is {lines}"


@check("With three steps, the result says that there is more",
       hint="TODO 2: after the loop, look for an edge that starts in `here`.")
def three(task):
    equal(task.walk("A17", 3)[-1], "Step limit reached. There is more.", "the last line")
    assert "There is more" not in " ".join(task.walk("A17", 4)), "a finished way has nothing more"


@check("Each step names its page", hint="TODO 3: the page is the fourth part of an edge.")
def pages(task):
    equal(task.walk("A17", 1), ["A17 contains Moon lamp (order page)", "Step limit reached. There is more."])


@check("An order that is not on the map gives an empty way, not a promise",
       hint="TODO 2: add MORE only if there really is another edge.")
def unknown(task):
    equal(task.walk("Z99", 4), [], "the way")
    answer = task.ask("Is my Z99 affected by the battery recall?")
    assert "does not prove" in answer, f"the answer is {answer!r}"


@check("Stella says that it looks like it", hint="TODO 1: find_connections must reach the recall.")
def answer(task):
    got = task.ask("Is my A17 affected by the battery recall?")
    assert got.startswith("It looks like it"), f"the answer is {got!r}"
