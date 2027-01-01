# Lesson 28: One plug for every tool: MCP

- **You will build:** an agent that gets its order tool from a server, over MCP, instead of from a copy in its own code.
- **Time:** 20 minutes
- **You need:** lesson 10 (your first agent) and lesson 25 (good tools).

Stella, the AI agent of a small lamp shop, has a hand-made copy of `get_order`. It knows old data only, so Sam hears that
his lamp is on its way, although it arrived on Monday. Emily already runs an orders server beside it.

The server is `orders_server.py`. Your program starts it on your own computer and closes it again. Tested with `mcp` 1.30.0,
`langchain-mcp-adapters` 0.3.2 and `google-adk` 2.17.1. The video shows a newer MCP package, so some names differ there.

## Choose your path

- [I work with LangGraph](langgraph)
- [I work with Google ADK](adk)

Both build the same thing. Pick one and stay with it. You can change later.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
