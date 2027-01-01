# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 40: Which memory is true?   LangGraph, our solution.

What this file does: Stella ends the old home with a date, keeps one box for each customer, and deletes on request.
How to run it:       python check.py 40 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # search list and script: shared.py
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import ToolRuntime
from langgraph.store.memory import InMemoryStore
from shared import RULES, INDEX, WHERE, add_to_index, script, search, show

from shopkit.for_langgraph import StandInModel

CLOCK = ["3 March"]                  # the day of the talk


def new_home(cards: list, city: str, day: str) -> list:
    """The cards after the customer has named a new home."""
    # The old card stays as history. Only its end is written.
    for card in cards:
        if card["until"] is None:
            card["until"] = day
    return cards + [{"city": city, "since": day, "until": None}]


@dataclass
class Login:
    """Who is logged in."""
    user: str


def drawer(user: str) -> tuple:
    """The namespace in the store where this customer's cards lie."""
    return ("customers", user)          # the name comes from the login, not from the chat


def save_home(city: str, runtime: ToolRuntime[Login]) -> dict:
    """Save the city where the customer says they live now."""
    user = runtime.context.user
    runtime.store.put(drawer(user), "home", {"cards": new_home(cards(user), city, CLOCK[0])})
    add_to_index(user, f"{user} lives in {city}")
    return {"note": f"Saved: {city}."}


def my_cards(runtime: ToolRuntime[Login]) -> dict:
    """Read the cards of this customer."""
    return {"cards": cards(runtime.context.user)}


def forget_home(runtime: ToolRuntime[Login]) -> dict:
    """Delete the address of this customer."""
    user = runtime.context.user
    runtime.store.delete(drawer(user), "home")
    # A deleted card that a search still finds is not deleted.
    INDEX[:] = [line for line in INDEX if line["owner"] != user]
    return {"note": "Your address is deleted."}


llm = StandInModel(script)
STORE = InMemoryStore()
stella = create_agent(llm, system_prompt=RULES, tools=[save_home, my_cards, forget_home], context_schema=Login,
                      store=STORE)


def ask(user: str, words: str, day: str = "20 October") -> str:
    """One new talk of this customer."""
    CLOCK[0] = day
    return stella.invoke({"messages": [("user", words)]}, context=Login(user))["messages"][-1].text


def cards(user: str) -> list:
    """What this customer's drawer holds."""
    item = STORE.get(drawer(user), "home")
    return item.value["cards"] if item else []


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
