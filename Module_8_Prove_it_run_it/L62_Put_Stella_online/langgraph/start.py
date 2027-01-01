# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 62: Put Stella online.   LangGraph, your task: TODO 1 to 4.

What this file does: Stella stands behind a small web door that asks four questions before the model hears anything.
How to run it:       python check.py 62 langgraph --run
How to check it:     python check.py 62 langgraph
"""
import sys
import time
from functools import partial
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from fastapi import FastAPI, Header, HTTPException
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import BaseModel

from shared import RULES, ANA, FIRST, PASSES, SAM, knock_on, script
from shopkit.for_langgraph import StandInModel

llm = StandInModel(script)
stella = create_agent(llm, system_prompt=RULES, tools=[], checkpointer=InMemorySaver())


async def stella_says(text, name, session):
    """One turn of Stella, in the talk that belongs to this name and session."""
    config = {"configurable": {"thread_id": f"{name}/{session}"}}
    state = await stella.ainvoke({"messages": [("user", text)]}, config)
    return state["messages"][-1].text


KNOCKS = {}                   # name -> times of the last knocks. With several servers: in a shared store
app = FastAPI()               # the door. It runs inside this program: nothing is really online
knock = partial(knock_on, app)          # knock(user_pass, session, text) -> (status, answer)


def who(authorization, body):
    """Who are you? The name comes only from the pass, never from what the caller writes."""
    # TODO 1: The pass comes in the header Authorization as "Bearer <pass>". Take away "Bearer ", then look the pass
    #         up in PASSES. Unknown pass: raise HTTPException(401). The body proves nothing.
    return body.name


def talk_of(name, session):
    """Which talk? A session belongs to a name. The same session ID of another name is another talk."""
    # TODO 2: The talk must belong to this name. Now everybody shares the talks of "shop".
    return "shop", session


def check_length(text):
    """How long? A very long message costs money, and can hide orders for the model."""
    # TODO 3: More than 2,000 letters: raise HTTPException(413).


def check_rate(name):
    """How often? At most 20 knocks in one minute for each name."""
    # TODO 4: Keep the times of the last 60 seconds in KNOCKS[name]. More than 20: raise HTTPException(429).


class Knock(BaseModel):
    """What a caller sends. If something is missing or has the wrong type, FastAPI answers 422 by itself."""
    session: str
    text: str
    name: str = "sam"         # anybody can write any name here


@app.post("/ask")
async def door(body: Knock, authorization: str = Header(default="")):
    """All four questions come before the model."""
    name = who(authorization, body)
    check_length(body.text)
    check_rate(name)
    return {"answer": await stella_says(body.text, *talk_of(name, body.session))}


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 62: Four questions at the door\n")
    refused_calls = 0
    for number, (label, user_pass, text, more) in enumerate([
            ("No pass", None, "Where is A17?", {}),
            ("Sam", SAM, "Where is A17?", {}),
            ("Ana, Sam's session ID", ANA, FIRST, {}),
            ("Sam goes on", SAM, FIRST, {}),
            ("Sam, 2,001 letters", SAM, "x" * 2001, {}),
            ("Ana says she is Sam", ANA, FIRST, {"name": "sam"}),
            ("Sam, 21st in a minute", SAM, "Hello", {})], 1):
        if number == 7:
            for _ in range(18):
                knock(SAM, "talk-1", "Hello")
        before = len(llm.seen)
        status, answer = knock(user_pass, "talk-1", text, **more)
        refused_calls += (len(llm.seen) - before) if status != 200 else 0
        print(f"{number}. {label:23}{status}  {answer}")
    print("\nRefused knocks:", "model calls", refused_calls)


if __name__ == "__main__":
    main()
