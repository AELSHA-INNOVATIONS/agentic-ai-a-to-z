# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 28: One plug for every tool: MCP.   Google ADK, our solution.

What this file does: Stella gets her order tool from a server, over MCP (stdio).
How to run it:       python check.py 28 adk --run --solution
"""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from google.adk.agents import Agent
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams
from mcp import StdioServerParameters

from shopkit.for_adk import StandInModel, final_text, new_runner
from shopkit.model import call_tool, say
from google.genai import types

# How to start the orders server. The same Python that runs this file runs the server.
SERVER = [str(Path(__file__).resolve().parents[1] / "orders_server.py")]


def plug():
    """A plug to the orders server. ADK starts the server when it first needs it."""
    server = StdioServerParameters(command=sys.executable, args=SERVER)
    return McpToolset(connection_params=StdioConnectionParams(server_params=server, timeout=60))


async def names():
    """Connects, reads the list, and closes the plug."""
    orders = plug()
    try:
        # The list comes from the server. A new tool there appears here, without a change.
        return [tool.name for tool in await orders.get_tools()]
    finally:
        await orders.close()


async def talk(question):
    """Builds Stella with the tools of the server, and asks her one question."""
    orders = plug()
    try:
        stella = Agent(name="stella", model=llm, tools=[orders])
        events = [event async for event in new_runner(stella).run_async(
            user_id="sam", session_id="1", new_message=types.UserContent(question))]
        return final_text(events)
    finally:
        await orders.close()             # this also stops the server


def reply(text):
    """The sentence that Stella makes from the answer of the tool."""
    # The server's answer says what to do next, so Stella asks for the number.
    if text.startswith("No order"):
        return "I cannot find that number. Can you check it for me?"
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
    return asyncio.run(names())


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
