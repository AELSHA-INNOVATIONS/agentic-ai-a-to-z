# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in model for Google ADK, and a short way to run an agent.

    model = StandInModel(script)            # script: see shopkit/model.py
    model.seen                              # every Talk the model was given so far

    runner = new_runner(agent)
    events = run(runner, "Where is A17?", session_id="sam-1", user_id="sam")
    print(final_text(events))

With MODEL=openai (or another provider) in .env, the same class asks a real model: see shopkit/real_model.py
"""
import asyncio
import sys
from typing import Any, Callable

from google.adk.models.base_llm import BaseLlm
from google.adk.models.llm_response import LlmResponse
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from pydantic import Field

from shopkit import real_model
from shopkit.model import Line, Talk, as_data, note


class StandInModel(BaseLlm):
    """Looks like a model to ADK. Inside, script(talk) decides, or a real model."""
    model: str = "stand-in"
    script: Callable
    seen: list[Any] = Field(repr=False)       # without repr=False, an error text would show every talk
    most_calls: int = 100                     # a real provider would send a bill, we stop

    real: Any = None                          # the provider's model. None: the script plays

    def __init__(self, script, **kwargs):
        provider = real_model.chosen()
        if provider:
            kwargs.setdefault("real", real_model.for_adk(provider))
        super().__init__(script=script, seen=[], **kwargs)

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        # Lesson 63 plays a stream with its own method. A real model streams by itself, so it goes.
        if "pieces" in getattr(cls, "__annotations__", {}) and real_model.chosen():
            del cls.generate_content_async

    async def generate_content_async(self, llm_request, stream=False):
        talk = read_talk(llm_request)
        note(self.seen, talk, sys.maxsize if self.real else self.most_calls)     # real: MAX_CALLS
        if self.real:
            real_model.keep_notes(self.script, talk)
            async for response in real_model.ask_adk(self.real, llm_request, stream):
                yield response
            return
        reply = self.script(talk)
        parts = [types.Part(text=reply.text)] if reply.text else []
        parts += [types.Part(function_call=types.FunctionCall(name=name, args=args))
                  for name, args in reply.calls]
        yield LlmResponse(content=types.Content(role="model", parts=parts))


def read_talk(request) -> Talk:
    """ADK request -> Talk."""
    lines = []
    for content in request.contents:
        parts = content.parts or []
        text = "".join(p.text for p in parts if p.text and not p.thought)     # no private thoughts of the model
        calls = [(p.function_call.name, dict(p.function_call.args or {})) for p in parts if p.function_call]
        if text or calls:
            lines.append(Line("assistant" if content.role == "model" else "user", text, calls=calls))
        for answer in (p.function_response for p in parts if p.function_response):
            lines.append(Line("tool", str(answer.response), tool=answer.name, result=as_data(answer.response)))
    return Talk(lines, str(request.config.system_instruction or ""), request.tools_dict)


def new_runner(agent) -> Runner:
    """A runner that keeps its sessions in the memory of this program."""
    return Runner(app_name="shop", agent=agent, session_service=InMemorySessionService(),
                  auto_create_session=True)


def run(runner, message, session_id="1", user_id="sam") -> list:
    """Send one message (a text, or a finished Content) and wait for all events of this run."""
    if isinstance(message, str):
        message = types.UserContent(message)

    async def collect():
        return [event async for event in runner.run_async(
            user_id=user_id, session_id=session_id, new_message=message)]
    return asyncio.run(collect())


def parts_of(message) -> list:
    """The parts of an event or a reply, without the private thoughts of the model. Some events have no content."""
    return [part for part in (message.content and message.content.parts) or [] if not part.thought]


def final_text(events) -> str:
    """The last sentence of a run. Empty, if there was none."""
    texts = [part.text for event in events for part in parts_of(event) if part.text]
    return texts[-1] if texts else ""


def open_question(events):
    """The question of a tool that waits for a person (tool confirmation). None, if there is none."""
    return next((call for event in events for call in event.get_function_calls()
                 if call.name == "adk_request_confirmation"), None)


def answer_question(question, yes: bool) -> types.Content:
    """The person's answer, ready for run(...). It carries the ID of the question."""
    reply = types.FunctionResponse(id=question.id, name=question.name, response={"confirmed": yes})
    return types.Content(role="user", parts=[types.Part(function_response=reply)])
