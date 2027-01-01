# Lesson 10: Your first agent, built twice

- **Your path:** LangGraph
- **You will build:** a small agent with one tool, which keeps a separate list for each conversation.
- **Time:** 20 minutes
- **You need:** lesson 9 (tool calls). You can read simple Python.

Sam asks Stella, the AI agent of a small lamp shop, where his order A17 is. Then he asks who signed for it, and Stella
has already forgotten him. You repair her.

## Steps

1. Run `start.py` and read what Stella says to Sam. She is not much help yet.
2. **TODO 1:** Close the loop, so that Stella gets the result of her tool.
3. **TODO 2:** Give her one place to save the talks.
4. **TODO 3:** Give every conversation its own ID.
5. Run the checks. Then read the last line of the output again: how many messages was the model given?

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 10 langgraph --run      run your start.py
python check.py 10 langgraph            check your work
```

The word `langgraph` or `adk` in a command is only needed if you want another path than yours.
`python check.py 10 --run` takes your path.

## What you should see

When all three TODOs are done:

```
Lesson 10: Your first agent, built twice

[sam-1] Sam: Where is A17?
[sam-1] Stella: It was delivered on Monday.

[sam-1] Sam: And who signed for it?
[sam-1] Stella: It was signed for by a neighbor.

[ana-1] Ana: Hi, where is my lamp?
[ana-1] Stella: What is your order number?

Messages that the model was given in each call: 1 3 5 1
```

The last line shows how the list grows. A model remembers nothing, so your code sends the whole list each time:

- **1**: Sam's question.
- **3**: his question, the wish of the model to use the tool, and the result of the tool.
- **5**: the same three, Stella's answer, and Sam's second question.
- **1**: Ana has a list of her own. It begins with her question.

## Hints

<details><summary>Hint for TODO 1</summary>

You need two lines. `builder.add_conditional_edges(...)` starts at "model" and gets `tools_condition`:
`builder.add_conditional_edges("model", tools_condition)`.
`builder.add_edge(...)` goes from "tools" back to "model".
</details>

<details><summary>Hint for TODO 2</summary>

`compile()` accepts a `checkpointer`, and `InMemorySaver` is already imported: `builder.compile(checkpointer=...)`.
</details>

## Go further

Build it once more without any framework: a list, a `while` loop, and `script(...)` as the model. It needs about
15 lines. After that, no framework will look like magic.

## What this shows, and what it doesn't

It shows that the kitchen around the model works: the loop, the tool, one list for each conversation. It does not show how
clever a real model is, because a small script plays the model. The lists live in memory: they are gone when the program ends.

**With a real model:** it usually looks up the order. It can also ask back first, and its words change. Sometimes it looks up
an order once more: then the last line has more numbers.
This is the first lesson that asks your own model, if you chose one with `python check.py --setup`. Before TODO 1 it never
gets the result of its tool, so it asks back, or its answer is empty: "(silence)".
It can also try an order number that nobody gave it, for example for Ana. Then it says that it can't find the order.
Before it can look anything up, it may invent what A17 is.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The rules and the tool

```python
model = llm.bind_tools([get_order])
RULES = SystemMessage("Help the customers of the lamp shop.")


def call_model(state: MessagesState):
    """The box of the model: the rules plus the whole list go onto the counter."""
    return {"messages": [model.invoke([RULES] + state["messages"])]}
```

The most important part is `[RULES] + state["messages"]`: the rules and the whole list go to the model in every call.

**What it does:** the model gets the rules, and the name and description of its tool. **Why:** a model can only ask for a
tool that it knows about. **Without the tool:** Stella cannot look up any order.

### 2. The loop

```python
# The first arrow has a question on it: is there a tool call? Then go to "tools", otherwise end.
builder.add_conditional_edges("model", tools_condition)
# This arrow back is the loop. Without it, nobody reads the result of the tool.
builder.add_edge("tools", "model")
```

**Without the arrow back:** the run ends after the tool. There is no error, but nobody writes a
sentence. Sam gets the raw result of the tool: `{"customer": "sam", "item": "Moon lamp", ...}`.

**What it does:** after a tool call it goes to the tool, and from there back to the model. **Why:** the tool only puts its
result into the list. Somebody must read it and write a sentence for Sam.

### 3. A place to save

```python
# The checkpointer keeps one list of messages for each thread ID, from one message to the next.
stella = builder.compile(checkpointer=InMemorySaver())
```

**What it does:** it keeps one list for each conversation, from one message to the next. **Why:** the model keeps nothing
between two calls. **Without it:** every message is the first message of Stella's life, and she asks: "Signed for what?"

### 4. One conversation, one ID

```python
def ask(text, session_id):
    """Send one message to Stella and return her answer."""
    # One conversation, one ID. A fixed ID would seat all customers at the same table.
    config = {"configurable": {"thread_id": session_id}}
    state = stella.invoke({"messages": [("user", text)]}, config)
```

**What it does:** the ID tells the framework which list to open. **Why:** Sam and Ana need two different lists.
**Without it:** with one fixed ID, Ana asks about her lamp and hears about Sam's. That is a leak of private data.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**1. The rules and the tool**

```python
stella = Agent(
    name="stella",
    model=llm,
    instruction="Help the customers of the lamp shop.",
    tools=[get_order],
)
```

`instruction` holds the rules, `tools` holds what Stella may ask for. ADK puts the whole list of messages behind them in
every call.

**2. The loop**

```python
llm = StandInModel(script)
# A ready-made agent: the loop from the model to the tool and back is already inside.
# But it can only ask for tools that are in this list.
```

There is no line for the loop: `Agent` already goes from the model to the tool and back, until an answer comes without a
tool call. **Without the tool in the list:** the loop is there, but it has nothing to do.

**3. A place to save**

```python
# One runner for the whole program. Its session service keeps one list of events for each session ID.
runner = Runner(app_name="shop", agent=stella, session_service=InMemorySessionService(),
                auto_create_session=True)
```

**4. One conversation, one ID**

```python
def ask(text, session_id):
    """Send one message to Stella and return her answer."""
    # One conversation, one ID. A fixed ID would seat all customers at the same table.
    events = run(runner, text, session_id=session_id)
    return final_text(events) or "(silence)"
```

**What is different**

In LangGraph you draw the loop yourself, so you see each arrow and can change it. In ADK you take a ready-made agent, so
you write less, and the loop is hidden inside. LangGraph calls the saved conversation a thread, ADK calls it a session, and
ADK also asks for a user ID. This is a difference of these two examples, not a law: LangChain has a ready-made agent, too,
and in ADK you can also draw.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
