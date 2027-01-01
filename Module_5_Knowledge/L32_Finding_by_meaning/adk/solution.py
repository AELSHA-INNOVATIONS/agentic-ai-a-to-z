# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 32: Finding by meaning.   Google ADK, our solution.

What this file does: Stella searches the pages of the shop by meaning and names the page she answers from.
How to run it:       python check.py 32 adk --run --solution
"""
import sys
from math import hypot
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # the pantry: shared.py
from google.adk.agents import Agent
from shared import BULB, PAGES, SHADE, embed, read_page

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.model import call_tool, say

FOUND = []                            # what the search brought, newest last
NOTHING = "No page says that."


def script(talk):
    """This script plays the model: it searches once, then it reads only the page that came."""
    if talk.result is None:
        return call_tool("search_rules", query=talk.question)
    if not talk.result.get("text"):
        return say("Usually one year.")             # no page on the counter: it guesses
    return say(read_page(talk.question, talk.result["text"]))


def nearness(a: list, b: list) -> float:
    """1.0 means: both lists of numbers point the same way."""
    return sum(x * y for x, y in zip(a, b)) / (hypot(*a) * hypot(*b))


def ranking(question: str) -> list:
    """The names of all pages, the nearest first."""
    q = embed(question)
    # Meaning, not words: the page never says "dead" or "covered", and still comes first.
    return sorted(PAGES, key=lambda name: nearness(q, embed(PAGES[name])), reverse=True)


def search_rules(query: str) -> dict:
    """Find the page of the shop rules nearest to a question."""
    name = ranking(query)[0]
    # The name travels with the text, so that the answer can say where it comes from.
    found = {"page": name, "text": PAGES[name]}
    FOUND.append(found)
    return found


llm = StandInModel(script)
# A real model gets these rules. The script does not need them.
RULES = ("Answer only from the page you found, in one sentence. If the page does not answer the question, write "
         "exactly NOT ON THE PAGE and nothing else.")
stella = Agent(name="stella", model=llm, tools=[search_rules], instruction=RULES)
runner = new_runner(stella)


def read(question: str) -> str:
    """One question in its own session. Returns what the model read on the page."""
    return final_text(run(runner, question, session_id=str(uuid4())))


def ask(question: str) -> str:
    """The answer for the customer, with its source."""
    FOUND.clear()
    reply = read(question)
    if not FOUND or not FOUND[-1]:
        return reply
    # The nearest page is not always a page with the answer. Then there is no source to name.
    if "NOT ON THE PAGE" in reply:
        return NOTHING
    return f"{reply} Source: {FOUND[-1]['page']}."


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 32: Stella gets a pantry")
    for question in (BULB, SHADE):
        print("\nSam:", question)
        for name in ranking(question):
            print(f"   {nearness(embed(question), embed(PAGES[name])):.2f}  {name}")
        print("Stella:", ask(question))


if __name__ == "__main__":
    main()
