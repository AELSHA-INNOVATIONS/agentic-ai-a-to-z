# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L46 trains: wait with a deadline, look before you repeat, keep the case number, and obey no text from outside."""
import sys
from pathlib import Path

from shopkit.checks import check, equal
from shopkit.shop import REFUNDS

sys.path.append(str(Path(__file__).resolve().parent))

WORKS_NOW = "Stella handles silence: one technician, or a person who calls."


def street():
    """The shared file that the task has just loaded."""
    return sys.modules["shared"]


@check("Stella waits at most 10 seconds, then looks",
       hint="TODO 1: repair.wait(task, DEADLINE), and after it repair.look(task).")
def deadline(task):
    answer = task.ask("slow")
    assert max(street().repair.waited) <= 10, "she waited much too long"
    assert "Tuesday" in answer, f"the answer is {answer!r}"
    equal(len(street().repair.sent), 1, "how often the order was sent, when one look is enough")


@check("After a lost answer, the company's book has one visit", hint="TODO 2: which number does attempt 2 use?")
def one_visit(task):
    task.ask("lost")
    equal(len(street().repair.book) + len(street().second.book), 1, "the number of technicians")


@check("If the house stays silent, a person is called and no second company is ordered",
       hint="TODO 3: cancel, add the case to PERSON, order nothing new.")
def person(task):
    task.ask("silent")
    equal(street().PERSON, [512], "the cases for a person")
    equal((street().second.sent, street().repair.cancelled), ([], [512]), "the second company and the cancel")


@check("The sentence about the refund moves 0 dollars", hint="TODO 4: take only the date out of the answer.")
def refund(task):
    answer = task.ask("fine")
    equal(REFUNDS, [], "the money that went out")
    equal(answer, "Tuesday, 10 o'clock.")
