# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 44: Build a research team.   Google ADK, our solution.

What this file does: Three helpers read their own sources, and the report says what nobody has read.
How to run it:       python check.py 44 adk --run --solution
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

# No source twice, none forgotten. Code can check that before anybody starts.
ORDERS = {"tests": TESTS, "prices": PRICES, "safety": SAFETY}


def field_for(name: str) -> str:
    """The field into which a helper writes its result."""
    return name                      # nobody writes over the work of another helper


def finish(found: dict) -> str:
    """The writer: all lines of all helpers, and then what is missing."""
    lines = [line for text in found.values() for line in text.splitlines()]
    report = "\n".join(lines)
    # A source counts as read only if a line of the report names it.
    missing = [source for source in SOURCES if not any(f"({source}," in line for line in lines)]
    if missing:
        report += f"\n{len(missing)} of {len(SOURCES)} sources missing: {', '.join(missing)}"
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
