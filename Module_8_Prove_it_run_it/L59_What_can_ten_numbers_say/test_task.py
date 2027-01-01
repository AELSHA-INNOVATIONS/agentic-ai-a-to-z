# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L59 trains: repeat each case, and say what you count: one good try, or all of them."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella is tested three times for each case, and you know which of your two numbers Emily needs."


@check("Each case gets three tries, and each try starts with an empty talk",
       hint="TODO 1: three tries, and a different session ID for each one.")
def three(task):
    runs = [task.tries(case) for case in task.CASES]
    equal([len(run) for run in runs], [3, 3, 3, 3], "the number of tries for each case")
    questions = [talk for talk in task.llm.seen if talk[-1].role == "user"]
    equal(max(len(talk) for talk in questions), 1, "the longest talk at the start of a try")
    equal(sum(run.count(True) for run in runs), 9, "the number of good tries of 12")


@check("One good try in 4 of 4 cases, all tries good in 2 of 4",
       hint="TODO 2: count the cases, not the tries.")
def counting(task):
    runs = [[True, True, True], [False, True, False], [False, False, False]]
    equal(task.count(runs), (2, 1), "count(...) for three cases of an example")
    equal(task.count([task.tries(case) for case in task.CASES]), (4, 2), "(at least one, all) for Stella")


@check("Six of ten means: somewhere from 31 to 83 percent", hint="TODO 3: multiply by 100, then round.")
def spread(task):
    equal(task.true_range(6, 10), (31, 83), "the range for 6 of 10")
    equal(task.true_range(45, 50), (79, 96), "the range for 45 of 50")
