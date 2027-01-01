# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L11 trains: a loop needs brakes of its own: a limit, a check for no progress, and a person at the end."""
from shopkit.checks import check, equal
from shopkit.model import Line, Talk

WORKS_NOW = "Stella stops by herself when she makes no progress, and a person takes over."


@check("The good question about A17 works as before",
       hint="Your brakes must not stop a run that is going well.")
def good(task):
    equal(task.ask("Where is A17?"), "It was delivered on Monday.")
    equal(len(task.llm.seen), 2, "the number of model calls")


@check("A new question each time ends after 8 model calls",
       hint='TODO 1: count the lines of talk with role "assistant". From 8 on, return "limit".')
def limit(task):
    task.ask("My lamp is lost, try every number.")
    equal(len(task.llm.seen), 8, "the number of model calls")


@check("A71 ends after exactly 3 model calls",
       hint="TODO 2: seen holds one text for each call with its result. Is one of them there 3 times?")
def stuck(task):
    task.ask("Where is A71?")
    equal(len(task.llm.seen), 3, "the number of model calls")


@check("A person gets a note, and Sam gets a sentence",
       hint="TODO 3: DESK.append({...}) first, then return the sentence for Sam.")
def person(task):
    talk = Talk([Line("user", "Where is A71?"), Line("assistant", calls=[("get_order", {"order_id": "A71"})])])
    text = task.hand_over(talk)
    equal(text, "I can't find this order. A colleague will take over.", "the sentence for Sam")
    equal(len(task.DESK), 1, "the number of notes")
    equal(task.DESK[0]["question"], "Where is A71?", "the question in the note")
    equal(task.DESK[0]["tried"], [("get_order", {"order_id": "A71"})], "what was tried")
