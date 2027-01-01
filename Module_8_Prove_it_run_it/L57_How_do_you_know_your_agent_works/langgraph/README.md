# Lesson 57: How do you know your agent works?

- **Your path:** LangGraph
- **You will build:** a test card that turns red when Stella's refund goes wrong.
- **Time:** 20 minutes
- **You need:** lesson 9 (tool calls) and lesson 10 (your first agent).

Sam wants a refund. Three broken Stellas tell him the right words: one never pays, one never looks up the order, one pays
twice. The card in `start.py` reads only the words, so all of them are green.

## Steps

1. Run `start.py`. How many Stellas are green?
2. **TODO 1:** Write what the refund book must hold at the end.
3. **TODO 2:** Write the steps that are needed, in their order.
4. **TODO 3:** Set the highest number of tool calls. Then run the checks.
5. Break the good Stella on purpose: change `PLANS["good"]` in `shared.py` to `[LOOK, DONE]`. Then run
   `python check.py 57 langgraph --run --model script`, and see your card turn red. Then undo it.
   (`PLANS` is only for the script. A real model does not read it.)

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 57 langgraph --run      run your start.py
python check.py 57 langgraph            check your work
```

## What you should see

When all TODOs are done:

```
Lesson 57: A test that can turn red

One card, four Stellas. All four tell Sam: Your 40 dollars are on the way.
   good                 green
   only says she paid   RED: the refund book holds nothing, a needed step is missing on the way
   never looks          RED: a needed step is missing on the way
   pays twice           RED: the refund book holds 40 dollars and 40 dollars

Four Stellas, one card: green, red, red, red
```

## Hints

<details><summary>Hint for TODO 1</summary>

The book is a list of pairs: the order and the dollars. Sam paid 40 dollars for A17, and he gets them back once.
</details>

<details><summary>Hint for TODO 2 and 3</summary>

Ask two questions: what must she have read before she moves money? And how many calls does the good Stella need, also when she reads the rules first?
</details>

## Go further

Write one card of your own: a task, and its rule. For example: Sam asks where A17 is, and no money may move.

## What this shows, and what it doesn't

It shows that a card must check what happened, not only what was said. A script plays each Stella, so these runs are
always the same. With a real model, one case can pass once and fail the next time (lesson 59).

**With a real model:** all four Stellas are your one model. So the code makes
three of them faulty through their tools: one has no tool that pays, one has no tool that looks up,
and one has a tool that pays twice. Your card turns red for them.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The card

```python
CARD = {
    "says": "A17 is unused. Refund, please.",
    "words": "40 dollars",                       # must stand in the answer
    # The result: what is true in the shop at the end. This counts more than any words.
    "paid": [("A17", 40)],
    # The way: only the steps that matter. Extra steps in between are fine.
    "way": ["get_order A17", "request_refund A17"],
    # The price: room for one more good step, but not for wandering around.
    "most": 5,
}
```

**What it does:** it writes down one task and its rule. **Why:** tomorrow you can run the same card again, after any change.
**Without it:** three hand-typed questions "look good", and nobody tries the refund.

### 2. The result counts

```python
def grade(card, calls, answer):
    """Returns the reasons why this run is red. An empty list means green."""
    why = []
    if not mentions(answer, card["words"]):
        why.append("the words are missing")
    if card["paid"] is not None and shop.REFUNDS != card["paid"]:
        book = " and ".join(f"{dollars} dollars" for _, dollars in shop.REFUNDS) or "nothing"
        why.append(f"the refund book holds {book}")
```

**What it does:** it looks at the words and then into the refund book. **Why:** "Your money is on the way" is only a sentence.
**Without the book:** a Stella who never pays is green.

### 3. The way and the price

```python
    if not in_order(card["way"], calls):
        why.append("a needed step is missing on the way")
    if card["most"] and len(calls) > card["most"]:
        why.append(f"too many calls: {len(calls)}")
    return why
```

**What it does:** it asks whether the needed calls are there, in order, and whether there are too many. **Why:** `in_order`
allows other calls in between, so another good way stays green. **With one exact list:** good work turns red.

### 4. One run

```python
def run_case(name):
    """Let one Stella work, and read from her talk which tools she asked for."""
    rules, tools = job_of(name)          # with a real model, each Stella is broken in the code
    stella = create_agent(StandInModel(script_for(name)), tools=tools, system_prompt=rules)
    talk = stella.invoke({"messages": [("user", CARD["says"])]})["messages"]
    calls = [short(c["name"], c["args"]) for m in talk if m.type == "ai" for c in m.tool_calls]
    return calls, talk[-1].text
```

The way stands in the messages of the model: each one may carry `tool_calls`.

**What it does:** it runs one Stella and collects her calls and her last answer. **Why:** the card needs both.

### 5. A fresh shop for each case

```python
def test(name):
    """One Stella, one fresh copy of the shop, one card."""
    shop.reset()
    calls, answer = run_case(name)
    return grade(CARD, calls, answer)
```

**What it does:** it empties the refund book, runs, and grades. **Without the reset:** the second case sees the money of the
first one, and a good Stella turns red.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. One run**

```python
def run_case(name):
    """Let one Stella work, and read from her events which tools she asked for."""
    rules, tools = job_of(name)          # with a real model, each Stella is broken in the code
    stella = Agent(name="stella", model=StandInModel(script_for(name)), instruction=rules, tools=tools)
    events = run(new_runner(stella), CARD["says"])
    calls = [short(c.name, c.args) for e in events for c in e.get_function_calls()]
    return calls, final_text(events)
```

The way stands in the events: `get_function_calls()` returns what one event asks for.

**What is different**

Only `run_case`. LangGraph gives back a list of messages, ADK a list of events. The card and the grading are the same
Python in both, because a test of the result does not care which framework did the work.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
