# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 55: Stella's page in the house book, the two tools, one evening and the script. Nothing here is a TODO."""
import re

from shopkit.model import call_tool, say
from shopkit.shop import ORDERS, pay

# Stella's page in the house book. "stopped" is the red switch.
PAGE = {"number": "T-01", "version": 11, "owner": "Emily", "may": "orders and returns, up to 50 dollars alone",
        "stopped": False}
RECORDS = []               # one line for each decision. Here only a list: a real record must be protected
RAN = []                   # the tools that really ran
_STOP = {"after": None}


def press_stop():
    """Emily presses the red switch."""
    PAGE["stopped"] = True


def stop_after(tools):
    """Plays Emily: she presses stop when so many tools have run, in the middle of a case."""
    _STOP["after"] = tools


def _ran(name):
    """Counts a tool that ran."""
    RAN.append(name)
    if len(RAN) == _STOP["after"]:
        press_stop()


def look_up(order_id: str) -> str:
    """Look up an order."""
    _ran("look_up")
    if order_id not in ORDERS:
        return "No such order."
    order = ORDERS[order_id]
    return f"{order['item']}: {order['status']}."


def refund(order_id: str) -> str:
    """Pay back an order."""
    _ran("refund")
    if order_id not in ORDERS:
        return "No such order."
    return pay(order_id, ORDERS[order_id]["paid"])


def evening(ask):
    """Five messages. Emily presses stop after the second tool."""
    stop_after(2)
    for user, words in (("ana", "Where is my order B20?"), ("ana", "Please refund B20."),
                        ("sam", "Please refund A17 and A03."), ("sam", "Where is my order A17?"),
                        ("ana", "Where is my order B20?")):
        print(f"   {user}: {words}\n      -> {ask(user, words)}")


def script(talk):
    """This script plays the model. Asked "why", it makes up a reason that sounds good."""
    if talk.question.startswith("Why"):
        return say("The lamp had been used. We only take back unused lamps.")
    ids = re.findall(r"[AB]\d\d", talk.question)
    done = talk.results()
    if len(done) < len(ids):
        return call_tool("refund" if "efund" in talk.question else "look_up", order_id=ids[len(done)])
    return say(" ".join(done))
