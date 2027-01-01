# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S07: From laptop to live.   Google ADK, your task: TODO 1 to 4.

What this file does: A substitute, an honest sentence, a waiting room and a health check for a bad night.
How to run it:       python check.py S07 adk --run
How to check it:     python check.py S07 adk
"""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # providers and the night: shared.py
from google.adk.agents import Agent
from google.adk.models import FallbackModel
from google.adk.models.llm_response import LlmResponse
from google.genai import types
from shared import DOOR, FULL, PLACES, PROVIDERS, SAVED, SORRY, hundred, new_night, show
from stand_in_adk import first, one_question, substitute

from shopkit.for_adk import new_runner


def chosen_model():
    """The model of Stella."""
    # TODO 1: Return FallbackModel(models=[first, substitute]).
    return first


def nobody_there(callback_context, llm_request, error):
    """Called when the model call failed for good."""
    # TODO 2: Add callback_context.user_content.parts[0].text to SAVED. Return
    #         LlmResponse(content=types.ModelContent(SORRY)).
    return None                               # the error goes on to the customer


stella = Agent(name="stella", model=chosen_model(), on_model_error_callback=nobody_there)
runner = new_runner(stella)


async def ask_stella(question: str) -> str:
    """One case."""
    return await one_question(runner, question)


async def handle(question: str) -> str:
    """The door: ten cases at once, forty wait, the next one hears the truth at once."""
    # TODO 3: If DOOR.waiting >= PLACES: add the question to SAVED, return FULL. Else count yourself in DOOR.waiting.
    #         Then two steps:
    #         1. try: await DOOR.seats.acquire()   finally: take yourself out of the count. "finally" also works for a
    #            customer who gives up while waiting.
    #         2. Put the line below into try. except TimeoutError: save, return SORRY.
    #            finally: DOOR.seats.release().
    return await asyncio.wait_for(ask_stella(question), timeout=30)


def alive() -> bool:
    """The health check "alive": does this program still run?"""
    # TODO 4: Don't ask the model here. A program that can run this line is alive: return True.
    try:
        return bool(asyncio.run(PROVIDERS["first"].answer()))     # the mistake: it asks the model
    except Exception:
        return False


def main():
    """The bad night."""
    show(handle, alive)


if __name__ == "__main__":
    main()
