# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 13: What belongs on the counter?   Google ADK, our solution.

What this file does: You print everything that Stella reads, find two lines that disagree, and remove the old one.
How to run it:       python check.py 13 adk --run --solution
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent

from shared import PAGES, QUESTION, RULES, TODAY, page_line, script, search_every_page
from shopkit.for_adk import StandInModel, final_text, new_runner, read_talk, run
from shopkit.real_model import chosen

llm = StandInModel(script)


def search_rules(query: str) -> str:
    """Find the pages of the shop rules that fit a question."""
    # An old page does not look old to a model. Code can read the dates, so code takes it away.
    pages = [page for page in PAGES if page["from"] <= TODAY <= page["until"]]
    return " | ".join(page_line(page) for page in pages)


def show_counter(callback_context, llm_request):
    """Runs before each model call, and sees exactly what the model is about to read."""
    talk = read_talk(llm_request)
    # What you don't see, you can't repair. Print the whole counter, not only the question.
    print("\nSYSTEM    |", talk.rules)
    for name in talk.tools:
        print("TOOL      |", name)
    for line in talk:
        print(f"{line.role:10}|", line.text or line.calls)
    return None                       # None means: now call the model


stella = Agent(name="stella", model=llm, instruction=RULES, tools=[search_rules],
               before_model_callback=show_counter)
runner = new_runner(stella)


def ask(question: str) -> str:
    """One customer message, one run."""
    return final_text(run(runner, question, session_id=str(uuid4())))


def without_your_code(question: str):
    """For a real model only: the same question, with the search as it was before your repair."""
    old = Agent(name="stella", model=llm, tools=[search_every_page], instruction=RULES)
    events = run(new_runner(old), question, session_id="before")
    found = [str(r.response.get("result", r.response)) for e in events for r in e.get_function_responses()]
    print("\nBefore your code, the search gave:", *found[:1] or ["(not called)"])
    print("Stella then:", final_text(events))
    print("\nNow with your code:")


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 13: What belongs on the counter?")
    print("\nSam:", QUESTION)
    if chosen():
        without_your_code(QUESTION)
    answer = ask(QUESTION)
    print("\nStella:", answer)


if __name__ == "__main__":
    main()
