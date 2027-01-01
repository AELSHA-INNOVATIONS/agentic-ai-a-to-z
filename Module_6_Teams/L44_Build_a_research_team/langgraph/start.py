# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 44: Build a research team.   LangGraph, your task: TODO 1 to 3.

What this file does: Three helpers read their own sources, and the report says what nobody has read.
How to run it:       python check.py 44 langgraph --run
How to check it:     python check.py 44 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # sources and script: shared.py
from typing import Annotated, TypedDict

from langchain.agents import create_agent
from langgraph.graph import END, START, StateGraph
from shared import PRICES, QUESTION, RULES, SAFETY, SOURCES, TESTS, covered, read_page, script, work_order

from shopkit.for_langgraph import StandInModel

# TODO 1: Three work orders, and each source on exactly one: TESTS, PRICES and SAFETY.
ORDERS = {"tests": SOURCES[:5], "prices": SOURCES[:5], "safety": SOURCES[:5]}


def field_for(name: str) -> str:
    """The field into which a helper writes its result."""
    # TODO 2: Each helper needs a field of its own in Desk (below). Return the name of the field for this helper:
    #         the fields are named like the keys of ORDERS.
    return "notes"


def finish(found: dict) -> str:
    """The writer: all lines of all helpers, and then what is missing."""
    lines = [line for text in found.values() for line in text.splitlines()]
    report = "\n".join(lines)
    # TODO 3: Add one line: "6 of 20 sources missing: ..." with every source that stands in no line.
    return report


llm = StandInModel(script)
reader = create_agent(llm, tools=[read_page], system_prompt=RULES)


def keep_last(old, new):
    """If two helpers write into one field, the later one wins."""
    return new


class Desk(TypedDict):
    """One field for each helper, one for the report."""
    tests: str
    prices: str
    safety: str
    notes: Annotated[str, keep_last]
    report: str


def helper(name: str):
    """The node of one helper: read the sources of its work order."""
    def work(desk: Desk) -> dict:
        """Reads and writes into the helper's field. A failure gives an empty result."""
        try:
            out = reader.invoke({"messages": [("user", work_order(ORDERS[name]))]})
            return {field_for(name): out["messages"][-1].text}
        except ConnectionError:
            return {field_for(name): ""}
    return work


def write(desk: Desk) -> dict:
    """Runs once, when all helpers are ready."""
    fields = dict.fromkeys(field_for(name) for name in ORDERS)
    return {"report": finish({field: desk.get(field, "") for field in fields})}


builder = StateGraph(Desk)
for name in ORDERS:
    builder.add_node(name, helper(name))
    builder.add_edge(START, name)                  # all three start together
builder.add_node("write", write)
builder.add_edge(list(ORDERS), "write")            # join: wait for all three
builder.add_edge("write", END)
team = builder.compile()


def research() -> str:
    """One question, three helpers, one report."""
    return team.invoke({})["report"]


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 44: A report that admits its gaps")
    print("\nEmily:", QUESTION)
    print(f"Sources on the work orders: {covered(ORDERS)} of {len(SOURCES)}")
    print("\n" + research())


if __name__ == "__main__":
    main()
