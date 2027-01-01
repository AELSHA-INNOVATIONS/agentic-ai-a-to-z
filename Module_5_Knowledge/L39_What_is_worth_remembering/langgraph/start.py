# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 39: What is worth remembering?   LangGraph, your task: TODO 1 to 4.

What this file does: Stella writes memory cards by a rule, and brings back only the cards that fit.
How to run it:       python check.py 39 langgraph --run
How to check it:     python check.py 39 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # talks and script: shared.py
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import ToolRuntime
from langgraph.store.memory import InMemoryStore
from shared import RULES, TALK_ONE, TALK_TWO, TODAY, nearness, script

from shopkit.for_langgraph import StandInModel

SAID_YES = set()                  # customers who said yes to keeping a health fact. Our program writes it.


def consent(user: str):
    """The customer pressed "yes, keep that"."""
    SAID_YES.add(user)


def check_card(kind: str, text: str, source: str, user: str) -> dict | str:
    """The rule for a new card. Returns the card, or the reason why there is none."""
    # TODO 1: Accept only the kinds "event", "fact" and "health". For all others return "Refused: not a fact.".
    # TODO 2: The card needs two more boxes: "day" (TODAY) and "source" (who said it).
    card = {"kind": kind, "text": text}
    # TODO 3: A "health" card from a user who is not in SAID_YES: return "Ask first. Not saved.". (SAID_YES holds the
    #         users who have said yes. consent(user) adds them.)
    return card


def fits(query: str, text: str) -> bool:
    """Does this card belong to this question?"""
    # TODO 4: Return True only if nearness(query, text) is above 0.6.
    return True


@dataclass
class Login:
    """Who is logged in."""
    user: str


def save_card(kind: str, text: str, source: str, runtime: ToolRuntime[Login]) -> str:
    """Save one card. kind: event, fact, health or opinion."""
    card = check_card(kind, text, source, runtime.context.user)
    if isinstance(card, str):
        return card
    runtime.store.put(("customers", runtime.context.user), text, card)
    return "Saved."


def find_cards(query: str, runtime: ToolRuntime[Login]) -> dict:
    """Read the cards of this customer that belong to the question."""
    items = runtime.store.search(("customers", runtime.context.user), limit=1000)    # without a limit: 10
    return {"cards": [item.value for item in items if fits(query, item.value["text"])]}


llm = StandInModel(script)
STORE = InMemoryStore()           # lives longer than a talk: one box for each customer
stella = create_agent(llm, system_prompt=RULES, tools=[save_card, find_cards], context_schema=Login, store=STORE)


def ask(user: str, message: str) -> str:
    """One new talk of this customer."""
    out = stella.invoke({"messages": [("user", message)]}, context=Login(user))
    return out["messages"][-1].text


def cards(user: str) -> list:
    """What is in this customer's box."""
    return [item.value for item in STORE.search(("customers", user), limit=1000)]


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
