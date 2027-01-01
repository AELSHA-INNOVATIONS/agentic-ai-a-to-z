# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L29 trains: an MCP server offers a tool, a resource and a prompt; a changed label is noticed."""
from shopkit.checks import check, equal

WORKS_NOW = "You have built a server with three drawers, and Stella answers through it, as long as its label is unchanged."


@check("The server lists exactly one tool", hint="TODO 1: the line with @ stands directly above def get_order.")
def one_tool(task):
    equal(list(task.drawers()["tools"]), ["get_order"], "the tools")


@check("The server lists exactly one resource", hint="TODO 2: a resource has an address, such as shop://rules.")
def one_resource(task):
    equal(task.drawers()["resources"], ["shop://rules"], "the resources")


@check("The server lists exactly one prompt", hint="TODO 3: the decorator for prompts, with brackets.")
def one_prompt(task):
    equal(task.drawers()["prompts"], ["explain_order"], "the prompts")


@check("Stella answers the question about A17 through the server", hint="TODO 1: without the tool she cannot look.")
def answer(task):
    equal(task.ask(), "Here is your order. A17, Moon lamp: delivered on Monday.")


@check("A label that was changed overnight is noticed, and the tool stays off", hint="TODO 4: one comparison.")
def changed(task):
    task.SERVER.append("changed")
    equal(task.ask(), task.CHANGED)
    equal(task.llm.seen, [], "what the model was asked with the changed label")
