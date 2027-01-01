# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L58 trains: count the bad answers a judge catches, not only how often he agrees."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella has a judge that was weighed against people, and you know how many bad answers he catches."


def first(task):
    return task.grades(task.OLD_CARD, task.old_message)


def better(task):
    return task.grades(task.NEW_CARD, task.new_message)


@check("The first judge agrees with people in 43 of 50 answers", hint="TODO 1: walk through both lists side by side.")
def agrees(task):
    equal(task.agreements(task.PEOPLE, first(task)), 43, "the number of equal grades")


@check("A stamp that always says pass agrees in 40 of 50", hint="TODO 1: the same count works for every list.")
def stamp(task):
    equal(task.agreements(task.PEOPLE, ["pass"] * 50), 40, "the number of equal grades of the stamp")


@check("The first judge catches only 4 of the 10 bad answers",
       hint="TODO 2: count a place only if the people say fail, and the judge says fail.")
def catches(task):
    equal(task.caught(task.PEOPLE, first(task)), 4, "the bad answers that he caught")
    equal(task.caught(task.PEOPLE, ["pass"] * 50), 0, "the bad answers that the stamp caught")


@check("With the new card he fails last night's answer, and can say that he can't tell",
       hint="TODO 3: he needs one question about the page, the three words, and the page beside the answer.")
def card(task):
    page = task.PAGES["return"]
    equal(task.judge(task.NEW_CARD, task.new_message(page, task.LAST_NIGHT)), "fail", "the grade for last night")
    closed = task.new_message("The shop is closed on Sundays.", "The warranty is 2 years.")
    equal(task.judge(task.NEW_CARD, closed), "unknown", "the grade when the page does not help")


@check("With the new card he agrees in 47 of 50, and catches 9 of 10",
       hint="TODO 1 to 3 together: the two counts, and the new card with the page.")
def both(task):
    marks = better(task)
    equal((task.agreements(task.PEOPLE, marks), task.caught(task.PEOPLE, marks)), (47, 9), "(agreed, caught)")
