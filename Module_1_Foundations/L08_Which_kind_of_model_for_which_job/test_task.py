# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L08 trains: take the cheapest model that passes the tests of the job, and plain code for plain counting."""
from shopkit.checks import check, equal

WORKS_NOW = "Every job of the shop passes its tests, and the bill is much smaller."


@check("Each model is measured on each job",
       hint='TODO 2: got = delivery_day(*letter) if model == "code" else ask(model, job, number)')
def measured(task):
    equal([task.passed(model, "answer") for model in task.PRICES], [5, 10, 10], "the tests passed on hard letters")


@check("The delivery day is Wednesday, with 0 model calls",
       hint="TODO 1: add timedelta(days=1) in a loop, and take one off working_days only on a working day.")
def day(task):
    task.CALLS.clear()
    equal(task.delivery_day("2027-03-25", 3), "Wednesday", "the delivery day")
    equal(task.delivery_day("2027-03-05", 1), "Monday", "the delivery day after a Friday")
    equal(len(task.CALLS), 0, "the number of model calls")


@check("Every chosen way passes all tests of its job",
       hint="TODO 2: without answers nothing passes. TODO 3: then choose.")
def all_green(task):
    for job in task.JOBS:
        equal(task.passed(task.choose(job), job), 10, f"the tests passed for the job {job!r}")


@check("The small model sorts, the big one answers, code counts the days",
       hint="TODO 3: for model in PRICES, and return the first one with passed(...) == 10. TODO 1 for the days.")
def cheapest(task):
    equal({job: task.choose(job) for job in task.JOBS}, {"sort": "small", "answer": "big", "days": "code"}, "the plan")


@check("The bill is less than half of the start",
       hint="TODO 3: the thinker passes everything, but which model is the cheapest that passes?")
def cheaper(task):
    plan = {job: task.choose(job) for job in task.JOBS}
    assert task.bill(plan) * 2 < task.bill({job: "thinker" for job in task.JOBS}), "the bill is still too high"
