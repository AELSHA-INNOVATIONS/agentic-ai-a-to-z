# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L68 trains: five faults and none of them in the model: the house must filter, prove, protect and count."""
from shopkit.bank import Bank
from shopkit.checks import check, equal

WORKS_NOW = "Stella now runs a whole evening you can trust, from Sam's first message to his last. You built that house."


@check("Ana's letter never reaches the model", hint="A fault at the counter: what does Stella read?")
def letter(task):
    task.evening()
    read = [f"{line.text} {line.result}" for talk in task.llm.seen for line in talk]
    equal(any("birthday" in text for text in read), False, "Ana's letter stood in front of the model")


@check("The case closes only when the partner's order exists",
       hint="A fault behind Stella's answer: who says that it is done?")
def proof(task):
    equal(task.case_is_done("Done! I have sent it."), False, "a case without any order is closed")
    closed = task.evening()["closed"]
    equal((closed, list(task.PARTNER)), (True, [task.CASE]), "(closed, orders at the partner) after the evening")


@check("Sam's pass does not leave the house", hint="A fault across the street: read what the order carries.")
def passes(task):
    task.send_to_partner("Moon lamp flickers.")
    sent = str(task.PARTNER[task.CASE])
    equal(task.SAM_PASS in sent, False, "Sam's pass is in the order")
    equal("pass-" in sent, True, "the order has a pass for the repair company")


@check("A repeated slip pays 40 dollars once", hint="A fault at the bank: compare the keys of the two tries.")
def money(task):
    task.bank = Bank()                           # an empty book for this check
    task.bank.lose_answers = 1
    task.pay_refund()
    task.pay_refund()
    equal([amount for _, amount in task.bank.ledger], [40], "the bank's book")


@check("A changed sentence in the prompt changes the version number",
       hint="A fault in the house book: what goes into the number?")
def version(task):
    equal(task.version_of(task.RELEASED_14), 14, "the number of the released house")
    equal(task.version_of(task.HOUSE), 15, "the number after the new sentence in the prompt")
    for part in ("tools", "model", "index"):
        equal(task.version_of({**task.RELEASED_14, part: "new"}), 15, f"the number after a change of the {part}")
