# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in models for ADK. You don't need to change it."""
from shared import script_of, numbers

from shopkit.for_adk import StandInModel


def connect(model: str):
    """A new model object: "small", "middle" or "big"."""
    return StandInModel(script_of(model))


def request_has_results(request) -> bool:
    """Is the plan already made?"""
    return any(p.function_response for c in request.contents for p in c.parts)


def first_text(request) -> str:
    """The message of the customer."""
    return request.contents[0].parts[0].text


def planned(answer) -> set:
    """The order numbers in the leader's plan."""
    asks = [str(p.function_call.args.get("request")) for p in answer.content.parts or [] if p.function_call]
    return set(numbers(" ".join(asks)))
