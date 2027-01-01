# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 55: Who answers when an agent is wrong?   LangGraph, our solution.

What this file does: Code checks a stop switch before each tool, and writes a record for each decision.
How to run it:       python check.py 55 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage

from shopkit.real_model import chosen
from shopkit.for_langgraph import StandInModel
from shopkit.shop import ORDERS, REFUNDS, pay
from shared import PAGE, RAN, RECORDS, evening, look_up, press_stop, refund, script, stop_after


def before_tool(name, order_id, user):
    """Code looks before each tool. Returns None, or the reason why the tool does not run."""
    no = None
    order = ORDERS.get(order_id)                 # a model can name an order that does not exist
    if order is None or order["customer"] != user:
        no = "No such order for you. The tool did not run."
    # The switch stands in the house book and is read before every single tool, not in the prompt.
    if PAGE["stopped"]:
        no = "Stopped. The tool did not run."
    if no is None and name == "refund" and order["paid"] > 50:
        no = "Above 50 dollars. Emily decides."
    write_record(user, f"{name} {order_id}", order, no or "done")
    return no


def new_case(user, words):
    """A new message arrives. Returns an answer if Stella must not take the case."""
    # While Stella is stopped, new cases go to a person, before any model is asked.
    if PAGE["stopped"]:
        write_record(user, words, None, "to a person")
        return "A person takes over."
    return None


def write_record(user, asked, order, decided):
    """One line for one decision. Everything comes from the program, nothing from Stella's words."""
    if order:
        evidence = f"shop: paid {order['paid']} dollars"
    else:
        evidence = "house book: stopped" if PAGE["stopped"] else "shop: no such order"
    RECORDS.append({"who": "Stella", "for_whom": user, "version": PAGE["version"],
                    "asked": asked, "evidence": evidence, "decided": decided})


@dataclass
class Login:
    """Who is logged in."""
    user: str


@wrap_tool_call
def hook(request, handler):
    """LangChain calls this before each tool."""
    call = request.tool_call
    no = before_tool(call["name"], call["args"]["order_id"], request.runtime.context.user)
    return ToolMessage(no, tool_call_id=call["id"]) if no else handler(request)


llm = StandInModel(script)
stella = create_agent(llm, tools=[look_up, refund], middleware=[hook], context_schema=Login)


def ask(user, words):
    """A customer writes to Stella."""
    answer = new_case(user, words)
    if answer:
        return answer
    out = stella.invoke({"messages": [("user", words)]}, context=Login(user))
    return out["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 55: Who answers when an agent is wrong?")
    print("\nOne evening. Emily presses stop while Sam's case is running.")
    # A real model may not pay before the stop. So our code first makes one payment, through the same check.
    if chosen() and before_tool("refund", "A03", "sam") is None:
        print("   Before the stop, our code pays for A03:", pay("A03", ORDERS["A03"]["paid"]))
    evening(ask)
    print("   paid out:", REFUNDS)
    print("   tools that ran:", len(RAN))
    print(f"\nThe record of that evening, {len(RECORDS)} lines:")
    for line in RECORDS:
        print("  ", " | ".join(str(value) for value in line.values()))
    PAGE["stopped"] = False                  # the next morning, Stella is switched on again
    before = list(RECORDS)
    print("\nLater, Ana asks why. Stella says:", ask("ana", "Why did you refuse B20?"))
    print("   did her story change the record?", "no" if RECORDS[:len(before)] == before else "yes")


if __name__ == "__main__":
    main()
