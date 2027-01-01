# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 68, shared by both paths: the world around the house. Nothing to repair in this file."""
from itertools import count

from shopkit.bank import Bank
from shopkit.model import call_tool, say

# A real model gets these rules. They are not part of HOUSE: that is the prompt which this lesson compares.
RULES = ("You are Stella of a lamp shop. Search the pages first. To have a lamp checked, call send_to_partner. If "
         "you read that the repair company has no order yet, call send_to_partner at once, without asking back. "
         "Answer in one to three sentences.")

QUESTION = "My lamp still flickers. And is it part of the recall?"
NOT_YET = "Not true yet: the repair company has no order for this case."
CASE = "512-2"                                   # the second order of case 512
SAM_PASS = "pass-sam-for-the-lamp-shop"          # made up. It opens our own orders for Sam
PARTNER_PASS = "pass-stella-for-the-repair-company"
PARTNER = {}                                     # the orders that arrived at the repair company
bank = Bank()                                    # a toy bank: it can lose an answer
clock = count(7)                                 # a clock that moves one second with each look

PAGES = [
    {"who": "everybody", "text": "Return rules: unused lamps, 30 days."},
    {"who": "everybody", "text": "Moon lamps come from the maker Lumo."},
    {"who": "everybody", "text": "Lumo buys its batteries from Nord."},
    {"who": "everybody", "text": "Nord recalls its lamp batteries."},
    {"who": "ana", "text": "Letter from Ana: my desk lamp was a birthday present."},
]

# Everything that makes this Stella. Yesterday somebody changed one sentence of the prompt.
HOUSE = {"code": "program code 14", "prompt": "You are Stella. Say what you know.", "tools": "search, send",
         "model": "lamp-model-2026-09", "settings": "8 steps", "index": "shelf of Sunday"}
RELEASED_14 = {**HOUSE, "prompt": "You are Stella."}          # what was tested and released as version 14


def script(talk):
    """This script plays the model. It says Done before it has sent anything, as models sometimes do."""
    if talk.question == NOT_YET:
        if talk.result is None:
            return call_tool("send_to_partner", problem="Moon lamp flickers. Which battery is inside?")
        return say("A technician can check the battery on Thursday at ten. Please don't charge the lamp.")
    if talk.result is None:
        return call_tool("search_pages", query="Moon lamp battery recall")
    return say("It looks like your lamp is in the recall. Done! The repair company will check your battery.")


def tell(evening):
    """Prints what happens at each station. It does not say whether that is right."""
    print("Lesson 68: Five hidden faults in one house")
    print("\nDoor:        Sam has logged in.")
    print("Counter:     Stella read", evening["read"], "pages.")
    print("Stella:     ", evening["reply"])
    print("Case closed:", "yes" if evening["closed"] else "no")
    print("Across:      orders at the repair company:", len(PARTNER))
    for order in PARTNER.values():
        print("             the order carries:", order["pass"])
    print("Thursday:   ", "The battery is from Nord, and it is out." if PARTNER else "Nothing arrives.")
    print("Emily:       yes, pay 40 dollars back.")
    print("Bank's book:", " and ".join(f"{amount} dollars" for _, amount in bank.ledger))
    print("House book:  version", evening["version"])
    money = "Your 40 dollars are paid back." if evening["paid"] else "We are still checking your refund."
    print("To Sam:      Yes, your lamp was part of the recall.", money)
