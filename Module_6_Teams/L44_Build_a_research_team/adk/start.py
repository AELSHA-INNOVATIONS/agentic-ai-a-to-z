# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 44: Build a research team.   Google ADK, your task: TODO 1 to 3.

What this file does: Three helpers read their own sources, and the report says what nobody has read.
How to run it:       python check.py 44 adk --run
How to check it:     python check.py 44 adk
"""
import logging
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # sources and script: shared.py
from google.adk.agents import Agent
from google.adk.events import Event
from google.adk.workflow import JoinNode, Workflow, node
from shared import PRICES, QUESTION, RULES, SAFETY, SOURCES, TESTS, covered, read_page, script, work_order

from shopkit.for_adk import StandInModel, final_text, new_runner, run

# TODO 1: Three work orders, and each source on exactly one: TESTS, PRICES and SAFETY.
ORDERS = {"tests": SOURCES[:5], "prices": SOURCES[:5], "safety": SOURCES[:5]}


def field_for(name: str) -> str:
    """The field into which a helper writes its result."""
    # TODO 2: Each helper needs a field of its own in ctx.state (see work below). Return the name of the
    #         field for this helper: the fields are named like the keys of ORDERS.
    return "notes"


def finish(found: dict) -> str:
    """The writer: all lines of all helpers, and then what is missing."""
    lines = [line for text in found.values() for line in text.splitlines()]
    report = "\n".join(lines)
    # TODO 3: Add one line: "6 of 20 sources missing: ..." with every source that stands in no line.
    return report


llm = StandInModel(script)
reader = Agent(name="reader", model=llm, instruction=RULES, tools=[read_page])


def helper(name: str):
    """The node of one helper: read the sources of its work order."""
    async def work(ctx):
        """Reads and writes into the helper's field. A failure gives an empty result."""
        try:
            ctx.state[field_for(name)] = await ctx.run_node(reader, work_order(ORDERS[name]))
        except Exception as error:             # ADK packs the error of a helper into one of its own
            logging.getLogger(__name__).info("helper %s failed: %s", name, error)
            ctx.state[field_for(name)] = ""
        return name
    return node(work, name=name, rerun_on_resume=True)


@node(rerun_on_resume=True)
async def write(ctx, node_input: dict):
    """Runs once, when all helpers are ready."""
    fields = dict.fromkeys(field_for(name) for name in ORDERS)
    return Event(message=finish({field: ctx.state.get(field) or "" for field in fields}))


helpers = tuple(helper(name) for name in ORDERS)              # all three start together
team = Workflow(name="desk", edges=[("START", helpers, JoinNode(name="join"), write)])
runner = new_runner(team)


def research() -> str:
    """One question, three helpers, one report."""
    return final_text(run(runner, QUESTION, session_id=str(uuid4())))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 44: A report that admits its gaps")
    print("\nEmily:", QUESTION)
    print(f"Sources on the work orders: {covered(ORDERS)} of {len(SOURCES)}")
    print("\n" + research())


if __name__ == "__main__":
    main()
