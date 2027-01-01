# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 67: LangGraph or ADK?   Google ADK, your task: TODO 1 to 3.

What this file does: one small refund case, with a path that you draw, and a pause for Emily.
How to run it:       python check.py 67 adk --run
How to check it:     python check.py 67 adk
"""
import sys
import json
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.events import Event, RequestInput
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.workflow import Workflow
from google.genai import types

from shared import SLIPS, SORT, Slip, find, path, pay, question, tell, tell_story
from shopkit import shop
from shopkit.for_adk import StandInModel, final_text, run as run_turn
from shopkit.model import say

llm = StandInModel(lambda talk: say(json.dumps(SLIPS[talk.question])))
sorter = Agent(name="sorter", model=llm, instruction=SORT, output_schema=Slip)
WAITING = {}                   # case ID -> the open question


def look_up(ctx, node_input: Slip):
    """Fetch the order, and name the way: tell, pay or ask."""
    order = ctx.state["order"] = find(node_input.order_id)
    return Event(route=path(node_input.wish, order))


def answer(ctx):
    """Answer without money."""
    return Event(message=tell(ctx.state["order"]))


def settle(order: dict, node_input=None):
    """Pay. After a question, node_input is Emily's answer."""
    return Event(message=pay(order, node_input == {"yes": True}))


def draw():
    """The path: sort, look up, and then one of three ways."""
    # TODO 1: Three ways, three stations: "tell", "pay" and "ask". Now "pay" ends where no money moves.
    ways = {"tell": answer, "pay": answer, "ask": ask_emily}
    flow = Workflow(name="stella", edges=[("START", sorter, look_up), (look_up, ways), (ask_emily, settle)])
    return Runner(node=flow, app_name="shop", session_service=InMemorySessionService(), auto_create_session=True)


def ask_emily(order: dict):
    """A refund over 50 dollars waits here for Emily."""
    # TODO 2: Stop here and show question(order) to Emily: yield RequestInput(message=...).
    return {"yes": None}


def run(case_id, message):
    """Run until the end or until a question. Gives back (question or None, reply or None)."""
    events = run_turn(runner, message, session_id=case_id)
    ask = next((call for event in events for call in event.get_function_calls()), None)
    WAITING[case_id] = ask
    return (ask.args["message"], None) if ask else (None, final_text(events))


def start(case_id, letter):
    """A new letter."""
    return run(case_id, letter)


def answer_emily(case_id, yes):
    """Emily answers, perhaps days later. The case goes on where it stopped."""
    ask = WAITING.get(case_id)
    if ask is None:
        return None, None
    # TODO 3: Her answer is thrown away: it is always no. Hand over what she said.
    reply = types.FunctionResponse(id=ask.id, name=ask.name, response={"yes": False})
    return run(case_id, types.Content(role="user", parts=[types.Part(function_response=reply)]))


runner = draw()


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    tell_story("Google ADK", start, answer_emily)


if __name__ == "__main__":
    main()
