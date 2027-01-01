# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L22 trains: a judge with something from outside, at most three rounds, and the best draft wins."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella writes, a judge checks with the rule page, and after three rounds the best letter is on the table."


@check("The judge gets the rule page in every round", hint="TODO 1: add RULE_PAGE to the text that judge_input returns.")
def outside(task):
    task.ask("Ana")
    seen = [talk.question for talk in task.judge_llm.seen]
    equal(all(task.RULE_PAGE in text for text in seen), True, "the rule page is in every text for the judge")


@check("No case runs longer than 3 rounds", hint="TODO 2: count the tries.")
def three(task):
    equal(len(task.ask("Ana")["grades"]), 3, "the number of rounds for Ana")


@check("After a good draft, the writer stops", hint="TODO 1 and 2: who says that a draft is good, and what does again() do then?")
def good(task):
    reply = task.ask("Ben")
    equal(reply["grades"], [5, 10], "the grades for Ben")
    equal(reply["for_person"], False, "for_person")


@check("When no draft is good enough, the best one comes back, marked for a person",
       hint="TODO 3: max(...) can take key=, a function that says what to compare.")
def keeps_best(task):
    reply = task.ask("Ana")
    equal((reply["grade"], reply["for_person"]), (8, True), "grade and for_person")
    equal("3 to 5 working days" in reply["letter"], True, "the letter with grade 8 is chosen")
