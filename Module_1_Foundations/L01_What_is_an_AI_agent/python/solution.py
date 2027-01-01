# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 1: What is an AI agent?   Python only, our solution.

What this file does: Five customers ask where their order is: first a tiny agent answers, then a fixed path in code.
How to run it:       python check.py 1 --run --solution
"""
import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from shopkit.shop import get_order

QUESTIONS = ["Where is my order A17?", "Where is A03?", "Has B20 arrived?",
             "Any news about A17?", "Where is my order A71?"]
# Four short jobs. You decide for each one: "workflow" or "agent"?
JOBS = ["Each new invoice: read the total, save it, send a thank-you.",
        "A parcel is lost: what to check next depends on what turns up.",
        "Each return form: check the date, then print a label.",
        "The till and the bank disagree: search until you find out why."]
CALLS = []          # one entry for each model call


def sentence(number: str, record: dict) -> str:
    """The words for Sam. The agent and the workflow use the same ones."""
    if "error" in record:
        return f"I can't find order {number}. Can you check the number?"
    return f"Order {number}: {record['status']}."


def model(messages: list):
    """A stand-in plays the model. It may use only what is in the messages."""
    CALLS.append(len(messages))
    number = re.search(r"[A-Z]\d\d", messages[0])[0]
    if len(messages) == 1:
        return {"tool": "get_order", "order_id": number}     # "please look this up"
    return sentence(number, messages[1])


def agent(question: str) -> str:
    """The agent: a list and a loop. The model chooses the next step."""
    messages = [question]
    while True:
        reply = model(messages)
        if isinstance(reply, str):
            return reply
        messages.append(get_order(reply["order_id"]))


def workflow(question: str) -> str:
    """The workflow: your code has fixed the path in advance. No model call."""
    found = re.search(r"[A-Z]\d\d", question)
    if not found:
        return "What is your order number?"
    # Both steps are known in advance, so plain code takes them. No model has to choose.
    return sentence(found[0], get_order(found[0]))


# The rule of the lesson: if you can write the steps down in advance, you don't need an agent.
DECISIONS = ["workflow", "agent", "workflow", "agent"]


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 1: What is an AI agent?")
    reference = [agent(question) for question in QUESTIONS]
    print()
    for name, answer in (("agent", agent), ("workflow", workflow)):
        CALLS.clear()
        answers = [answer(question) for question in QUESTIONS]
        right = sum(got == want for got, want in zip(answers, reference))
        print(f"{name:9} {right} right answers, {len(CALLS):2} model calls")
    print(f"\nSam asks about A71. The workflow says: {workflow(QUESTIONS[-1])!r}")
    print("\nYour decisions:")
    for job, choice in zip(JOBS, DECISIONS):
        print(f"   {choice:8}  {job}")


if __name__ == "__main__":
    main()
