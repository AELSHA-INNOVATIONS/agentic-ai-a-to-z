# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 37: When the answer is between the pages.   Google ADK, your task: TODO 1 to 3.

What this file does: Stella walks from page to page over a small map and shows every step with its page.
How to run it:       python check.py 37 adk --run
How to check it:     python check.py 37 adk
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # map and script: shared.py
from google.adk.agents import Agent
from shared import RULES, EDGES, MORE, script

from shopkit.for_adk import StandInModel, final_text, new_runner, run

LIMIT = 4                            # so many steps at most


def walk(start: str, limit: int) -> list:
    """The way from one thing to the next, at most `limit` steps."""
    steps, here = [], {start}
    # TODO 1: Take up to `limit` steps, not only one.
    for _ in range(1):
        step = [edge for edge in EDGES if edge[0] in here]
        steps += step
        here = {edge[2] for edge in step}          # the next step starts where this one ended
    tail = []
    # TODO 2: If an edge in EDGES still starts at one of the things in `here`, the way goes on: set tail = [MORE].
    # TODO 3: Put the page behind each line: "A17 contains Moon lamp (order page)". The page is the fourth part of a
    #         step.
    lines = [f"{a} {link} {b}" for a, link, b, page in steps]
    return lines + tail


def find_connections(start: str) -> dict:
    """Follow the connections of an order or a product."""
    return {"path": walk(start, LIMIT)}


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[find_connections])
runner = new_runner(stella)


def ask(question: str) -> str:
    """One question, one answer. Each question has its own session."""
    return final_text(run(runner, question, session_id=str(uuid4())))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 37: Four steps to the recall")
    print("\nSam: Is my A17 affected by the battery recall?")
    answer = ask("Is my A17 affected by the battery recall?")
    found = llm.seen[-1].results("find_connections")
    for line in found[-1]["path"] if found else []:        # a real model may not call the tool
        print("  ", line)
    print("Stella:", answer)
    print("\nThe same walk with only three steps:")
    for line in walk("A17", 3):
        print("  ", line)


if __name__ == "__main__":
    main()
