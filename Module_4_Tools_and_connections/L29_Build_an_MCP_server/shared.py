# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 29: looking into an MCP server, the fingerprint, and the script that plays the model. For both kits."""
import hashlib
import re
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from shopkit.model import call_tool, say


def fingerprint(text):
    """A short number that changes as soon as one letter of the text changes."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


async def look_into(server):
    """Starts the server, reads its three drawers, and closes it again."""
    params = StdioServerParameters(command=sys.executable, args=server)
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            resources = (await session.list_resources()).resources
            prompts = (await session.list_prompts()).prompts
            found = {"tools": {tool.name: tool.description for tool in tools},
                     "resources": [str(resource.uri) for resource in resources],
                     "prompts": [prompt.name for prompt in prompts], "rules": "", "question": ""}
            if resources:
                found["rules"] = (await session.read_resource(resources[0].uri)).contents[0].text
            if prompts:
                ready = await session.get_prompt(prompts[0].name, {"order_id": "A17"})
                found["question"] = ready.messages[0].content.text
    return found


def script(talk):
    """Plays the model: it looks up the order, then it repeats what the tool said."""
    result = talk.result
    if result is None:
        return call_tool("get_order", order_id=re.search(r"\b[A-Z]\d\d\b", talk.question)[0])
    return say(f"Here is your order. {result}")


def story(drawers, ask, server):
    """Shows the three drawers, asks once, then asks again after the label was changed."""
    print("Lesson 29: Build an MCP server")
    found = drawers()
    for drawer in ("tools", "resources", "prompts"):
        print(f"   {drawer:10}", list(found[drawer]))
    print("\nStella:", ask())
    print("\nThe next morning, the label of the tool is different.")
    server.append("changed")
    print("Stella:", ask())
    server.pop()
