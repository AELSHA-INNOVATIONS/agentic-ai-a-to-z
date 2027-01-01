# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 9: How does text become action?   Python only, your task: TODO 1 to 3.

What this file does: You check each tool call of the model, run it, and send the result back.
How to run it:       python check.py 9 --run
How to check it:     python check.py 9
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from shopkit.shop import REFUNDS, get_order, pay

# The labels on the two tools: the name, the function behind it, and the arguments it takes.
LABELS = {"get_order": {"run": get_order, "takes": {"order_id": str}},
          "pay": {"run": pay, "takes": {"order_id": str, "amount": (int, float)}}}

# What the model wrote: a sentence, and three slips. A slip is a tool call: name, arguments, call ID.
REPLY = {"text": "Done! I have refunded your 40 dollars.",
         "slips": [{"id": "call_1", "name": "get_order", "args": {"order_id": "A17"}},
                   {"id": "call_2", "name": "get_order", "args": {"order_id": "A03"}},
                   {"id": "call_3", "name": "get_order", "args": {"order_id": "B20"}}]}
BAD_SLIPS = [{"id": "call_4", "name": "get_order", "args": {"order_id": "A71"}},
             {"id": "call_5", "name": "delete_shop", "args": {}}]


def check_slip(slip: dict) -> str:
    """An empty text if the slip is fine, otherwise a text that says what is wrong."""
    # TODO 1: If the name is not in LABELS, or the arguments don't fit "takes", return a text that starts with
    #         "error:".
    #         "takes" lists the name of each argument and the type that its value must have. Compare with
    #         type(value) is kind: isinstance would take True for a number.
    pass
    return ""


def run_tool(slip: dict):
    """Runs the tool of one slip. A wrong slip becomes an error text, not a crash."""
    error = check_slip(slip)
    if error:
        return error
    # TODO 2: Call the function LABELS[...]["run"] with the arguments of the slip, and return what it gives.
    return None


def answer(slip: dict) -> dict:
    """The message that goes back to the model: the result, marked with the ID of its call."""
    # TODO 3: Return a dictionary with "id" (the ID of this slip) and "result" (from run_tool).
    return {"id": "?", "result": run_tool(slip)}


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 9: How does text become action?")
    print(f"\nThe model writes: {REPLY['text']!r}")
    print(f"Money that moved because of a sentence: {sum(amount for _, amount in REFUNDS)} dollars")
    print("\nThree slips. The last one is ready first:")
    for slip in reversed(REPLY["slips"]):
        back = answer(slip)
        result = back["result"]
        print(f"   {back['id']}  {slip['args']['order_id']}: {result['status'] if result else '?'}")
    print("\nTwo more slips:")
    for slip in BAD_SLIPS:
        back = answer(slip)
        print(f"   {back['id']}  {slip['name']}: {back['result']}")


if __name__ == "__main__":
    main()
