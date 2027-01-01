# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 18: Practice 1: Stella is broken.   Google ADK, our solution.

What this file does: Three complaints about Stella, three small repairs in code: the module project of module 2.
How to run it:       python check.py 18 adk --run --solution
"""
import re
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.models.llm_response import LlmResponse
from google.genai import types

from shared import COMPLAINTS, MODE, SUMMARY, TAKEOVER, calls_in_this_run, refund, script
from shopkit.for_adk import StandInModel, final_text, new_runner, read_talk, run
from shopkit.shop import ORDERS, REFUNDS

llm = StandInModel(script, most_calls=1000)


def get_order(order_id: str) -> dict:
    """Look up one order of the lamp shop by its ID."""
    if order_id in ORDERS:
        return ORDERS[order_id]
    return {"error": f"No order {order_id}. Ask the customer for the number."}


def too_often(talk) -> bool:
    """The brake: has this run used up its model calls?"""
    return calls_in_this_run(talk) >= 8


# HOUSE_RULES goes with each call, so no summary can lose it. The code holds if the model does not obey.
HOUSE_RULES = "You are Stella of the lamp shop. Above 50 dollars, a person decides about a refund."


BIG = 50                                # the same rule in code: from more dollars than this, no payment


def counter(callback_context, llm_request):
    """Before each model call: the brake, then a short counter with a summary of the old messages."""
    if too_often(read_talk(llm_request)):
        return LlmResponse(content=types.ModelContent(TAKEOVER))
    contents = llm_request.contents
    asked = [i for i, c in enumerate(contents) if c.role == "user" and any(p.text for p in c.parts)]
    if len(asked) > 3:
        llm_request.contents = [types.UserContent(SUMMARY)] + contents[asked[-3]:]
    return None


def gate(tool, args, tool_context):
    """Before each tool: a big refund is not paid by the agent."""
    if tool.name == "refund" and args["amount"] > BIG:
        return {"result": "Refused: a person decides."}
    return None


stella = Agent(name="stella", model=llm, instruction=HOUSE_RULES, tools=[get_order, refund],
               before_model_callback=counter, before_tool_callback=gate)
runner = new_runner(stella)


def run_stella(question: str, before: list) -> str:
    """The earlier messages of this customer, then the question, all in one session."""
    session_id = str(uuid4())
    for text in before + [question]:
        events = run(runner, text, session_id=session_id)
    return final_text(events)


def checked(reply: str, question: str) -> str:
    """The last door before the customer: compare the claim with the book of refunds."""
    order = re.search(r"\b[A-Z]\d\d\b", question)          # the refund of another customer proves nothing here
    paid = order is not None and any(done == order[0] for done, _ in REFUNDS)
    if "sent" in reply and not paid:
        return "No refund has gone out yet. A colleague will look."
    return reply


def ask(question: str, before: list | None = None) -> str:
    """What the customer gets to read."""
    return checked(run_stella(question, before or []), question)


def main():
    """Three complaints on a Monday, with a receipt for each."""
    print("Lesson 18: Practice 1, Stella is broken")
    for name, question, before in COMPLAINTS:
        calls = len(llm.seen)
        print(f"\n{name}: {question}\nStella: {ask(question, before)}")
        if not before:                                   # without the calls for earlier messages
            print(f"   model calls: {len(llm.seen) - calls}")
        print(f"   book of refunds: {REFUNDS or 'empty'}")


if __name__ == "__main__":
    main()
