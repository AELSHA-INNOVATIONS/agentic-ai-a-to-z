# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in models for ADK, one for each provider. You don't need to change it."""
from itertools import count

from google.adk.models.llm_response import LlmResponse
from google.genai import types
from shared import PROVIDERS

from shopkit.for_adk import StandInModel, final_text

NUMBERS = count(1)                            # each question gets its own session


class Played(StandInModel):
    """A model that asks the played provider with its name."""

    async def generate_content_async(self, llm_request, stream=False):
        """One call to the provider."""
        text = await PROVIDERS[self.model].answer()
        yield LlmResponse(content=types.Content(role="model", parts=[types.Part(text=text)]))


first = Played(str, model="first")
substitute = Played(str, model="substitute")


async def one_question(runner, question: str) -> str:
    """One question in its own session. Returns the answer."""
    events = runner.run_async(user_id="sam", session_id=f"case-{next(NUMBERS)}",
                              new_message=types.UserContent(question))
    return final_text([event async for event in events])
