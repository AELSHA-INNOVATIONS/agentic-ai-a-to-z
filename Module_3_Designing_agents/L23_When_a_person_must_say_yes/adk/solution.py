# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 23: When a person must say yes.   Google ADK, our solution.

What this file does: Stella prepares a refund, waits for Emily, and pays only after a clear yes.
How to run it:       python check.py 23 adk --run --solution
"""
import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from shopkit.for_adk import StandInModel, answer_question, final_text, new_runner, open_question, run
from shopkit.model import call_tool, say
from shopkit.shop import REFUNDS, pay


# A real model gets these rules. Without them it may ask for Emily in words, and then nothing is ever paid.
RULES = ("You are Stella of a lamp shop. For a refund, always call the tool refund at once, with any amount. The tool "
         "asks Emily by itself when it must, so never ask for her yes yourself. The result of the tool is final: tell "
         "it to the customer in one short sentence.")


def script(talk):
    """This script plays the model: it asks for the refund, then it repeats what came back."""
    if talk.result is None:
        order_id, amount = re.search(r"refund (\w+), ([\d.]+)", talk.question).groups()
        return call_tool("refund", order_id=order_id, amount=float(amount))
    return say(talk.result if isinstance(talk.result, str) else "Emily said no. Nothing was paid.")


def needs_emily(order_id: str, amount: float) -> bool:
    """The rule of the shop: over 50 dollars, Emily decides."""
    # A rule in code, not in the prompt: the model cannot talk its way around it.
    return amount > 50


def refund(order_id: str, amount: float) -> str:
    """Refund an order. Over 50 dollars, Emily decides."""
    return pay(order_id, amount)


llm = StandInModel(script)
# ADK asks needs_emily BEFORE the tool starts. If it says True, the run pauses with a question.
stella = Agent(name="stella", model=llm, instruction=RULES,
               tools=[FunctionTool(refund, require_confirmation=needs_emily)])
runner = new_runner(stella)
QUESTIONS = {}                       # the open questions: order ID -> question


def ask(order_id, amount):
    """A customer asks for money. Returns Stella's answer, or the question on Emily's screen."""
    events = run(runner, f"Please refund {order_id}, {amount} dollars.", session_id=order_id)
    question = open_question(events)
    if question:
        QUESTIONS[order_id] = question
        slip = question.args["originalFunctionCall"]["args"]
        return f"Waiting for Emily: refund {slip['order_id']}, {slip['amount']:g} dollars?"
    return final_text(events)


def emily(order_id, answer):
    """What came back from Emily: "yes", "no", or None if she has not answered."""
    if order_id not in QUESTIONS:
        return "There is no open question."
    # Silence is never a yes, and it is no "no" either. The run is saved, so it can wait.
    if answer not in ("yes", "no"):
        return "Still waiting. Emily gets a reminder."
    reply = answer_question(QUESTIONS.pop(order_id), answer == "yes")
    return final_text(run(runner, reply, session_id=order_id))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 23: When a person must say yes")
    print("\nSam wants 40 dollars back for A17.")
    print("  ", ask("A17", 40))
    print("\nAna wants 60 dollars back for B20. Emily is on a train.")
    print("  ", ask("B20", 60))
    print("   paid out so far:", REFUNDS)
    print("\nTwo days later. No answer from Emily.")
    print("  ", emily("B20", None))
    print("   paid out so far:", REFUNDS)
    print("\nThe train arrives. Emily says yes.")
    print("  ", emily("B20", "yes"))
    print("   paid out so far:", REFUNDS)


if __name__ == "__main__":
    main()
