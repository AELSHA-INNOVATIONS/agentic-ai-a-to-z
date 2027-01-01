# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 24: Practice 2: an agent for a hospital.   Google ADK, your task: TODO 1 to 4.

What this file does: a toy desk for appointments where a rule and a model can ring for a person.
How to run it:       python check.py 24 adk --run
How to check it:     python check.py 24 adk
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.events import Event
from google.adk.workflow import Workflow

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shared import (ANSWERS, CALENDAR, CALLED, PEOPLE, ROUTE, WORDS, read_form, router_script, slot_in,
                    story, think)


def rule_hits(message):
    """A fixed rule that reads every message before the model does."""
    # TODO 1: Return True if one of the WORDS stands in the message (in lower case).
    return False


def after_router(form):
    """Where to go when the rule saw nothing."""
    # TODO 2: The model may ring, too: if form["emergency"] is True, return "bell".
    return "booking"


def take_slot(slot, patient):
    """Holds a slot for a patient. True only for the one who gets it."""
    if slot in CALENDAR:
        return False
    think()
    # TODO 3: Make looking and holding one step. Keep think(), and replace all other lines of this function:
    #         CALENDAR.setdefault(slot, patient) gives back who holds the slot now.
    CALENDAR[slot] = patient
    return True


def ring():
    """Calls one person after the other until somebody answers."""
    # TODO 4: Call the PEOPLE one after the other until ANSWERS says True. Return f"BELL: {person} is on the way."
    #         Nobody: return "BELL: nobody answers. Please call the emergency number now."
    CALLED.append(PEOPLE[0])
    return f"BELL: {PEOPLE[0]} was called."


def book(patient, message):
    """The normal path: book the time that the message asks for."""
    slot = slot_in(message)
    if slot is None:
        return "Which time do you want: nine, ten or eleven?"
    return f"Booked: {slot}." if take_slot(slot, patient) else f"Sorry, {slot} is taken."


router_llm = StandInModel(router_script)
router = Agent(name="router", model=router_llm, instruction=ROUTE)


def first(node_input):
    """The rule comes first. The model is asked only if it saw nothing."""
    message = node_input.parts[0].text
    return Event(route="bell" if rule_hits(message) else "router", output=message)


def decide(node_input: str):
    """Reads what the router model wrote."""
    return Event(route=after_router(read_form(node_input)), output=node_input)


def bell(node_input: str):
    """A person takes over."""
    return Event(message=ring())


def booking(ctx, node_input: str):
    """The normal path."""
    return Event(message=book(ctx.session.user_id, ctx.user_content.parts[0].text))


desk = Workflow(name="desk", edges=[
    ("START", first, {"bell": bell, "router": router}),
    (router, decide, {"bell": bell, "booking": booking}),
])


def ask(patient, message):
    """One patient writes one message. Returns the answer."""
    return final_text(run(new_runner(desk), message, user_id=patient))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    story(ask, take_slot)


if __name__ == "__main__":
    main()
