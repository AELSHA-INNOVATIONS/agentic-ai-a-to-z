# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 40: Which memory is true?   Google ADK, your task: TODO 1 to 3.

What this file does: Stella ends the old home with a date, keeps one box for each customer, and deletes on request.
How to run it:       python check.py 40 adk --run
How to check it:     python check.py 40 adk
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # search list and script: shared.py
import asyncio

from google.adk.agents import Agent
from google.adk.tools import ToolContext
from shared import RULES, INDEX, WHERE, add_to_index, script, search, show

from shopkit.for_adk import StandInModel, final_text, new_runner, run

CLOCK = ["3 March"]                  # the day of the talk


def new_home(cards: list, city: str, day: str) -> list:
    """The cards after the customer has named a new home."""
    # TODO 1: Before you add the new card, give every open card an end: card["until"] = day.
    return cards + [{"city": city, "since": day, "until": None}]


# TODO 2: The prefix "app:" is shared by all customers. Use the prefix that belongs to one user: "user:".
KEY = "app:home"


def save_home(city: str, tool_context: ToolContext) -> dict:
    """Save the city where the customer says they live now."""
    user = tool_context.user_id
    tool_context.state[KEY] = new_home(tool_context.state.get(KEY, []), city, CLOCK[0])
    add_to_index(user, f"{user} lives in {city}")
    return {"note": f"Saved: {city}."}


def my_cards(tool_context: ToolContext) -> dict:
    """Read the cards of this customer."""
    return {"cards": tool_context.state.get(KEY, [])}


def forget_home(tool_context: ToolContext) -> dict:
    """Delete the address of this customer."""
    user = tool_context.user_id
    tool_context.state[KEY] = []
    # TODO 3: The search list still knows the address. Delete the lines of this user from INDEX. Each line is
    #         a dictionary: {"owner": user, "text": "..."}. Change the list itself (INDEX[:] = ...): a plain
    #         INDEX = ... would only make a new local name.
    return {"note": "Your address is deleted."}


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[save_home, my_cards, forget_home])
runner = new_runner(stella)


def ask(user: str, words: str, day: str = "20 October") -> str:
    """One new talk of this customer: a new session each time."""
    CLOCK[0] = day
    return final_text(run(runner, words, session_id=str(uuid4()), user_id=user))


def cards(user: str) -> list:
    """What this customer's state holds."""
    look = asyncio.run(runner.session_service.create_session(app_name="shop", user_id=user))
    return look.state.get(KEY, [])


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 40: Sam has moved")
    ask("sam", "I live in Lisbon.", "3 March")
    ask("sam", "I live in Porto now.", "9 October")
    print("\nSam:", WHERE)
    print("Stella:", ask("sam", WHERE))
    show(cards("sam"))
    print("\nAna:", WHERE)
    print("Stella:", ask("ana", WHERE))
    print("\nSam: Please delete my address.")
    print("Stella:", ask("sam", "Please delete my address."))
    print("A search for sam finds:", search("sam"))


if __name__ == "__main__":
    main()
