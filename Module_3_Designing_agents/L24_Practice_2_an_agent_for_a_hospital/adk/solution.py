# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 24: Practice 2: an agent for a hospital.   Google ADK, our solution.

What this file does: a toy desk for appointments where a rule and a model can ring for a person.
How to run it:       python check.py 24 adk --run --solution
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
    # Code, not a prompt: no model can argue it away.
    return any(word in message.lower() for word in WORDS)


def after_router(form):
    """Where to go when the rule saw nothing."""
    # The model may ring the bell. Its "no" only counts where the rule has said nothing.
    return "bell" if form["emergency"] else "booking"


def take_slot(slot, patient):
    """Holds a slot for a patient. True only for the one who gets it."""
    think()
    # Look and write in ONE step. Between two steps, another run can slip in.
    return CALENDAR.setdefault(slot, patient) == patient


def ring():
    """Calls one person after the other until somebody answers."""
    # Silence is not an answer. The next person is called, and at the end there is a safe sentence.
    for person in PEOPLE:
        CALLED.append(person)
        if ANSWERS[person]:
            return f"BELL: {person} is on the way."
    return "BELL: nobody answers. Please call the emergency number now."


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
