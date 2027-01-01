# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L52 trains: check signature, end time and door; the program carries the pass, never the model."""
import sys
from inspect import signature

from shopkit.checks import check, equal

WORKS_NOW = "Your orders server opens for one kind of pass only, and the model never sees it."
SIGNED = "TODO 1: what can be wrong with a pass? Missing, not signed by our login server, or too old."
DOOR = "TODO 2: a real pass can be made for another door. Which claim says for which one?"
CARRY = "TODO 3: what does the model need to know? Who carries the pass to the server?"


def answers(task):
    return {name: task.orders_server("A17", token) for name, token in task.five_knocks()}


@check("No pass, an old one and a stranger's one get 401", hint=SIGNED)
def bad(task):
    got = answers(task)
    for name in ("no pass", "an old pass", "signed by a stranger"):
        equal(got[name], "401", f"the answer for {name}")
    unsigned = task.five_knocks()[-1][1].partition(".")[0]
    equal(task.orders_server("A17", unsigned), "401", "the answer for a pass without a signature")


@check("A pass for the repair company gets 401", hint=DOOR)
def other_door(task):
    equal(answers(task)["made for the repair company"], "401")


@check("The right pass gets Sam's order", hint=SIGNED)
def right(task):
    equal(answers(task)["the right pass"], "Moon lamp, delivered on Monday.")


@check("The pass appears in nothing that the model reads", hint=CARRY)
def hidden(task):
    equal(task.ask("Where is my order A17?"), "Moon lamp, delivered on Monday.")
    read = str([(talk.rules, [(line.text, line.result, line.calls) for line in talk]) for talk in task.llm.seen])
    equal(task.PASSES["sam"] in read, False, "whether the model has read the pass")
    equal("token" in signature(task.get_order).parameters, False, "whether get_order still asks the model for a pass")


@check("Sam's password appears nowhere in Stella's program", hint=CARRY)
def password(task):
    task.ask("Where is my order A17?")
    secret = sys.modules["shared"]._PASSWORDS["sam"]
    read = str([[line.text for line in talk] for talk in task.llm.seen])
    held = str({name: value for name, value in vars(task).items() if name != "__builtins__"})
    equal(secret in read + held, False, "whether Stella's program holds the password")
