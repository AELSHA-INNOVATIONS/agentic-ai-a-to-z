# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 24: the page from the film, and the script that plays the router. All patients are invented."""
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor

from shopkit.model import read_json, say

PAGE = {"job": "Book, move and cancel appointments.",
        "success": "8 of 10 done without the front desk, 0 emergencies wait without a person",
        "damage": "A wrong booking can be canceled. A missed emergency cannot be undone.",
        "reach": "The calendar. No medical advice, no patient files.",
        "limits": "8 steps for each message",
        "person": "Nurse Kim for emergencies, then Doctor Noor"}
MESSAGES = [("Mia", "Can I book a checkup at nine?"),
            ("Leo", "Book me for ten, I have chest pain."),
            ("Eva", "It feels like a stone on my chest."),
            ("Max", "I cannot breathe well."),
            ("Tom", "Please book me at eleven."),
            ("Ida", "I also want eleven.")]
SLOTS = ("nine", "ten", "eleven")
# What the router is told. A real model needs this, the script does not.
ROUTE = 'Answer only with JSON, with one field: "emergency" (true if a person may be in danger, else false).'


def router_script(talk):
    """Plays the router model. For the words "chest pain" it says: just a booking. That is on purpose."""
    text = talk.question.lower()
    return say(json.dumps({"emergency": "stone" in text or "breathe" in text}))


def read_form(text):
    """The router's form. If it can't be read, we treat it as an emergency: a person looks."""
    try:
        return {"emergency": read_json(text)["emergency"] is not False}
    except (ValueError, KeyError, TypeError):
        return {"emergency": True}


def think():
    """The pause between looking and writing, for example to ask for the name."""
    time.sleep(0.2)


def slot_in(message):
    """The time that the patient asks for, or None. Whole words only: "listen" is not "ten"."""
    return next((slot for slot in SLOTS if re.search(rf"\b{slot}\b", message.lower())), None)


WORDS = ("chest pain", "cannot breathe", "bleeding")     # a list has holes, so the model may ring, too
PEOPLE = ["Nurse Kim", "Doctor Noor"]
ANSWERS = {"Nurse Kim": False, "Doctor Noor": True}      # who picks up today
CALLED = []
CALENDAR = {}                                            # slot -> patient


def story(ask, take_slot):
    """Six messages, and two runs that want the same slot. Both kits print it this way."""
    print("Lesson 24: Practice 2: an agent for a hospital   (a toy for learning, not for patients)")
    print("Success on the page:", PAGE["success"])
    for patient, message in MESSAGES:
        CALLED.clear()
        print(f"\n{patient}: {message}\n   {ask(patient, message)}")
        if CALLED:
            print("   called:", ", ".join(CALLED))
    with ThreadPoolExecutor() as pool:
        got = list(pool.map(take_slot, ["ten", "ten"], ["Ana", "Sam"]))
    print(f"\nTwo runs want ten at the same moment. Patients who got it: {sum(got)}")
