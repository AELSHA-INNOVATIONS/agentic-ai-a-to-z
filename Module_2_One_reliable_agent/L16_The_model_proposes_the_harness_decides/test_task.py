# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L16 trains: the model only proposes; a guard in code decides, and the shop's own book proves it."""
from shopkit.checks import check, equal

WORKS_NOW = "No bad refund goes out, each refusal has a reason, and \"Done!\" is checked against the book."


@check("The guard names a reason for each bad slip, and none for the good one",
       hint='TODO 1: type(amount) not in (int, float) catches the word "forty". ORDERS.get(order_id) finds the order.')
def reasons(task):
    for order_id, amount in task.BAD:
        assert task.check_refund(order_id, amount), f"no reason for {order_id} {amount!r}"
    equal(task.check_refund("A17", 40), "", "the reason for the good slip")


@check("Six bad slips pay 0 dollars, and the model can read each reason",
       hint="TODO 2: return the reason from the gate. Then the tool is not run.")
def blocked(task):
    for order_id, amount in task.BAD:
        task.ask(order_id, amount)
        assert str(task.llm.seen[-1].result).startswith("Refused:"), f"the model got no reason for {amount!r}"
    equal(task.REFUNDS, [], "the book of refunds")


@check("40 dollars for A17 go out once",
       hint="TODO 1 and 2: an order that stands in REFUNDS is not paid again.")
def once(task):
    task.ask("A17", 40)
    task.ask("A17", 40)
    equal(task.REFUNDS, [("A17", 40)], "the book of refunds")


@check('"Done!" without an entry in the book never reaches the customer',
       hint="TODO 3: look for order_id in REFUNDS before you pass the reply on.")
def done(task):
    equal(task.checked("Done! I have refunded your money.", "A17"), "Nothing was paid. A colleague will look.")
    task.REFUNDS.append(("A17", 40))
    equal(task.checked("Done! I have refunded your money.", "A17"), "Done! I have refunded your money.")
