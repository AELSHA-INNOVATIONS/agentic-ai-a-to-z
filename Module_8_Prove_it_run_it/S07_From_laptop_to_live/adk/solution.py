# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S07: From laptop to live.   Google ADK, our solution.

What this file does: A substitute, an honest sentence, a waiting room and a health check for a bad night.
How to run it:       python check.py S07 adk --run --solution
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
    return FallbackModel(models=[first, substitute])      # experimental in ADK 2.17.1


def nobody_there(callback_context, llm_request, error):
    """Called when the model call failed for good."""
    SAVED.append(callback_context.user_content.parts[0].text)     # so the sentence is true
    return LlmResponse(content=types.Content(role="model", parts=[types.Part(text=SORRY)]))


stella = Agent(name="stella", model=chosen_model(), on_model_error_callback=nobody_there)
runner = new_runner(stella)


async def ask_stella(question: str) -> str:
    """One case."""
    return await one_question(runner, question)


async def handle(question: str) -> str:
    """The door: ten cases at once, forty wait, the next one hears the truth at once."""
    if DOOR.waiting >= PLACES:
        SAVED.append(question)
        return FULL
    DOOR.waiting += 1
    try:
        await DOOR.seats.acquire()            # waits here for one of the ten seats
    finally:
        DOOR.waiting -= 1                     # also when the customer gives up
    try:
        return await asyncio.wait_for(ask_stella(question), timeout=30)
    except TimeoutError:                      # a provider that never answers must not keep the seat
        SAVED.append(question)
        return SORRY
    finally:
        DOOR.seats.release()


def alive() -> bool:
    """The health check "alive": does this program still run?"""
    return True                               # a restart does not repair a silent provider


def main():
    """The bad night."""
    show(handle, alive)


if __name__ == "__main__":
    main()
