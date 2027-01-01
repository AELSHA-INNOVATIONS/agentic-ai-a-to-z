# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 31: Practice 3: connect Stella to three systems.   LangGraph, our solution.

What this file does: one agent with an MCP server, a small tool and an old website.
How to run it:       python check.py 31 langgraph --run --solution
"""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

from shopkit.for_langgraph import StandInModel
from shared import RULES, CALLS, LUMO, NOW, ask_company, script, story

SERVER = [str(Path(__file__).resolve().parents[1] / "orders_server.py")]
DESK = []            # drafts that a person has to send
# One reason for each choice. First look at the system, then choose the connection.
REASONS = {
    "get_order": "Several programs share the orders, so an MCP server.",
    "get_parcel_status": "Only Stella asks parcels, so a small tool.",
    "prepare_part_order": "Lumo has only a screen, so a person sends.",
}


def get_parcel_status(order_id: str) -> dict:
    """Where one parcel is now."""
    # The limit is checked here, before the question leaves our house.
    if len([time for time in CALLS if NOW[0] - time < 60]) >= 10:
        return {"status": "busy", "day": "later"}
    return ask_company(order_id)


def prepare_part_order(part: str, order_id: str) -> str:
    """Prepare one spare part order. A person sends it."""
    LUMO.fill(part=part, pieces=1, reason=order_id)
    # It costs money, so it stops on a desk. Stella has no tool that sends.
    DESK.append(LUMO.form)
    return "prepared, a person has to send it"


def person_sends():
    """A person reads the draft and sends it with her own login."""
    LUMO.form = DESK.pop()
    LUMO.send(login="emily")


llm = StandInModel(script)


async def server_tools():
    """Connects to the orders server and takes what Stella needs."""
    client = MultiServerMCPClient({"orders": {"command": sys.executable, "args": SERVER, "transport": "stdio"}})
    # Take only what the job needs. What Stella does not hold, she cannot misuse.
    return [tool for tool in await client.get_tools() if tool.name == "get_order"]


async def talk(question):
    """Builds Stella with her three connections, and asks her."""
    tools = [*await server_tools(), get_parcel_status, prepare_part_order]
    stella = create_agent(llm, system_prompt=RULES, tools=tools)
    out = await stella.ainvoke({"messages": [("user", question)]})
    return out["messages"][-1].text


def ask(question):
    """One message from Sam. Returns Stella's answer."""
    return asyncio.run(talk(question))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    story(ask, get_parcel_status, llm, DESK, REASONS)


if __name__ == "__main__":
    main()
