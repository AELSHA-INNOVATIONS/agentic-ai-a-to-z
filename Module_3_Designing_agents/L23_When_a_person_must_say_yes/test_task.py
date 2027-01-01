# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L23 trains: the agent prepares, saves and waits; silence is never a yes."""
from shopkit.checks import check, equal
from shopkit.shop import REFUNDS

WORKS_NOW = "Stella waits for Emily, for two minutes or two days, and pays only after a yes."
PAUSE = "TODO 2: pause if needs_emily(...) says True. The question must stand before the payment."
ONLY_YES = 'TODO 3: ask yourself what None means. Only "yes" and "no" are answers.'


@check("The rule: over 50 dollars, Emily decides",
       hint="TODO 1: return True only if the amount is over 50. What does your rule say about exactly 50?")
def rule(task):
    for amount, want in ((40, False), (50, False), (50.01, True), (60, True)):
        equal(task.needs_emily("B20", amount), want, f"needs_emily for {amount} dollars")


@check("Up to and including 50 dollars, Stella pays alone",
       hint="TODO 1 and 2: the pause must come only if needs_emily(...) says True.")
def small_amounts(task):
    task.ask("A17", 40)
    task.ask("B20", 50)
    equal(REFUNDS, [("A17", 40), ("B20", 50)], "the money that went out")


@check("Over 50 dollars, nothing is paid before Emily answers", hint=PAUSE)
def pause(task):
    equal(task.ask("B20", 60), "Waiting for Emily: refund B20, 60 dollars?", "the text on Emily's screen")
    equal(REFUNDS, [], "the money that went out")


@check("After her yes, the money goes out once", hint=PAUSE)
def yes(task):
    task.ask("B20", 60)
    equal(REFUNDS, [], "the money that went out before the yes")
    equal(task.emily("B20", "yes"), "Refund paid: 60 dollars.")
    equal(task.emily("B20", "yes"), "There is no open question.", "the reaction to a second yes")
    equal(REFUNDS, [("B20", 60)], "the money that went out")


@check("After her no, nothing is paid", hint=PAUSE)
def no(task):
    task.ask("B20", 60)
    equal(task.emily("B20", "no"), "Emily said no. Nothing was paid.")
    equal(REFUNDS, [], "the money that went out")


@check("Silence is not a yes, and the case stays open", hint=ONLY_YES)
def silence(task):
    task.ask("B20", 60)
    for not_an_answer in (None, "", "maybe"):
        equal(task.emily("B20", not_an_answer), "Still waiting. Emily gets a reminder.")
        equal(REFUNDS, [], f"the money that went out after the answer {not_an_answer!r}")
    equal(task.emily("B20", "yes"), "Refund paid: 60 dollars.", "the answer after a late yes")
