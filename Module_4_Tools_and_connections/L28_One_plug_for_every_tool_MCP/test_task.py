# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L28 trains: the tools come from the server over MCP, not from a copy in the agent."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella finds her order tool at the plug of the orders server, and reads today's status."


@check("The list of tools comes from the server", hint="TODO 1: connect, then ask for the tools.")
def found(task):
    equal(task.tool_names(), ["get_order"], "the tools found at the plug")


@check("A17 gives today's status, not the old one", hint="TODO 2: which tools does Stella hold?")
def today(task):
    equal(task.ask("Where is A17?"), "Your order: A17, Moon lamp: delivered on Monday.")


@check("A second tool on the server reaches Stella without a change in your code",
       hint="TODO 1 and 2: Stella must get the list from the server, not a list that you typed.")
def second(task):
    task.SERVER.append("--more")
    task.ask("Where is A17?")
    equal(sorted(task.llm.seen[-1].tools), ["get_order", "get_return_rules"], "the tools that the model sees")


@check("For an unknown number, Stella asks Sam", hint="TODO 3: read what the server answers for A71.")
def unknown(task):
    equal(task.ask("Where is A71?"), "I cannot find that number. Can you check it for me?")
