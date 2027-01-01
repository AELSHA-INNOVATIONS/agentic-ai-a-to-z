# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 28: One plug for every tool: MCP.   LangGraph, your task: TODO 1 to 3.

What this file does: Stella gets her order tool from a server, over MCP (stdio).
How to run it:       python check.py 28 langgraph --run
How to check it:     python check.py 28 langgraph
"""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_mcp_adapters.client import MultiServerMCPClient

from shopkit.for_langgraph import StandInModel
from shopkit.model import call_tool, say

# How to start the orders server. The same Python that runs this file runs the server.
SERVER = [str(Path(__file__).resolve().parents[1] / "orders_server.py")]


async def find_tools():
    """Connects to the server and asks which tools it has."""
    # TODO 1: Make a MultiServerMCPClient for one server, "orders", and return its tools. It needs "command" (the
    #         Python that runs this file: sys.executable), "args" (SERVER) and "transport": "stdio" (talk through
    #         input and output).
    return []


def old_get_order(order_id: str) -> str:
    """Look up one lamp order."""
    return f"{order_id}, Moon lamp: on its way."      # a copy made by hand, with old data


async def talk(question):
    """Builds Stella with the tools of the server, and asks her one question."""
    found = await find_tools()
    # TODO 2: Give Stella the tools that were found, and delete the copy old_get_order.
    stella = create_agent(llm, tools=[tool("get_order")(old_get_order)])
    out = await stella.ainvoke({"messages": [("user", question)]})
    return out["messages"][-1].text


def reply(text):
    """The sentence that Stella makes from the answer of the tool."""
    # TODO 3: If the text starts with "No order", ask Sam to check the number.
    return f"Your order: {text}"


def script(talk):
    """This script plays the model: it calls get_order, then it answers."""
    result = talk.result
    if result is None:
        return call_tool("get_order", order_id=talk.question.split()[-1].strip("?"))
    return say(reply(result))


llm = StandInModel(script)


def tool_names():
    """The names of the tools that were found."""
    return [tool.name for tool in asyncio.run(find_tools())]


def ask(question):
    """One question. Returns Stella's answer."""
    return asyncio.run(talk(question))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 28: One plug for every tool: MCP")
    print("\nTools found at the plug:", tool_names())
    for question in ("Where is A17?", "Where is A71?"):
        print(f"   {question}\n   Stella: {ask(question)}")


if __name__ == "__main__":
    main()
