# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The three desks and the scripted model. All invented, and the same in both kits."""
from shopkit.model import call_tool, say

INVOICE = "Can I have an invoice for A17?"
REFUND = "I sent A17 back. Can I have my money?"
RULES = {
    "stella": "Desk stella. You give the customer to the right desk. An invoice goes to the desk orders, money back "
              "goes to the desk refunds.",
    "orders": "Desk orders. You answer questions about orders. Invoices belong to the desk refunds.",
    "refunds": "Desk refunds. You handle refunds. A question about money back is your own job: answer it yourself in "
               "one sentence and do not pass it on. Invoices belong to the desk orders.",
}
# A real model must use the tool to pass a customer on: words alone move nothing.
RULES = {name: rules + " To pass a customer on, call give_to." for name, rules in RULES.items()}


def script(talk):
    """This script plays all three desks. The rules of the desk tell it who it is."""
    me = talk.rules.split("Desk ")[1].split(".")[0]
    if talk.result is not None:
        return say("I am passing you on.")
    if me == "stella":
        return call_tool("give_to", desk="refunds" if talk.question == REFUND else "orders")
    if me == "refunds" and talk.question == REFUND:
        return say("Hello Sam! I am looking at your refund for A17.")
    return call_tool("give_to", desk="refunds" if me == "orders" else "orders")      # "not my job"
