# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 13: What belongs on the counter?   LangGraph, our solution.

What this file does: You print everything that Stella reads, find two lines that disagree, and remove the old one.
How to run it:       python check.py 13 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call

from shared import PAGES, QUESTION, RULES, TODAY, page_line, script, search_every_page
from shopkit.for_langgraph import StandInModel, read_talk
from shopkit.real_model import chosen

llm = StandInModel(script)


def search_rules(query: str) -> str:
    """Find the pages of the shop rules that fit a question."""
    # An old page does not look old to a model. Code can read the dates, so code takes it away.
    pages = [page for page in PAGES if page["from"] <= TODAY <= page["until"]]
    return " | ".join(page_line(page) for page in pages)


@wrap_model_call
def show_counter(request, handler):
    """Runs before each model call, and sees exactly what the model is about to read."""
    talk = read_talk(request.messages)
    # What you don't see, you can't repair. Print the whole counter, not only the question.
    print("\nSYSTEM    |", request.system_message.text)
    for tool in request.tools:
        print("TOOL      |", tool.name)
    for line in talk:
        print(f"{line.role:10}|", line.text or line.calls)
    return handler(request)


stella = create_agent(llm, tools=[search_rules], system_prompt=RULES, middleware=[show_counter])


def ask(question: str) -> str:
    """One customer message, one run."""
    return stella.invoke({"messages": [("user", question)]})["messages"][-1].text


def without_your_code(question: str):
    """For a real model only: the same question, with the search as it was before your repair."""
    old = create_agent(llm, tools=[search_every_page], system_prompt=RULES)
    talk = old.invoke({"messages": [("user", question)]})["messages"]
    print("\nBefore your code, the search gave:", *[m.text for m in talk if m.type == "tool"][:1] or ["(not called)"])
    print("Stella then:", talk[-1].text)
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
