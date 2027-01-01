# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 26: Systems you don't own.   LangGraph, your task: TODO 1 to 3.

What this file does: a busy parcel company is asked again in one place only, with clear rules.
How to run it:       python check.py 26 langgraph --run
How to check it:     python check.py 26 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent

from shopkit.for_langgraph import StandInModel
from shared import ASKED, WAITS, ask_company, reset, script_for, sleep

# Three layers. How often does each one try? They multiply.
# TODO 1: Leave the repeating in one place only: "web" keeps 3, the other two get 1.
TRIES = {"web": 3, "tool": 3, "agent": 3}
BUSY = "The parcel company is busy. I will look again later."


class Refused(Exception):
    """403: asking again cannot help."""


def web_call(order_id):
    """Layer 1: asks the company. Only this layer repeats."""
    for number in range(TRIES["web"]):
        status, seconds, parcel = ask_company(order_id)
        if status == 200:
            return parcel
        # TODO 2: For status 403, raise Refused. Otherwise, before the next try, sleep for `seconds` (the wait that
        #         the company names), or for 2 ** number if it names none.
        if number < TRIES["web"] - 1:
            sleep(1)
    return None


def get_parcel_status(order_id: str) -> dict:
    """Where one parcel is now."""
    # Layer 2: the tool
    for _ in range(TRIES["tool"]):
        try:
            parcel = web_call(order_id)
        except Refused:
            return {"error": "I am not allowed to see this parcel."}
        if parcel:
            return parcel
    # TODO 3: Give the model one honest sentence instead of "error 429": BUSY.
    return {"error": "error 429"}


llm = StandInModel(script_for(TRIES))
stella = create_agent(llm, tools=[get_parcel_status])          # layer 3: the agent


def ask():
    """Sam asks where A17 is. Returns Stella's answer."""
    return stella.invoke({"messages": [("user", "Where is A17?")]})["messages"][-1].text


def count(tries, *answers):
    """Asks once with these settings, and counts the questions at the company."""
    saved = dict(TRIES)
    TRIES.update(tries)
    reset(*answers)
    try:
        ask()
    finally:
        TRIES.update(saved)
    return len(ASKED)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 26: Systems you don't own")
    print("\nThe parcel company is busy the whole time.")
    before = count({"web": 3, "tool": 3, "agent": 3})
    now = count({})
    print(f"   Questions at their window: before {before}, now {now}.")
    print("\nThe company says 403, not allowed.")
    print("   Questions:", count({}, (403, None)))
    print("\nBusy once, and they say: wait 20 seconds.")
    reset((429, 20), (200, None))
    answer = ask()
    print("   waited:", WAITS, "seconds")
    print("   Stella:", answer)


if __name__ == "__main__":
    main()
