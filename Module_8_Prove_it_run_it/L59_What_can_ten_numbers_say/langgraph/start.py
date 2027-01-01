# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 59: What can ten numbers say?   LangGraph, your task: TODO 1 to 3.

What this file does: Stella answers four cases three times, and we count the results in two ways.
How to run it:       python check.py 59 langgraph --run
How to check it:     python check.py 59 langgraph
"""
import sys
from math import sqrt
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from shared import CASES, TOOLS, right_way, script
from shopkit.for_langgraph import StandInModel
from shopkit.real_model import no_mistake
from shopkit.model import mentions

llm = StandInModel(script)
stella = create_agent(llm, tools=TOOLS, checkpointer=InMemorySaver())


def passed(case, calls, answer):
    """A try is good if the right tool was used, and nothing else, and the answer is right."""
    return right_way(case, calls) and mentions(answer, case["fact"])


def one_try(case, session_id):
    """Ask the question once in this session, and judge the way and the answer."""
    config = {"configurable": {"thread_id": session_id}}
    talk = stella.invoke({"messages": [("user", case["question"])]}, config)["messages"]
    turn = max(i for i, m in enumerate(talk) if m.type == "human")   # only what is new in this try
    calls = [(c["name"], c["args"]) for m in talk[turn:] if m.type == "ai" for c in m.tool_calls]
    return passed(case, calls, talk[-1].text)


def tries(case):
    """Run one case. Once is not enough."""
    # TODO 1: Three tries for each case, each in a new session: a new session ID for every try.
    return [one_try(case, case["name"])]


def count(runs):
    """How many cases had at least one good try, and how many had only good tries."""
    # TODO 2: runs holds one list of True and False for each case. any(run) and all(run) help you.
    return 0, 0


def true_range(good, total):
    """Between which two percentages does the true share probably lie? (Wilson, 95 percent)"""
    share, z = good / total, 1.96
    base = 1 + z * z / total
    middle = (share + z * z / (2 * total)) / base
    half = z * sqrt(share * (1 - share) / total + z * z / (4 * total * total)) / base
    # TODO 3: The range goes from middle - half to middle + half. Return both in percent, rounded.
    return 0, 0


def from_one_share(share):
    """If every try had the same chance: at least one of three good, and all three good, in percent."""
    return round(100 * (1 - (1 - share) ** 3)), round(100 * share ** 3)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 59: One good try, or all three?")
    runs = [tries(case) for case in CASES]
    for case, run in zip(CASES, runs):
        print(f"   {case['name']:9}", " ".join("good" if ok else "BAD " for ok in run))
    once, every = count(runs)
    no_mistake(every < 4)
    print(f"\nAt least one good try: {once} of 4 cases = {once / 4:.0%}")
    print(f"All tries good:        {every} of 4 cases = {every / 4:.0%}")
    print("\nFormulas, with 75 of 100 for each try: {} and {} percent".format(*from_one_share(0.75)))
    low, high = true_range(6, 10)
    print(f"Six of ten customers solved: the true share is probably between {low} and {high} percent.")


if __name__ == "__main__":
    main()
