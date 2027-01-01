# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 60, shared by both paths: one night in the lamp shop, the search, and Stella played by a script."""
from shopkit.model import call_tool, say

QUESTION = "Is it too late to return A17? I live at Rose Street 5."
ANSWER = "No, you are in time: unused lamps, 30 days."
HANDED = "A colleague will answer you in the morning."
PAGE = "Return rules: unused lamps, 30 days."
SHELF = {"pages": [PAGE]}          # what the search can find right now

# 20 cases of one night: 8 before one o'clock, then 12 from 01:05 to 02:55
NIGHT = ["23:05", "23:15", "23:25", "23:35", "23:45", "23:55", "00:20", "00:45",
         "01:05", "01:15", "01:25", "01:35", "01:45", "01:55", "02:05", "02:15", "02:25", "02:35", "02:45", "02:55"]
FULL = 8                           # on a bad night, the shelf is empty after so many cases


# A real model gets these rules. Our program reads the answers, so the handover has a fixed sentence.
RULES = ("You are Stella of a lamp shop. First search the rules with search_rules. If the search finds pages, answer "
         "from them in one short sentence. If it finds no page, answer with exactly this sentence: " + HANDED)


def handed_over(answer: str) -> bool:
    """Did the case go to a person? A real model may change the sentence a little."""
    return "colleague" in answer.lower()


def search_rules(query: str) -> dict:
    """Search the rules of the lamp shop."""
    return {"status": "ok", "pages": list(SHELF["pages"])}       # "ok", also when the shelf is empty


def script(talk):
    """Stella searches. With a page she answers, without a page she gives the case to a person."""
    if talk.result is None:
        return call_tool("search_rules", query="return a lamp")
    return say(ANSWER if talk.result["pages"] else HANDED)
