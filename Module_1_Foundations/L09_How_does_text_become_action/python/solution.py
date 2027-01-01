# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 9: How does text become action?   Python only, our solution.

What this file does: You check each tool call of the model, run it, and send the result back.
How to run it:       python check.py 9 --run --solution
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
    # The slip is only text that a model wrote. Nothing runs before your code has looked at it.
    label = LABELS.get(slip["name"])
    if label is None:
        return f"error: there is no tool called {slip['name']}"
    takes, args = label["takes"], slip["args"]
    # type() is strict on purpose: isinstance(True, int) is True, and True would be paid out as 1 dollar.
    if set(args) != set(takes) or not all(type(args[name]) is kind for name, kind in takes.items()):
        return f"error: {slip['name']} takes {', '.join(takes)}"
    return ""


def run_tool(slip: dict):
    """Runs the tool of one slip. A wrong slip becomes an error text, not a crash."""
    error = check_slip(slip)
    if error:
        return error
    # This is the only line in the program where something really happens in the shop.
    return LABELS[slip["name"]]["run"](**slip["args"])


def answer(slip: dict) -> dict:
    """The message that goes back to the model: the result, marked with the ID of its call."""
    # With three slips on the way, only the ID says which result answers which request.
    return {"id": slip["id"], "result": run_tool(slip)}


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
