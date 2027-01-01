# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 59, shared by both paths: two tools, four cases, and the unsteady Stella that a script plays."""
from collections import Counter

from shopkit.model import call_tool, say

RULES = {"return": "Unused lamps can be returned within 30 days.", "warranty": "2 years on lamps and LED bulbs."}


def get_order(order_id: str) -> str:
    """Look up one order of the lamp shop."""
    return "Moon lamp, 40 dollars, delivered on Monday"


def search_rules(query: str) -> str:
    """Find a rule of the lamp shop."""
    return next((text for topic, text in RULES.items() if topic in query.lower()), "Nothing found.")


TOOLS = [get_order, search_rules]

# The question, the tool that must be used, the right answer, and how three tries go (True = she looks it up)
CASES = [
    {"name": "order", "fact": "Monday", "question": "Where is my order A17?",
     "tool": ("get_order", {"order_id": "A17"}),
     "answer": "Your Moon lamp was delivered on Monday.", "good": (True, True, True)},
    {"name": "price", "fact": "40 dollars", "question": "What did I pay for A17?",
     "tool": ("get_order", {"order_id": "A17"}),
     "answer": "You paid 40 dollars for your Moon lamp.", "good": (True, True, True)},
    {"name": "warranty", "fact": "2 years", "question": "How long is the warranty on a bulb?",
     "tool": ("search_rules", {"query": "warranty"}),
     "answer": "The warranty on LED bulbs is 2 years.", "good": (True, False, True)},
    {"name": "return", "fact": "30 days", "question": "How long can I return an unused lamp?",
     "tool": ("search_rules", {"query": "return"}),
     "answer": "You can return an unused lamp within 30 days.", "good": (False, True, False)},
]
FROM_MEMORY = {"order": "It should be with you soon.", "price": "Around 50 dollars, I think.",
               "warranty": "Usually it is one year.", "return": "Usually 14 days."}
TRIES = Counter()      # how many tries of each case have begun


def right_way(case, calls):
    """The right tool, once, and nothing else. A real model may word its search as it likes."""
    tool, args = case["tool"]
    return [(name, given.get("order_id")) for name, given in calls] == [(tool, args.get("order_id"))]


def script(talk):
    """Twice this Stella answers from memory. And what she already said in a talk, she simply says again."""
    case = next(c for c in CASES if c["question"] == talk.question)
    if talk.result is not None:
        return say(case["answer"])
    earlier = [line.text for line in talk if line.role == "assistant" and line.text]
    if earlier:
        return say(earlier[-1])
    good = case["good"][TRIES[case["name"]] % 3]
    TRIES[case["name"]] += 1
    return call_tool(case["tool"][0], **case["tool"][1]) if good else say(FROM_MEMORY[case["name"]])
