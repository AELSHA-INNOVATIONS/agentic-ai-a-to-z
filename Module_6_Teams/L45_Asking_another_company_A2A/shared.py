# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The repair company's kitchen, the scripted model, and the street between the two houses. All invented.

The street is real A2A: a2a-sdk messages as JSON. They travel inside this one program, without a network.
"""
import asyncio

import httpx
from a2a.client import ClientConfig, create_client
from a2a.server.agent_execution import AgentExecutor
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore, TaskUpdater
from a2a.helpers import new_task_from_user_message, new_text_message
from a2a.types import AgentCapabilities, AgentCard, AgentInterface, AgentSkill, Role, SendMessageRequest, TaskState
from google.protobuf.json_format import MessageToJson
from starlette.applications import Starlette

from shopkit.model import call_tool, say

# A real model at the repair company gets these rules.
RULES = ("You plan repairs for a repair company. If the city is missing, call ask_city and ask the customer for it. "
         "If you know the city, call look_in_stock and then find_visit. Tell the customer only the date and the "
         "place: the stock and its prices stay inside.")

URL = "http://repair.local"                 # a name that exists only inside this program
ORDER = "A Moon lamp flickers. New cable tried. Please send a technician."
CITIES = ["Porto", "Lisbon"]


# --- the kitchen of the repair company: nobody outside should see it ---
def look_in_stock() -> dict:
    """Look into the van for spare parts."""
    return {"stock": "3 cables in van 2, bought for 4 dollars each"}


def ask_city() -> dict:
    """Ask the customer for the city that is missing in the order."""
    return {"question": "Which city is the lamp in?"}


def find_visit(city: str) -> dict:
    """Find a date for a technician in this city."""
    return {"visit": f"Possible: Tuesday, 10 o'clock, {city}"}


TOOLS = [look_in_stock, ask_city, find_visit]


def script(talk):
    """This script plays the model inside the repair company."""
    city = next((c for c in CITIES if c in talk.question), None)
    result = talk.result
    if result is None:
        return call_tool("look_in_stock") if city else call_tool("ask_city")
    if "stock" in result:
        return call_tool("find_visit", city=city)
    return say(result.get("question") or result["visit"])


# --- the street ---
def skill(name: str, text: str) -> AgentSkill:
    """One entry of the sign at the door."""
    return AgentSkill(id=name, name=name, description=text, tags=["repair"])


def open_door(work, skills: list) -> Starlette:
    """The door: a sign (agent card) with these skills, and `work` for each message that arrives."""
    card = AgentCard(
        name="Lamp Repair Agent", description="Plans repairs for lamps", version="1.0.0",
        capabilities=AgentCapabilities(), default_input_modes=["text/plain"], default_output_modes=["text/plain"],
        supported_interfaces=[AgentInterface(url=URL + "/a2a", protocol_binding="JSONRPC", protocol_version="1.0")],
        skills=skills)

    class Door(AgentExecutor):
        async def execute(self, context, queue):
            updater = TaskUpdater(queue, context.task_id, context.context_id)
            if not context.current_task:
                await queue.enqueue_event(new_task_from_user_message(context.message))
            await updater.start_work()
            await work(updater, context.get_user_input(), context.task_id)

        async def cancel(self, context, queue):
            await TaskUpdater(queue, context.task_id, context.context_id).cancel()

    handler = DefaultRequestHandler(agent_executor=Door(), task_store=InMemoryTaskStore(), agent_card=card)
    return Starlette(routes=[*create_agent_card_routes(card), *create_jsonrpc_routes(handler, rpc_url="/a2a")])


async def _visit(app) -> dict:
    """Stella's side: read the sign, send the order, answer a question once."""
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url=URL) as web:
        sign = (await web.get("/.well-known/agent-card.json")).json()
        partner = await create_client(URL, ClientConfig(streaming=False, httpx_client=web))
        seen = {"skills": [s["id"] for s in sign["skills"]], "states": [], "ids": [], "lines": [], "raw": ""}
        task_id = ""
        for words in (ORDER, "Porto"):
            message = new_text_message(words, role=Role.ROLE_USER)
            message.task_id = task_id
            seen["lines"].append(f"Stella -> {words}")
            async for news in partner.send_message(SendMessageRequest(message=message)):
                task = news.task
            task_id = task.id
            state = TaskState.Name(task.status.state).removeprefix("TASK_STATE_").lower().replace("_", " ")
            seen["states"].append(state)
            seen["ids"].append(task.id)
            seen["raw"] += MessageToJson(task)
            parts = [*task.status.message.parts] + [p for a in task.artifacts for p in a.parts]
            seen["lines"] += [f"Repair -> {p.text}" for p in parts]
            if state != "input required":
                break
        return seen


def visit(app) -> dict:
    """One visit of Stella at the door. Returns what she could see."""
    return asyncio.run(_visit(app))
