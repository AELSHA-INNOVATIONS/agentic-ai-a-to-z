# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""A small map drawn by hand, and the scripted model. All invented, and the same in both kits."""
import re

from shopkit.model import call_tool, say

# A real model gets these rules. The script needs none: it knows its job.
RULES = ("You are Stella of a lamp shop. A17 is an order number.\n"
         "How things are connected: use find_connections with the order number.\n"
         "Show each step with its page.\n"
         "A path is not a proof: a person checks batch and date.")

# thing, connection, other thing, and the page that says so
EDGES = [("A17", "contains", "Moon lamp", "order page"),
         ("A03", "contains", "LED bulb", "order page"),
         ("Moon lamp", "comes from", "Lumo", "product page"),
         ("Lumo", "buys from", "Nord", "supplier page"),
         ("Nord", "has recalled", "its batteries", "recall page")]
MORE = "Step limit reached. There is more."


def script(talk):
    """This script plays the model: it asks for the connections of the order, then it reports the path."""
    if talk.result is None:
        order_id = re.search(r"\b[A-Z]\d\d\b", talk.question)[0]
        return call_tool("find_connections", start=order_id)
    path = talk.result["path"]
    if not path:
        return say("I found no connection. That does not prove that there is none.")
    if "has recalled" in path[-1]:
        return say("It looks like it. A person checks the batch and the date.")
    return say("I could not follow the way to its end, so I cannot say.")
