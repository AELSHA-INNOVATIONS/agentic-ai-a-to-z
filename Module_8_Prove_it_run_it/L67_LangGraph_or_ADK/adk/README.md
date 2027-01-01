# Lesson 67: LangGraph or ADK?

- **Your path:** Google ADK
- **You will build:** one refund case in both frameworks, and your own choice with two reasons.
- **Time:** 25 minutes
- **You need:** lesson 23 (the pause) and lesson 10 (both frameworks).

Sam and Ana write about refunds. Up to 50 dollars the shop pays at once, above that Emily decides. This is the one lesson
where you build in both kitchens: the shop, the form and the tests are the same, only the drawing differs.

## Steps

1. Run `start.py`. Who gets money, and is Emily asked?
2. **TODO 1:** Connect the three ways: tell, pay, ask Emily. The way "pay" leads to the wrong station.
3. **TODO 2:** Pause before a refund over 50 dollars.
4. **TODO 3:** Go on with her yes or her no. Then run the checks.
5. Do the same three TODOs in the other folder of this lesson, `langgraph`. It needs its own packages. Install them into the
   same `.venv`: `python -m pip install -r requirements-langgraph.txt`. Both paths work side by side.
6. Choose, with these five questions: **Language** (what does your team write?), **Place** (where must it run?),
   **State** (where do paused cases wait?), **Control** (which difference hits you?), **Team** (what do people know already?).
   Write your choice and two reasons.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 67 adk --run            run your start.py
python check.py 67 adk                  check your work
```

## What you should see

When all TODOs are done:

```
Lesson 67: One case in two kitchens, here Google ADK

1. A customer writes: Where is my order A17?
   Answer: Moon lamp: delivered on Monday.
   Money: none

2. A customer writes: Please refund A17.
   Answer: 40 dollars are on their way.
   Money: 40 dollars for A17

3. A customer writes: Please refund B20.
   Emily reads: Refund B20, 60 dollars?  She says yes.
   Answer: 60 dollars are on their way.
   Money: 60 dollars for B20

4. A customer writes: Please refund B20.
   Emily reads: Refund B20, 60 dollars?  She says no.
   Answer: Emily said no. Nothing was paid.
   Money: none

5. A customer writes: Please refund A71.
   Answer: I can't find this order. Is the number right?
   Money: none
```

## Hints

<details><summary>Hint for TODO 1</summary>

`path()` already returns one of three words. Look where each word leads in `ways`.
</details>

<details><summary>Hint for TODO 2 and 3</summary>

Look back at lesson 23. One function stops and shows a question; the other one brings the answer back to the stopped case.
</details>

## Go further

Put a `print` before the line that pauses, and answer once. How often does it print in each of the two builds?

## What this shows, and what it doesn't

It shows that rules, money and tests stay the same when the framework changes. The sorter is played by a script, so this
says nothing about nicer answers. The case waits in memory; a real one waits in a database. Five small cases cannot decide a
framework for a big system.

**With a real model:** the sorter may choose another tray. The rules, the money and the pause for Emily stay the same.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The drawing

```python
def draw():
    """The path: sort, look up, and then one of three ways."""
    # Three ways, and our rule chooses. The names on the left come from path().
    ways = {"tell": answer, "pay": settle, "ask": ask_emily}
    flow = Workflow(name="stella", edges=[("START", sorter, look_up), (look_up, ways), (ask_emily, settle)])
    return Runner(node=flow, app_name="shop", session_service=InMemorySessionService(), auto_create_session=True)
```

**What it does:** it connects the steps, with three ways after the look-up. **Why:** our rule chooses the way, not the model.
**With one way:** each letter gets the same treatment.

### 2. The pause

```python
def ask_emily(order: dict):
    """A refund over 50 dollars waits here for Emily."""
    # RequestInput stops the workflow. Her answer becomes the output of this node.
    yield RequestInput(message=question(order))
```

**What it does:** it stops the case and shows Emily the question. **Why:** she may answer in two days.
**Without it:** the lock in `pay` still says no, but nobody was asked.
The 50 dollar rule stands twice on purpose, in `shared.py`: `path` says whom to ask, `pay` is the lock. Raise it only in
`path`, and Emily is not asked about B20, but `pay` still refuses. You then read "Emily said no", although nobody asked.
Raise it only in `pay`, and Emily is asked, but B20 is paid even when she says no.

### 3. Her answer comes back

```python
def answer_emily(case_id, yes):
    """Emily answers, perhaps days later. The case goes on where it stopped."""
    ask = WAITING.get(case_id)
    if ask is None:
        return None, None
    # The reply carries the ID of the question, and her yes or no.
    reply = types.FunctionResponse(id=ask.id, name=ask.name, response={"yes": yes})
    return run(case_id, types.Content(role="user", parts=[types.Part(function_response=reply)]))
```

The function response carries the ID of the question. It becomes the output of the node, which does not run again.

**What it does:** it continues the right case with her word. **Without the case ID:** her yes could reach another refund.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**1. The drawing**

```python
    g.add_edge(START, "sort")
    g.add_edge("sort", "look_up")
    # Three ways, and our rule chooses. The names on the left come from path().
    ways = {"tell": "tell", "pay": "pay", "ask": "ask_emily"}
    g.add_conditional_edges("look_up", lambda c: path(c["slip"]["wish"], c["order"]), ways)
    g.add_edge("ask_emily", "pay")
    g.add_edge("tell", END)
    g.add_edge("pay", END)
    return g.compile(checkpointer=InMemorySaver())
```

**2. The pause**

```python
def ask_emily(case):
    """A refund over 50 dollars waits here for Emily."""
    # interrupt stops the graph. After her answer this function starts again, so nothing stands before it.
    return {"yes": interrupt(question(case["order"]))}
```

**What is different**

LangGraph describes a graph with nodes and edges, ADK one list of edges. LangGraph starts the paused function again after
the answer, so keep payments out of it. In ADK a question node does not run again by default. The shop is one file, used by
both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
