# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 67: LangGraph or ADK?   LangGraph, your task: TODO 1 to 3.

What this file does: one small refund case, with a path that you draw, and a pause for Emily.
How to run it:       python check.py 67 langgraph --run
How to check it:     python check.py 67 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from typing import Optional, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from shared import SLIPS, SORT, Slip, find, path, pay, question, tell, tell_story
from shopkit import shop
from shopkit.for_langgraph import StandInModel
from shopkit.model import call_tool

llm = StandInModel(lambda talk: call_tool("Slip", **SLIPS[talk.question]))
sorter = llm.with_structured_output(Slip)


class Case(TypedDict, total=False):
    """What one case remembers on its way through the graph."""
    letter: str
    slip: dict
    order: Optional[dict]
    yes: bool
    reply: str


def sort(case):
    """The model fills in the slip. We keep it as a plain dict, so that it can be saved."""
    return {"slip": sorter.invoke([("system", SORT), ("user", case["letter"])]).model_dump()}


def draw():
    """The path: sort, look up, and then one of three ways."""
    g = StateGraph(Case)
    g.add_node("sort", sort)
    g.add_node("look_up", lambda c: {"order": find(c["slip"]["order_id"])})
    g.add_node("tell", lambda c: {"reply": tell(c["order"])})
    g.add_node("pay", lambda c: {"reply": pay(c["order"], c.get("yes"))})
    g.add_node("ask_emily", ask_emily)
    g.add_edge(START, "sort")
    g.add_edge("sort", "look_up")
    # TODO 1: Three ways, three stations: "tell", "pay" and "ask". Now "pay" ends where no money moves.
    ways = {"tell": "tell", "pay": "tell", "ask": "ask_emily"}
    g.add_conditional_edges("look_up", lambda c: path(c["slip"]["wish"], c["order"]), ways)
    g.add_edge("ask_emily", "pay")
    g.add_edge("tell", END)
    g.add_edge("pay", END)
    return g.compile(checkpointer=InMemorySaver())


def ask_emily(case):
    """A refund over 50 dollars waits here for Emily."""
    # TODO 2: Stop here and show question(case["order"]) to Emily: interrupt(...) gives back her answer.
    return {"yes": None}


def run(work, case_id):
    """Run until the end or until a question. Gives back (question or None, reply or None)."""
    out = stella.invoke(work, {"configurable": {"thread_id": case_id}})
    asks = out.get("__interrupt__")
    return (asks[0].value if asks else None), out.get("reply")


def start(case_id, letter):
    """A new letter."""
    return run({"letter": letter}, case_id)


def answer_emily(case_id, yes):
    """Emily answers, perhaps days later. The case goes on where it stopped."""
    # TODO 3: Her answer is thrown away: it is always no. Hand over what she said.
    return run(Command(resume=False), case_id)


stella = draw()


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    tell_story("LangGraph", start, answer_emily)


if __name__ == "__main__":
    main()
