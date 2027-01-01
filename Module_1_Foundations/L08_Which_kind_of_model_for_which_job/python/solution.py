# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 8: Which kind of model for which job?   Python only, our solution.

What this file does: It tests three stand-ins on three jobs, and picks the cheapest one that does each job right.
How to run it:       python check.py 8 --run --solution
"""
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # so that Python finds shared.py
from shared import CALLS, HOLIDAYS, JOBS, PRICES, TESTS, ask


def delivery_day(ordered: str, working_days: int) -> str:
    """The day of delivery, for example "Friday". Weekends and holidays don't count."""
    # date.weekday() is 0 for Monday and 6 for Sunday. A calendar needs no model: code counts the same every time.
    day = date.fromisoformat(ordered)
    while working_days > 0:
        day += timedelta(days=1)
        if day.weekday() < 5 and day.isoformat() not in HOLIDAYS:
            working_days -= 1
    return day.strftime("%A")


def passed(model: str, job: str) -> int:
    """How many of the ten test letters come out right? The model "code" is our own function."""
    right = 0
    for number, (letter, want) in enumerate(TESTS[job]):
        # The same tests for every model and for plain code: only then can they be compared.
        got = delivery_day(*letter) if model == "code" else ask(model, job, number)
        right += got == want
    return right


def choose(job: str) -> str:
    """The cheapest way to do this job that passes all its tests."""
    if job == "days" and passed("code", job) == len(TESTS[job]):
        return "code"
    # Not the best one, and not the newest one: the cheapest one that is good enough for THIS job.
    for model in PRICES:
        if passed(model, job) == len(TESTS[job]):
            return model
    return "thinker"                                    # no model passes all tests: take the best one, and let a person look


def bill(plan: dict) -> int:
    """Cents for ten letters of each job. Plain code costs no model call."""
    return sum(PRICES.get(model, 0) * 10 for model in plan.values())


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 8: Which kind of model for which job?")
    before = {job: "thinker" for job in JOBS}
    plan = {job: choose(job) for job in JOBS}
    print()
    for job, model in plan.items():
        print(f"{job:7} {model:8} {passed(model, job):2} of 10 tests   {bill({job: model}):4} cents")
    CALLS.clear()
    print(f"\nDelivery day for an order of 2027-03-25, 3 working days: {delivery_day('2027-03-25', 3) or '?'}")
    print(f"Model calls for this count: {len(CALLS)}")
    print(f"\nBill before: {bill(before)} cents. Bill now: {bill(plan)} cents.")


if __name__ == "__main__":
    main()
