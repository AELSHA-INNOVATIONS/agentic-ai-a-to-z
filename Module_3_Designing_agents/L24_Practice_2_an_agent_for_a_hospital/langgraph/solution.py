# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 24: Practice 2: an agent for a hospital.   LangGraph, our solution.

What this file does: a toy desk for appointments where a rule and a model can ring for a person.
How to run it:       python check.py 24 langgraph --run --solution
"""
import sys
from pathlib import Path
from typing import TypedDict

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langgraph.graph import END, START, StateGraph

from shopkit.for_langgraph import StandInModel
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


class Case(TypedDict):
    """One message of one patient, and what happened to it."""
    patient: str
    message: str
    emergency: bool
    answer: str


def router(case: Case):
    """The model reads the message."""
    return read_form(router_llm.invoke([("system", ROUTE), ("user", case["message"])]).text)


builder = StateGraph(Case)
builder.add_node(router)
builder.add_node("bell", lambda case: {"answer": ring()})
builder.add_node("booking", lambda case: {"answer": book(case["patient"], case["message"])})
builder.add_conditional_edges(START, lambda case: "bell" if rule_hits(case["message"]) else "router",
                              ["bell", "router"])
builder.add_conditional_edges("router", after_router, ["bell", "booking"])
builder.add_edge("bell", END)
builder.add_edge("booking", END)
desk = builder.compile()


def ask(patient, message):
    """One patient writes one message. Returns the answer."""
    return desk.invoke({"patient": patient, "message": message})["answer"]


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    story(ask, take_slot)


if __name__ == "__main__":
    main()
