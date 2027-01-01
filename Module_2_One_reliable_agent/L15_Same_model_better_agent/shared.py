# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in model and the words of the check. The same for both paths."""
from shopkit.model import call_tool, say

QUESTION = "Has my order arrived?"
REASON = "Write your whole answer again, and name the order number that you looked up."
PERSON = "A colleague will take over."
# For a real model: what the script knows by itself. It does not ask for the number in the reply: the check does that.
RULES = ("You are Stella of a lamp shop. The customer is Sam. His newest order is A17. Look it up with get_order, "
         "then answer in one short, friendly sentence.")
HELD = []                            # drafts that were held back and never reached Sam
MODE = {"learns": True}              # with False, the stand-in ignores the reason


def script(talk):
    """This script plays the model. Its first draft forgets to say which order it means."""
    if not talk.results("get_order"):
        return call_tool("get_order", order_id="A17")
    told = any(REASON in f"{line.text} {line.result}" for line in talk)
    if told and MODE["learns"]:
        return say("Your order A17 was delivered on Monday.")
    return say("Your order was delivered on Monday.")
