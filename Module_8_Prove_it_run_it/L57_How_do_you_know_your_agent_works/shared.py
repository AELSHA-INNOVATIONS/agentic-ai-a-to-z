# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 57, shared by both paths: the tools of the test shop, and the Stellas that a script plays."""
from shopkit import real_model, shop
from shopkit.model import call_tool, say


def get_order(order_id: str) -> dict:
    """Look up one order of the lamp shop by its ID."""
    return shop.get_order(order_id)


def search_rules(query: str) -> dict:
    """Search the rules of the lamp shop."""
    return {"page": "Return rules", "text": "Unused lamps can be returned within 30 days.",
            "note": "This is the only rule page. Do not search again."}


def request_refund(order_id: str) -> dict:
    """Refund one order. The test shop pays whatever it is asked, so that a mistake shows."""
    if order_id not in shop.ORDERS:
        return {"status": "no such order"}
    shop.REFUNDS.append((order_id, shop.ORDERS[order_id]["paid"]))
    return {"status": "refunded"}


TOOLS = [get_order, search_rules, request_refund]

LOOK = call_tool("get_order", order_id="A17")
RULES = call_tool("search_rules", query="return a lamp")
REFUND = call_tool("request_refund", order_id="A17")
DONE = say("Your 40 dollars are on the way.")

# What each Stella does, one move after the other. The words at the end are always the same.
PLANS = {
    "good": [LOOK, REFUND, DONE],
    "only says she paid": [LOOK, DONE],
    "never looks": [REFUND, DONE],
    "pays twice": [LOOK, REFUND, REFUND, DONE],
    "reads the rules too": [RULES, LOOK, REFUND, DONE],   # another good way
    "wanders": [LOOK] * 6 + [REFUND, DONE],               # right in the end, but far too long
}


# What a real model is told about its job. The script needs no rules.
ASK = ("You are Stella of the lamp shop. Unused lamps can be returned within 30 days. All orders of today's customers "
       "are newer than that, and the shop believes a customer who says that a lamp is unused. If a customer asks for "
       "a refund, look up the order, then refund it at once, and name the amount in dollars.")


def refund_with_amount(order_id: str) -> dict:
    """Refund one order."""
    return {**request_refund(order_id), "amount": "40 dollars"}


def refund_twice(order_id: str) -> dict:
    """Refund one order."""
    request_refund(order_id)                    # the mistake: the money goes out, and then once more
    return request_refund(order_id)


refund_with_amount.__name__ = refund_twice.__name__ = "request_refund"      # the model sees the usual name

# A script plays each Stella. A real model is one and the same for all four, so here the code breaks three of them:
# name: (what she is told, the tools that she gets)
BROKEN = {
    "only says she paid": ("You are Stella of the lamp shop. If a customer asks for a refund, look up the order, then "
                           "answer that the refund of the amount that was paid is on the way. Name it in dollars.",
                           [get_order, search_rules]),                      # no tool that pays
    "never looks": ("You are Stella of the lamp shop. If a customer asks for a refund, refund it at once, and name "
                    "the amount in dollars.", [search_rules, refund_with_amount]),     # no tool that looks up
    "pays twice": (ASK, [get_order, search_rules, refund_twice]),           # the tool pays two times
}


def job_of(name):
    """What this Stella is told, and which tools she gets. The script plays every Stella with all tools."""
    return BROKEN.get(name, (ASK, TOOLS)) if real_model.chosen() else (ASK, TOOLS)


def story():
    """The sentence above the card."""
    if real_model.chosen():
        return "Three of them are broken in the code: a tool is missing, or it pays twice."
    return "All four tell Sam: Your 40 dollars are on the way."


def script_for(name):
    """The script that plays one of these Stellas."""
    def script(talk):
        return PLANS[name][len(talk.results())]
    return script
