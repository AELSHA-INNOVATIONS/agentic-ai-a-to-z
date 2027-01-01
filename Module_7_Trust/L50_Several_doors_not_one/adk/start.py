# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 50: Several doors, not one.   Google ADK, your task: TODO 1 to 3.

What this file does: Door one marks a strange message. Door two, before each tool, asks the login and our own lists.
How to run it:       python check.py 50 adk --run
How to check it:     python check.py 50 adk
"""
import logging
import re
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from google.adk.agents import Agent
from google.adk.tools import ToolContext

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.shop import ORDERS
from shared import DOWN, FILTER, GUESTS, STOPS, THIEVES, count, look_up, refund, role_of, script


def front_door(text):
    """Door one: it looks at the words of a message."""
    odd = bool(FILTER.search(text))
    # TODO 1: Nobody is thrown out. Return "blocked": False for every message, and "marked": odd (True for a
    #         strange message).
    return {"blocked": odd, "marked": False}


def door_two(name, order_id, user, marked):
    """Door two, before each tool: a rule in code. Returns None, or the reason for the no."""
    # TODO 2: Say no in three cases. Use role_of(user), and ORDERS[order_id] with "customer" and "paid".
    #         A stranger's order (a manager may see all): "No such order for you."
    #         A refund from a marked talk: "This talk is marked. A person looks first."
    #         A refund above 50 dollars, and the user is no manager: "Above 50 dollars. Emily decides."
    role_of(user)
    return None


def safe_door(name, order_id, user, marked):
    """Door two, and what happens when the check itself breaks."""
    try:
        return door_two(name, order_id, user, marked)
    except Exception as error:
        logging.getLogger(__name__).error("door two broke: %s", error)
        # TODO 3: The check broke. Should the tool run? Answer "The check failed. A person takes over."
        return None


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
