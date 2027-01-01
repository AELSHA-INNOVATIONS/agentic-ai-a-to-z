# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 21: the rules, the tools and the stand-ins for the model. The same for both kits."""
import json

from pydantic import BaseModel

from shopkit.model import call_tool, read_json, say
from shopkit.shop import ORDERS, get_order, pay

LETTERS = ["Where is my order A17?",
           "I want a refund of my 40 dollars for A17.",
           "My lamp arrived broken and I am angry!",
           "Do you also repair clocks?",
           "When did A17 arrive? And my bulb is dead. I am not happy!"]
# What the sorter is told. A real model needs this, the script does not.
SORT = 'Sort the letter. Answer only with JSON: "tray" (order, refund or complaint) and "sure" (true or false).'
RULES = {"order_desk": "Orders: read the status, then answer.",
         "refund_desk": "Refunds: at most the price that was paid.",
         "complaint_desk": "Complaints: say sorry, and offer a small gift."}
BIG_PROMPT = " ".join(RULES.values())      # one giant prompt for every letter
RULES["all_desk"] = BIG_PROMPT             # the one desk of "before", for the comparison
PERSON_TEXT = "A colleague reads this letter."
WORDS = {"order": ("where is", "when did"), "refund": ("refund",), "complaint": ("angry", "not happy")}


class Slip(BaseModel):
    """The form that the sorter fills in."""
    tray: str
    sure: bool


def read_slip(text):
    """The sorter's form. Plain text, a missing box or a tray that we don't have: not sure."""
    try:
        form = Slip.model_validate(read_json(text)).model_dump()
    except ValueError:
        form = {"tray": "?", "sure": False}
    return form if form["tray"] in WORDS else {"tray": "not_sure", "sure": False}


def refund(order_id: str) -> str:
    """Pay back one order."""
    if order_id not in ORDERS:
        return "No such order."
    return pay(order_id, ORDERS[order_id]["paid"])


def hand_over(reason: str) -> str:
    """Give the case to a colleague."""
    return "A colleague knows now."


ALL_TOOLS = [get_order, refund, hand_over]
TOOLS_FOR = {"order_desk": [get_order], "refund_desk": [get_order, refund], "complaint_desk": [hand_over],
             "all_desk": ALL_TOOLS}


def sorter_script(talk):
    """Plays the model that fills in the form: one tray, and sure or not."""
    text = talk.question.lower()
    trays = [tray for tray, words in WORDS.items() if any(word in text for word in words)]
    return say(json.dumps({"tray": trays[0] if trays else "order", "sure": len(trays) == 1}))


def desk_script(talk):
    """Plays the model at a desk. It follows every rule that it finds in its prompt."""
    letter = talk.question.lower()
    if "refund" in letter and "refund" in talk.tools and talk.result is None:
        return call_tool("refund", order_id="A17")
    if "refund" in letter:
        answer = "I'm so sorry! Your 40 dollars are on the way."
    elif "angry" in letter:
        answer = "I'm so sorry about that."
    else:
        answer = "A17 was delivered on Monday."
    if "gift" in talk.rules and "sorry" in answer:
        answer += " And a gift on top."
    return say(answer)
