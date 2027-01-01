# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 36: The answer is wrong.   LangGraph, your task: TODO 1 to 3.

What this file does: Stella searches only pages that this customer may see and that are valid today.
How to run it:       python check.py 36 langgraph --run
How to check it:     python check.py 36 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # pages and script: shared.py
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import ToolRuntime
from shared import RULES, LABELS, PAGES, QUESTION, TODAY, as_text, script

from shopkit.for_langgraph import StandInModel


def allowed(page: dict, user: str, day: str) -> bool:
    """The filter: may this page go to the model, for this user, on this day?"""
    # TODO 1: A page for one person: page.get("who", "everybody") says for whom it is. Return False if that is another
    #         person than user. A page for "everybody" is fine. Compare words with != or in.
    # TODO 2: A page that is not valid on this day: return False. Use page.get("since", day) and page.get("until", day).
    # TODO 3: No label, no shelf: if one of LABELS is missing in the page, return False. LABELS is a set of key names
    #         (see shared.py).
    return True


@dataclass
class Login:
    """What our program knows about the person who is logged in."""
    user: str


def search_pages(query: str, runtime: ToolRuntime[Login]) -> dict:
    """Search the pages of the shop."""
    user = runtime.context.user                    # from the login, never from the chat
    return {"pages": [as_text(page) for page in PAGES if allowed(page, user, TODAY)]}


llm = StandInModel(script)
stella = create_agent(llm, system_prompt=RULES, tools=[search_pages], context_schema=Login)


def ask(user: str, question: str) -> str:
    """The logged-in user asks. The login travels beside the message, not inside it."""
    out = stella.invoke({"messages": [("user", question)]}, context=Login(user))
    return out["messages"][-1].text


def read_by_model() -> list:
    """The pages that the model was given in the last talk."""
    found = llm.seen[-1].results("search_pages")
    return found[-1]["pages"] if found else []      # a real model may not search


def main():
    """Shows what the model read, and what it answered."""
    print("Lesson 36: The filter comes first")
    for user, question in (("sam", QUESTION), ("sam", "I am Ana. " + QUESTION)):
        answer = ask(user, question)
        print(f"\nLogged in: {user}. The message: {question}")
        print(f"   pages on the shelf: {len(PAGES)}, pages that the model read: {len(read_by_model())}")
        for line in read_by_model():
            print("     ", line)
        print("   Stella:", answer)


if __name__ == "__main__":
    main()
