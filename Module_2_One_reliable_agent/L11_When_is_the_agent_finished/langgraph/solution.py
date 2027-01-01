# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 11: When is the agent finished?   LangGraph, our solution.

What this file does: Stella's tool fails again and again, and two brakes end the loop and hand the case to a person.
How to run it:       python check.py 11 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from shared import DESK, script
from shopkit.for_langgraph import StandInModel, read_talk
from shopkit.shop import get_order
from shopkit.real_model import no_mistake

llm = StandInModel(script, most_calls=500)     # 500: the fuse in shared.py stops each run first
model = llm.bind_tools([get_order])


def way_out(talk) -> str:
    """Why the loop should end now. An empty text means: go on."""
    calls = [call for line in talk for call in line.calls]
    results = [line.result for line in talk if line.role == "tool"]
    seen = [f"{name}({args}) -> {result}" for (name, args), result in zip(calls, results)]
    # A limit is the last safety net: it works also when nothing repeats.
    if sum(line.role == "assistant" for line in talk) >= 8:
        return "limit"
    # Same call and same result, three times: a fourth try will not teach her anything new.
    if any(seen.count(one) >= 3 for one in seen):
        return "stuck"
    return ""


def hand_over(talk) -> str:
    """The polite end: a note for a colleague, and one sentence for the customer."""
    # The colleague must not start from zero, so the note says what was asked and what was tried.
    DESK.append({"question": talk.question, "tried": [call for line in talk for call in line.calls]})
    return "I can't find this order. A colleague will take over."


def call_model(state: MessagesState):
    """The box of the model."""
    return {"messages": [model.invoke(state["messages"])]}


def guard(state: MessagesState) -> str:
    """Sits on the arrow back: go to the model again, or leave the loop?"""
    return "hand_over" if way_out(read_talk(state["messages"])) else "model"


def colleague(state: MessagesState):
    """The box behind the way out."""
    return {"messages": [("assistant", hand_over(read_talk(state["messages"])))]}


builder = StateGraph(MessagesState)
builder.add_node("model", call_model)
builder.add_node("tools", ToolNode([get_order]))
builder.add_node("hand_over", colleague)
builder.add_edge(START, "model")
builder.add_conditional_edges("model", tools_condition)
# The arrow back has a question on it now: your two brakes answer it.
builder.add_conditional_edges("tools", guard, ["model", "hand_over"])
builder.add_edge("hand_over", END)
stella = builder.compile()


def ask(text: str) -> str:
    """One customer message, one run."""
    # recursion_limit is the framework's own net. We set it high, so that you can see your brakes work.
    state = stella.invoke({"messages": [("user", text)]}, {"recursion_limit": 200})
    return state["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 11: When is the agent finished?")
    for text in ("Where is A17?", "Where is A71?", "My lamp is lost, try every number."):
        before = len(llm.seen)
        answer = ask(text)
        print(f"\nSam: {text}\nStella: {answer}\n   model calls: {len(llm.seen) - before}")
    print("\nNotes on the desk of a colleague:", len(DESK))
    no_mistake(bool(DESK) or len(llm.seen) - before >= 8)        # for a real model: did it go round and round?


if __name__ == "__main__":
    main()
