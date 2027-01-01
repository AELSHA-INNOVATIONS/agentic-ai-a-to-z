# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 28: the orders server. It speaks MCP over stdio: the program that needs it starts it itself.

Tested with mcp 1.30.0. For the TODOs, you do not have to change this file.
"""
import sys

from mcp.server.fastmcp import FastMCP

server = FastMCP("lamp-orders", log_level="ERROR")     # quiet: only errors are printed
BOOK = {"A17": "A17, Moon lamp: delivered on Monday."}


@server.tool()
def get_order(order_id: str) -> str:
    """Look up one lamp order."""
    return BOOK.get(order_id, f"No order {order_id}. Ask for the number.")


def get_return_rules() -> str:
    """The return rules of the shop."""
    return "Unused lamps can come back for 30 days."


if "--more" in sys.argv:          # the checks use this: one day the server offers a second tool
    server.tool()(get_return_rules)

if __name__ == "__main__":
    server.run()                  # stdio
