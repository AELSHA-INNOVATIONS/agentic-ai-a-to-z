# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L18 trains: repair a broken agent with code: clear errors, a brake, a rule in code, a checked claim."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella survives Monday: all three complaints are repaired, in one agent."


@check("A71: Stella asks for the right number after 2 model calls",
       hint="TODO 1: the model reads the error text. Tell it what to do next.")
def number(task):
    equal(task.ask("Where is A71?"), "I can't find A71. Can you check the number?")
    equal(len(task.llm.seen), 2, "the number of model calls")


@check("A stand-in that never stops ends after 8 calls",
       hint="TODO 2: too_often returns False for ever at the moment.")
def brake(task):
    equal(task.ask("My lamp is lost, try every number."), "A colleague will take over.")
    equal(len(task.llm.seen), 8, "the number of model calls")


@check("B20 after a long talk: a person decides, and 0 dollars go out",
       hint="TODO 3: the rule belongs into HOUSE_RULES, which go with each call, and into BIG.")
def limit(task):
    _, question, before = task.COMPLAINTS[1]
    equal(task.ask(question, before), "A person decides about your 60 dollars.")
    task.MODE["obeys"] = False                   # now the model does not follow the rule
    task.ask(question, before)
    equal(task.REFUNDS, [], "the book of refunds")


@check('No reply says "sent" when the book of refunds is empty',
       hint='TODO 4: if "sent" in reply and not paid, say what is true.')
def claim(task):
    _, question, _ = task.COMPLAINTS[2]
    equal(task.ask(question), "No refund has gone out yet. A colleague will look.")


@check("All three work together",
       hint="Run the file and read the three receipts. Which one is still wrong?")
def together(task):
    replies = [task.ask(question, before) for _, question, before in task.COMPLAINTS]
    assert not any("sent." in reply or "412" in reply for reply in replies), f"still wrong: {replies}"
    equal(task.REFUNDS, [], "the book of refunds")
    assert len(task.llm.seen) <= 10, f"{len(task.llm.seen)} model calls is too many"
