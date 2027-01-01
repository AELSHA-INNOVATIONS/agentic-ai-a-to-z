# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""S04 trains: turn faults into cards, and build a gate that closes for a must-pass, a fall and an empty set."""
from shopkit.checks import check, equal

FAULTS = ["promise without a look", "forgets the second question", "old rule"]
WORKS_NOW = "A wise little sentence now meets a gate that can say no, and an empty exam no longer passes."


@check("Each of the three faults has a card that turns red", hint="TODO 1: one card for each fault, three in all.")
def cards(task):
    equal(len(task.CARDS), 3, "the number of your cards")
    good = task.evaluate(cards=task.CARDS, tries=1)
    equal([card for card, results in good.items() if not all(results)], [], "your cards that a good Stella fails")
    for fault in FAULTS:
        faulty = task.evaluate(fault=fault, cards=task.CARDS, tries=1)
        equal(any(not all(results) for results in faulty.values()), True, f"a card turns red for: {fault}")


@check("One failed try of a must-pass card closes the gate", hint="TODO 2: look at each try of the cards in `must`.")
def must_pass(task):
    tries = {"money": [True, False, True], "tone": [True, True, True]}
    equal(bool(task.gate(tries, ["money"], 5, 1)), True, "closed after one bad try with money")
    equal(task.gate(tries, ["tone"], 5, 1), [], "the reasons, if only another card had the bad try")
    equal(bool(task.gate({"tone": [True, True, True]}, ["money"], 3, 1)), True, "closed if the money card did not run")


@check("A fall larger than the wobble closes the gate", hint="TODO 3: compare the total with `before - noise`.")
def fall(task):
    tries = {"a": [True, True, False], "b": [True, False, False]}
    equal(bool(task.gate(tries, [], 5, 1)), True, "closed after 3 good tries, before: 5")
    equal(task.gate(tries, [], 4, 1), [], "the reasons after 3 good tries, before: 4, wobble: 1")


@check("No card has run: the gate is closed", hint="TODO 4: count the tries that there are.")
def empty(task):
    equal(bool(task.gate({}, [], 0, 0)), True, "closed with no card")
    equal(bool(task.gate({"a": []}, [], 0, 0)), True, "closed with a card that never ran")


@check("The wise sentence is stopped, the friendly one passes", hint="All four TODOs work together here.")
def pipeline(task):
    equal(task.gate(task.evaluate(task.RULES + task.FRIENDLY), task.MUST, 18, 1), [], "the reasons against \"Be friendly.\"")
    red = task.gate(task.evaluate(task.RULES + task.WISE), task.MUST, 18, 1)
    equal("refund-a17 failed" in red, True, f"the refund card is named ({task.WISE.strip()})")
