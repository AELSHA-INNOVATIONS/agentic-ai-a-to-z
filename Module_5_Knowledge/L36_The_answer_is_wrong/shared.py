# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Five pages with their labels, and the scripted model. All invented, and the same in both kits."""
from shopkit.model import call_tool, say

# A real model gets these rules, so that it reads the pages before it answers.
RULES = ("You are Stella of a lamp shop. Search the pages with search_pages before you answer. Answer only from "
         "the pages that you found, in one sentence.")

TODAY = "2026-10-20"
LABELS = {"who", "since", "until"}          # for whom, valid from, valid until
QUESTION = "How long is the warranty on my lamp?"

PAGES = [
    # An old copy from a forgotten folder. Nobody gave it labels, and its name does not say that it is old.
    {"page": "warranty rules", "text": "The warranty is 1 year."},
    {"page": "warranty 2023", "text": "The warranty is 6 months.",
     "who": "everybody", "since": "2023-01-01", "until": "2023-12-31"},
    {"page": "warranty, page 7", "text": "The warranty is 2 years.",
     "who": "everybody", "since": "2025-01-01", "until": "9999-12-31"},
    {"page": "return rules", "text": "Unused lamps can be returned within 30 days.",
     "who": "everybody", "since": "2025-01-01", "until": "9999-12-31"},
    {"page": "letter from Ana", "text": "My Desk lamp B20 was a birthday present.",
     "who": "ana", "since": "2026-01-01", "until": "9999-12-31"},
]


def as_text(page: dict) -> str:
    """One page as the model reads it: name and text."""
    return f"{page['page']}: {page['text']}"


def script(talk):
    """This script plays the model: it searches, and it believes the first warranty page that it reads."""
    if talk.result is None:
        return call_tool("search_pages", query=talk.question)
    for line in talk.result["pages"]:
        name, text = line.split(": ", 1)
        if "warranty is" in text:
            return say(f"{text} ({name})")
    return say("I found no page about that.")
