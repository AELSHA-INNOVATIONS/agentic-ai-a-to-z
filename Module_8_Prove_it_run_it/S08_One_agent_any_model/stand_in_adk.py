# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in for two model providers, for ADK. You don't need to change it."""
from google.adk.agents import Agent
from shared import script_of

from shopkit.for_adk import StandInModel, final_text, new_runner, run


def connect(provider: str, model: str):
    """Stands where a model class of ADK would stand."""
    return StandInModel(script_of(model))


def hello(model) -> str:
    """One greeting to a model, through an agent without tools."""
    return final_text(run(new_runner(Agent(name="hello", model=model)), "Hello"))
