# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in model for ADK. It reports its tokens like a real one. You don't need to change it."""
import asyncio
from itertools import count

from google.genai import types
from shared import USE, script

from shopkit.for_adk import StandInModel, final_text, run

NUMBERS = count(1)                            # each case gets its own session


class Reporting(StandInModel):
    """The stand-in model with token numbers on each answer."""

    async def generate_content_async(self, llm_request, stream=False):
        """One answer with its token numbers."""
        kind = "card texts" if "card" in llm_request.contents[-1].parts[-1].text else "orders"
        async for response in super().generate_content_async(llm_request):
            response.usage_metadata = types.GenerateContentResponseUsageMetadata(
                prompt_token_count=USE[kind]["input"], cached_content_token_count=USE[kind]["cached"],
                candidates_token_count=USE[kind]["written"], thoughts_token_count=USE[kind]["thinking"])
            yield response


def model():
    """A new stand-in model."""
    return Reporting(script)


def one_case(runner, user: str, state: dict, message: str) -> str:
    """One case in its own session, with its label in the state. Returns the answer."""
    session = f"case-{next(NUMBERS)}"
    asyncio.run(runner.session_service.create_session(app_name="shop", user_id=user, session_id=session, state=state))
    return final_text(run(runner, message, session_id=session, user_id=user))
