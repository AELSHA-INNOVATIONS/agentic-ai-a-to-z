# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 52: Who are you?   LangGraph, your task: TODO 1 to 3.

What this file does: An orders server opens its door only for a good pass, and the program carries the pass.
How to run it:       python check.py 52 langgraph --run
How to check it:     python check.py 52 langgraph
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
    # TODO 1: Return "401" if there are no claims. Then take the two parts of the pass:
    #         body, _, signature = token.partition("."). Return "401" if signature is not the same as
    #         sign(body, LOGIN_KEY). Compare them with hmac.compare_digest(a.encode(), b.encode()), the safe way.
    #         Return "401" too if claims["exp"] is in the past (time.time()).
    # TODO 2: Was this pass made for me? "401" if claims["aud"] is not "orders".
    if order_id not in ORDERS:
        return "404"                                # the pass is good, but there is no such order
    order = ORDERS[order_id]
    return f"{order['item']}, {order['status']}."


def carry(user, words, from_model):
    """What the model reads, and which pass goes to the door."""
    # TODO 3: The model must not see the pass. carry gives back two things: the words for the model, and the pass for
    #         the door. Put only the words into the first, and take the second from PASSES[user]. Don't use
    #         from_model: that is a pass which the model has written itself.
    #         Then the model needs no place for a pass: in get_order below, delete the token parameter, and give carry
    #         an empty text ("") instead of token.
    return f"{words} My pass: {PASSES[user]}", from_model


@dataclass
class Login:
    """Who is logged in."""
    user: str


def get_order(order_id: str, runtime: ToolRuntime[Login], token: str = "") -> str:
    """Ask the orders server for one order."""
    _, token = carry(runtime.context.user, "", token)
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
