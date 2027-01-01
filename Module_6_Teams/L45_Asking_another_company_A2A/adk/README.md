# Lesson 45: Asking another company: A2A

- **Your path:** Google ADK
- **You will build:** the A2A door of a repair company: its sign, its question, and what may leave.
- **Time:** 25 minutes
- **You need:** lesson 10 (an agent with a tool). This task uses the package a2a-sdk.

Sam's Moon lamp flickers. Stella, the agent of the lamp shop, orders a technician from a repair company that has its own
agent. That agent works, but its door shows its tools and sends its whole kitchen across the street.

## Steps

1. Run `start.py`. The sign lists tools, and Stella reads the name of a tool and its raw result.
2. **TODO 1:** Put only the two customer skills on the sign.
3. **TODO 2:** Let only the answer leave the house.
4. **TODO 3:** When the city is missing, leave the task open with one question.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 45 adk --run            run your start.py
python check.py 45 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 45: A door with closed curtains

The sign at the door: book_repair, estimate_price

What crossed the street:
   Stella -> A Moon lamp flickers. New cable tried. Please send a technician.
   Repair -> Which city is the lamp in?
   Stella -> Porto
   Repair -> Possible: Tuesday, 10 o'clock, Porto

States of the task: input required, completed
Same task ID in every answer: True
```

## Hints

<details><summary>Hint for TODO 2</summary>

`lines` is a list of pairs, a kind and a text. The newest pair is `lines[-1]`. Its kind is "say", "call" or "result".
</details>

<details><summary>Hint for TODO 3</summary>

`("call", "ask_city") in lines` is True when the kitchen asked for the city. Do not forget `return` after the question.
</details>

## Go further

Order with the city already in the text in `shared.py`. How many messages cross the street now?

## What this shows, and what it doesn't

The messages are real A2A from a2a-sdk, but they travel inside one program, with no network, login or signature. A closed
door does not check who knocks. A script plays the model in the repair company.

**With a real model:** the model in the repair company is told to keep the stock inside. It writes its own words, and what passes the
door is still decided by code. A question in plain words leaves the task open: code checks that a tool for the visit ran.
It may still talk about its van or its spare parts in its own words, or send `{}` in place of a question. Our filter looks at
the kind of a line, not at its words.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The sign

```python
SKILLS = [skill("book_repair", "Finds a date and books a technician"),
          skill("estimate_price", "Says what a repair may cost")]
```

**What it does:** the agent card names what a customer can ask for. **Why not the tools:** they are your own business, and
they change. **Without it:** every visitor learns how your house works.

### 2. The kitchen

```python
    lines = []
    for event in run(runner, words, session_id=task_id):       # the same task is the same talk
        for part in parts_of(event):
            if part.function_call:
                lines.append(("call", part.function_call.name))
            elif part.function_response:
                lines.append(("result", str(part.function_response.response)))
            elif part.text:
                lines.append(("say", part.text))
    return lines
```

**What it does:** it runs our own agent and notes what happened. **Why the task ID as the talk:** the second message must
meet the first one. **Without it:** "Porto" arrives, and nobody knows why.

### 3. What may leave

```python
def outside(lines: list) -> str:
    """What may leave the house."""
    kind, text = lines[-1] if lines else ("", "")
    # Only spoken words cross the street. A tool result, such as our stock, stays inside.
    return text if kind == "say" else "A colleague will answer you."
```

**What it does:** it keeps only the final words, and only if they were spoken. **Why here:** one place decides what crosses. **Without it:** A2A sends
whatever you give it, also your buying prices.

### 4. The door

```python
async def work(updater, words: str, task_id: str):
    """One message at the door."""
    lines = await asyncio.to_thread(inside, words, task_id)
    # The task stays open. The answer "Porto" then comes back under the same task ID.
    if ("call", "ask_city") in lines:
        await updater.requires_input(new_text_message(outside(lines)))
        return
    # A model can also ask in plain words. Without a date for a visit nothing is done, so the task stays open.
    if ("call", "ask_city") not in lines and ("call", "find_visit") not in lines:
        await updater.requires_input(new_text_message(outside(lines)))
        return
    await updater.add_artifact([new_text_part(outside(lines))])
    await updater.complete()
```

**What it does:** if the city was asked for, or no visit was looked up, the task stays "input required". Else it is
completed. **Why a state:** the other side can read it without guessing. **Without it:** a question looks like a finished
job.
`updater` is the a2a-sdk object that reports on this task: `requires_input` leaves it open, `complete` closes it.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**2. The kitchen**

```python
    case = {"configurable": {"thread_id": task_id}}            # the same task is the same talk
    before = len(repair.get_state(case).values.get("messages", []))
    lines = []
    for m in repair.invoke({"messages": [("user", words)]}, case)["messages"][before + 1:]:
        if m.type == "tool":
            lines.append(("result", m.content))
        else:
            lines += [("call", c["name"]) for c in m.tool_calls]
            lines += [("say", m.text)] if m.text else []
    return lines
```

**What is different**

The door is the same code in both kits: an executor of a2a-sdk
(the part that handles each message). ADK can also open such a door for you with `to_a2a`, as the
video shows; here we write it by hand, so that you see what leaves. We have not used `to_a2a` in this task.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
