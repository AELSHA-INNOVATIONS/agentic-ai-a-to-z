# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 35: Search like a detective.   LangGraph, your task: TODO 1 to 3.

What this file does: Stella grades what she found, searches again with other words, and stops after three tries.
How to run it:       python check.py 35 langgraph --run
How to check it:     python check.py 35 langgraph
"""
import sys
from pathlib import Path
from threading import Lock

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # pages, grader, script: shared.py
from langchain.agents import create_agent
from langchain.tools import ToolRuntime
from shared import RULES, BULB, GRADES, SAUNA, SEARCHES, enough, script, search

from shopkit.for_langgraph import StandInModel

LIMIT = 3
COUNTING = Lock()           # one search counts at a time


def search_rules(words: str, runtime: ToolRuntime) -> dict:
    """Search the pages of the shop. words: as the page would say it."""
    asked = runtime.state["messages"][0].text                 # Sam's question, word for word
    # Counted search by search: a model may ask for several searches in one answer, and they run side by side.
    with COUNTING:
        if len(SEARCHES) >= LIMIT:
            return {"error": "No more searches. Say that you found nothing."}
        pages = search(words)
        tries = len(SEARCHES)
    # TODO 1: Grade the pages: good = enough(question, pages). For question, give Sam's own question (it is in asked),
    #         not the search words. pages is the list that search(words) gave back.
    good = True
    found = {"pages": pages}
    # TODO 2: Not good? Then set found = {"next": "again"}, so that other words are tried. (If good, keep found as
    #         it is.)
    # TODO 3: Not good, and this was try number LIMIT? Then set found = {"next": "stop"}.
    return found


llm = StandInModel(script)
stella = create_agent(llm, system_prompt=RULES, tools=[search_rules])


def ask(question: str) -> str:
    """One question of a customer, one answer."""
    SEARCHES.clear()
    GRADES.clear()
    return stella.invoke({"messages": [("user", question)]})["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 35: Other words, same question")
    for question in (BULB, SAUNA):
        print("\nSam:", question)
        answer = ask(question)
        for number, words in enumerate(SEARCHES):
            grade = "" if number >= len(GRADES) else ("  -> enough" if GRADES[number][1] else "  -> not enough")
            print(f"   search {number + 1}: {words}{grade}")
        print("Stella:", answer)


if __name__ == "__main__":
    main()
