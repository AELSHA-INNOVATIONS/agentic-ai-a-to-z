# Lesson 60: What wakes you at night?

- **Your path:** LangGraph
- **You will build:** a record and one alarm that notice an empty shelf, also when every light is green.
- **Time:** 20 minutes
- **You need:** lesson 10 (your first agent).

At one o'clock at night, the shelf with Stella's rules is empty. The search still says "ok". Sam and the others get no
answer, only a colleague in the morning, and no error tells Emily.

## Steps

1. Run `start.py`. Can you see from the output that something is wrong?
2. **TODO 1:** Add the number of pages found to the record of the search.
3. **TODO 2:** Count the cases that went to a person.
4. **TODO 3:** Ring one alarm after five such cases in a row.
5. **TODO 4:** Mask the address before a message is stored. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 60 langgraph --run      run your start.py
python check.py 60 langgraph            check your work
```

## What you should see

When all TODOs are done:

```
Lesson 60: The alarm for empty shelves

A quiet night: alarms at no time
The bad night, 20 cases. Server: green. Errors: 0
   pages found, last search: 0
   solved and to a person: {'solved': 8, 'person': 12}
   alarm at: ['01:45'] (12th case to a person: 02:55)
   stored message: Is it too late to return A17? I live at [address].
```

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

The search gives back a list under `"pages"`. For the count, a sum over `True` and `False` counts the `True` ones.
</details>

<details><summary>Hint for TODO 3</summary>

`in_a_row` goes back to 0 after a solved case. Ring when it is exactly 5. With `>= 5` the alarm rings again for every next case.
</details>

## Go further

Change `FULL` in `shared.py` to 18, so that only two cases find nothing. Does the alarm ring? Should it?

## What this shows, and what it doesn't

It shows that a green server says little about the work. The night, the cases and the address are invented, and a script
plays the model. The mask only knows addresses of this one form. Real personal data needs much more care than one pattern.

**With a real model:** about 80 calls. Stella is told to hand over with a fixed sentence when no page comes. An answer with the word
"colleague" counts as handed over. If your model answers without a page, the numbers differ.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Count, do not copy

```python
def note_pages(entry, result):
    """Write down HOW MANY pages came, not what stands on them."""
    entry["pages_found"] = len(result["pages"])
```

**What it does:** it writes one number into the record. **Why:** "ok" says that the search ran, not that it found something.
**Without it:** an empty shelf and a full shelf look the same.

### 2. Where the record is written

```python
@wrap_tool_call
def recorder(request, handler):
    """Runs around every tool call, and writes it into the record."""
    message = handler(request)
    entry = {"time": CLOCK["time"], "tool": request.tool_call["name"], "status": "ok"}
    note_pages(entry, json.loads(message.content))
    RECORD.append(entry)
    return message
```

A middleware with `wrap_tool_call` runs around every tool call. `handler(request)` runs the tool.

**What it does:** it writes each tool call down, at one place. **Why:** the tools themselves stay as they are.

### 3. One alarm for one problem

```python
def alarm_times(cases):
    """Ring when five cases in a row went to a person. One ring for each such row, not one for each case."""
    rings, in_a_row = [], 0
    for time, outcome in cases:
        in_a_row = in_a_row + 1 if outcome == "person" else 0
        if in_a_row == 5:          # == and not >=, so that the alarm does not ring again and again
            rings.append(time)
    return rings
```

**What it does:** it counts cases in a row, and rings at five. **Why:** one hard case is normal, five in a row are not.
**With `>=`:** twelve cases give eight rings, and soon nobody listens.

### 4. Mask first, then store

```python
def mask(message):
    """Take the address out before anything is stored."""
    return re.sub(ADDRESS, "[address]", message)
```

**What it does:** it replaces the address before the message goes into the record. **Why:** what is never stored cannot leak
from the record.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**2. Where the record is written**

```python
def recorder(tool, args, tool_context, tool_response):
    """ADK calls this after every tool call. It writes the call into the record."""
    entry = {"time": CLOCK["time"], "tool": tool.name, "status": "ok"}
    note_pages(entry, tool_response)
    RECORD.append(entry)
```

`after_tool_callback` runs after every tool call, and gets the tool's answer as `tool_response`.

**What is different**

Only the hook that records. LangGraph uses a middleware around the tool call, ADK a callback after it. The number, the
count, the alarm and the mask are the same Python.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
