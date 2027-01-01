# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L12 trains: read what the agent did, find the first wrong step, and keep the case as a test."""
from shopkit.checks import check, equal

WORKS_NOW = "You can read what Stella did, step by step, and a repaired case stays repaired."


@check("The receipt shows question, calls, results and answer in the right order",
       hint="TODO 1: one model message is one step. A step has calls, or it has the answer.")
def paper(task):
    lines = task.receipt(task.SAM)
    equal(len(lines), 12, "the number of lines")
    equal([line.split()[0] for line in lines[:4]], ["question:", "step", "result", "step"], "how the first lines begin")
    equal(lines[3], "step 2: call    get_order(A71)", "the fourth line")
    assert lines[-1].startswith("step 6: answer"), "the last line should be the answer of step 6"


@check("The first wrong step is step 2",
       hint="TODO 2: which step is the first one that Sam would not agree with?")
def first_wrong(task):
    equal(task.WRONG_STEP, 2, "WRONG_STEP")


@check("With the new rule, Stella looks up A17 for Sam",
       hint="TODO 3: add the sentence of the TODO to NEW_RULES.")
def repaired(task):
    equal(task.looked_up(task.SAM, task.NEW_RULES), ["A17"], "the orders that were looked up")


@check("The test for two orders stays green",
       hint='A rule such as "only the last number counts" repairs Sam and breaks this one.')
def old(task):
    equal(task.looked_up("Can I still give A17 or A03 back?", task.NEW_RULES), ["A17", "A03"], "the orders looked up")


@check("Sam's case is now a test: red with the old rules, green with the new ones",
       hint="TODO 4: TESTS.append((name, question, orders)).")
def kept(task):
    names = [name for name, question, _ in task.TESTS if question == task.SAM]
    assert names, "no test in TESTS asks Sam's question"
    equal(task.run_tests(task.RULES)[names[0]], False, "the new test with the old rules")
    equal(task.run_tests(task.NEW_RULES)[names[0]], True, "the new test with the new rules")
