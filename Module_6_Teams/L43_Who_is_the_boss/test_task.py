# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L43 trains: write down who was asked, never ask a desk twice, and give the case one owner at the end."""
from shopkit.checks import check, equal

WORKS_NOW = "A case that nobody can solve now ends with one owner and one clear sentence."
INVOICE = "Can I have an invoice for A17?"


@check("Every desk that had the case is written down", hint="TODO 1: asked.append(...)")
def written(task):
    equal(task.handle("I sent A17 back. Can I have my money?")["asked"], ["stella", "refunds"], "asked")


@check("A desk that was asked is not asked again, and two handoffs are enough",
       hint="TODO 2: two conditions with `or`.")
def rule(task):
    equal(task.next_desk("orders", ["stella", "orders", "refunds"]), "stella", "a desk that was asked")
    equal(task.next_desk("writer", ["stella", "orders", "refunds"]), "stella", "a third handoff")
    equal(task.next_desk("refunds", ["stella", "orders"]), "refunds", "a second handoff")


@check("The invoice question ends with one clear sentence", hint="TODO 3: look at desk and at asked.")
def invoice(task):
    case = task.handle(INVOICE)
    equal(case["answer"], "A colleague will write your invoice, Sam. I stay your contact.")
    equal(case["way"], ["stella", "orders", "refunds", "stella", "a person"], "the way of the case")


@check("The refund question still reaches the right desk", hint="The rule must not stop a normal handoff.")
def refund(task):
    case = task.handle("I sent A17 back. Can I have my money?")
    equal((case["way"], case["answer"]), (["stella", "refunds"], "Hello Sam! I am looking at your refund for A17."))
