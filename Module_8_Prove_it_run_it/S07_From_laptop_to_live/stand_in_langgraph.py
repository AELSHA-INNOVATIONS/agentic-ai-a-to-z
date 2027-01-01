# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in models for LangGraph, one for each provider. You don't need to change it."""
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from shared import PROVIDERS

from shopkit.for_langgraph import StandInModel


class Played(StandInModel):
    """A model that asks one played provider."""
    who: str = "first"

    async def _agenerate(self, messages, stop=None, run_manager=None, **kwargs):
        """One call to the provider."""
        text = await PROVIDERS[self.who].answer()
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=text))])


first = Played(str, who="first")
substitute = Played(str, who="substitute")
