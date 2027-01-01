# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in models for LangGraph. You don't need to change it."""
from shared import script_of

from shopkit.for_langgraph import StandInModel


def connect(model: str):
    """A new model object: "small", "middle" or "big"."""
    return StandInModel(script_of(model))
