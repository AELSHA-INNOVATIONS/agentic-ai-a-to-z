# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 61: What does a solved case cost?   LangGraph, your task: TODO 1 to 3.

What this file does: one case with five calls to the model, and what it costs.
How to run it:       python check.py 61 langgraph --run
How to check it:     python check.py 61 langgraph
"""
import sys
from itertools import count
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langchain.agents.middleware import dynamic_prompt

from shared import HOUSE_RULES, QUESTION, TOOLS, cents, counter, script
from shopkit.for_langgraph import StandInModel

CLOCK = count(7)          # a clock that moves one second with each look, so that every run is the same


def now():
    """What the clock says."""
    return f"Now: Monday, 08:14:{next(CLOCK):02d}."


def same_beginning(before, this):
    """How many letters at the start are the same. Only this part can come from the cache."""
    # TODO 1: Count from the first letter, as long as before and this have the same letter.
    return 0


def house_rules():
    """The first thing on the counter. It never changes, so the provider can reuse its work."""
    # TODO 2: This first line is new in each call. Move now() to the end of the question, in with_time().
    return f"{now()}\n{HOUSE_RULES}"


def with_time(question):
    """The time stands at the end, beside the question. It is written once and then stays."""
    return question


def solved_case(tries, cents_per_try, help_of_100, help_cents=300):
    """Cents for one solved case: all tries, plus the people who help with some of 100 cases."""
    # TODO 3: Add the people: help_of_100 cases of 100 need help, and each help costs help_cents.
    return tries * cents_per_try


@dynamic_prompt
def rules(request):
    """LangChain asks for the system prompt before each call."""
    return house_rules()


def run_case():
    """One case with five calls. Gives back what the model was given in each call."""
    llm = StandInModel(script)
    stella = create_agent(llm, tools=TOOLS, middleware=[rules])
    stella.invoke({"messages": [("user", with_time(QUESTION))]})
    return llm.seen


def measure(talks):
    """Letters read in all calls, and how many of them were the same as in the call before."""
    texts = [counter(talk) for talk in talks]
    cached = sum(same_beginning(before, this) for before, this in zip(texts, texts[1:]))
    return sum(map(len, texts)), cached


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 61: The line that costs money")
    talks = run_case()
    read, cached = measure(talks)
    print(f"\nOne case, {len(talks)} calls, about {round(read, -3):,} tokens read.")
    print(f"   same beginning as in the call before: about {round(cached, -3):,} tokens")
    print(f"   the bill if nothing comes from the cache: {cents(read, 0):.1f} cents")
    print(f"   your bill:                                {cents(read, cached):.1f} cents")
    print("\nOne solved case, with people's help:")
    print(f"   small model, 3 tries:  {solved_case(3, 0.8, 20):.0f} cents")
    print(f"   strong model, 1 try:   {solved_case(1, 8, 5):.0f} cents")


if __name__ == "__main__":
    main()
