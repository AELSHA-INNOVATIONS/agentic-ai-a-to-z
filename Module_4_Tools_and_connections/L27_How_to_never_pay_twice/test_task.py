# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L27 trains: no answer is not a no; look first, then repeat with the same key."""
from contextlib import suppress

from shopkit.checks import check, equal

WORKS_NOW = "Stella can try again after a lost answer, and Sam still gets his money exactly once."
REFUND = "Please refund A17"
PAID_ONCE = [("refund:A17:request1", 40)]


@check("A slow payment and a repeat: the money goes out once",
       hint="TODO 1: the second try must carry the same key as the first. What changes from try to try in your key?")
def same_key(task):
    task.bank.slow = 1
    task.ask("sam", REFUND)
    task.bank.late_arrivals()
    equal(task.bank.ledger, PAID_ONCE, "the bank's book")


@check("The bank forgets its keys, and still the money goes out once",
       hint="TODO 2: before you pay, save what bank.find(key) gives you in row['receipt'].")
def look_first(task):
    row = task.open_row("sam", "A17")
    task.bank.lose_answers = 1
    with suppress(TimeoutError):
        task.pay_once(row)
    task.bank.forget_keys()
    task.pay_once(row)
    equal(task.bank.ledger, PAID_ONCE, "the bank's book")


@check("Ana cannot get the money for Sam's order",
       hint="TODO 3: the name must come from the login, not from a fixed word in the code.")
def who_is_asking(task):
    equal(task.ask("ana", REFUND), "I cannot find this order.")
    equal(task.bank.ledger, [], "the bank's book")
    equal(task.ask("ana", "Please refund B20"), "Your money is on the way.", "the answer for Ana's own order")


@check("If the bank stays silent, Stella does not say that nothing was paid",
       hint='TODO 4: the timeout ended our waiting, perhaps not the work of the bank. Return {"status": "unknown"}.')
def unknown(task):
    task.bank.slow = 5
    equal(task.ask("sam", REFUND), "I do not know yet if it was paid. A colleague will look.")
