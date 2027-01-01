# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in model for LangGraph. It reports its tokens like a real one. You don't need to change it."""
from dataclasses import dataclass

from shared import USE, script

from shopkit.for_langgraph import StandInModel


@dataclass
class Case:
    """What travels with one case."""
    tags: dict
    feature: str
    cases: int


class Reporting(StandInModel):
    """The stand-in model with token numbers on each answer."""

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        """One answer with its token numbers."""
        result = super()._generate(messages)
        use = USE["card texts" if "card" in messages[-1].text else "orders"]
        out = use["written"] + use["thinking"]
        result.generations[0].message.usage_metadata = {
            "input_tokens": use["input"], "output_tokens": out, "total_tokens": use["input"] + out,
            "input_token_details": {"cache_read": use["cached"]},
            "output_token_details": {"reasoning": use["thinking"]}}
        return result


def model():
    """A new stand-in model."""
    return Reporting(script)
