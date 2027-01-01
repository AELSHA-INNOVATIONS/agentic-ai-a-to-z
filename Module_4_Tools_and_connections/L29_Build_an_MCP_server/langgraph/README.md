# Lesson 29: Build an MCP server

- **Your path:** LangGraph
- **You will build:** a small MCP server with one tool, one page and one ready question, and the agent that uses it.
- **Time:** 25 minutes
- **You need:** lesson 28 (MCP).

Emily, the owner of a small lamp shop, wants several programs to use her orders. So she builds one server, and Stella, her
AI agent, answers Sam through it. One morning, the label of her tool is different.

In your `start.py`, the upper part is the server and the lower part is Stella. When Stella needs the server, the program
starts this same file a second time, with the word `serve`. Tested with `mcp` 1.30.0, `langchain-mcp-adapters` 0.3.2 and
`google-adk` 2.17.1. The video shows a newer MCP package, so some names differ there.

## Steps

1. Run `start.py`. The three drawers are empty.
2. **TODO 1:** Offer `get_order` as a tool, with its label.
3. **TODO 2:** Offer the return rules as a resource.
4. **TODO 3:** Offer "Explain this order" as a prompt.
5. **TODO 4:** Compare the fingerprint of the label with the approved one. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 29 langgraph --run      run your start.py
python check.py 29 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 29: Build an MCP server
   tools      ['get_order']
   resources  ['shop://rules']
   prompts    ['explain_order']

Stella: Here is your order. A17, Moon lamp: delivered on Monday.

The next morning, the label of the tool is different.
Stella: The label of my order tool has changed. It stays off until a person has read it.
```

## Hints

<details><summary>Hint for TODO 1 to 3</summary>

Each TODO is one line with `@`, directly above `def`. The comment shows it. Keep the brackets.
</details>

<details><summary>Hint for TODO 4</summary>

`fingerprint(label)` gives a short text. `APPROVED` is the text that belongs to the label that was read.
</details>

## Go further

Add a second ready question, for example about returns, and list the prompts again.

## What this shows, and what it doesn't

It shows a server with a tool, a resource and a prompt over stdio, and a check of one label. A script plays the model. The
fingerprint covers the label only: a server can also change what its tool does, and no fingerprint sees that. The rules page
and the ready question come from the server, too, and nobody checks them here. A real system approves them in the same way.

**With a real model:** it usually calls the tool of the server, and then answers in its own words.
It may add things that the tool never said, such as a tracking number.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Drawer one, the tool

```python
@server.tool(description=LABEL)
def get_order(order_id: str) -> str:
    """Drawer 1, a tool: the model decides when to use it."""
    return f"{order_id}, Moon lamp: delivered on Monday."
```

**What it does:** the line with `@` puts the function into the server. **Why a tool:** the model decides when to look up an
order. **Without the line:** it is only a function that nobody outside can see.

### 2. Drawers two and three

```python
@server.resource("shop://rules")
def rules() -> str:
    """Drawer 2, a resource: a page that the application reads."""
    return "Return rules: unused lamps can come back for 30 days."


@server.prompt()
def explain_order(order_id: str) -> str:
    """Drawer 3, a prompt: a ready question that a person picks."""
    return f"Explain this order: {order_id}. Where is it?"
```

**What it does:** a resource is a page to read, a prompt is a ready question. **Why different:** the application picks the
resource, a person picks the prompt. The model picks neither.

### 3. Read the label before you trust it

```python
def label_is_approved(label):
    """Is this still the label that a person has read?"""
    # A label goes into the model's context like an instruction. A changed one must be read again.
    return fingerprint(label) == APPROVED
```

**What it does:** it compares the label of today with the one that was read. `APPROVED` is the fingerprint of the label that a person
has read. A new label gets a new fingerprint. **Why:** the model reads labels as part of its input. **Without it:** a changed label gives your agent new instructions overnight.

### 4. The tool stays off

```python
def ask():
    """Looks at the server, checks the label, and lets Stella answer the ready question about A17."""
    found = drawers()
    if "get_order" not in found["tools"]:
        return "I have no tool to look up orders."
    if not label_is_approved(found["tools"]["get_order"]):
        return CHANGED
    return asyncio.run(talk(found["rules"], found["question"] or "Where is A17?"))
```

**What it does:** the check comes before the agent is built. **Why before:** a model that never sees the label cannot follow it.

### 5. Stella as the client

```python
async def talk(rules, question):
    """Stella gets the tool from the server, and the rules page as her instructions."""
    client = MultiServerMCPClient({"orders": {"command": sys.executable, "args": SERVER, "transport": "stdio"}})
    approved = [tool for tool in await client.get_tools() if tool.name == "get_order"]    # only what a person has read
    stella = create_agent(llm, tools=approved, system_prompt=rules)
    out = await stella.ainvoke({"messages": [("user", question)]})
    return out["messages"][-1].text
```

**What it does:** the tool comes from the server, and the rules page becomes her instructions.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**5. Stella as the client**

```python
async def talk(rules, question):
    """Stella gets the tool from the server, and the rules page as her instructions."""
    server_process = StdioServerParameters(command=sys.executable, args=SERVER)
    orders = McpToolset(connection_params=StdioConnectionParams(server_params=server_process, timeout=60),
                        tool_filter=["get_order"])       # only what a person has read
    try:
        stella = Agent(name="stella", model=llm, tools=[orders], instruction=rules)
        events = [event async for event in new_runner(stella).run_async(
            user_id="sam", session_id="1", new_message=types.UserContent(question))]
        return final_text(events)
    finally:
        await orders.close()
```

**What is different**

The server is the same in both. LangGraph connects with `MultiServerMCPClient` from `langchain-mcp-adapters`, ADK with its
own `McpToolset`, which you close at the end. To read resources and prompts we use the `mcp` package directly in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
