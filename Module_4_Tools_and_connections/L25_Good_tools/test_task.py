# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L25 trains: a label with one job and a "not for" line, a small result, and an error that says what next."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella picks the right parcel tool, gets only what she needs, and knows what to do with a wrong number."
ONE, RULES = "get_parcel_status", "get_delivery_rules"
UNSEEN = [("Where is A17 now?", ONE), ("Do you ship to other countries?", RULES), ("Has my lamp arrived?", ONE),
          ("How long does shipping take?", RULES), ("What status does B20 have?", ONE),
          ("What is your rule for weekends?", RULES), ("Who signed for B20?", ONE),
          ("Do parcels usually come fast?", RULES), ("Did my parcel leave today?", ONE),
          ("How does delivery work in general?", RULES)]


def right_picks(task, questions):
    return sum(task.ask(question)[0] == wanted for question, wanted in questions)


@check("Right picks: 10 of 10", hint="TODO 1: which words does a customer use for one parcel (where, my), and which for all?")
def ten(task):
    equal(right_picks(task, task.QUESTIONS), 10, "the number of right picks")


@check("Right picks also with ten questions that you have not seen: 10 of 10",
       hint='TODO 1: add a "Not for ..." sentence to each label.')
def unseen(task):
    equal(right_picks(task, UNSEEN), 10, "the number of right picks")


@check("The result has at most three fields, and no driver or depot", hint="TODO 2: build a new, small dict.")
def small(task):
    equal(task.get_parcel_status("A17"), {"status": "delivered", "day": "Monday"}, "the result for A17")


@check("A71 gives a hint to ask for the number, and the run goes on", hint="TODO 3: the key is 'hint'.")
def hint(task):
    equal("Ask" in task.get_parcel_status("A71").get("hint", ""), True, "there is a hint that says to ask")
    equal("A71" in task.ask("Where is A71?")[1], True, "the answer names the number")
