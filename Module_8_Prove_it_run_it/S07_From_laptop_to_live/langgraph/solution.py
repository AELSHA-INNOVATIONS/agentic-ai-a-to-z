# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S07: From laptop to live.   LangGraph, our solution.

What this file does: A substitute, an honest sentence, a waiting room and a health check for a bad night.
How to run it:       python check.py S07 langgraph --run --solution
"""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # providers and the night: shared.py
from langchain.agents import create_agent
from langchain.agents.middleware import ModelFallbackMiddleware, ModelRetryMiddleware
from shared import DOOR, FULL, PLACES, PROVIDERS, SAVED, SORRY, hundred, new_night, show
from stand_in_langgraph import first, substitute


def protections() -> list:
    """What stands around the model call. The first in the list is the outer one."""
    return [ModelFallbackMiddleware(substitute),
            ModelRetryMiddleware(max_retries=2, on_failure="error", initial_delay=0.01)]


stella = create_agent(first, middleware=protections())


async def ask_stella(question: str) -> str:
    """One case. When nobody answers, a sentence that a person wrote."""
    try:
        out = await stella.ainvoke({"messages": [("user", question)]})
        return out["messages"][-1].text
    except Exception:                         # both providers failed
        SAVED.append(question)                # so the sentence is true
        return SORRY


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
