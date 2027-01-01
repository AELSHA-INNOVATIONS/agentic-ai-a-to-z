# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The map after a night of growing, the register numbers, and the scripted model. All invented."""
import copy
import re

from shopkit.model import call_tool, say

# thing, connection, other thing, page, end date (None: still true)
_EDGES = [["A17", "contains", "Moon lamp", "order page", None],
          ["Moon lamp", "comes from", "Lumo", "product page", None],
          ["Lumo Lights", "buys from", "Volt", "old supplier page", None],
          ["Lumo Lights", "buys from", "Nord", "supplier page", None],
          ["Nord", "has recalled", "its batteries", "recall page", None]]

# The company numbers from one register. None: we have no number.
NUMBERS = {"Lumo": 4471, "Lumo Lights": 4471, "Lumo Home": 9005, "Lumo Ltd": None, "Nord": 8812}

# Names that look alike. A model may propose such pairs. It does not decide.
CANDIDATES = [("Lumo", "Lumo Lights"), ("Lumo", "Lumo Home"), ("Lumo", "Lumo Ltd")]


# A real model gets these rules. The script needs none: it knows its job.
RULES = ("You are Stella of a lamp shop. A17 is an order number. For a question about a recall, call "
         "find_connections with the order number. Then answer with the note of the tool, word for word, and add "
         "nothing that the note does not say.")


def new_map() -> list:
    """A fresh copy of the map."""
    return copy.deepcopy(_EDGES)


def walk(edges: list, start: str, joined: list) -> list:
    """The way from `start`, as in lesson 37. Joined names count as one company. Ended edges are not followed."""
    path, here, seen = [], [start], set()
    while here:
        thing = here.pop(0)
        if thing in seen:
            continue
        seen.add(thing)
        for a, b in joined:                          # both names stay, one number ties them
            other = b if thing == a else a if thing == b else None
            if other and other not in seen:
                path.append(f"{thing} is {other} (company number {NUMBERS[a]})")
                here.append(other)
        for a, link, b, page, until in edges:
            if a == thing and until is None:
                path.append(f"{a} {link} {b} ({page})")
                here.append(b)
    return path


def script(talk):
    """This script plays the model: it asks for the connections, then it passes on the note."""
    if talk.result is None:
        return call_tool("find_connections", start=re.search(r"\b[A-Z]\d\d\b", talk.question)[0])
    return say(talk.result["note"])
