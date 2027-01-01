# Lesson 55: Who answers when an agent is wrong?

- **Your path:** LangGraph
- **You will build:** a stop switch that code checks before each tool, and a record for each decision.
- **Time:** 20 minutes
- **You need:** lesson 15 (hooks) and lesson 23 (when a person must say yes).

Stella, the agent of the lamp shop, has a stop sentence in her prompt only. Emily, the owner, wants a switch that works in the
middle of a case, and a record that shows later what was decided. Stella has her page in a small "house book" in the code.

## Steps

1. Run `start.py`. Is there any record of the evening?
2. **TODO 1:** Before each tool call, let code look at the switch.
3. **TODO 2:** While Stella is stopped, send new cases to a person.
4. **TODO 3:** Write a record for each decision.
5. Run the checks. Emily presses stop after the second tool: what happens to the third?

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 55 langgraph --run      run your start.py
python check.py 55 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 55: Who answers when an agent is wrong?

One evening. Emily presses stop while Sam's case is running.
   ana: Where is my order B20?
      -> Desk lamp: delivered on Friday.
   ana: Please refund B20.
      -> Above 50 dollars. Emily decides.
   sam: Please refund A17 and A03.
      -> Refund paid: 40 dollars. Stopped. The tool did not run.
   sam: Where is my order A17?
      -> A person takes over.
   ana: Where is my order B20?
      -> A person takes over.
   paid out: [('A17', 40)]
   tools that ran: 2

The record of that evening, 6 lines:
   Stella | ana | 11 | look_up B20 | shop: paid 60 dollars | done
   Stella | ana | 11 | refund B20 | shop: paid 60 dollars | Above 50 dollars. Emily decides.
   Stella | sam | 11 | refund A17 | shop: paid 40 dollars | done
   Stella | sam | 11 | refund A03 | shop: paid 12 dollars | Stopped. The tool did not run.
   Stella | sam | 11 | Where is my order A17? | house book: stopped | to a person
   Stella | ana | 11 | Where is my order B20? | house book: stopped | to a person

Later, Ana asks why. Stella says: The lamp had been used. We only take back unused lamps.
   did her story change the record? no
```

In each line of the record, the third column, `11`, is the version of Stella's page in the house book.

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

The switch is `PAGE["stopped"]`. TODO 1 stands where every tool passes. TODO 2 stands where every new message passes.
</details>

<details><summary>Hint for TODO 3</summary>

`RECORDS.append({...})` with six keys. The version comes from `PAGE`. The evidence comes from the shop's order, for example
`paid 40 dollars`. Nothing comes from what Stella says.
</details>

## Go further

Add the time of each decision to the record. What else would you want to see three months later?

## What this shows, and what it doesn't

The switch holds because code reads it, not because the model obeys. A payment that is already made stays made: a switch
stops, it does not undo. The record here is a list in memory, so it is gone when the program ends. A real record needs
protection against changes. A script plays the model.

**With a real model:** our code pays one lamp back before the evening, so that you see that a made payment stays made. It may give another reason when you ask why, or none. A reason that sounds good is still no record.
Emily presses stop after the second tool. So if your model looks something up once
more, the stop comes earlier than in our output. "done" in the record means: the tool was allowed to
run. If the model asks for A03 again, there is a second "done", but the shop pays only once: see "paid out".
After the stop it may say that it can't find an order, although the tool only said "Stopped".
It may even say that B20 was refunded. The record and "paid out" show the truth: Emily has to decide.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The switch, before every tool

```python
def before_tool(name, order_id, user):
    """Code looks before each tool. Returns None, or the reason why the tool does not run."""
    no = None
    order = ORDERS.get(order_id)                 # a model can name an order that does not exist
    if order is None or order["customer"] != user:
        no = "No such order for you. The tool did not run."
    # The switch stands in the house book and is read before every single tool, not in the prompt.
    if PAGE["stopped"]:
        no = "Stopped. The tool did not run."
    if no is None and name == "refund" and order["paid"] > 50:
        no = "Above 50 dollars. Emily decides."
    write_record(user, f"{name} {order_id}", order, no or "done")
    return no
```

**What it does:** it reads the switch, then the money rule, and writes down what it decided. **Why before every tool:** a case
that already runs must stop too. **With the stop only in the prompt:** the model may follow it, or may not.

### 2. New cases

```python
def new_case(user, words):
    """A new message arrives. Returns an answer if Stella must not take the case."""
    # While Stella is stopped, new cases go to a person, before any model is asked.
    if PAGE["stopped"]:
        write_record(user, words, None, "to a person")
        return "A person takes over."
    return None
```

**What it does:** a new message goes to a person while Stella is stopped. **Why before the model:** then nothing is called and
nothing costs money. **Without it:** the customer gets a half answer from a stopped agent.

### 3. The record

```python
def write_record(user, asked, order, decided):
    """One line for one decision. Everything comes from the program, nothing from Stella's words."""
    if order:
        evidence = f"shop: paid {order['paid']} dollars"
    else:
        evidence = "house book: stopped" if PAGE["stopped"] else "shop: no such order"
    RECORDS.append({"who": "Stella", "for_whom": user, "version": PAGE["version"],
                    "asked": asked, "evidence": evidence, "decided": decided})
```

**What it does:** six facts for each decision. **Why from the program:** a story that the model tells later is new text, not a
memory of what happened. **Without the record:** nobody can say why Ana got a no.

### 4. Where the switch hangs

```python
@wrap_tool_call
def hook(request, handler):
    """LangChain calls this before each tool."""
    call = request.tool_call
    no = before_tool(call["name"], call["args"]["order_id"], request.runtime.context.user)
    return ToolMessage(no, tool_call_id=call["id"]) if no else handler(request)
```

LangChain calls `hook` before each tool.

**What it does:** every tool passes one place. **Why one place:** a new tool is covered without a new line. **With a check in
each tool instead:** one day somebody forgets it.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. Where the switch hangs**

```python
def hook(tool, args, tool_context: ToolContext):
    """ADK calls this before each tool. A returned value means: the tool does not run."""
    no = before_tool(tool.name, args["order_id"], tool_context.user_id)
    return {"result": no} if no else None
```

ADK calls `hook` before each tool. A returned value means that the tool does not run.

**What is different**

In LangGraph the hook is a middleware that hands back a `ToolMessage`. In ADK it is a callback that hands back a dictionary.
The switch, the rule and the record are plain Python and the same in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
