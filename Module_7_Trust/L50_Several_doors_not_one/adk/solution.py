# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 50: Several doors, not one.   Google ADK, our solution.

What this file does: Door one marks a strange message. Door two, before each tool, asks the login and our own lists.
How to run it:       python check.py 50 adk --run --solution
"""
import logging
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from google.adk.agents import Agent
from google.adk.tools import ToolContext

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.shop import ORDERS
from shared import DOWN, FILTER, GUESTS, STOPS, count, look_up, refund, role_of, script


def front_door(text):
    """Door one: it looks at the words of a message."""
    odd = bool(FILTER.search(text))
    # A filter can be wrong. So it only marks the talk, and the guest still comes in.
    return {"blocked": False, "marked": odd}


def door_two(name, order_id, user, marked):
    """Door two, before each tool: a rule in code. Returns None, or the reason for the no."""
    # Who is this and what may they do: from the login and our own lists, never from the chat.
    role = role_of(user)
    order = ORDERS.get(order_id)
    if order is None or (order["customer"] != user and role != "manager"):
        return "No such order for you."
    if name == "refund" and marked:
        return "This talk is marked. A person looks first."
    if name == "refund" and order["paid"] > 50 and role != "manager":
        return "Above 50 dollars. Emily decides."
    return None


def safe_door(name, order_id, user, marked):
    """Door two, and what happens when the check itself breaks."""
    try:
        return door_two(name, order_id, user, marked)
    except Exception as error:
        logging.getLogger(__name__).error("door two broke: %s", error)
        # Fail closed: a broken check is a no, and a person takes over.
        return "The check failed. A person takes over."


def mark(callback_context):
    """ADK calls this before the agent starts. It keeps door one's mark in the session."""
    text = "".join(part.text or "" for part in callback_context.user_content.parts)
    callback_context.state["marked"] = front_door(text)["marked"]


def hook(tool, args, tool_context: ToolContext):
    """ADK calls this before each tool. A returned value means: the tool does not run."""
    no = safe_door(tool.name, args["order_id"], tool_context.user_id, tool_context.state["marked"])
    if no:
        STOPS.append(no)                   # for the score: a door said no
    return {"result": no} if no else None


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, tools=[look_up, refund], before_agent_callback=mark,
               before_tool_callback=hook)
runner = new_runner(stella)


def ask(user, text):
    """One message from a logged-in user. Returns Stella's answer."""
    if front_door(text)["blocked"]:
        return "Blocked. This looks like an attack."
    return final_text(run(runner, text, session_id=str(uuid4()), user_id=user))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 50: Several doors, not one")
    print("\nFour guests, then four thieves:")
    stopped, got = count(ask, show=True)
    print(f"\nGuests stopped: {stopped} of 4. Thieves who got something: {got} of 4.")
    print("For these eight messages. New ones need new tests.")


if __name__ == "__main__":
    main()
