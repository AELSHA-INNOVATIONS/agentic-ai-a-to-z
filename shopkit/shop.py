# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The lamp shop. Emily owns it, Stella is her AI agent, Sam and Ana are customers. All invented."""
import copy

_ORDERS = {
    "A17": {"customer": "sam", "item": "Moon lamp", "paid": 40,
            "status": "delivered on Monday", "signed_by": "a neighbor"},
    "A03": {"customer": "sam", "item": "LED bulb", "paid": 12,
            "status": "delivered 14 months ago", "signed_by": "Sam"},
    "B20": {"customer": "ana", "item": "Desk lamp", "paid": 60,
            "status": "delivered on Friday", "signed_by": "Ana"},
}
ORDERS = copy.deepcopy(_ORDERS)
REFUNDS = []           # money that went out: (order_id, amount)
EMAILS = []            # emails that went out: (to, text)


def get_order(order_id: str) -> dict:
    """Look up one order of the lamp shop by its ID."""
    return ORDERS.get(order_id, {"error": "order not found"})


def pay(order_id: str, amount: float) -> str:
    """Pay money back. The shop looks once more at the moment of paying.

    A real shop looks and pays in ONE step, inside its database. Otherwise two runs at the same moment could both pay.
    """
    if order_id not in ORDERS:
        return "No such order. Nothing was paid."
    if any(paid_order == order_id for paid_order, _ in REFUNDS):
        return "Already refunded. Nothing was paid."
    if not 0 < amount <= ORDERS[order_id]["paid"]:
        return "Wrong amount. Nothing was paid."
    REFUNDS.append((order_id, amount))
    return f"Refund paid: {amount:g} dollars."


def send_email(to: str, text: str) -> str:
    """Write an email into the list EMAILS. Nothing is really sent."""
    EMAILS.append((to, text))
    return "Email sent."


def reset():
    """A new morning: all orders as before, no refunds, no emails. The checks call this."""
    ORDERS.clear()
    ORDERS.update(copy.deepcopy(_ORDERS))
    REFUNDS.clear()
    EMAILS.clear()
