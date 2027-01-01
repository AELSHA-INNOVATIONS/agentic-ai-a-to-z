# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Two kinds of work, the pages, the invented prices in tokens, and the scripted model. The same in both kits."""
from shopkit.model import call_tool, say

# A real model gets these rules. The code counts promises and prices, so their form is fixed.
RULES = ("Read every page that you are asked to read, with read_page. The customer's lamp flickers. Then answer in one "
         "of three ways, and write nothing else, no summary. If a page says what we do about a flicker, write PROMISE "
         "and that offer in the words of the page. Promise one thing only: if you read the cause, the offer that fits "
         "the cause. If you read prices, write one line for each supplier: Name: 123 dollars. Else write: noted.")

# kind -> case -> the four pages that the case needs
CASES = {
    "lamp": {"Sam": ["order", "cause", "repair", "refund"], "Ana": ["order", "cause", "repair", "refund"]},
    "suppliers": {"bulbs": ["Volta", "Rapid", "Lux", "Nord"], "cables": ["Volta", "Rapid", "Lux", "Nord"]},
}
PAGE = {
    "order": "The order: a Moon lamp, 40 dollars paid.",
    "cause": "The cause: a loose cable.",
    "repair": "Repair desk: for a flicker we send a new cable by Friday.",
    "refund": "Refund desk: for a flicker we pay the 40 dollars back.",
    "Volta": "LONG PRICE LIST. Volta: 310 dollars.",
    "Rapid": "LONG PRICE LIST. Rapid: 290 dollars.",
    "Lux": "LONG PRICE LIST. Lux: 340 dollars.",
    "Nord": "LONG PRICE LIST. Nord: 280 dollars.",
}
REPAIR, REFUND = "cable by Friday", "40 dollars back"      # a real model may write "New cable" or "a new cable"


def tokens(talk) -> int:
    """What one model call costs, invented: 100 for the question, and each page that lies in the talk again."""
    return 100 + sum(1000 if page["text"].startswith("LONG") else 100 for page in talk.results("read_page"))


def conclude(pages: list) -> str:
    """What a reader can say from the pages that it has read, and only from them."""
    text = " ".join(pages)
    if "PRICE LIST" in text:
        return " ".join(page.split(". ", 1)[1] for page in pages)
    if "new cable" in text:
        return f"PROMISE a new {REPAIR}"        # with the cause in mind, one reader promises only the repair
    if "pay the 40 dollars" in text:
        return f"PROMISE {REFUND}"              # it does not know the cause
    return "noted"


def script(talk):
    """This script plays the model: it reads its pages one after the other, then it concludes."""
    names = talk.question.split(": ")[1].split(", ")
    done = [result["text"] for result in talk.results("read_page")]
    if len(done) < len(names):
        return call_tool("read_page", name=names[len(done)])
    return say(conclude(done))
