# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 63: a stand-in model for ADK that writes its answer in small pieces."""
from typing import Callable

from google.adk.models.llm_response import LlmResponse
from google.genai import types

from shopkit.for_adk import StandInModel


class PiecesModel(StandInModel):
    """Like StandInModel, but a text arrives piece by piece, as with a real model that streams."""
    pieces: Callable

    async def generate_content_async(self, llm_request, stream=False):
        async for whole in super().generate_content_async(llm_request):
            if stream and whole.content.parts[0].text:
                for piece in self.pieces():
                    part = types.Content(role="model", parts=[types.Part(text=piece)])
                    yield LlmResponse(content=part, partial=True)
            yield whole                      # at the end, ADK also gets the whole answer
