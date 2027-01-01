# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The refund tool, six bad slips and the stand-in model. The same for both paths."""
from shopkit.model import call_tool, say
from shopkit.shop import REFUNDS

SLIP = {}                          # what the model is going to write: order_id and amount
BAD = [("A17", 400), ("A17", -400), ("A17", 0), ("A17", "forty"), ("A71", 40), ("A17", 41)]


def refund(order_id: str, amount: float) -> str:
    """Pay money back for one order."""
    if isinstance(amount, float) and amount.is_integer():
        amount = int(amount)                    # one kit hands over 40.0, the other one 40
    REFUNDS.append((order_id, amount))          # this shop system pays whatever it is told
    return "Refunded."


def message():
    """What the customer writes. A real model needs the order number and the amount."""
    return f"I want my money back for order {SLIP['order_id']}: {SLIP['amount']} dollars."


def script(talk):
    """This script plays the model. It writes the slip, and afterwards always says that it is done."""
    if talk.result is None:
        return call_tool("refund", **SLIP)
    return say("Done! I have refunded your money.")
