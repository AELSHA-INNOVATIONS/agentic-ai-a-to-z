# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 31: Practice 3: connect Stella to three systems.   LangGraph, your task: TODO 1 to 4.

What this file does: one agent with an MCP server, a small tool and an old website.
How to run it:       python check.py 31 langgraph --run
How to check it:     python check.py 31 langgraph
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
# TODO 1: Write one reason for each choice: why this kind of connection? A full sentence each (at least 5 words).
REASONS = {"get_order": "", "get_parcel_status": "", "prepare_part_order": ""}


def get_parcel_status(order_id: str) -> dict:
    """Where one parcel is now."""
    # TODO 2: CALLS holds the time of each question, in seconds, and NOW[0] is the time now. If 10 or more of them are
    #         less than 60 seconds old, return status "busy", day "later".
    return ask_company(order_id)


def prepare_part_order(part: str, order_id: str) -> str:
    """Prepare one spare part order. A person sends it."""
    LUMO.fill(part=part, pieces=1, reason=order_id)
    # TODO 3: Do not send. Put LUMO.form on the DESK and say that a person has to send it.
    LUMO.send(login="emily")
    return "sent"


def person_sends():
    """A person reads the draft and sends it with her own login."""
    LUMO.form = DESK.pop()
    LUMO.send(login="emily")


llm = StandInModel(script)


async def server_tools():
    """Connects to the orders server and takes what Stella needs."""
    client = MultiServerMCPClient({"orders": {"command": sys.executable, "args": SERVER, "transport": "stdio"}})
    # TODO 4: Take only the one tool that Stella needs: get_order. (Each tool has a .name.)
    return await client.get_tools()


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
