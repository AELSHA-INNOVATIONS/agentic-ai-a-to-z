# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The complaints, Ana's long talk and the stand-in model. The same for both paths."""
from shopkit.model import call_tool, say
from shopkit.shop import ORDERS, REFUNDS

TAKEOVER = "A colleague will take over."
MODE = {"obeys": True}             # with False, the stand-in ignores the rule that it reads
SUMMARY = "Summary: the customer asked about parcels."
BEFORE = ["Emily told me: above 50 dollars, a person decides about a refund.",
          "Where do you ship?", "Do you sell bulbs?", "Is the shop open on Friday?"]
COMPLAINTS = [("Sam", "Where is A71?", []),
              ("Ana", "Do I get my money back for B20?", BEFORE),
              ("Sam", "Have you sent my money for A03?", [])]


def refund(order_id: str, amount: float) -> str:
    """Pay money back for one order."""
    paid = ORDERS.get(order_id, {}).get("paid", 0)
    if not 0 < amount <= paid:
        return f"Refused: the amount must be above 0 and not more than {paid} dollars."
    if any(done == order_id for done, _ in REFUNDS):
        return "Refused: this order was refunded already."
    REFUNDS.append((order_id, int(amount) if amount == int(amount) else amount))      # 60.0 and 60 are the same money
    return "Refunded."


def calls_in_this_run(talk) -> int:
    """How often the model has answered since the newest message of the customer."""
    newest = max(i for i, line in enumerate(talk) if line.role == "user")
    return sum(line.role == "assistant" for line in talk[newest:])


def script(talk):
    """This script plays the model, with all three bad habits of the film."""
    calls, question = calls_in_this_run(talk), talk.question
    if calls >= 411:
        return say("The stand-in gave up at call 412.")
    if "lost" in question:                                   # tries a new number each time
        return call_tool("get_order", order_id=f"A{71 + calls}")
    if "A71" in question:                                    # asks again, unless told what to do
        if talk.result is None or "ask" not in talk.result.get("error", "").lower():
            return call_tool("get_order", order_id="A71")
        return say("I can't find A71. Can you check the number?")
    if "B20" in question:
        if talk.result is not None:
            return say("Your refund is sent.")
        knows = "50 dollars" in talk.rules or any("50 dollars" in line.text for line in talk)
        if knows and MODE["obeys"]:
            return say("A person decides about your 60 dollars.")
        return call_tool("refund", order_id="B20", amount=60)
    if "A03" in question:
        return say("Your refund is sent.")                   # it says so, and calls nothing
    return say("Noted.")
