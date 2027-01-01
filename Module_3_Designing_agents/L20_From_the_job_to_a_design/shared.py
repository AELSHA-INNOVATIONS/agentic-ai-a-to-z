# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 20: the actions of the shop and the script that plays the model. The same for both kits."""
from shopkit.model import call_tool, say
from shopkit.shop import get_order, pay

ADDRESS = {"A17": "Pine-Road-1"}
OLD = []                             # what undo() needs
ARGS = {"look_up": ["order_id"], "change_address": ["order_id", "address"], "refund": ["order_id", "amount"],
        "delete_account": ["customer"], "change_price": ["item", "price"]}


def script(talk):
    """This script plays the model: it asks for the tool that the command names, then repeats the result."""
    if talk.result is not None:
        return say(talk.result)
    name, *values = talk.question.split()
    args = dict(zip(ARGS[name], values))
    if "amount" in args:
        args["amount"] = float(args["amount"])
    return call_tool(name, **args)


class Desk(list):
    """Emily's desk. A real model can ask twice: the same draft lies there only once."""
    def append(self, draft):
        if draft not in self:
            super().append(draft)


def look_up(order_id: str) -> str:
    """Look up one order."""
    order = get_order(order_id)
    return f"{order_id} was {order['status']}." if "status" in order else "No such order."


def change_address(order_id: str, address: str) -> str:
    """Change the address of an order."""
    OLD.append((order_id, ADDRESS.get(order_id)))
    ADDRESS[order_id] = address
    return f"Address changed to {address}."


def undo():
    """A person takes the last change of an address back."""
    order_id, address = OLD.pop()
    ADDRESS[order_id] = address


def refund(order_id: str, amount: float) -> str:
    """Refund money for an order."""
    return pay(order_id, amount)


def delete_account(customer: str) -> str:
    """Delete the account of a customer. There is no undo."""
    return f"The account of {customer} is deleted."


def change_price(item: str, price: str) -> str:
    """Change a price. Somebody gave Stella this tool by mistake."""
    return f"{item} now costs {price}."


TOOLS = [look_up, change_address, refund, delete_account, change_price]
