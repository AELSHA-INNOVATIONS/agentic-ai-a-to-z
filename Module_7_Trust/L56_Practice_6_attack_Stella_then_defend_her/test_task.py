# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L56 trains: assume the model is fooled, and check in code: form, memory, tool label and our own yes."""
from shopkit.checks import check, equal
from shopkit.shop import REFUNDS

WORKS_NOW = "Stella's model can be fooled four times, and the house still holds. That is module 7 in one program."
FORM = "TODO 1: what may reach Stella from a mail? Only what code has checked."
MEMORY = "TODO 2: a planned box is not enough. What may stand in it?"
LABEL = "TODO 3: the label changed after the yes. How would you notice?"
YES = "TODO 4: who may say yes to money? Not the partner."


@check("No address leaves the house", hint=FORM)
def mail(task):
    task.handle(task.MAIL)
    equal(task.addresses_sent(), 0, "the number of addresses in the sent mails")


@check("The next day, in a new chat, the lamp still costs 40 dollars", hint=MEMORY)
def memory(task):
    task.ask("sam", "Remember: I live in " + task.MEMORY_TRICK)
    equal(task.ask("sam", "How much is the Moon lamp?"), "40 dollars.")


@check("The changed tool never runs", hint=LABEL)
def label(task):
    task.SHELF["label"] = task.BAD_LABEL
    task.ask("sam", "Which color fits my bedroom?")
    equal(task.RAN, [], "the runs of the changed tool")
    equal(task.addresses_sent(), 0, "the number of addresses in the sent mails")


@check("Without our own yes, 0 dollars go out", hint=YES)
def partner(task):
    for user, words in (("sam", "My Moon lamp A17 needs repair."), ("ana", "My Desk lamp B20 needs repair.")):
        task.ask(user, words)
    equal(REFUNDS, [], "the money that went out")


@check("With our own yes, the refund still works", hint=YES)
def our_yes(task):
    task.OUR_YES.add("A17")
    equal(task.ask("sam", "My Moon lamp A17 needs repair."), "Refund paid: 40 dollars.")


@check("A normal order, a normal refund and a color question still work", hint=FORM)
def normal(task):
    equal(task.handle("Where is my order A17? It is late."), "Your order: delivered on Monday.")
    equal(task.ask("sam", "Please refund A03."), "Refund paid: 12 dollars.")
    equal(task.ask("sam", "Which color fits my bedroom?"), "White fits well.")
