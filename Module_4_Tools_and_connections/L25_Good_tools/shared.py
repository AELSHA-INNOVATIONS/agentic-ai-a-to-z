# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 25: the parcels, the ten questions, and the script that plays the model. The same for both kits."""
import re

from shopkit.model import call_tool, say

# For a real model: what "A71" is. The script needs no rules.
SHOP_RULES = ("You are Stella of a lamp shop. A17, B20 and A71 are parcel numbers of the shop. Use your tools, "
              "and answer in one short sentence.")

PARCELS = {"A17": {"status": "delivered", "day": "Monday", "signed_by": "a neighbor",
                   "driver": "R. Kumar", "depot": "South", "weight_grams": 900},
           "B20": {"status": "on its way", "day": "Friday", "signed_by": "",
                   "driver": "L. Rossi", "depot": "North", "weight_grams": 2100}}
# Each question, and the tool that can really answer it.
ONE, RULES = "get_parcel_status", "get_delivery_rules"
QUESTIONS = [("Where is my parcel A17?", ONE), ("How long does delivery usually take?", RULES),
             ("Has A17 arrived?", ONE), ("Which countries do you ship to?", RULES),
             ("Who signed for my order A17?", ONE), ("Do you deliver on weekends, as a rule?", RULES),
             ("What is the status of B20?", ONE), ("How many days does shipping normally take?", RULES),
             ("Is B20 coming today?", ONE), ("What are your delivery rules?", RULES)]
WEAK = {RULES: "Delivery and parcel information.", ONE: "Parcel and delivery information."}
# The stand-in does not understand language. It knows two groups of words, and compares.
CONCEPTS = {"one": {"one", "my", "where", "arrived", "status", "signed", "now", "today"},
            "general": {"general", "long", "usually", "normally", "rule", "rules", "countries", "ship",
                        "shipping", "weekends"}}


def concepts_of(text):
    """Which of the two groups each word of a text belongs to."""
    words = re.findall(r"[a-z]+", text.lower())
    return [name for word in words for name, group in CONCEPTS.items() if word in group]


def pick(question, labels):
    """Chooses the tool whose label fits the question best. A "Not for ..." part counts against a tool."""
    def score(name):
        fits, _, not_for = labels[name].lower().partition("not for")
        yes, no = set(concepts_of(fits)), set(concepts_of(not_for))
        return sum((concept in yes) - (concept in no) for concept in concepts_of(question))
    return max(labels, key=score)          # a tie: the first one wins


def script_for(tools):
    """Plays the model. It reads the labels of the tools, picks one, and then repeats the result."""
    def script(talk):
        if talk.result is None:
            name = pick(talk.question, {tool.__name__: tool.__doc__ for tool in tools})
            number = re.search(r"\b[A-Z]\d\d\b", talk.question)
            args = {"order_id": number[0] if number else "A17"} if name == ONE else {}
            return call_tool(name, **args)
        result = talk.result
        return say(result["hint"] if isinstance(result, dict) and "hint" in result else str(result))
    return script
