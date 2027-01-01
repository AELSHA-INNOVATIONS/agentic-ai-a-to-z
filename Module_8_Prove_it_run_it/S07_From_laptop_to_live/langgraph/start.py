# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S07: From laptop to live.   LangGraph, your task: TODO 1 to 4.

What this file does: A substitute, an honest sentence, a waiting room and a health check for a bad night.
How to run it:       python check.py S07 langgraph --run
How to check it:     python check.py S07 langgraph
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
    # TODO 1: Return ModelFallbackMiddleware(substitute), then ModelRetryMiddleware(on_failure="error"), in a list.
    #         ("error": after the last try, the error goes on, so that the substitute can catch it.)
    return []


stella = create_agent(first, middleware=protections())


async def ask_stella(question: str) -> str:
    """One case. When nobody answers, a sentence that a person wrote."""
    # TODO 2: Put the two lines below in try. except Exception: add the question to SAVED and return SORRY.
    out = await stella.ainvoke({"messages": [("user", question)]})
    return out["messages"][-1].text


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
