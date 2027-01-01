# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L39 trains: save events and facts with day and source, ask before health facts, bring back only what fits."""
import sys
from pathlib import Path

from shopkit.checks import check, equal

sys.path.append(str(Path(__file__).resolve().parent))
from shared import TALK_ONE, TALK_TWO

WORKS_NOW = "Stella remembers the cable, keeps no opinions, and asks before she keeps a health fact."


def texts(task):
    """The texts in Sam's box."""
    return sorted({card["text"] for card in task.cards("sam")})


@check("The card \"difficult\" is refused", hint="TODO 1: look at kind, before the card is built.")
def opinion(task):
    task.ask("sam", TALK_ONE)
    assert "Sam is difficult" not in texts(task), "an opinion about Sam is in the box"


@check("The cable is saved with its day and its source", hint="TODO 2: two more keys in the card.")
def day(task):
    task.ask("sam", TALK_ONE)
    cable = [card for card in task.cards("sam") if card["text"] == "Sent a new cable"]
    equal(cable[:1], [{"kind": "event", "text": "Sent a new cable", "day": "Tuesday", "source": "shop system"}])


@check("The allergy is saved only after a yes", hint="TODO 3: who is in SAID_YES?")
def health(task):
    task.ask("sam", TALK_ONE)
    assert "Allergic to nickel" not in texts(task), "saved without a yes"
    task.consent("sam")
    task.ask("sam", TALK_ONE)
    assert "Allergic to nickel" in texts(task), "not saved although Sam said yes"


@check("In the next talk the cable comes back, and nothing else", hint="TODO 4: compare the nearness with 0.6.")
def fitting(task):
    task.consent("sam")
    task.ask("sam", TALK_ONE)
    equal(task.ask("sam", TALK_TWO), "Hello Sam! On Tuesday we sent you a new cable. Did it help?")
