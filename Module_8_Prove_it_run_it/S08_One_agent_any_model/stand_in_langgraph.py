# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in for two model providers, for LangGraph. You don't need to change it."""
from shared import script_of

from shopkit.for_langgraph import StandInModel


def connect(provider: str, model: str):
    """Stands where init_chat_model(model, model_provider=provider) would stand."""
    return StandInModel(script_of(model))


def hello(model) -> str:
    """One greeting straight to a model, without an agent."""
    return model.invoke("Hello").text
