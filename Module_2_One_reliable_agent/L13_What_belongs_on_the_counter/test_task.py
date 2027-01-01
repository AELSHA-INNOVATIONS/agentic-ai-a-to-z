# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L13 trains: look at everything the model is given, and let only what is true today reach it."""
import contextlib
import io

from shopkit.checks import check, equal

WORKS_NOW = "You can see all that Stella reads, and an old rule page no longer reaches her."


def on_screen(task) -> str:
    """Asks Sam's question and gives back what was printed meanwhile."""
    text = io.StringIO()
    with contextlib.redirect_stdout(text):
        task.ask(task.QUESTION)
    return text.getvalue()


@check("Only one return page reaches the model, the one that is valid today",
       hint='TODO 1: pages = [page for page in PAGES if ...]. Compare the two dates with TODAY.')
def one_page(task):
    found = task.search_rules("return")
    assert "30 days" in found, "the page of today is missing"
    assert "14 days" not in found, "the old page with 14 days still comes through"


@check("Stella's answer says 30 days", hint="TODO 1: the model reads what search_rules returns.")
def answer(task):
    equal(task.ask(task.QUESTION), "Yes, you can. Unused lamps can come back within 30 days.")


@check("Before each model call, the house rules, the tool and each message are printed",
       hint="TODO 2: print inside show_counter, before the model is called.")
def counter(task):
    text = on_screen(task)
    equal(text.count(task.RULES), 2, "how often the house rules are printed")
    assert "search_rules" in text, "the name of the tool is not printed"
    equal(text.count(task.QUESTION), 2, "how often Sam's question is printed")
    assert "30 days" in text, "the lines of talk are not all printed: the tool result is missing"
