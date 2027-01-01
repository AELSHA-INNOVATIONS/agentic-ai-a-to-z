# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 10: Your first agent, built twice.   LangGraph, our solution.

What this file does: Stella answers three messages, and keeps the talks of Sam and Ana apart.
How to run it:       python check.py 10 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from langchain_core.messages import SystemMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from shopkit.for_langgraph import StandInModel
from shopkit.model import call_tool, say
from shopkit.shop import get_order


def script(talk):
    """This script plays the model. It uses only what is in the talk that it was given."""
    records = talk.results("get_order")
    if "A17" in talk.question:
        if talk.result is not None:
            return say(f"It was {talk.result['status']}.")
        return call_tool("get_order", order_id="A17") if talk.tools else say("I have no tool for that.")
    if "signed" in talk.question:
        return say(f"It was signed for by {records[-1]['signed_by']}." if records else "Signed for what?")
    return say(f"Your {records[-1]['item']} was {records[-1]['status']}." if records
               else "What is your order number?")


llm = StandInModel(script)
model = llm.bind_tools([get_order])
RULES = SystemMessage("Help the customers of the lamp shop.")


def call_model(state: MessagesState):
    """The box of the model: the rules plus the whole list go onto the counter."""
    return {"messages": [model.invoke([RULES] + state["messages"])]}


builder = StateGraph(MessagesState)
builder.add_node("model", call_model)
builder.add_node("tools", ToolNode([get_order]))
builder.add_edge(START, "model")
# The first arrow has a question on it: is there a tool call? Then go to "tools", otherwise end.
builder.add_conditional_edges("model", tools_condition)
# This arrow back is the loop. Without it, nobody reads the result of the tool.
builder.add_edge("tools", "model")

# The checkpointer keeps one list of messages for each thread ID, from one message to the next.
stella = builder.compile(checkpointer=InMemorySaver())


def ask(text, session_id):
    """Send one message to Stella and return her answer."""
    # One conversation, one ID. A fixed ID would seat all customers at the same table.
    config = {"configurable": {"thread_id": session_id}}
    state = stella.invoke({"messages": [("user", text)]}, config)
    return state["messages"][-1].text or "(silence)"


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 10: Your first agent, built twice")
    for session_id, name, text in (("sam-1", "Sam", "Where is A17?"),
                                   ("sam-1", "Sam", "And who signed for it?"),
                                   ("ana-1", "Ana", "Hi, where is my lamp?")):
        print(f"\n[{session_id}] {name}: {text}")
        print(f"[{session_id}] Stella: {ask(text, session_id)}")
    print("\nMessages that the model was given in each call:", *[len(talk) for talk in llm.seen])


if __name__ == "__main__":
    main()
