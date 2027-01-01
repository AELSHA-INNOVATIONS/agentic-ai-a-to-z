# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 63: a stand-in model for LangGraph that writes its answer in small pieces."""
import json
from typing import Callable

from langchain_core.messages import AIMessageChunk
from langchain_core.outputs import ChatGenerationChunk

from shopkit.for_langgraph import StandInModel


class PiecesModel(StandInModel):
    """Like StandInModel, but a text arrives piece by piece, as with a real model that streams."""
    pieces: Callable

    def bind_tools(self, tools, **kwargs):
        return self

    def _stream(self, messages, stop=None, run_manager=None, **kwargs):
        reply = self._generate(messages).generations[0].message
        calls = [{"name": c["name"], "args": json.dumps(c["args"]), "id": c["id"], "index": n}
                 for n, c in enumerate(reply.tool_calls)]
        for piece in [""] if calls else self.pieces():
            chunk = ChatGenerationChunk(message=AIMessageChunk(content=piece, tool_call_chunks=calls))
            if run_manager:
                run_manager.on_llm_new_token(piece, chunk=chunk)
            yield chunk
