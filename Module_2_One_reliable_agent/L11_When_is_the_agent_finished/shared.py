# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in model of this lesson, and the desk of a colleague. The same for both paths."""
import re

from shopkit.model import call_tool, say

DESK = []          # cases that wait for a person: one note for each


def script(talk):
    """This script plays the model. It is stubborn on purpose: after an error it asks again."""
    calls_before = sum(line.role == "assistant" for line in talk)
    if calls_before >= 49:
        return say("The fuse of this exercise stopped me after 50 calls.")
    if "lost" in talk.question:                      # this one tries a new number every time
        return call_tool("get_order", order_id=f"A{71 + calls_before}")
    number = re.search(r"[A-Z]\d\d", talk.question)[0]
    if talk.result is None or "error" in talk.result:
        return call_tool("get_order", order_id=number)
    return say(f"It was {talk.result['status']}.")
