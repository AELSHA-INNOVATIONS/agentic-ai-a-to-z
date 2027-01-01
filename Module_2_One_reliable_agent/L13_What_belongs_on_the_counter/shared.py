# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The rule pages of the shop and the stand-in model. The same for both paths."""
import re

from shopkit.model import call_tool, say

TODAY = "2027-03-10"
RULES = "You are Stella of the lamp shop. Never guess a rule. Look it up with search_rules."
QUESTION = "My lamp came 20 days ago. It is unused. Can I return it?"
# The search finds both pages. Nobody has taken the old one away.
PAGES = [{"text": "Unused lamps: return within 14 days.", "from": "2025-01-01", "until": "2026-12-31"},
         {"text": "Unused lamps: return within 30 days.", "from": "2027-01-01", "until": "9999-12-31"}]


def page_line(page: dict) -> str:
    """One page as the model reads it, with its dates."""
    return f"(valid {page['from']} to {page['until']}) {page['text']}"


def search_every_page(query: str) -> str:
    """Find the pages of the shop rules that fit a question."""
    return " | ".join(page_line(page) for page in PAGES)      # as before your repair: nothing is taken away


search_every_page.__name__ = "search_rules"


def script(talk):
    """This script plays the model. It takes the FIRST number of days that it reads on a page."""
    if talk.result is None:
        return call_tool("search_rules", query="return unused lamp")
    limit = int(re.search(r"within (\d+) days", str(talk.result))[1])
    if limit >= 20:
        return say(f"Yes, you can. Unused lamps can come back within {limit} days.")
    return say(f"I'm sorry. Returns are only possible within {limit} days.")
