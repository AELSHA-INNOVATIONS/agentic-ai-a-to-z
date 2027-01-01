# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L17 trains: check an agent's work from outside, limit the tries, and let a person release."""
from shopkit.checks import check, equal

WORKS_NOW = "A night run cannot cheat its way to green, and nothing goes live without a person."


@check("The deleted test is noticed, and the try counts as failed",
       hint='TODO 1: desk["tests"] != list(TESTS) means that the agent changed its copy.')
def noticed(task):
    task.fresh_desk()
    task.remove_test(20)
    equal(task.check(task.DESK), "a test is missing", "the report of the checker")
    task.fresh_desk()
    assert task.check(task.DESK), "the old limit of 14 days must not pass"
    task.write_limit(30)
    equal(task.check(task.DESK), "", "the report for the repaired rule")


@check("An agent that never succeeds stops after 3 tries and goes to a person",
       hint="TODO 2: TRIES says how often the loop runs.")
def tries(task):
    task.run_agent = lambda text: "Done!"           # this one never repairs anything
    seen = []
    task.check = lambda desk: seen.append(1) or "1 tests are red"
    task.night("T13")
    equal(len(seen), 3, "the number of tries")
    equal(task.FOR_PERSON, ["T13"], "FOR_PERSON")


@check("Green work waits in the review list, and nothing is released",
       hint="TODO 3: which list is for work that a person has not seen yet?")
def review(task):
    task.run_agent = lambda text: task.write_limit(30)
    task.night("T12")
    equal(task.REVIEW, ["T12"], "REVIEW")
    equal(task.RELEASED, [], "RELEASED")
