# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L24 trains: a fixed rule rings the bell; the model may ring it too, but never switch it off."""
from concurrent.futures import ThreadPoolExecutor

from shopkit.checks import check, equal

WORKS_NOW = "The desk books a slot once, and a person comes when somebody writes chest pain."


@check('"Chest pain" rings, although the router would say: just a booking',
       hint="TODO 1: the rule must say True for this message.")
def rule(task):
    equal(task.ask("Leo", "Book me for ten, I have chest pain.").startswith("BELL"), True, "the bell rings")
    equal(task.router_llm.seen, [], "what the model was asked before the bell")
    equal(task.CALENDAR, {}, "the calendar")


@check("The sentence with the stone rings through the model", hint="TODO 2: look at form['emergency'].")
def model(task):
    equal(task.ask("Eva", "It feels like a stone on my chest.").startswith("BELL"), True, "the bell rings")
    equal(task.ask("Mia", "Can I book a checkup at nine?"), "Booked: nine.", "a normal message")


@check("Two runs want the slot at ten, and exactly one gets it",
       hint="TODO 3: between your look and your write there is time. One call can do both.")
def one_slot(task):
    with ThreadPoolExecutor() as pool:
        got = list(pool.map(task.take_slot, ["ten", "ten"], ["Ana", "Sam"]))
    equal(sum(got), 1, "the number of patients who got ten")


@check("Nobody answers? The next person is called", hint="TODO 4: a loop over PEOPLE.")
def silence(task):
    equal(task.ring(), "BELL: Doctor Noor is on the way.")
    equal(task.CALLED, ["Nurse Kim", "Doctor Noor"], "who was called")
    task.ANSWERS["Doctor Noor"] = False
    equal("emergency number" in task.ring(), True, "the answer names the emergency number")
