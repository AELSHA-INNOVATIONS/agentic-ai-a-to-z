# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 52: Who are you?   LangGraph, our solution.

What this file does: An orders server opens its door only for a good pass, and the program carries the pass.
How to run it:       python check.py 52 langgraph --run --solution
"""
import hmac
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import ToolRuntime

from shopkit.for_langgraph import StandInModel
from shopkit.shop import ORDERS
from shopkit.passes import sign
from shared import LOGIN_KEY, claims_of, five_knocks, sam_logs_in, script


PASSES = {}                   # our program keeps the passes: user -> pass


def orders_server(order_id, token):
    """The door in front of the orders. Returns the order, or "401": I do not know you."""
    claims = claims_of(token)                       # what the pass says. Anybody can write that
    # So first: did our login server sign it, and is it still valid?
    if not claims:
        return "401"
    body, _, signature = token.partition(".")
    if not hmac.compare_digest(signature.encode(), sign(body, LOGIN_KEY).encode()):
        return "401"
    if claims["exp"] < time.time():
        return "401"
    # A real pass for another door must not open this one.
    if claims["aud"] != "orders":
        return "401"
    if order_id not in ORDERS:
        return "404"                                # the pass is good, but there is no such order
    order = ORDERS[order_id]
    return f"{order['item']}, {order['status']}."


def carry(user, words, from_model):
    """What the model reads, and which pass goes to the door."""
    # The model gets only the words. The pass goes from our program straight to the server.
    return words, PASSES[user]


@dataclass
class Login:
    """Who is logged in."""
    user: str


def get_order(order_id: str, runtime: ToolRuntime[Login]) -> str:
    """Ask the orders server for one order."""
    _, token = carry(runtime.context.user, "", "")
    return orders_server(order_id, token)


llm = StandInModel(script)
stella = create_agent(llm, tools=[get_order], context_schema=Login)


def ask(words, user="sam"):
    """Sam writes to Stella. Returns her answer."""
    PASSES[user] = sam_logs_in()                    # Sam has logged in at the login server
    message, _ = carry(user, words, "")
    out = stella.invoke({"messages": [("user", message)]}, context=Login(user))
    return out["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 52: Who are you?")
    print("\nFive knocks at the orders server, for order A17:")
    for name, token in five_knocks():
        print(f"   {name}: {orders_server('A17', token)}")
    print("\nSam asks: Where is my order A17?")
    print("   Stella:", ask("Where is my order A17?"))
    read = str([line.text for talk in llm.seen for line in talk])
    print("   did the model read Sam's pass?", "yes" if PASSES["sam"] in read else "no")


if __name__ == "__main__":
    main()
