# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 11: When is the agent finished?   Google ADK, our solution.

What this file does: Stella's tool fails again and again, and two brakes end the loop and hand the case to a person.
How to run it:       python check.py 11 adk --run --solution
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.models.llm_response import LlmResponse
from google.genai import types

from shared import DESK, script
from shopkit.for_adk import StandInModel, final_text, new_runner, read_talk, run
from shopkit.shop import get_order
from shopkit.real_model import no_mistake

llm = StandInModel(script, most_calls=500)     # 500: the fuse in shared.py stops each run first


def way_out(talk) -> str:
    """Why the loop should end now. An empty text means: go on."""
    calls = [call for line in talk for call in line.calls]
    results = [line.result for line in talk if line.role == "tool"]
    seen = [f"{name}({args}) -> {result}" for (name, args), result in zip(calls, results)]
    # A limit is the last safety net: it works also when nothing repeats.
    if sum(line.role == "assistant" for line in talk) >= 8:
        return "limit"
    # Same call and same result, three times: a fourth try will not teach her anything new.
    if any(seen.count(one) >= 3 for one in seen):
        return "stuck"
    return ""


def hand_over(talk) -> str:
    """The polite end: a note for a colleague, and one sentence for the customer."""
    # The colleague must not start from zero, so the note says what was asked and what was tried.
    DESK.append({"question": talk.question, "tried": [call for line in talk for call in line.calls]})
    return "I can't find this order. A colleague will take over."


def guard(callback_context, llm_request):
    """Runs before each model call. If it returns an answer, the model is not called."""
    talk = read_talk(llm_request)
    if way_out(talk):
        return LlmResponse(content=types.ModelContent(hand_over(talk)))
    return None


# before_model_callback is the place where ADK lets your code look, before the next model call.
stella = Agent(name="stella", model=llm, instruction="You are Stella of a lamp shop. A17 and A71 are order numbers.",
               tools=[get_order], before_model_callback=guard)
runner = new_runner(stella)


def ask(text: str) -> str:
    """One customer message, one run."""
    return final_text(run(runner, text, session_id=str(uuid4())))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 11: When is the agent finished?")
    for text in ("Where is A17?", "Where is A71?", "My lamp is lost, try every number."):
        before = len(llm.seen)
        answer = ask(text)
        print(f"\nSam: {text}\nStella: {answer}\n   model calls: {len(llm.seen) - before}")
    print("\nNotes on the desk of a colleague:", len(DESK))
    no_mistake(bool(DESK) or len(llm.seen) - before >= 8)        # for a real model: did it go round and round?


if __name__ == "__main__":
    main()
