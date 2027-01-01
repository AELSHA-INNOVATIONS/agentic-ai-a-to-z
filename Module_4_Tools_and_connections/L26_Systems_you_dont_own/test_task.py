# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L26 trains: repeat in one place only; busy means wait, not allowed means stop."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella asks a busy company 3 times, not 27, waits as long as they say, and stops at once at a 403."


@check("A busy company gets 3 questions, not 27", hint="TODO 1: three layers, three tries each: 3 times 3 times 3.")
def three(task):
    task.reset()
    task.ask()
    equal(len(task.ASKED), 3, "the number of questions")
    equal(len(task.llm.seen[-1].results()), 1, "the number of results that the model sees")


@check("After 429 with a time, exactly this time is waited", hint="TODO 2: ask_company gives back the seconds.")
def wait(task):
    task.reset((429, 20), (200, None))
    equal(task.ask(), "A17 was delivered on Monday.")
    equal(task.WAITS, [20], "the pauses in seconds")


@check("After 403 there is only 1 question", hint="TODO 1 and 2: who else would ask again after a 403?")
def forbidden(task):
    task.reset((403, None))
    task.ask()
    equal(len(task.ASKED), 1, "the number of questions")


@check("After the last try, the model gets one honest sentence", hint="TODO 3: the sentence is already written.")
def honest(task):
    task.reset()
    equal(task.ask(), "The parcel company is busy. I will look again later.")
