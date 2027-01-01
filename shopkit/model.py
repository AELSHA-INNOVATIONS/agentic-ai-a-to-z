# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""What a stand-in model reads (a Talk) and what it can answer (a Reply). The same for both kits.

A stand-in is a small function, written by us. It plays the model, like an actor:

    def script(talk):
        if talk.result is None:
            return call_tool("get_order", order_id="A17")
        return say(f"It was {talk.result['status']}.")
"""
import json
import re
import unicodedata
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Line:
    """One message on the counter."""
    role: str                                   # "user", "assistant" or "tool"
    text: str = ""
    tool: str | None = None                     # role "tool": which tool gave this result
    result: Any = None                          # role "tool": the result itself
    calls: list = field(default_factory=list)   # role "assistant": tool requests, as (name, args)


class Talk(list):
    """All lines that the model was given in this call, plus the rules and the names of its tools."""

    def __init__(self, lines, rules="", tools=()):
        super().__init__(lines)
        self.rules = rules
        self.tools = list(tools)

    @property
    def question(self) -> str:
        """The newest message of the user."""
        return next((line.text for line in reversed(self) if line.role == "user"), "")

    @property
    def result(self):
        """The tool result, if the newest line is one. Otherwise None."""
        return self[-1].result if self and self[-1].role == "tool" else None

    def results(self, tool=None) -> list:
        """All tool results in this talk, oldest first. With a name: only those of this tool."""
        return [line.result for line in self if line.role == "tool" and tool in (None, line.tool)]


@dataclass
class Reply:
    """What the stand-in answers: a text, or requests for tools."""
    text: str = ""
    calls: list = field(default_factory=list)


def say(text: str) -> Reply:
    """The model writes a sentence."""
    return Reply(text=text)


def call_tool(name: str, /, **args) -> Reply:
    """The model asks for one tool."""
    return Reply(calls=[(name, args)])


def call_tools(*replies: Reply) -> Reply:
    """The model asks for several tools at once: call_tools(call_tool(...), call_tool(...))."""
    return Reply(calls=[call for reply in replies for call in reply.calls])


def note(seen: list, talk: Talk, most_calls: int):
    """Keeps the talk in the list of a stand-in, and stops a loop that never ends."""
    if len(seen) >= most_calls:
        raise RuntimeError(f"the model was asked {most_calls} times. Is there a loop that never ends?")
    seen.append(talk)


def read_json(text: str):
    """The first JSON object in a text. A real model often puts a ```json fence or words around it."""
    return json.JSONDecoder().raw_decode(text[text.index("{"):])[0]      # no "{" at all: a ValueError


NUMBERS = dict(zip("one two three four five six seven eight nine ten".split(), map(str, range(1, 11)))) | {"forty": "40", "sixty": "60"}


def mentions(text: str, fact: str) -> bool:
    """Is this fact in the text? "$40" is "40 dollars", and "Two years" or "2-year" is "2 years"."""
    def plain(words):
        words = unicodedata.normalize("NFKC", words)               # some models write special spaces and hyphens
        words = re.sub("[\u2010-\u2015]", "-", words).replace("*", "")
        words = re.sub(r"\$\s?(\d+)(\.00)?", r"\1 dollars", words.lower())
        words = re.sub(r"\b(\d+)(\.00)? ?usd\b", r"\1 dollars", words)
        words = re.sub(rf"\b({'|'.join(NUMBERS)})\b", lambda found: NUMBERS[found[1]], words)
        return re.sub(r"\b(\d+)(?:\.00)?[- ](day|year|month|dollar)s?\b", r"\1 \2s", words)
    return re.search(r"(?<![\d.])" + re.escape(plain(fact)), plain(text)) is not None


def as_data(value):
    """Tool results travel as text or in a wrapper. This gives back the plain value."""
    if isinstance(value, dict) and isinstance(value.get("content"), list):
        value = value["content"]                         # the wrapper of an MCP server, in ADK
    if isinstance(value, list) and value and all(isinstance(b, dict) and b.get("type") == "text" for b in value):
        return "\n".join(block["text"] for block in value)      # MCP sends a list of text blocks
    if isinstance(value, dict) and list(value) == ["result"]:
        return as_data(value["result"])
    if isinstance(value, str) and value[:1] in ("{", "["):
        try:
            return json.loads(value)
        except ValueError:
            return value
    return value
