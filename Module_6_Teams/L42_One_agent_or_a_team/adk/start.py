# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 42: One agent or a team?   Google ADK, your task: TODO 1 to 3.

What this file does: One agent and a team of four get the same cases and the same budget, and the count decides.
How to run it:       python check.py 42 adk --run
How to check it:     python check.py 42 adk
"""
import re
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # cases and script: shared.py
from google.adk.agents import Agent
from shared import RULES, CASES, PAGE, REFUND, REPAIR, script, tokens

from shopkit.for_adk import StandInModel, final_text, new_runner, run

BUDGET = 6000                  # tokens for one case
# TODO 1: The team gets the same budget as one Stella.
TEAM_BUDGET = 4 * BUDGET
BUDGETS = {"one Stella": BUDGET, "team": TEAM_BUDGET}


def read_page(name: str) -> dict:
    """Read one page."""
    return {"text": PAGE.get(name, f"There is no page {name}.")}


llm = StandInModel(script)
agent = Agent(name="stella", model=llm, instruction=RULES, tools=[read_page])
runner = new_runner(agent)


def read(names: list) -> str:
    """One agent with its own, empty head reads these pages."""
    task = "Please read: " + ", ".join(names)
    return final_text(run(runner, task, session_id=str(uuid4())))


def run_case(build: str, kind: str, case: str) -> dict:
    """One case, by one of the two builds: what came out, and what it cost."""
    pages, first = CASES[kind][case], len(llm.seen)
    replies = [read(pages)] if build == "one Stella" else [read([name]) for name in pages]
    text = " ".join(replies)
    promises = sorted({p for p in (REPAIR, REFUND) if p in text})
    prices = dict(re.findall(r"(\w+): (\d+) dollars", text))
    cost = sum(tokens(talk) for talk in llm.seen[first:])
    if kind == "lamp":
        good = len(promises) == 1
    else:
        good = len(prices) == 4                  # a comparison needs all four suppliers
    return {"solved": good and cost <= BUDGETS[build], "promises": promises, "tokens": cost}


def count(results: list) -> dict:
    """The counts of one build for one kind of work."""
    # TODO 2: Count the solved cases and add up the tokens. A clash is a case whose list r["promises"] holds two or
    #         more promises: count these cases, too.
    return {"solved": len(results), "clashes": 0, "tokens": 0}


def choose(table: dict) -> str:
    """The build for one kind of work. table: build -> counts."""
    # TODO 3: Return the build with the most solved cases. On a tie, the one with fewer tokens.
    return "team"


def main():
    """The same cases for both builds, one table for each kind of work."""
    print("Lesson 42: One Stella against a team")
    for kind, cases in CASES.items():
        table = {build: count([run_case(build, kind, case) for case in cases]) for build in BUDGETS}
        print(f"\nWork: {kind}  ({len(cases)} cases)")
        for build, row in table.items():
            print(f"   {build:10}  solved {row['solved']}  clashes {row['clashes']}  "
                  f"tokens {row['tokens']:5}  budget for each case {BUDGETS[build]}")
        best = choose(table)
        print(f"   Take {best}: it solved {table[best]['solved']} of {len(cases)} within the budget.")


if __name__ == "__main__":
    main()
