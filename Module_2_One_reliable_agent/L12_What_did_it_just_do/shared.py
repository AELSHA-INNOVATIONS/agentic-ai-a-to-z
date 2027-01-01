# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in model, the rule search and the lines of a receipt. The same for both paths."""
import re

from shopkit.model import call_tool, call_tools, say

SAM = "Can I give my lamp A71 back? Sorry, I mean A17! It's unused."
PAGES = {"return a lamp": "unused lamps: 30 days",
         "order not found": "we only take back our own lamps",
         "lamp from another shop": "ask the shop that sold it"}


# The words that lead to each page. A real model asks in its own words.
WORDS = {"return a lamp": "return refund back unused polic rule",
         "order not found": "found missing unknown number",
         "lamp from another shop": "another other different elsewhere"}


def search_rules(query: str) -> str:
    """Search the rules of the lamp shop."""
    if query in PAGES:
        return PAGES[query]
    asked = re.findall(r"[a-z]+", query.lower())
    hits = {page: sum(any(word.startswith(key) for word in asked) for key in keys.split())
            for page, keys in WORDS.items()}
    best = max(hits, key=hits.get)
    return PAGES[best] if hits[best] else "nothing found"


def script(talk):
    """This script plays the model. Without a rule for a correction, it takes the FIRST number."""
    rules = talk.rules.lower()
    numbers = re.findall(r"\b[A-Z]\d\d\b", talk.question)
    if "last order number" in rules or ("Sorry" in talk.question and "corrected one" in rules):
        numbers = numbers[-1:]
    elif "Sorry" in talk.question:
        numbers = numbers[:1]
    done = talk.results()
    if not done:
        return call_tool("search_rules", query="return a lamp")
    if len(done) == 1:
        return call_tools(*[call_tool("get_order", order_id=number) for number in numbers])
    if "error" in done[1]:                          # the wrong turn: now it searches for a way out
        later = [call_tool("get_order", order_id=numbers[0][1:]),
                 call_tool("search_rules", query="order not found"),
                 call_tool("search_rules", query="lamp from another shop"),
                 say("This lamp is not from us. Please ask the shop that sold it.")]
        return later[len(done) - 2]
    told = ["yes, within 30 days, if unused" if "Monday" in order["status"] else "no, it is too old"
            for order in done[1:]]
    return say("; ".join(f"{number}: {text}" for number, text in zip(numbers, told)) + ".")


def call_line(step: int, name: str, args: dict) -> str:
    """One request of the model."""
    return f"step {step}: call    {name}({', '.join(map(str, args.values()))})"


def result_line(result) -> str:
    """What a tool gave back."""
    return f"        result  {result}"


def answer_line(step: int, text: str) -> str:
    """What Sam gets to read."""
    return f"step {step}: answer  {text}"
