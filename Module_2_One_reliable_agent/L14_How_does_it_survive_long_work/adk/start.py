# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 14: How does it survive long work?   Google ADK, your task: TODO 1 to 2.

What this file does: One note survives a long talk, so that Stella still knows about Sam's allergy at message 61.
How to run it:       python check.py 14 adk --run
How to check it:     python check.py 14 adk
"""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.tools import ToolContext
from google.genai import types

from shared import RULES, SAVED, SUMMARY, TALK, script
from shopkit.for_adk import StandInModel, final_text, new_runner, parts_of, run

llm = StandInModel(script)


def save_note(text: str, tool_context: ToolContext) -> str:
    """Note a hard fact. Copy names and numbers exactly."""
    # TODO 1: Add text to the list tool_context.state["notes"]. Start from .get("notes", []).
    return SAVED


def set_counter(callback_context, llm_request):
    """Runs before each model call, and decides what the model gets to read."""
    contents = llm_request.contents
    asked = [i for i, c in enumerate(contents) if c.role == "user" and any(p.text for p in c.parts)]
    last_rounds = contents[asked[-3:][0]:]          # from the third last question on
    first = SUMMARY                                  # what is left of all the older messages
    # TODO 2: Set first to the notes: f"Notes: {callback_context.state.get('notes', [])}"
    llm_request.contents = [types.UserContent(first)] + last_rounds


# The session keeps all events. Trimming changes only what the model reads.
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[save_note],
               before_model_callback=set_counter)
runner = new_runner(stella)


def ask(text: str) -> str:
    """One more message in Sam's talk."""
    return final_text(run(runner, text, session_id="sam-1"))


def session():
    """The saved session of Sam."""
    return asyncio.run(runner.session_service.get_session(app_name="shop", user_id="sam", session_id="sam-1"))


def notes() -> list:
    """The notes that are saved with the talk."""
    return session().state.get("notes", [])


def saved_texts() -> list:
    """All texts of the talk that are still saved."""
    return [part.text for event in session().events for part in parts_of(event) if part.text]


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 14: How does it survive long work?")
    for text in TALK:
        answer = ask(text)
    print(f"\nSam, message 61: {TALK[-1]}\nStella: {answer}")
    print(f"\nTexts saved in the talk: {len(saved_texts())}")
    print(f"On the counter for the last call: {len(llm.seen[-1])}")
    print(f"The first of them: {llm.seen[-1][0].text}")


if __name__ == "__main__":
    main()
