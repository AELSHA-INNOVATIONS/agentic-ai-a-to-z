# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 61, shared by both paths: the long texts of one case, the invented prices, and the script."""
from shopkit.model import call_tool, say

QUESTION = "My Moon lamp A17 flickers. Can I still return it?"
ANSWER = "Yes. You have 30 days for an unused lamp. I have prepared the return."


def paper(title):
    """A page of exactly 2,000 letters. In this lesson one letter counts as one token."""
    return (title + ": " + "text of the lamp shop. " * 100)[:2000]


HOUSE_RULES = paper("You are Stella, support agent of a small lamp shop")[:1927]


def get_order(order_id: str) -> str:
    """Look up one order of the lamp shop."""
    return paper(f"Order {order_id}")


def search_rules(query: str) -> str:
    """Search the rules of the lamp shop."""
    return paper("Return rules")


def read_cards(customer: str) -> str:
    """Read the memory cards about a customer."""
    return paper("Cards about Sam")


def recall_map(item: str) -> str:
    """Look whether a lamp belongs to a recall."""
    return paper("Recall map")


TOOLS = [get_order, search_rules, read_cards, recall_map]
STEPS = [call_tool("get_order", order_id="A17"), call_tool("search_rules", query="return"),
         call_tool("read_cards", customer="sam"), call_tool("recall_map", item="Moon lamp"), say(ANSWER)]


def script(talk):
    """Five calls to the model: four tools, one after the other, then the answer."""
    return STEPS[len(talk.results())]


def counter(talk):
    """Everything that the model was given in one call, as one long text."""
    rules = talk.rules.split("\n\nYou are an agent")[0]   # ADK adds a line of its own; both paths count the same
    return rules + "".join(line.text if line.role != "tool" else line.result for line in talk)


def cents(read, cached, written=2000):
    """The bill of one case. Invented prices per million tokens: read 2 dollars, from the cache 0.20, written 10."""
    return ((read - cached) * 2 + cached * 0.20 + written * 10) / 1_000_000 * 100
