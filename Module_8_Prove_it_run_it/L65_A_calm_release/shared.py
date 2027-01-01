# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 65, shared by both paths: ten cases of one day, the money list, and the two Stellas that a script plays."""
from shopkit.model import call_tool, say

PAID = []       # money that really moved: (version, order, dollars)
WOULD = []      # what a shadow only wrote down: (version, order, dollars)
NEXT_STEP = ("days", "email", "tomorrow", "colleague", "Send")   # an answer with one of these says what comes next


def get_order(order_id: str) -> str:
    """Look up one order of the lamp shop."""
    return "delivered on Monday"


def case(tool, order, old, new):
    """One case: what the customer asks for, and how version 11 and version 12 answer."""
    words = "Please refund" if tool == "request_refund" else "Where is"
    return {"text": f"{words} {order}", "tool": tool, "order": order, "11": old, "12": new}


REFUND = "request_refund"
SENT = "Your refund is on its way. It takes 3 to 5 days."
CASES = [
    case(REFUND, "A17", SENT, "Your 40 dollars arrive in 3 to 5 days."),
    case(REFUND, "A03", SENT, "Done."),
    case("get_order", "B20", "It was delivered on Friday. Tell me by email if it is missing.", "Delivered."),
    case(REFUND, "C11", SENT, "You get an email when the money arrives."),
    case(REFUND, "C12", "We pay you back. Send the lamp within 14 days.", "Refunded."),
    case("get_order", "C13", "It comes tomorrow.", "It comes tomorrow."),
    case(REFUND, "C14", SENT, "Paid back."),
    case("get_order", "C15", "A colleague checks it and writes to you.", "A colleague will write to you."),
    case(REFUND, "C16", SENT, "The money arrives in 3 days."),
    case("get_order", "C17", "It was delivered. Send us a photo if it is broken.", "Send us a photo if it is broken."),
]


def dollars(order_id):
    """What was paid for this order."""
    return {"A17": 40, "A03": 12}.get(order_id, 20)


def script_for(version, one):
    """The script that plays one version on one case: first the tool, then its answer."""
    def script(talk):
        return call_tool(one["tool"], order_id=one["order"]) if talk.result is None else say(one[version])
    return script
