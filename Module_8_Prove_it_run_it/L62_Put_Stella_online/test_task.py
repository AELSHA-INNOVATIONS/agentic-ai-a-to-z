# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L62 trains: online anybody can knock, so the program decides who, which talk, how long and how often."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella has a door: Ana gets her own talk, never Sam's, and strangers do not reach the model."


@check("Without a good pass: 401, and the model hears nothing",
       hint="TODO 1: only PASSES says who somebody is.")
def who(task):
    for user_pass in (None, "pass-guess"):
        equal(task.knock(user_pass, "talk-1", "Where is A17?", name="sam")[0], 401, "the status")
    equal(len(task.llm.seen), 0, "the number of model calls")


@check("Ana with Sam's session ID gets a new talk of her own, and Sam's talk goes on",
       hint="TODO 2 (after TODO 1): the talk belongs to the name from the pass, not only to the session ID.")
def which_talk(task):
    task.knock(task.SAM, "talk-1", "Where is A17?")
    equal(task.knock(task.ANA, "talk-1", task.FIRST), (200, "This is your first question."), "Ana's answer")
    equal(task.knock(task.SAM, "talk-1", task.FIRST), (200, "It was: Where is A17?"), "Sam's answer")


@check("2,001 letters are refused, 2,000 are fine", hint="TODO 3: check len(text) before the model.")
def how_long(task):
    equal(task.knock(task.SAM, "talk-1", "x" * 2001)[0], 413, "the status for 2,001 letters")
    equal(len(task.llm.seen), 0, "the number of model calls")
    equal(task.knock(task.SAM, "talk-1", "x" * 2000)[0], 200, "the status for 2,000 letters")


@check("The 21st knock in a minute is refused, and Ana can still knock",
       hint="TODO 4: count for each name on its own, and only the last 60 seconds.")
def how_often(task):
    codes = [task.knock(task.SAM, "talk-1", "Hello")[0] for _ in range(23)]
    equal(codes, [200] * 20 + [429] * 3, "the statuses of 23 quick knocks")
    equal(len(task.llm.seen), 20, "the number of model calls")
    equal(task.knock(task.ANA, "talk-1", "Hello")[0], 200, "the status for Ana")
