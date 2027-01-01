# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L19 trains: six lines before any code; a line is clear when two people reach the same verdict."""
from shopkit.checks import check, equal

WORKS_NOW = "You have one page for a job you know, and three cases that test it."


def gaps_in(task, *lines):
    return [f"{line}: {text}" for line, text in task.gaps(task.PAGE) if line in lines]


@check("Job, damage and reach are clear", hint="TODO 1: one full sentence for each. Which word would two people read in two ways?")
def first_lines(task):
    equal(gaps_in(task, "job", "damage", "reach"), [], "the list of gaps")


@check("Success has one number that pushes and one that holds back",
       hint="TODO 2: how could somebody reach your first number the wrong way? The second number stops that.")
def success(task):
    equal(gaps_in(task, "success"), [], "the list of gaps")


@check("Limits have numbers, and a person is named", hint="TODO 3: how many, how long, how much? And who, not 'somebody'.")
def limits(task):
    equal(gaps_in(task, "limits", "person"), [], "the list of gaps")


@check("Three cases, and each has one verdict", hint="TODO 4: copy the words of VERDICTS exactly.")
def cases(task):
    equal(task.case_gaps(task.CASES), [], "the list of gaps")


@check("The program finds a vague line", hint="Put the list VAGUE back as it was.")
def vague(task):
    page = {**task.EMILY, "job": "The agent should be helpful and careful."}
    equal([line for line, _ in task.gaps(page)], ["job", "job"], "the lines with gaps")
