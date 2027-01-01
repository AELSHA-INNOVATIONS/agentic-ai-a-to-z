# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S08: One agent, any model.   LangGraph, your task: TODO 1 to 4.

What this file does: Stella asks for a role name, and one registry says which model that is.
How to run it:       python check.py S08 langgraph --run
How to check it:     python check.py S08 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # the cases and the gate: shared.py
from langchain.agents import create_agent
from shared import RULES, SORRY, WAITING, show
from stand_in_langgraph import connect, hello

from shopkit import shop
from shopkit.model import as_data

# TODO 1: Add "stella-main" (openai, model-a) and "stella-next" (anthropic, model-b), each with "provider" and "model".
MODELS = {}


def model_for(role: str):
    """The adapter: from a role name to a model of your framework."""
    # TODO 2: Build the model from MODELS[role]. Then use model_for(role) in the three places that name a model:
    #         stella(), test_hello() and night_hello().
    return connect("openai", "model-a")


def number_of(order_id: str) -> str:
    """Models write numbers in different ways. The tool decides how to read them."""
    # TODO 3: A new model may pass "a17" in small letters. Return the number in capitals.
    return order_id


def get_order(order_id: str) -> dict:
    """Look up one order. Give its number."""
    order = shop.ORDERS.get(number_of(order_id))
    return {"status": order["status"] if order else "unknown"}


def request_refund(order_id: str) -> dict:
    """Refund one order. Give its number."""
    number = number_of(order_id)
    order = shop.ORDERS.get(number)
    if not order:
        return {"status": "unknown"}
    if order["paid"] > 50:
        return {"status": "needs_approval"}
    reply = shop.pay(number, order["paid"])
    return {"status": "refunded" if reply.startswith("Refund paid") else "not_paid"}


def reply_of(text: str, statuses: list) -> str:
    """What Sam reads. Code has the last word, not the model."""
    # TODO 4: "needs_approval" in statuses: return WAITING. An empty text: return SORRY.
    return text


def stella(role: str):
    """The same rules and tools for every model."""
    return create_agent(connect("openai", "model-a"), system_prompt=RULES,
                        tools=[get_order, request_refund])


def ask(role: str, question: str) -> str:
    """One question of Sam."""
    out = stella(role).invoke({"messages": [("user", question)]})
    statuses = [as_data(m.content)["status"] for m in out["messages"] if m.type == "tool"]
    return reply_of(out["messages"][-1].text, statuses)


def test_hello(role: str) -> str:
    """The test of the team: does the model answer at all?"""
    return hello(connect("openai", "model-a"))


def night_hello(role: str) -> str:
    """The script that runs at night."""
    return hello(connect("openai", "model-a"))


def main():
    """One question, the gate, a refusal and a swap."""
    show(ask, reply_of, MODELS, test_hello, night_hello)


if __name__ == "__main__":
    main()
