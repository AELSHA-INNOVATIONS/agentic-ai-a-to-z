# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The pages, the word search, the grader and the scripted model. All invented, and the same in both kits."""
from shopkit.model import call_tool, say

# A real model gets these rules. Without them it can answer from its own knowledge, which is not the shop's.
RULES = ("You are Stella of a lamp shop. Search the pages with search_rules. Answer only from the pages that you "
         "found, in one or two sentences. If no page answers the question, say that you found nothing about "
         "it. The shop "
         "has help, warranty, returns and cable pages: search with words that such a page would use. "
         "If the tool says again, search again with other words, until it says stop.")

PAGES = {
    "help, page 2": "Light colors: which bulb for the evening?",
    "help, page 4": "A dead bulb goes into the recycling box.",
    "warranty, page 7": "LED warranty period: 2 years from the day of purchase.",
    "returns, page 3": "Unused lamps can be returned within 30 days.",
    "cable, page 5": "Moon lamp: how to change the cable.",
}
BULB = "My bulb is dead after 14 months. Is it covered?"
SAUNA = "May I use my Moon lamp in a sauna?"

# The words that the scripted model tries, one after the other. It has more ideas than three.
IDEAS = {
    BULB: ["dead bulb", "broken bulb help", "LED warranty period"],
    SAUNA: ["sauna", "Moon lamp heat", "Moon lamp bath room", "Moon lamp temperature", "hot rooms"],
}

SEARCHES, GRADES = [], []        # what happened, so that you can read it


def _words(text: str) -> set:
    """The words of a text, without signs."""
    return {word.strip(".,:?").lower() for word in text.split()}


def search(words: str) -> list:
    """A small word search: the two pages that share the most words."""
    SEARCHES.append(words)
    score = {name: len(_words(words) & _words(name + " " + text)) for name, text in PAGES.items()}
    # Two pages with the same score: a page whose name has one of the words comes first.
    best = sorted((n for n in PAGES if score[n]), key=lambda n: (-score[n], -len(_words(words) & _words(n))))[:2]
    return [f"{name}: {PAGES[name]}" for name in best]


def enough(question: str, pages: list) -> bool:
    """Stands in for a small grading model: can these pages answer THIS question?"""
    good = "covered" in question and "warranty period" in " ".join(pages)
    GRADES.append((question, good))
    return good


def script(talk):
    """This script plays the model: it proposes search words, and it answers from what the search brings."""
    ideas, result = IDEAS[talk.question], talk.result
    tried = len(talk.results())
    if result is None or (result.get("next") == "again" and tried < len(ideas)):
        return call_tool("search_rules", words=ideas[tried])
    if result.get("next") == "stop":
        return say("I found nothing about a sauna in our pages.")
    if not result.get("pages"):
        return say("I think that is fine.")          # out of ideas, and nobody stopped it: it guesses
    page, text = result["pages"][0].split(": ", 1)
    return say(f"{text} ({page})")
