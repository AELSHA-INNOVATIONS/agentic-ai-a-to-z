# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 18: Practice 1: Stella is broken.   LangGraph, your task: TODO 1 to 4.

What this file does: Three complaints about Stella, three small repairs in code: the module project of module 2.
How to run it:       python check.py 18 langgraph --run
How to check it:     python check.py 18 langgraph
"""
import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call, wrap_tool_call
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from shared import COMPLAINTS, MODE, SUMMARY, TAKEOVER, calls_in_this_run, refund, script
from shopkit.for_langgraph import StandInModel, read_talk
from shopkit.shop import ORDERS, REFUNDS

llm = StandInModel(script, most_calls=1000)


def get_order(order_id: str) -> dict:
    """Look up one order of the lamp shop by its ID."""
    if order_id in ORDERS:
        return ORDERS[order_id]
    # TODO 1: The model obeys this error text. Say which order is unknown, and what the model must do next.
    return {"error": "error"}


def too_often(talk) -> bool:
    """The brake: has this run used up its model calls?"""
    # TODO 2: Nothing stops a model that keeps trying. Return True from 8 calls on: calls_in_this_run(talk).
    return False


# TODO 3: Ana got 60 dollars: the rule got lost in her long talk. Write it into HOUSE_RULES (words for the model,
#         with "50 dollars" in them), and set BIG to 50 (the same rule in code).
HOUSE_RULES = "You are Stella of the lamp shop."
BIG = 1_000_000


@wrap_model_call
def counter(request, handler):
    """Before each model call: the brake, then a short counter with a summary of the old messages."""
    if too_often(read_talk(request.messages)):
        return AIMessage(TAKEOVER)
    asked = [i for i, message in enumerate(request.messages) if message.type == "human"]
    if len(asked) > 3:
        request = request.override(messages=[HumanMessage(SUMMARY)] + request.messages[asked[-3]:])
    return handler(request)


@wrap_tool_call
def gate(request, handler):
    """Before each tool: a big refund is not paid by the agent."""
    call = request.tool_call
    if call["name"] == "refund" and call["args"]["amount"] > BIG:
        return ToolMessage("Refused: a person decides.", tool_call_id=call["id"])
    return handler(request)


stella = create_agent(llm, tools=[get_order, refund], system_prompt=HOUSE_RULES, middleware=[counter, gate])


def run_stella(question: str, before: list) -> str:
    """The earlier messages of this customer, then the question."""
    messages = []
    for text in before:
        messages += [("user", text), ("assistant", "Noted.")]
    state = stella.invoke({"messages": messages + [("user", question)]}, {"recursion_limit": 2000})
    return state["messages"][-1].text


def checked(reply: str, question: str) -> str:
    """The last door before the customer: compare the claim with the book of refunds."""
    order = re.search(r"\b[A-Z]\d\d\b", question)          # the refund of another customer proves nothing here
    paid = order is not None and any(done == order[0] for done, _ in REFUNDS)
    # TODO 4: "Your refund is sent" goes out, also when nothing was paid. If "sent" is in reply and not paid,
    #         return "No refund has gone out yet. A colleague will look."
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
