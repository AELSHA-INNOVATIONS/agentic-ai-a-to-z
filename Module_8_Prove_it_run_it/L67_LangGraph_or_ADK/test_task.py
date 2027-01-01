# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L67 trains: the same parts have other names; code that is right in one framework can go wrong in the other."""
from shopkit.checks import check, equal
from shopkit.shop import REFUNDS

WORKS_NOW = "You built Stella's refund case, and five tests prove it. Build it in the other kitchen too, then choose."
NO = "Emily said no. Nothing was paid."


def case(task, letter, money, reply):
    """One letter that needs no question to Emily."""
    asks, said = task.start("case-1", letter)
    equal(asks, None, "the question for Emily")
    equal((REFUNDS, said), (money, reply), "(money, answer)")


def b20(task, yes, money, reply):
    """Ana's refund of 60 dollars: a question first, then Emily's answer."""
    asks, _ = task.start("case-1", "Please refund B20.")
    equal(asks, "Refund B20, 60 dollars?", "what Emily reads")
    equal(REFUNDS, [], "the money before her answer")
    asks, said = task.answer_emily("case-1", yes)
    equal((asks, REFUNDS, said), (None, money, reply), "(question, money, answer)")


@check("1. Where is A17: an answer, no money, no question", hint="TODO 1: the way for tell.")
def status(task):
    case(task, "Where is my order A17?", [], "Moon lamp: delivered on Monday.")


@check("2. A17, 40 dollars: paid without asking Emily", hint="TODO 1: connect the way for pay.")
def small(task):
    case(task, "Please refund A17.", [("A17", 40)], "40 dollars are on their way.")


@check("3. B20, Emily says no: she was asked, and nothing is paid",
       hint="TODO 1 and 2: the way for ask, and a real pause in ask_emily.")
def no(task):
    b20(task, False, [], NO)


@check("4. B20, Emily says yes: the money goes out once", hint="TODO 3: her yes must arrive in the case.")
def yes(task):
    b20(task, True, [("B20", 60)], "60 dollars are on their way.")


@check("5. An order that does not exist: an honest answer", hint="TODO 1: path() says tell for it.")
def unknown(task):
    case(task, "Please refund A71.", [], "I can't find this order. Is the number right?")
