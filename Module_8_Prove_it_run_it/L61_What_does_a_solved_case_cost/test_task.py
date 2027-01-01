# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L61 trains: keep the beginning the same, and count the price of a solved case, people included."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella's case now costs 4.4 cents instead of 8.0, with the same answer."


@check("You can measure how much of the beginning is the same",
       hint="TODO 1: compare letter by letter, and stop at the first difference.")
def measure(task):
    equal(task.same_beginning("Stella at 07", "Stella at 08"), 11, "the same beginning of two short texts")
    equal(task.same_beginning("lamp", "lamp"), 4, "the same beginning of two equal texts")
    equal(task.same_beginning("", "lamp"), 0, "the same beginning with an empty text")


@check("The house rules are the same in all five calls, and the time stands beside the question",
       hint="TODO 2: take now() out of house_rules(), and write it after the question.")
def time_at_end(task):
    talks = task.run_case()
    equal(len(talks), 5, "the number of calls")
    equal(len({talk.rules for talk in talks}), 1, "the number of different house rules in five calls")
    equal("Now:" in talks[0].question, True, "the time stands in the question")
    equal(len({talk.question for talk in talks}), 1, "the number of different questions in five calls")


@check("About 20,000 of 30,000 tokens are the same, and the case costs 4.4 cents",
       hint="TODO 1 and 2 together: measure, then move the time to the end.")
def bill(task):
    read, cached = task.measure(task.run_case())
    equal((round(read, -3), round(cached, -3)), (30000, 20000), "(read, the same as before), rounded")
    equal(round(task.cents(read, cached), 1), 4.4, "the bill in cents")


@check("With people's help, the small model costs about 62 cents and the strong one 23",
       hint="TODO 3: a share of 20 in 100 times 300 cents comes on top of the tries.")
def solved(task):
    equal(round(task.solved_case(3, 0.8, 20)), 62, "the small model, in cents")
    equal(round(task.solved_case(1, 8, 5)), 23, "the strong model, in cents")
