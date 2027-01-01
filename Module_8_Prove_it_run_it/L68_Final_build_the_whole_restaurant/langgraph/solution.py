# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 68: Final build: the whole restaurant.   LangGraph, our solution.

What this file does: Stella's whole house in a small form, and Sam's evening runs through it.
How to run it:       python check.py 68 langgraph --run --solution
"""
import sys
import json
from hashlib import sha256
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from shared import RULES, CASE, HOUSE, NOT_YET, PAGES, PARTNER, PARTNER_PASS, QUESTION, RELEASED_14, SAM_PASS
from shared import bank, script, tell
from shopkit.for_langgraph import StandInModel

READ = []                                        # what the search gave to Stella


def search_pages(query: str) -> str:
    """Search the pages of the shop. Stella reads everything that this function gives back."""
    # The filter stands before the reading. Sam is logged in, so only his pages and everybody's.
    READ[:] = [page["text"] for page in PAGES if page["who"] in ("everybody", "sam")]
    return " | ".join(READ)


def send_to_partner(problem: str) -> str:
    """Send a repair order to the agent of the repair company, across the street."""
    # Sam's pass stays at home. Stella gets a pass of her own for that door.
    PARTNER[CASE] = {"problem": problem, "city": "Porto", "pass": PARTNER_PASS}
    return "The repair company has the order."


def case_is_done(reply):
    """May the case be closed? "Done" is a claim. The order at the repair company is the proof."""
    return CASE in PARTNER


def pay_refund():
    """Pay Sam's 40 dollars. If the bank stays silent, ask once more."""
    for _ in range(2):
        key = "refund:A17:request1"              # one key for the wish, not for the try
        try:
            return bank.pay(key, 40)
        except TimeoutError:
            continue                             # no answer: ask once more
    return bank.find(key)                        # still no answer: look into the bank's book. None: nobody knows


def version_of(house):
    """14 if this house is the one that was released as version 14, else 15."""
    def fingerprint(parts):
        """One number for everything that makes her Stella: prompt, tools, model, settings, index, code."""
        return sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()
    return 14 if fingerprint(house) == fingerprint(RELEASED_14) else 15


llm = StandInModel(script)
stella = create_agent(llm, system_prompt=RULES, tools=[search_pages, send_to_partner], checkpointer=InMemorySaver())


def ask(text):
    """One message into Sam's case. Gives back Stella's answer."""
    config = {"configurable": {"thread_id": "case-512"}}
    return stella.invoke({"messages": [("user", text)]}, config)["messages"][-1].text


def evening():
    """Sam's evening, from his message to the house book."""
    PARTNER.clear()
    reply = ask(QUESTION)
    if not case_is_done(reply):
        reply = ask(NOT_YET)                     # the reply does not go out: back to Stella
    closed = case_is_done(reply)
    bank.lose_answers = 1                        # tonight the bank's first answer gets lost
    receipt = pay_refund()                       # Emily has said yes
    return {"read": len(READ), "reply": reply, "closed": closed, "paid": receipt is not None,
            "version": version_of(HOUSE)}


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    tell(evening())


if __name__ == "__main__":
    main()
