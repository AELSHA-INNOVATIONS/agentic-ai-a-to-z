# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 55: Who answers when an agent is wrong?   Google ADK, our solution.

What this file does: Code checks a stop switch before each tool, and writes a record for each decision.
How to run it:       python check.py 55 adk --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from uuid import uuid4

from google.adk.agents import Agent
from google.adk.tools import ToolContext

from shopkit.real_model import chosen
from shopkit.for_adk import StandInModel, final_text, new_runner, run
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


def hook(tool, args, tool_context: ToolContext):
    """ADK calls this before each tool. A returned value means: the tool does not run."""
    no = before_tool(tool.name, args["order_id"], tool_context.user_id)
    return {"result": no} if no else None


llm = StandInModel(script)
stella = new_runner(Agent(name="stella", model=llm, tools=[look_up, refund], before_tool_callback=hook))


def ask(user, words):
    """A customer writes to Stella."""
    answer = new_case(user, words)
    if answer:
        return answer
    return final_text(run(stella, words, session_id=str(uuid4()), user_id=user))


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
