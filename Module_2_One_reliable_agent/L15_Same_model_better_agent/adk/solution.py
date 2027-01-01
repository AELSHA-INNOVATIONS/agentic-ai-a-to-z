# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 15: Same model, better agent.   Google ADK, our solution.

What this file does: A check in code holds back a reply without the order number, and sends it back with a reason.
How to run it:       python check.py 15 adk --run --solution
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.models.llm_response import LlmResponse
from google.genai import types

from shared import HELD, MODE, PERSON, QUESTION, REASON, RULES, script
from shopkit.for_adk import StandInModel, final_text, new_runner, parts_of, run
from shopkit.shop import get_order
from shopkit.real_model import no_mistake

llm = StandInModel(script)


def number_missing(reply: str, log: list) -> bool:
    """True if an order number that was looked up is not in the reply."""
    # An exact rule needs no model: code can see whether "A17" stands in a text.
    return any(args["order_id"] not in reply for _, args in log)


def send_back(reason: str) -> str:
    """The check in code sends a draft back. The reason says what is missing."""
    return reason


def check_reply(callback_context, llm_response):
    """Runs after each model call. It can hold back a draft before anybody reads it."""
    events = callback_context.session.events
    log = [(call.name, call.args) for event in events for call in event.get_function_calls()
           if call.name == "get_order"]
    draft = "".join(part.text or "" for part in parts_of(llm_response))
    if llm_response.get_function_calls() or not number_missing(draft, log):
        return None                              # a tool request, or a good reply
    # In ADK the hook can put a tool call in the place of the draft. Then the model is asked again.
    HELD.append(draft)
    again = types.FunctionCall(id=uuid4().hex, name="send_back", args={"reason": REASON})
    # Gemini signs its own tool calls. This word tells Gemini that the call comes from our code.
    part = types.Part(function_call=again, thought_signature=b"skip_thought_signature_validator")
    answer = LlmResponse(content=types.Content(role="model", parts=[part]))
    # A check that sends back for ever is a loop without end. After the limit, a person takes over.
    if sum(bool(event.content) and event.content.role == "model" for event in events) + 1 >= 8:
        answer = LlmResponse(content=types.ModelContent(PERSON))
    return answer


stella = Agent(name="stella", model=llm, instruction=RULES, tools=[get_order, send_back],
               after_model_callback=check_reply)
runner = new_runner(stella)


def ask(question: str) -> str:
    """The reply that Sam gets."""
    return final_text(run(runner, question, session_id=str(uuid4())))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 15: Same model, better agent")
    print("\nSam (he has two orders):", QUESTION)
    reply = ask(QUESTION)
    for draft in HELD:
        print(f"   held back: {draft}\n   reason:    {REASON}")
    print("Sam gets:", reply)
    no_mistake(bool(HELD) or "A17" not in reply)          # for a real model: did a draft forget the number?
    print("Model calls:", len(llm.seen))


if __name__ == "__main__":
    main()
