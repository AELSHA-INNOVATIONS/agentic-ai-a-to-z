# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 31: the orders server (MCP over stdio). Three programs of the shop use it, so it offers three tools.

Tested with mcp 1.30.0. You do not have to change this file.
"""
from mcp.server.fastmcp import FastMCP

server = FastMCP("lamp-orders", log_level="ERROR")


@server.tool()
def get_order(order_id: str) -> str:
    """Look up one lamp order."""
    return "A17, Moon lamp, 40 dollars." if order_id == "A17" else f"No order {order_id}."


@server.tool()
def list_all_orders() -> str:
    """All orders of all customers. For Emily's own program."""
    return "A17 (Sam), B20 (Ana)"


@server.tool()
def delete_order(order_id: str) -> str:
    """Delete an order. For the warehouse program."""
    return f"{order_id} deleted."


if __name__ == "__main__":
    server.run()
