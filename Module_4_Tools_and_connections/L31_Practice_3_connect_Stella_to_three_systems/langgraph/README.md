# Lesson 31: Practice 3: connect Stella to three systems

- **Your path:** LangGraph
- **You will build:** one agent with three kinds of connection: an MCP server, a small tool of your own, and an old website.
- **Time:** 25 minutes
- **You need:** lessons 25 to 30 (good tools, limits, never pay twice, MCP, your own server, proposals). This is the module project.

One evening Sam writes: the shade of my new lamp is cracked. Stella needs the order from a server that three programs share,
the parcel from a company that allows ten questions a minute, and a new shade from Lumo, which has only an old web page.

The server is `orders_server.py`, started by your program and closed again. The company and Lumo are stand-ins. Tested with
`mcp` 1.30.0, `langchain-mcp-adapters` 0.3.2 and `google-adk` 2.17.1.

## Steps

1. Run `start.py`. Which tools does Stella hold, and what was sent to Lumo?
2. **TODO 1:** Write one reason for each choice.
3. **TODO 2:** Give the parcel tool its limit.
4. **TODO 3:** For Lumo, fill in the form and put it on a person's desk.
5. **TODO 4:** Take only the one server tool that Stella needs. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 31 langgraph --run      run your start.py
python check.py 31 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 31: Practice 3: connect Stella to three systems

Sam: The shade of my new lamp is cracked. It is order A17.
Stella: I found order A17. The parcel was delivered on Monday. New shade: prepared, a person has to send it.

Stella sees these tools: ['get_order', 'get_parcel_status', 'prepare_part_order']
On a person's desk: [{'part': 'shade', 'pieces': 1, 'reason': 'A17'}]
Sent to Lumo: []
11 parcel questions in one minute, and at the company arrive: 10

Why each connection:
   get_order: Several programs share the orders, so an MCP server.
   get_parcel_status: Only Stella asks parcels, so a small tool.
   prepare_part_order: Lumo has only a screen, so a person sends.
```

## Hints

<details><summary>Hint for TODO 2</summary>

A list of the times that are still young: `[t for t in CALLS if NOW[0] - t < 60]`.
How many entries may it have before the next question must wait?
`CALLS` holds one time for each question that reached the company. `NOW[0]` is our stand-in clock, in seconds: the
lesson sets it by hand, so no real minute passes.
</details>

<details><summary>Hint for TODO 4</summary>

`get_tools()` gives a list. Keep the tool whose `name` is `get_order`.
</details>

## Go further

Let Lumo "ring us" when the shade is sent: write a function that receives the news and saves it before it answers.

## What this shows, and what it doesn't

It shows one agent with three kinds of connection, a limit of our own, and a person who sends. A script plays the model, and
the parcel company and Lumo are a few lines of Python. A real old website is harder to fill in, and its rules may forbid it.

**With a real model:** Stella is told not to ask back before she prepares the part. It may still call the tools in another order.
It may also say that the part is on its way. The line "Sent to Lumo" comes from the code: as long as it is empty, a
person still has to send it.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The reasons

```python
# One reason for each choice. First look at the system, then choose the connection.
REASONS = {
    "get_order": "Several programs share the orders, so an MCP server.",
    "get_parcel_status": "Only Stella asks parcels, so a small tool.",
    "prepare_part_order": "Lumo has only a screen, so a person sends.",
}
```

**What it does:** it writes down why each connection looks as it does. **Why:** a later reader can check the choice.

### 2. A limit of our own

```python
def get_parcel_status(order_id: str) -> dict:
    """Where one parcel is now."""
    # The limit is checked here, before the question leaves our house.
    if len([time for time in CALLS if NOW[0] - time < 60]) >= 10:
        return {"status": "busy", "day": "later"}
    return ask_company(order_id)
```

**What it does:** it counts the questions of the last minute. **Why before the call:** the eleventh question never leaves.

### 3. Fill in, then stop

```python
def prepare_part_order(part: str, order_id: str) -> str:
    """Prepare one spare part order. A person sends it."""
    LUMO.fill(part=part, pieces=1, reason=order_id)
    # It costs money, so it stops on a desk. Stella has no tool that sends.
    DESK.append(LUMO.form)
    return "prepared, a person has to send it"
```

**What it does:** the form is filled and put on a desk. **Why:** sending costs money. **Without it:** one wrong photo or one
wrong number becomes a real order.

### 4. Only one tool from the server

```python
async def server_tools():
    """Connects to the orders server and takes what Stella needs."""
    client = MultiServerMCPClient({"orders": {"command": sys.executable, "args": SERVER, "transport": "stdio"}})
    # Take only what the job needs. What Stella does not hold, she cannot misuse.
    return [tool for tool in await client.get_tools() if tool.name == "get_order"]
```

**What it does:** the server offers three tools, Stella holds one of them. **Without it:** she could delete orders.

### 5. Three connections, one agent

```python
async def talk(question):
    """Builds Stella with her three connections, and asks her."""
    tools = [*await server_tools(), get_parcel_status, prepare_part_order]
    stella = create_agent(llm, system_prompt=RULES, tools=tools)
    out = await stella.ainvoke({"messages": [("user", question)]})
    return out["messages"][-1].text
```

**What it does:** the server's tool and our two functions stand in one list. **Why:** the model does not care where a tool
comes from. Your program does.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. Only one tool from the server**

```python
def server_tools():
    """A plug to the orders server that lets through what Stella needs."""
    process = StdioServerParameters(command=sys.executable, args=SERVER)
    # Take only what the job needs. What Stella does not hold, she cannot misuse.
    return McpToolset(connection_params=StdioConnectionParams(server_params=process, timeout=60),
                      tool_filter=["get_order"])
```

**5. Three connections, one agent**

```python
async def talk(question):
    """Builds Stella with her three connections, and asks her."""
    orders = server_tools()
    try:
        stella = Agent(name="stella", model=llm, instruction=RULES,
                       tools=[orders, get_parcel_status, prepare_part_order])
        events = [event async for event in new_runner(stella).run_async(
            user_id="sam", session_id="1", new_message=types.UserContent(question))]
        return final_text(events)
    finally:
        await orders.close()
```

**What is different**

LangGraph loads the server's tools as a list, and you filter the list. ADK takes a `McpToolset` with `tool_filter` and lets
it stand beside the plain functions. The limit, the desk and the reasons are the same code.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
