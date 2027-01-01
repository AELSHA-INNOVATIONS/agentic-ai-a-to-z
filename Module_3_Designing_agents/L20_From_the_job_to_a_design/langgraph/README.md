# Lesson 20: From the job to a design

- **Your path:** LangGraph
- **You will build:** a table with one level of autonomy for each action, and the rule that reads it before a tool runs.
- **Time:** 15 minutes
- **You need:** lesson 10 (your first agent) and lesson 16 (least privilege).

Stella, the AI agent of a small lamp shop, has one level for everything: act alone. So she refunds 60 dollars and deletes
Sam's account without asking. Emily, the owner, wants a level for each action.

## Steps

1. Run `start.py`. What did Stella do alone?
2. **TODO 1:** Fill the table with a level for each action.
3. **TODO 2:** Write the rule that reads the table. A refund up to and including 50 dollars is allowed alone.
4. **TODO 3:** Allow level 3 only where an undo exists. (The four levels: 1 suggest, 2 prepare for a person, 3 act, but
   it can be undone, 4 act alone.)
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 20 langgraph --run      run your start.py
python check.py 20 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 20: From the job to a design

Stella's dial: {'look_up': 4, 'change_address': 3, 'refund': 2, 'delete_account': 1}
   look_up A17                      -> A17 was delivered on Monday.
   change_address A17 Oak-Street-5  -> Address changed to Oak-Street-5.
   refund A17 40                    -> Refund paid: 40 dollars.
   refund B20 60                    -> Prepared for Emily. Nothing is done yet.
   delete_account sam               -> I can only suggest this. A person does it.
   change_price lamp 1              -> Refused: this action is not on the dial.

Money that went out: [('A17', 40.0)]
On Emily's desk: B20, 60 dollars
```

## Hints

<details><summary>Hint for TODO 2</summary>

`LEVELS.get(action, 0)` gives 0 for a name that is not in the table. After that, one `if` for the small refund.
</details>

<details><summary>Hint for TODO 3</summary>

The set `CAN_UNDO` names the actions that have an undo. You need one `if` with `not in`.
</details>

## Go further

Level four means that somebody reads samples later. Keep a list of everything that ran alone, and print every third entry.

## What this shows, and what it doesn't

It shows that code can read a level before each tool runs. A small script plays the model. A draft on the desk only waits
here: the real pause, with Emily's yes, comes in lesson 23.

**With a real model:** it may ask for another tool than the command names. A value that the shop does not know can stop the run.
It may also say that a refund is done, although it only waits on Emily's desk. The last two lines come from your code: they are true.
If a value is missing, it may ask for it and call no tool. Then the dial has nothing to decide.
It may also refuse by itself, with a reason of its own, and call no tool: then the dial was not asked.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The dial

```python
# The dial: 1 suggest, 2 prepare, 3 act with undo, 4 act alone. One level for each action.
LEVELS = {"look_up": 4, "change_address": 3, "refund": 2, "delete_account": 1}
CAN_UNDO = {"change_address"}        # only here we have built an undo
```

**What it does:** it gives each action a number. **Why in one table:** Emily can read it and change it, without reading the
rest of the program. **With one level for all:** small questions wait for a person, or big mistakes pass.

### 2. The rule that reads it

```python
def level_for(action, args):
    """Which level the dial shows for this one action. 0 means: there is no such key."""
    # An action that nobody wrote into the table gets 0, not a default.
    level = LEVELS.get(action, 0)
    if action == "refund" and args["amount"] <= 50:
        level = 4
    # Level three promises that a person can take it back. Without an undo, that is not true.
    if level == 3 and action not in CAN_UNDO:
        level = 2
    return level
```

**What it does:** unknown actions get 0, a small refund gets 4, and level 3 without an undo drops to 2. **Why:** hope is not
an undo. **Without the 0:** a new tool that nobody thought about runs alone.

### 3. What each level does

```python
def gate(action, args):
    """Reads the dial BEFORE a tool runs. Returns None to let it run, or the answer instead of it."""
    level = level_for(action, args)
    if level == 0:
        return "Refused: this action is not on the dial."
    if level == 1:
        return "I can only suggest this. A person does it."
    if level == 2:
        DESK.append((action, args))
        return "Prepared for Emily. Nothing is done yet."
    return None
```

**What it does:** it decides before the tool starts: refuse, only suggest, put a draft on the desk, or let it run.
**Why before:** after the tool has run, there is nothing left to decide.

### 4. The door in the framework

```python
@wrap_tool_call
def door(request, handler):
    """LangChain calls this around every tool. handler(request) is what really runs the tool."""
    call = request.tool_call
    answer = gate(call["name"], call["args"])
    if answer is None:
        return handler(request)
    return ToolMessage(answer, tool_call_id=call["id"], name=call["name"])
```

LangChain calls `door` around every tool. Without `handler(request)`, the tool does not run.

**What it does:** it puts your rule between the model and the tool. **Why here:** all tools pass this one place, also the
tools that are added later. **Without it:** the table is only a wish.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. The door in the framework**

```python
def door(tool, args, tool_context):
    """ADK calls this before every tool. If it returns a value, the tool does not run."""
    answer = gate(tool.name, args)
    return None if answer is None else {"result": answer}
```

ADK calls `door` before every tool. A returned value takes the place of the tool's result.

**What is different**

LangChain gives you a wrapper around the tool call, so you decide whether `handler` runs. ADK gives you a function that runs
before the tool: return nothing to go on, return a value to skip the tool. The table and the rule are the same code in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
