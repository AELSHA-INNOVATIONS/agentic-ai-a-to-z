# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 15: Same model, better agent.   Google ADK, your task: TODO 1 to 3.

What this file does: A check in code holds back a reply without the order number, and sends it back with a reason.
How to run it:       python check.py 15 adk --run
How to check it:     python check.py 15 adk
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.models.llm_response import LlmResponse
from google.genai import types

from shared import HELD, MODE, PERSON, QUESTION, REASON, RULES, script
from shopkit.for_adk import StandInModel, final_text, new_runner, parts_of, run
from shopkit.shop import get_order
from shopkit.real_model import no_mistake

llm = StandInModel(script)


def number_missing(reply: str, log: list) -> bool:
    """True if an order number that was looked up is not in the reply."""
    # TODO 1: log holds (tool, args) pairs. Return True if one of the args["order_id"] is not in reply.
    return False


def send_back(reason: str) -> str:
    """The check in code sends a draft back. The reason says what is missing."""
    return reason


def check_reply(callback_context, llm_response):
    """Runs after each model call. It can hold back a draft before anybody reads it."""
    events = callback_context.session.events
    log = [(call.name, call.args) for event in events for call in event.get_function_calls()
           if call.name == "get_order"]
    draft = "".join(part.text or "" for part in parts_of(llm_response))
    if llm_response.get_function_calls() or not number_missing(draft, log):
        return None                              # a tool request, or a good reply
    answer = None
    # TODO 2: Add draft to HELD. Set answer to an LlmResponse that calls the tool "send_back" with reason=REASON.
    # TODO 3: After 8 model calls (events with role "model", plus this one), answer with PERSON instead.
    return answer


stella = Agent(name="stella", model=llm, instruction=RULES, tools=[get_order, send_back],
               after_model_callback=check_reply)
runner = new_runner(stella)


def ask(question: str) -> str:
    """The reply that Sam gets."""
    return final_text(run(runner, question, session_id=str(uuid4())))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 15: Same model, better agent")
    print("\nSam (he has two orders):", QUESTION)
    reply = ask(QUESTION)
    for draft in HELD:
        print(f"   held back: {draft}\n   reason:    {REASON}")
    print("Sam gets:", reply)
    no_mistake(bool(HELD) or "A17" not in reply)          # for a real model: did a draft forget the number?
    print("Model calls:", len(llm.seen))


if __name__ == "__main__":
    main()
