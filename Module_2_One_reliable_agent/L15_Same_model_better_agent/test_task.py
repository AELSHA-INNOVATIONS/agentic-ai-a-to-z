# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L15 trains: a rule in code checks the reply and sends it back with a reason; the same model does better."""
from shopkit.checks import check, equal

WORKS_NOW = "No reply without the order number reaches Sam, and the model stayed the same."
LOG = [("get_order", {"order_id": "A17"})]


@check("The rule sees a missing order number",
       hint='TODO 1: any(args["order_id"] not in reply for _, args in log)')
def rule(task):
    equal(task.number_missing("Your order was delivered.", LOG), True, "number_missing for a reply without A17")
    equal(task.number_missing("Your order A17 was delivered.", LOG), False, "number_missing for a reply with A17")
    equal(task.number_missing("We are open on Monday.", []), False, "number_missing if nothing was looked up")


@check("The first draft never reaches Sam, and the reply that he gets names A17",
       hint="TODO 2: the hook returns None at the moment, so the draft goes out.")
def held(task):
    equal(task.ask(task.QUESTION), "Your order A17 was delivered on Monday.", "the reply that Sam gets")
    equal(task.HELD, ["Your order was delivered on Monday."], "the drafts that were held back")


@check("A stand-in that never learns is stopped after 8 calls, and a person takes over",
       hint="TODO 3: count the model calls. From 8 on, the answer is PERSON.")
def never(task):
    task.MODE["learns"] = False
    equal(task.ask(task.QUESTION), "A colleague will take over.", "the reply that Sam gets")
    equal(len(task.llm.seen), 8, "the number of model calls")
