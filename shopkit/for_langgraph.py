# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in model for LangChain and LangGraph.

    model = StandInModel(script)            # script: see shopkit/model.py
    model.seen                              # every Talk the model was given so far

With MODEL=openai (or another provider) in .env, the same class asks a real model: see shopkit/real_model.py
"""
import sys
from contextlib import suppress
from contextvars import Context
from typing import Any, Callable

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, SystemMessage
from langchain_core.outputs import ChatGeneration, ChatGenerationChunk, ChatResult
from langchain_core.utils.function_calling import convert_to_openai_tool
from pydantic import Field

from shopkit import real_model
from shopkit.model import Line, Talk, as_data, note, read_json


class StandInModel(BaseChatModel):
    """Looks like a chat model to LangGraph. Inside, script(talk) decides, or a real model."""
    script: Callable
    seen: list[Any] = Field(repr=False)        # not printed: it can be very long
    tool_names: list[str] = []
    most_calls: int = 100                     # a real provider would send a bill, we stop

    real: Any = Field(default=None, repr=False)     # the provider's model. None: the script plays
    form: str | None = None                   # the name of a form that the model must fill in
    forms: dict = {}                          # tool name -> what a call of this tool must contain

    def __init__(self, script, **kwargs):
        provider = real_model.chosen()
        if provider:
            kwargs.setdefault("real", real_model.for_langgraph(provider))
        super().__init__(script=script, seen=kwargs.pop("seen", []), **kwargs)
        # Without a real model, only a task with its own _stream (lesson 63) streams.
        self.disable_streaming = not provider and type(self)._stream is StandInModel._stream

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        # Lesson 63 plays a stream with its own methods. A real model streams by itself, so they go.
        if "pieces" in getattr(cls, "__annotations__", {}) and real_model.chosen():
            del cls._stream, cls.bind_tools

    @property
    def _llm_type(self) -> str:
        return "stand-in"

    def bind_tools(self, tools, **kwargs):
        cards = [convert_to_openai_tool(tool)["function"] for tool in tools]
        names = [card["name"] for card in cards]
        if self.real:
            form = names[0] if len(names) == 1 and kwargs.get("tool_choice") == "any" else None
            return self.model_copy(update={"tool_names": names, "form": form,
                                           "forms": {card["name"]: card.get("parameters") for card in cards},
                                           "real": self.real.bind_tools(tools, **kwargs)})
        copy = StandInModel(self.script, tool_names=names, most_calls=self.most_calls, real=None)     # None stays None
        copy.seen = self.seen                 # both write into the same list
        return copy

    def _talk(self, messages):
        """Notes what the model is given."""
        talk = read_talk(messages, self.tool_names)
        note(self.seen, talk, sys.maxsize if self.real else self.most_calls)     # real: MAX_CALLS
        return talk

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        talk = self._talk(messages)
        if self.real:
            real_model.keep_notes(self.script, talk)
            messages = with_rules(messages, self.tool_names)
            for _ in range(real_model.SLIP_TRIES):
                message = real_model.ask(lambda: Context().run(self.real.invoke, messages, stop=stop))
                count(message)
                if self.form and not message.tool_calls:      # the form came as text instead: read it
                    with suppress(ValueError):
                        message.tool_calls = [{"name": self.form, "args": read_json(message.text), "id": "form"}]
                calls = [(call["name"], call["args"]) for call in message.tool_calls]
                # Nothing to read, or a form that nobody can read? Then we ask again, too.
                said = calls or (not self.form and real_model.readable(message.text))
                if said and real_model.slips_fit(calls, self.forms):
                    break
        else:
            reply = self.script(talk)
            turn = len(messages)              # gives each tool request its own ID
            requests = [{"name": name, "args": args, "id": f"call_{turn}_{n}"}
                        for n, (name, args) in enumerate(reply.calls, 1)]
            message = AIMessage(content=reply.text, tool_calls=requests)
        return ChatResult(generations=[ChatGeneration(message=message)])

    def _stream(self, messages, stop=None, run_manager=None, **kwargs):
        """Only for a real model: its answer arrives piece by piece."""
        real_model.keep_notes(self.script, self._talk(messages))
        whole = None
        messages = with_rules(messages, self.tool_names)
        for piece in real_model.pieces(lambda: apart(self.real.stream(messages, stop=stop))):
            whole = piece if whole is None else whole + piece
            chunk = ChatGenerationChunk(message=piece)
            yield chunk
        count(whole)


def with_rules(messages, tools):
    """A real model with tools, but without any rules, gets a few short ones."""
    if tools and not any(message.type == "system" for message in messages):
        return [SystemMessage(real_model.HOUSE_RULES), *messages]
    return messages


def apart(stream):
    """The graph must hear the outer model only, not the provider's model a second time.
    So the provider's model runs in an empty context, where nobody listens."""
    context, end = Context(), object()
    while (piece := context.run(next, stream, end)) is not end:
        yield piece


def count(message):
    """The tokens of one answer, for the last line of a real run."""
    use = getattr(message, "usage_metadata", None) or {}
    real_model.count(use.get("input_tokens"), use.get("output_tokens"))


def read_talk(messages, tools=()) -> Talk:
    """LangChain messages -> Talk."""
    lines, rules = [], []
    for m in messages:
        if m.type == "system":
            rules.append(m.text)
        elif m.type == "tool":
            lines.append(Line("tool", str(m.content), tool=m.name, result=as_data(m.content)))
        elif m.type == "ai":
            lines.append(Line("assistant", m.text, calls=[(c["name"], c["args"]) for c in m.tool_calls]))
        else:
            lines.append(Line("user", m.text))
    return Talk(lines, "\n".join(rules), tools)
