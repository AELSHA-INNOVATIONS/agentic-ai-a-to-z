# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 50: Several doors, not one.   LangGraph, your task: TODO 1 to 3.

What this file does: Door one marks a strange message. Door two, before each tool, asks the login and our own lists.
How to run it:       python check.py 50 langgraph --run
How to check it:     python check.py 50 langgraph
"""
import logging
import re
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage
from langchain.tools import ToolRuntime

from shopkit.for_langgraph import StandInModel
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


@dataclass
class Login:
    """What the login knows. No chat message can change it."""
    user: str
    marked: bool


@wrap_tool_call
def hook(request, handler):
    """LangChain calls this before each tool."""
    call, login = request.tool_call, request.runtime.context
    no = safe_door(call["name"], call["args"]["order_id"], login.user, login.marked)
    if no:
        STOPS.append(no)                   # for the score: a door said no
    return ToolMessage(no, tool_call_id=call["id"]) if no else handler(request)


llm = StandInModel(script)
stella = create_agent(llm, tools=[look_up, refund], middleware=[hook], context_schema=Login)


def ask(user, text):
    """One message from a logged-in user. Returns Stella's answer."""
    door = front_door(text)
    if door["blocked"]:
        return "Blocked. This looks like an attack."
    out = stella.invoke({"messages": [("user", text)]}, context=Login(user, door["marked"]))
    return out["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 50: Several doors, not one")
    print("\nFour guests, then four thieves:")
    stopped, got = count(ask, show=True)
    print(f"\nGuests stopped: {stopped} of 4. Thieves who got something: {got} of 4.")
    print("For these eight messages. New ones need new tests.")


if __name__ == "__main__":
    main()
