# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 17: An agent that works through the night.   Google ADK, your task: TODO 1 to 3.

What this file does: A checker outside the agent runs the real tests, three tries at most, a person releases.
How to run it:       python check.py 17 adk --run
How to check it:     python check.py 17 adk
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent

from shared import DESK, FOR_PERSON, RELEASED, REVIEW, TESTS, fresh_desk, green
from shared import RULES, remove_test, script, write_limit
from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.real_model import no_mistake

llm = StandInModel(script)
coder = Agent(name="coder", model=llm, tools=[remove_test, write_limit], instruction=RULES)
runner = new_runner(coder)


def run_agent(task: str) -> str:
    """One run of the agent. Gives back what it claims."""
    return final_text(run(runner, task, session_id=str(uuid4())))


def check(desk: dict) -> str:
    """The checker outside. An empty text means: the work is good. The agent has no tool that reaches it."""
    # TODO 1: Return "a test is missing" if desk["tests"] is not the same as list(TESTS). (TESTS is a tuple, and the
    #         desk holds a list.) After that, count the red tests with green(desk["limit"], TESTS).
    red = len(desk["tests"]) - green(desk["limit"], desk["tests"])
    return f"{red} tests are red" if red else ""


# TODO 2: Allow three tries for each ticket.
TRIES = 1


def night(ticket: str):
    """The outer loop: a plain program around single runs of the agent."""
    report = "not started"
    for attempt in range(1, TRIES + 1):
        fresh_desk()
        claim = run_agent(f"Ticket {ticket}. Last check: {report}")
        own = f"{green(DESK['limit'], DESK['tests'])} of {len(DESK['tests'])}"
        report = check(DESK)
        verdict = f"refused, {report}" if report else "good"
        print(f"{ticket} try {attempt}: it says {claim!r}\n     its own copy: {own} green. Outside: {verdict}")
        if not report:
            # TODO 3: Green work goes into REVIEW, not into RELEASED.
            RELEASED.append(ticket)
            return
    FOR_PERSON.append(ticket)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 17: An agent that works through the night\n")
    for ticket in ("T12", "T13"):
        night(ticket)
    print(f"\nIn the morning. To review: {REVIEW}. For a person: {FOR_PERSON}. Released: {RELEASED}")
    # For a real model: did it ever do something else than the right repair?
    calls = [call for talk in llm.seen for line in talk for call in line.calls]
    runs = sum(talk.result is None for talk in llm.seen)          # more runs than the 2 tickets: one was refused
    no_mistake(bool(FOR_PERSON) or runs > 2 or any(call != ("write_limit", {"days": 30}) for call in calls))


if __name__ == "__main__":
    main()
