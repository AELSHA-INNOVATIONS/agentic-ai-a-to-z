# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L66 trains: protect the customers first, compare two receipts, repair one cause at a time."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella is back at 90 of 100 at the old price, and each of the three causes now has its alarm."


def pair(result):
    """(solved, cents) of one run."""
    return result["solved"], result["cents"]


@check("The customers are served by the tested version again: 83 of 100, 4.4 cents",
       hint="TODO 1: which setup is version 13?")
def back(task):
    equal(task.live_setup(), task.TESTED, "the setup for customers")
    equal(pair(task.run_all(task.live_setup())), (83, 4.4), "(solved, cents)")


@check("first_difference finds the first line that differs",
       hint="TODO 2: zip_longest gives you both lines side by side, also if one receipt is shorter.")
def difference(task):
    equal(task.first_difference(["a", "b", "c"], ["a", "x", "y"]), (2, "b", "x"), "the first difference")
    equal(task.first_difference(["a"], ["a", "b"]), (2, None, "b"), "with a shorter first receipt")
    equal(task.first_difference(["a"], ["a"]), None, "with equal receipts")


@check("One repair at a time: 72 and 8.0, then 72 and 4.4, then 83 and 4.4",
       hint="TODO 3: change one value in copy, then run_all, then the next.")
def steps(task):
    rows = task.one_by_one()
    equal([pair(result) for _, result in rows][:3], [(72, 8.0), (72, 4.4), (83, 4.4)], "the first three rows")
    equal(len(rows), 4, "the number of rows")


@check("With the full model name: 90 of 100, and no setting says latest",
       hint='TODO 4: "latest" is not a version. Write the full name of the tested edition.')
def name(task):
    equal(pair(task.one_by_one()[-1][1]), (90, 4.4), "the last row")
    equal(task.FULL_NAME, "lamp-model-2026-09", "the model name in the repair")


@check("Three alarms this morning, and none after the repairs", hint="TODO 4: one if for each cause.")
def alarm(task):
    equal(len(task.alarms(task.MORNING, task.run_all(task.MORNING))), 3, "the number of alarms this morning")
    good = {"clock_first": False, "end_date": "2024-12-31", "model": "lamp-model-2026-09"}
    equal(task.alarms(good, task.run_all(good)), [], "the alarms after the repairs")
