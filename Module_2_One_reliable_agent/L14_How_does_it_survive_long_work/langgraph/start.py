# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 14: How does it survive long work?   LangGraph, your task: TODO 1 to 2.

What this file does: One note survives a long talk, so that Stella still knows about Sam's allergy at message 61.
How to run it:       python check.py 14 langgraph --run
How to check it:     python check.py 14 langgraph
"""
import operator
import sys
from pathlib import Path
from typing import Annotated

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import AgentState, create_agent
from langchain.agents.middleware import wrap_model_call
from langchain.tools import ToolRuntime
from langchain_core.messages import HumanMessage, ToolMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from shared import RULES, SAVED, SUMMARY, TALK, script, without_thinking
from shopkit.for_langgraph import StandInModel

llm = StandInModel(script)


class Board(AgentState):
    """The state of a talk: the messages, and our notes beside them."""
    notes: Annotated[list[str], operator.add]


def save_note(text: str, runtime: ToolRuntime) -> Command:
    """Note a hard fact. Copy names and numbers exactly."""
    update = {"messages": [ToolMessage(SAVED, tool_call_id=runtime.tool_call_id)]}
    # TODO 1: Put the list [text] into update under the key "notes".
    return Command(update=update)


@wrap_model_call
def set_counter(request, handler):
    """Runs before each model call, and decides what the model gets to read."""
    messages = request.messages
    asked = [i for i, message in enumerate(messages) if message.type == "human"]
    last_rounds = [without_thinking(m) for m in messages[asked[-3:][0]:]]     # from the third last question on
    first = HumanMessage(SUMMARY)                    # what is left of all the older messages
    # TODO 2: Replace first with a HumanMessage with the notes: f"Notes: {request.state.get('notes', [])}"
    return handler(request.override(messages=[first] + last_rounds))


# The checkpointer saves the whole talk. Trimming changes only what the model reads.
stella = create_agent(llm, tools=[save_note], state_schema=Board, system_prompt=RULES,
                      middleware=[set_counter], checkpointer=InMemorySaver())
CONFIG = {"configurable": {"thread_id": "sam-1"}}


def ask(text: str) -> str:
    """One more message in Sam's talk."""
    return stella.invoke({"messages": [("user", text)]}, CONFIG)["messages"][-1].text


def notes() -> list:
    """The notes that are saved with the talk."""
    return stella.get_state(CONFIG).values.get("notes", [])


def saved_texts() -> list:
    """All texts of the talk that are still saved."""
    messages = stella.get_state(CONFIG).values["messages"]
    return [message.text for message in messages if message.text and message.type != "tool"]


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 14: How does it survive long work?")
    for text in TALK:
        answer = ask(text)
    print(f"\nSam, message 61: {TALK[-1]}\nStella: {answer}")
    print(f"\nTexts saved in the talk: {len(saved_texts())}")
    print(f"On the counter for the last call: {len(llm.seen[-1])}")
    print(f"The first of them: {llm.seen[-1][0].text}")


if __name__ == "__main__":
    main()
