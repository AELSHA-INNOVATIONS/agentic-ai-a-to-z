# Lesson 28: One plug for every tool: MCP

- **Your path:** LangGraph
- **You will build:** an agent that gets its order tool from a server, over MCP, instead of from a copy in its own code.
- **Time:** 20 minutes
- **You need:** lesson 10 (your first agent) and lesson 25 (good tools).

Stella, the AI agent of a small lamp shop, has a hand-made copy of `get_order`. It knows old data only, so Sam hears that
his lamp is on its way, although it arrived on Monday. Emily already runs an orders server beside it.

The server is `orders_server.py`. Your program starts it on your own computer and closes it again. Tested with `mcp` 1.30.0,
`langchain-mcp-adapters` 0.3.2 and `google-adk` 2.17.1. The video shows a newer MCP package, so some names differ there.

## Steps

1. Run `start.py`. What does Stella tell Sam?
2. **TODO 1:** Connect to the server and ask for its tools.
3. **TODO 2:** Give these tools to Stella, and remove the copy.
4. **TODO 3:** Read the answer for A71, and let her ask for the number.
5. Run the checks. One of them adds a second tool to the server.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 28 langgraph --run      run your start.py
python check.py 28 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 28: One plug for every tool: MCP

Tools found at the plug: ['get_order']
   Where is A17?
   Stella: Your order: A17, Moon lamp: delivered on Monday.
   Where is A71?
   Stella: I cannot find that number. Can you check it for me?
```

## Hints

<details><summary>Hint for TODO 1</summary>

`MultiServerMCPClient` takes a dict: the name of the server, and for it `command`, `args` and `transport`. `get_tools()`
needs `await`.
</details>

<details><summary>Hint for TODO 3</summary>

`text.startswith(...)` is enough here. Look at the last line of `get_order` in `orders_server.py`.
</details>

## Go further

Add a tool of your own to `orders_server.py` with `@server.tool()`, and print the list of tools again.

## What this shows, and what it doesn't

It shows a real MCP server and client over stdio. A small script plays the model. A server on your own computer needs no
login; a server over a network needs more care, and you trust its labels only after you have read them.

**With a real model:** it usually calls the tool of the server, and then answers in its own words.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. How to start the server

```python
# How to start the orders server. The same Python that runs this file runs the server.
SERVER = [str(Path(__file__).resolve().parents[1] / "orders_server.py")]
```

**What it does:** it names the file of the server. **Why this way:** with stdio, your program starts the server itself and
talks to it through input and output. No network port is needed.

### 2. Ask for the tools

```python
async def find_tools():
    """Connects to the server and asks which tools it has."""
    # The list comes from the server. A new tool there appears here, without a change.
    client = MultiServerMCPClient({"orders": {"command": sys.executable, "args": SERVER, "transport": "stdio"}})
    return await client.get_tools()      # each use starts the server and closes it again
```

**What it does:** it reads names, labels and arguments from the server. **Why:** you do not write them a second time.
**With a copy:** the server changes, and your copy does not.

### 3. Stella gets them

```python
async def talk(question):
    """Builds Stella with the tools of the server, and asks her one question."""
    found = await find_tools()
    stella = create_agent(llm, tools=found)
    out = await stella.ainvoke({"messages": [("user", question)]})
    return out["messages"][-1].text
```

**What it does:** the tools of the server become the tools of the agent. **Why:** the model does not speak MCP. Your
program does, and hands the model an ordinary tool.

### 4. The answer of a server

```python
def reply(text):
    """The sentence that Stella makes from the answer of the tool."""
    # The server's answer says what to do next, so Stella asks for the number.
    if text.startswith("No order"):
        return "I cannot find that number. Can you check it for me?"
    return f"Your order: {text}"
```

**What it does:** it reads what came back. **Why:** the server is another program, so your agent must handle its "no", too.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**2. Ask for the tools**

```python
def plug():
    """A plug to the orders server. ADK starts the server when it first needs it."""
    server = StdioServerParameters(command=sys.executable, args=SERVER)
    return McpToolset(connection_params=StdioConnectionParams(server_params=server, timeout=60))
```
```python
async def names():
    """Connects, reads the list, and closes the plug."""
    orders = plug()
    try:
        # The list comes from the server. A new tool there appears here, without a change.
        return [tool.name for tool in await orders.get_tools()]
    finally:
        await orders.close()
```

**3. Stella gets them**

```python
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
```

**What is different**

LangGraph uses the package `langchain-mcp-adapters`: its client gives you LangChain tools, and each call starts the server
again. ADK has `McpToolset` built in: you hand the whole plug to the agent, and you close it at the end.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
