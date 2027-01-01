# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 59: What can ten numbers say?   LangGraph, our solution.

What this file does: Stella answers four cases three times, and we count the results in two ways.
How to run it:       python check.py 59 langgraph --run --solution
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
    """Run one case three times. Each try is a new session, so she cannot read her last answer."""
    return [one_try(case, f"{case['name']}-{number}") for number in (1, 2, 3)]


def count(runs):
    """How many cases had at least one good try, and how many had only good tries."""
    return sum(any(run) for run in runs), sum(all(run) for run in runs)


def true_range(good, total):
    """Between which two percentages does the true share probably lie? (Wilson, 95 percent)"""
    share, z = good / total, 1.96
    base = 1 + z * z / total
    middle = (share + z * z / (2 * total)) / base
    half = z * sqrt(share * (1 - share) / total + z * z / (4 * total * total)) / base
    # From the middle, go one half down and one half up. Then make percentages.
    return round(100 * (middle - half)), round(100 * (middle + half))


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
