# Lesson 62: Put Stella online

- **Your path:** Google ADK
- **You will build:** a small web door in front of Stella that asks four questions before the model hears anything.
- **Time:** 20 minutes
- **You need:** lesson 10 (sessions).

Stella goes online. On your laptop you knew who was typing. Now Ana knocks and brings the session ID of Sam, and at the
start the door simply believes her.

## Steps

1. Run `start.py`. Who gets in, and what does Ana hear?
2. **TODO 1:** Take the name only from the pass.
3. **TODO 2:** Give each name its own talks.
4. **TODO 3:** Refuse messages over 2,000 letters.
5. **TODO 4:** Refuse more than 20 knocks in a minute. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 62 adk --run            run your start.py
python check.py 62 adk                  check your work
```

## What you should see

When all TODOs are done:

```
Lesson 62: Four questions at the door

1. No pass                401  
2. Sam                    200  Your lamp was delivered on Monday.
3. Ana, Sam's session ID  200  This is your first question.
4. Sam goes on            200  It was: Where is A17?
5. Sam, 2,001 letters     413  
6. Ana says she is Sam    200  It was: What was my first question?
7. Sam, 21st in a minute  429  

Refused knocks: model calls 0
```

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

The dict `PASSES` gives the name for a pass, or nothing. For the talk, return the name together with the session.
</details>

<details><summary>Hint for TODO 4</summary>

Keep a list of times for each name. Drop the times older than 60 seconds, add the new one, and look at the length.
</details>

## Go further

Give Ana her own limit of 5 knocks a minute, and Sam 20. Where does the number belong?

## What this shows, and what it doesn't

It shows that four decisions belong to your program, before any model call. The passes are made-up words; real ones are
signed by a login service and end after a while. The door runs inside one program, and the counting lives in its memory. A real
shop needs a server, encryption and a shared store.

**With a real model:** Stella is told that A17 is an order number, and that she can't look up orders here. So she says that.
This task makes more than 20 calls in a few seconds. A plan with few calls a minute makes it wait, or stops it.
The limit counts a real minute. If your model needs longer than that for all calls, the last knock is let in: you see 200
and not 429.
It may tell Ana about an earlier question that nobody asked. That is invented, and not a text of another customer.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Who, from the pass

```python
def who(authorization, body):
    """Who are you? The name comes only from the pass, never from what the caller writes."""
    name = PASSES.get(authorization.removeprefix("Bearer "))
    if name is None:
        raise HTTPException(401)
    return name
```

**What it does:** it turns the pass into a name, or refuses. **Why:** the caller can write any name into the body.
**Without it:** Ana writes "sam", and is Sam.

### 2. Which talk

```python
def talk_of(name, session):
    """Which talk? A session belongs to a name. The same session ID of another name is another talk."""
    return name, session
```

**What it does:** the name is part of the address of a talk. **Why:** a session ID can be copied or guessed.
**With the ID alone:** Ana reads Sam's talk.

### 3. How long and how often

```python
def check_length(text):
    """How long? A very long message costs money, and can hide orders for the model."""
    if len(text) > 2000:
        raise HTTPException(413)


def check_rate(name):
    """How often? At most 20 knocks in one minute for each name."""
    now = time.monotonic()
    KNOCKS[name] = [t for t in KNOCKS.get(name, []) if now - t < 60] + [now]
    if len(KNOCKS[name]) > 20:
        raise HTTPException(429)
```

**What it does:** `check_length` refuses more than 2,000 letters with 413. `check_rate` counts the knocks of the last
60 seconds for one name. Before row 7 the program knocks 18 more times, so row 7 is Sam's 21st knock in that minute.
**Why:** a program with a real pass can still knock a thousand times, and every call costs.

### 4. Stella behind the door

```python
async def stella_says(text, name, session):
    """One turn of Stella, in the talk that belongs to this name and session."""
    turn = runner.run_async(user_id=name, session_id=session, new_message=types.UserContent(text))
    return final_text([event async for event in turn])
```

ADK keeps sessions by user ID and session ID, so both go in.

**What it does:** it runs one turn. **Why:** only requests that passed all four questions arrive here.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. Stella behind the door**

```python
async def stella_says(text, name, session):
    """One turn of Stella, in the talk that belongs to this name and session."""
    config = {"configurable": {"thread_id": f"{name}/{session}"}}
    state = await stella.ainvoke({"messages": [("user", text)]}, config)
    return state["messages"][-1].text
```

The `thread_id` holds both: name and session.

**What is different**

Only `stella_says`. In LangGraph you build the `thread_id` from name and session yourself. ADK asks for `user_id` and
`session_id` anyway. The door and its four questions are the same.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
