# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 36: The answer is wrong.   Google ADK, our solution.

What this file does: Stella searches only pages that this customer may see and that are valid today.
How to run it:       python check.py 36 adk --run --solution
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # pages and script: shared.py
from google.adk.agents import Agent
from google.adk.tools import ToolContext
from shared import RULES, LABELS, PAGES, QUESTION, TODAY, as_text, script

from shopkit.for_adk import StandInModel, final_text, new_runner, run


def allowed(page: dict, user: str, day: str) -> bool:
    """The filter: may this page go to the model, for this user, on this day?"""
    if page.get("who", "everybody") not in ("everybody", user):
        return False
    if not page.get("since", day) <= day <= page.get("until", day):
        return False
    # A page that nobody labeled may be old or private. So the doubt keeps it out.
    if not LABELS <= page.keys():
        return False
    return True


def search_pages(query: str, tool_context: ToolContext) -> dict:
    """Search the pages of the shop."""
    user = tool_context.user_id                    # from the login, never from the chat
    return {"pages": [as_text(page) for page in PAGES if allowed(page, user, TODAY)]}


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[search_pages])
runner = new_runner(stella)


def ask(user: str, question: str) -> str:
    """The logged-in user asks. The login travels beside the message, not inside it."""
    events = run(runner, question, session_id=str(uuid4()), user_id=user)
    return final_text(events)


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
