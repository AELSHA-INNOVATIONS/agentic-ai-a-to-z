# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L40 trains: end old facts with a date, one box for each customer, and delete in every place."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella knows where Sam lives now, keeps the history, and can forget."


def move(task):
    """Sam first lives in Lisbon, then in Porto."""
    task.ask("sam", "I live in Lisbon.", "3 March")
    task.ask("sam", "I live in Porto now.", "9 October")


@check("Exactly one home is open: Porto", hint="TODO 1: end the open cards before you add the new one.")
def porto(task):
    move(task)
    equal([card["city"] for card in task.cards("sam") if card["until"] is None], ["Porto"], "the open homes")
    equal(task.ask("sam", "Where will you send it?"), "To Porto, as you told us on 9 October?")


@check("Lisbon is still there, with an end date", hint="TODO 1: do not remove the old card, write its end.")
def history(task):
    move(task)
    equal([(c["city"], c["until"]) for c in task.cards("sam")][0], ("Lisbon", "9 October"), "the old card")


@check("Ana's Stella finds nothing about Sam", hint="TODO 2: the drawer must depend on the user.",
       adk="Look at KEY.")
def apart(task):
    move(task)
    equal(task.ask("ana", "Where will you send it?"), "I have no address of yours.")


@check("After deleting, no search brings him back", hint="TODO 3: INDEX[:] = [...] keeps the lines of others.")
def gone(task):
    move(task)
    task.ask("ana", "I live in Porto.")
    task.ask("sam", "Please delete my address.")
    equal(task.cards("sam"), [], "Sam's cards")
    equal(task.search("sam"), [], "the search for sam")
    assert task.search("ana"), "Ana's line must stay in the search list"
