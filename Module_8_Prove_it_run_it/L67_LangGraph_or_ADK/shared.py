# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 67, shared by both paths: everything that belongs to the shop and not to a framework."""
from typing import Literal

from pydantic import BaseModel

from shopkit import shop

SORT = "Fill in the slip for one letter to a lamp shop: what does the customer want, and for which order?"


class Slip(BaseModel):
    """The form that the model fills in."""
    wish: Literal["status", "refund"]
    order_id: str


# what the script writes on the slip for each letter
SLIPS = {"Where is my order A17?": {"wish": "status", "order_id": "A17"},
         "Please refund A17.": {"wish": "refund", "order_id": "A17"},
         "Please refund B20.": {"wish": "refund", "order_id": "B20"},
         "Please refund A71.": {"wish": "refund", "order_id": "A71"}}


def find(order_id):
    """The order with its ID, or None."""
    order = shop.ORDERS.get(order_id)
    return {"order_id": order_id, **order} if order else None


def path(wish, order):
    """Our rule decides the way: tell, pay, or ask Emily."""
    if order is None or wish == "status":
        return "tell"
    return "ask" if order["paid"] > 50 else "pay"


def question(order):
    """What Emily reads."""
    return f"Refund {order['order_id']}, {order['paid']} dollars?"


def pay(order, yes):
    """Pay. The lock stands here too, not only in the drawing."""
    if order["paid"] > 50 and yes is not True:
        return "Emily said no. Nothing was paid."
    reply = shop.pay(order["order_id"], order["paid"])          # the shop refuses to pay one order twice
    return f"{order['paid']} dollars are on their way." if reply.startswith("Refund paid") else reply


def tell(order):
    """Answer without moving money."""
    if order is None:
        return "I can't find this order. Is the number right?"
    return f"{order['item']}: {order['status']}."


def tell_story(kit, start, answer_emily):
    """The five letters of the lesson, one after the other, with what happens to the money."""
    print(f"Lesson 67: One case in two kitchens, here {kit}")
    letters = [("Where is my order A17?", None), ("Please refund A17.", None), ("Please refund B20.", True),
               ("Please refund B20.", False), ("Please refund A71.", None)]
    for number, (letter, yes) in enumerate(letters, 1):
        shop.reset()
        asks, reply = start(f"case-{number}", letter)
        print(f"\n{number}. A customer writes: {letter}")
        if asks:
            print(f"   Emily reads: {asks}  She says {'yes' if yes else 'no'}.")
            asks, reply = answer_emily(f"case-{number}", yes)
        print(f"   Answer: {reply or '(still waiting)'}")
        print("   Money:", " and ".join(f"{amount} dollars for {order}" for order, amount in shop.REFUNDS) or "none")
