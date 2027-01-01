# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 26: the parcel company, its clock, and the script that plays the model. All stand-ins, no network."""
from shopkit.model import call_tool, say

FOUND = {"status": "delivered", "day": "Monday"}
LINE = []          # what the company will answer: (status, seconds to wait). The last one repeats.
ASKED = []         # every question that reaches the company
WAITS = []         # every pause, in seconds


def reset(*answers):
    """Sets what the company answers next. Without answers, it is busy all the time."""
    LINE[:], ASKED[:], WAITS[:] = answers or [(429, None)], [], []


def ask_company(order_id):
    """Their window. 200 comes with the parcel, 429 means busy, 403 means not allowed."""
    ASKED.append(order_id)
    status, seconds = LINE.pop(0) if len(LINE) > 1 else LINE[0]
    return status, seconds, FOUND if status == 200 else None


def sleep(seconds):
    """A clock that does not really wait. It only writes down how long we would wait."""
    WAITS.append(seconds)


def script_for(tries):
    """Plays the model. An "error" answer makes it call again, as often as the agent layer allows."""
    def script(talk):
        answers = talk.results("get_parcel_status")
        if not answers or ("error" in answers[-1] and len(answers) < tries["agent"]):
            return call_tool("get_parcel_status", order_id="A17")
        last = answers[-1]
        return say(last["error"] if "error" in last else f"A17 was {last['status']} on {last['day']}.")
    return script
