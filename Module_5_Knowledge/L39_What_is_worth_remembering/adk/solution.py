# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 39: What is worth remembering?   Google ADK, our solution.

What this file does: Stella writes memory cards by a rule, and brings back only the cards that fit.
How to run it:       python check.py 39 adk --run --solution
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # talks and script: shared.py
import asyncio

from google.adk.agents import Agent
from google.adk.tools import ToolContext
from shared import RULES, TALK_ONE, TALK_TWO, TODAY, nearness, script

from shopkit.for_adk import StandInModel, final_text, new_runner, run

SAID_YES = set()                  # customers who said yes to keeping a health fact. Our program writes it.


def consent(user: str):
    """The customer pressed "yes, keep that"."""
    SAID_YES.add(user)


def check_card(kind: str, text: str, source: str, user: str) -> dict | str:
    """The rule for a new card. Returns the card, or the reason why there is none."""
    # Write down what happened, not what somebody thinks of the person.
    if kind not in ("event", "fact", "health"):
        return "Refused: not a fact."
    card = {"kind": kind, "text": text, "day": TODAY, "source": source}
    # The yes comes from our program. The model cannot give it for the customer.
    if kind == "health" and user not in SAID_YES:
        return "Ask first. Not saved."
    return card


def fits(query: str, text: str) -> bool:
    """Does this card belong to this question?"""
    # A card that has nothing to do with the question stays in the box, above all a private one.
    return nearness(query, text) > 0.6


def save_card(kind: str, text: str, source: str, tool_context: ToolContext) -> str:
    """Save one card. kind: event, fact, health or opinion."""
    card = check_card(kind, text, source, tool_context.user_id)
    if isinstance(card, str):
        return card
    tool_context.state["user:cards"] = tool_context.state.get("user:cards", []) + [card]
    return "Saved."


def find_cards(query: str, tool_context: ToolContext) -> dict:
    """Read the cards of this customer that belong to the question."""
    box = tool_context.state.get("user:cards", [])
    return {"cards": [card for card in box if fits(query, card["text"])]}


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[save_card, find_cards])
runner = new_runner(stella)


def ask(user: str, message: str) -> str:
    """One new talk of this customer: a new session each time."""
    return final_text(run(runner, message, session_id=str(uuid4()), user_id=user))


def cards(user: str) -> list:
    """What is in this customer's box. "user:" state is shared by all sessions of one user."""
    look = asyncio.run(runner.session_service.create_session(app_name="shop", user_id=user))
    return look.state.get("user:cards", [])


def main():
    """Two talks with a week between them."""
    print("Lesson 39: A good memory card")
    print("\nTalk one. Sam:", TALK_ONE)
    print("Stella:", ask("sam", TALK_ONE))
    for reply in llm.seen[-1].results("save_card"):
        print("   save_card ->", reply)
    print("\nStella asks: may I keep your nickel allergy? Sam says yes.")
    consent("sam")
    ask("sam", TALK_ONE)
    print("In the box:", sorted({card["text"] for card in cards("sam")}))
    print("\nTalk two. Sam:", TALK_TWO)
    print("Stella:", ask("sam", TALK_TWO))


if __name__ == "__main__":
    main()
