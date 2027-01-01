# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 63, shared by both paths: what Sam's screen shows, the tool, and the words of the script."""
import re

from shopkit.model import call_tool, say
from shopkit.real_model import chosen

LOG = []                  # in the order of time: ("screen", text) is what Sam sees, ("tool", "ready") is the look-up
PROGRESS = "I'm looking up your order."
EMAIL = r"[\w.+-]+@[\w-]+(\.[\w-]+)+"        # finds an email address. The address below is invented
# The model writes its answer in these small pieces. The last sentence has no period.
PIECES = ["Sure, Sa", "m. Your Moon lamp was deli", "vered on Monday. For questions, write to emi",
          "ly.k@lamps.", "example. Have a nice ev", "ening"]


def get_order(order_id: str) -> str:
    """Look up one order of the lamp shop."""
    LOG.append(("tool", "ready"))
    # A real model knows no address. So the tool gives it one, and your check has something to cover.
    return "Moon lamp, delivered on Monday" + (". For questions: emily.k@lamps.example" if chosen() else "")


def screen(text):
    """Sam sees this text now."""
    LOG.append(("screen", text))


def seen_by_sam():
    """All texts that reached his screen, in order."""
    return [text for where, text in LOG if where == "screen"]


def mask(sentence):
    """The check of this lesson: cover each email address."""
    return re.sub(EMAIL, "[email]", sentence)


def script(talk):
    """This script plays the model: first one look-up, then the answer."""
    return call_tool("get_order", order_id="A17") if talk.result is None else say("".join(PIECES))
