# Lesson 14: How does it survive long work?

- **Your path:** LangGraph
- **You will build:** a note that survives a long talk, and a short counter for the model.
- **Time:** 20 minutes
- **You need:** lessons 10 and 13. You can read simple Python.

In his first message, Sam tells Stella, the AI agent of a small lamp shop, that he is allergic to nickel. Sixty messages
later she recommends the nickel lamp. Old messages were replaced by a summary, and the summary lost the allergy.

## Steps

1. Run `start.py` and read what Stella recommends.
2. **TODO 1:** Save the fact as a note, outside the list of messages.
3. **TODO 2:** Send the note with the last three rounds.
4. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 14 langgraph --run      run your start.py
python check.py 14 langgraph            check your work
```

## What you should see

When both TODOs are done:

```
Lesson 14: How does it survive long work?

Sam, message 61: Which lamp fits me?
Stella: I left out everything with nickel. Take the ash wood lamp.

Texts saved in the talk: 62
On the counter for the last call: 6
The first of them: Notes: ['Sam: nickel allergy, order A17']
```

## Hints

<details><summary>Hint for TODO 1</summary>

`Command(update=...)` is how a tool writes into the state, the saved data of the talk. `update` is a dictionary. The key
`"notes"` adds to the field `notes` of the state.
</details>

<details><summary>Hint for TODO 2</summary>

Only the line that builds `first` changes: your notes go where the summary was.
`request.state` reads the saved data.
The last three rounds are already chosen.
</details>

## Go further

Keep only one round instead of three. Which questions could Stella no longer answer?

## What this shows, and what it doesn't

It shows that a fact you must not lose belongs in a note that code adds to each call. A script plays the model, and the bad
summary was written by us. A real model decides itself when to call the tool, so a note can also be missed.

**With a real model:** it decides itself when to save a note. It can forget one, or save too many. It makes 30 to 60 calls, and can take two minutes.
It may even copy the note into its answer. Sam would then read a text that was meant for the model only.
Some models write very long answers here. They may offer lamps that the shop does not have, or stop in the middle,
because an answer has a limit (`MAX_TOKENS`).
It may also overlook a note that is on the counter, and ask again. The last line shows what it got.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The note

```python
class Board(AgentState):
    """The state of a talk: the messages, and our notes beside them."""
    notes: Annotated[list[str], operator.add]
```
```python
def save_note(text: str, runtime: ToolRuntime) -> Command:
    """Note a hard fact. Copy names and numbers exactly."""
    update = {"messages": [ToolMessage(SAVED, tool_call_id=runtime.tool_call_id)]}
    # The note is a field of its own in the state. Trimming the messages cannot touch it.
    update["notes"] = [text]
    return Command(update=update)
```

**What it does:** the state gets a field for notes, and the tool adds to it. `operator.add` appends to the old list.

**Why:** a note is short and exact. **Without it:** the fact lives only in an old message.

### 2. What the model reads

```python
def set_counter(request, handler):
    """Runs before each model call, and decides what the model gets to read."""
    messages = request.messages
    asked = [i for i, message in enumerate(messages) if message.type == "human"]
    last_rounds = [without_thinking(m) for m in messages[asked[-3:][0]:]]     # from the third last question on
    # A summary may lose a detail. A note that your code puts there in each call cannot get lost.
    first = HumanMessage(f"Notes: {request.state.get('notes', [])}")
    return handler(request.override(messages=[first] + last_rounds))
```

**What it does:** before each call it puts the note in front of the last three rounds. **Why three:** the model needs the
thread of the talk, not all of it. **Without the note:** what is older than three rounds is gone for the model.

### 3. The talk stays saved

```python
# The checkpointer saves the whole talk. Trimming changes only what the model reads.
stella = create_agent(llm, tools=[save_note], state_schema=Board, system_prompt=RULES,
                      middleware=[set_counter], checkpointer=InMemorySaver())
```

**What it does:** it keeps every message, while the model reads few. **Why:** you may need them for a complaint or a test.
**Without saving:** what was cut cannot be brought back.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**1. The note**

```python
def save_note(text: str, tool_context: ToolContext) -> str:
    """Note a hard fact. Copy names and numbers exactly."""
    # The note is kept in the session state. Trimming the messages cannot touch it.
    tool_context.state["notes"] = tool_context.state.get("notes", []) + [text]
    return SAVED
```

**What it does:** the tool writes into the session state, which is stored beside the events.

**2. What the model reads**

```python
def set_counter(callback_context, llm_request):
    """Runs before each model call, and decides what the model gets to read."""
    contents = llm_request.contents
    asked = [i for i, c in enumerate(contents) if c.role == "user" and any(p.text for p in c.parts)]
    last_rounds = contents[asked[-3:][0]:]          # from the third last question on
    # A summary may lose a detail. A note that your code puts there in each call cannot get lost.
    first = f"Notes: {callback_context.state.get('notes', [])}"
    llm_request.contents = [types.UserContent(first)] + last_rounds
```

**3. The talk stays saved**

```python
# The session keeps all events. Trimming changes only what the model reads.
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[save_note],
               before_model_callback=set_counter)
runner = new_runner(stella)
```

**What is different**

LangGraph keeps the note as a field of your own state, and the checkpointer saves it. ADK keeps it in the session state. In
both, a few lines of yours choose what is sent. ADK can also summarize old events for you, which this task does not use.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
