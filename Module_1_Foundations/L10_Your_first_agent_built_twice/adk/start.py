# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 10: Your first agent, built twice.   Google ADK, your task: TODO 1 to 3.

What this file does: Stella answers three messages, and keeps the talks of Sam and Ana apart.
How to run it:       python check.py 10 adk --run
How to check it:     python check.py 10 adk
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from shopkit.for_adk import StandInModel, final_text, run
from shopkit.model import call_tool, say
from shopkit.shop import get_order


def script(talk):
    """This script plays the model. It uses only what is in the talk that it was given."""
    records = talk.results("get_order")
    if "A17" in talk.question:
        if talk.result is not None:
            return say(f"It was {talk.result['status']}.")
        return call_tool("get_order", order_id="A17") if talk.tools else say("I have no tool for that.")
    if "signed" in talk.question:
        return say(f"It was signed for by {records[-1]['signed_by']}." if records else "Signed for what?")
    return say(f"Your {records[-1]['item']} was {records[-1]['status']}." if records
               else "What is your order number?")


llm = StandInModel(script)
# A ready-made agent: the loop from the model to the tool and back is already inside.
# TODO 1: Close the loop: give Stella her tool, get_order.
stella = Agent(
    name="stella",
    model=llm,
    instruction="Help the customers of the lamp shop.",
    tools=[],
)


def ask(text, session_id):
    """Send one message to Stella and return her answer."""
    # TODO 2: Every message gets a new, empty place to save. Move the runner out of ask(), so that there is only one.
    runner = Runner(app_name="shop", agent=stella, session_service=InMemorySessionService(),
                    auto_create_session=True)
    # TODO 3: One conversation, one ID. This one is the same for everybody.
    events = run(runner, text, session_id="test")
    return final_text(events) or "(silence)"


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 10: Your first agent, built twice")
    for session_id, name, text in (("sam-1", "Sam", "Where is A17?"),
                                   ("sam-1", "Sam", "And who signed for it?"),
                                   ("ana-1", "Ana", "Hi, where is my lamp?")):
        print(f"\n[{session_id}] {name}: {text}")
        print(f"[{session_id}] Stella: {ask(text, session_id)}")
    print("\nMessages that the model was given in each call:", *[len(talk) for talk in llm.seen])


if __name__ == "__main__":
    main()
