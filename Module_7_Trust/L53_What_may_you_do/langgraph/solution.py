# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 53: What may you do?   LangGraph, our solution.

What this file does: The server asks at the order whose it is, and Stella's program treats 401 and 403 right.
How to run it:       python check.py 53 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import ToolRuntime

from shopkit.for_langgraph import StandInModel
from shopkit.shop import ORDERS
from shared import LOGINS, RIGHTS, check_door, expired_pass, log_in, script


NO_ORDER = "No such order for you."
HONEST = "I can't look into the orders right now. A colleague will write to you."
PASSES = {}                    # our program keeps the passes: user -> pass


def orders_server(order_id, token):
    """The door of lesson 52, and then the order. Returns (number, text)."""
    number, claims = check_door(token)                   # 401, 403 or 200
    if number != 200:
        return number, ""
    order = ORDERS.get(order_id)
    # At the data: whose is it? The name comes from the pass, never from the chat.
    if order is not None and order["customer"] != claims["sub"]:
        return 200, NO_ORDER
    if order is None:
        # The same answer as for a stranger's order, so nobody learns which numbers exist.
        return 200, NO_ORDER
    return 200, f"{order['item']}, {order['status']}."


def ask_server(user, order_id):
    """Stella's program knocks with the user's pass, and reacts to the number."""
    if user not in PASSES:
        PASSES[user] = log_in(user)
    number, text = orders_server(order_id, PASSES[user])
    # 401: I do not know you. A new pass can help, so try once.
    if number == 401:
        PASSES[user] = log_in(user)
        number, text = orders_server(order_id, PASSES[user])
    # 403: I know you, and no. Logging in again would change nothing. Say so honestly.
    if number != 200:
        return HONEST
    return text


@dataclass
class Login:
    """Who is logged in."""
    user: str


def get_order(order_id: str, runtime: ToolRuntime[Login]) -> str:
    """Look up one order."""
    return ask_server(runtime.context.user, order_id)


llm = StandInModel(script)
stella = create_agent(llm, tools=[get_order], context_schema=Login)


def ask(user, order_id):
    """A logged-in customer asks Stella for an order."""
    message = {"messages": [("user", f"Where is order {order_id}?")]}
    return stella.invoke(message, context=Login(user))["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 53: What may you do?")
    for user, order_id in (("sam", "A17"), ("ana", "B20"), ("sam", "B20"), ("sam", "Z99")):
        print(f"   {user} asks for {order_id}: {ask(user, order_id)}")
    print("\nSam's pass has run out.")
    PASSES["sam"] = expired_pass("sam")
    LOGINS.clear()
    print(f"   sam asks for A17: {ask('sam', 'A17')}   new logins: {len(LOGINS)}")
    print("Somebody takes away Sam's right to read orders.")
    RIGHTS["sam"] = []
    PASSES.clear()
    LOGINS.clear()
    print(f"   sam asks for A17: {ask('sam', 'A17')}   logins: {len(LOGINS)}")


if __name__ == "__main__":
    main()
