# Lesson 9: How does text become action?

- **You will build:** the part of an agent that runs tool calls: check the slip, run the tool, send the result back.
- **Time:** 15 minutes
- **You need:** lesson 1 (the agent and its tools). You can read simple Python.

Stella, the AI agent of a small lamp shop, writes "Done! I have refunded your 40 dollars." No money moved. A model only
writes. To look up an order, it writes a slip, and your code stands behind the hatch and does the work.

## Steps

1. Run `start.py`. Every result has the ID "?", and nothing was looked up.
2. **TODO 1:** Check the slip against the label of the tool.
3. **TODO 2:** Run the tool.
4. **TODO 3:** Send each result back with the ID of its call.
5. Run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 9 --run      run your start.py
python check.py 9            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 9: How does text become action?

The model writes: 'Done! I have refunded your 40 dollars.'
Money that moved because of a sentence: 0 dollars

Three slips. The last one is ready first:
   call_3  B20: delivered on Friday
   call_2  A03: delivered 14 months ago
   call_1  A17: delivered on Monday

Two more slips:
   call_4  get_order: {'error': 'order not found'}
   call_5  delete_shop: error: there is no tool called delete_shop
```

## Hints

<details><summary>Hint for TODO 1</summary>

`LABELS.get(name)` gives `None` for an unknown tool. For a known one, the set of argument names must be equal to the set in
`takes`, and each value must pass `isinstance`.
</details>

<details><summary>Hint for TODO 2</summary>

A function in a dictionary can be called like any other. `**slip["args"]` hands over the arguments by their names.
</details>

## Go further

Add a slip that pays 400 dollars for order A17 to the reply. Who stops it: your check, or the shop?

## What this shows, and what it doesn't

It shows the path from a request to an action and back. The slips are written by us, not by a model. Checking the names and
types is only the first guard; lesson 16 adds rules about what is allowed.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The labels

```python
# The labels on the two tools: the name, the function behind it, and the arguments it takes.
LABELS = {"get_order": {"run": get_order, "takes": {"order_id": str}},
          "pay": {"run": pay, "takes": {"order_id": str, "amount": (int, float)}}}
```

**What it does:** it lists which tools exist, and what each one takes. **Why:** this is also what a model is told about its
tools. **Without it:** you would run whatever name arrives.

### 2. Check before running

```python
    label = LABELS.get(slip["name"])
    if label is None:
        return f"error: there is no tool called {slip['name']}"
    takes, args = label["takes"], slip["args"]
    # type() is strict on purpose: isinstance(True, int) is True, and True would be paid out as 1 dollar.
    if set(args) != set(takes) or not all(type(args[name]) is kind for name, kind in takes.items()):
        return f"error: {slip['name']} takes {', '.join(takes)}"
```

**What it does:** it turns a wrong slip into a sentence. **Why:** a model can read the error and try again.
**Without it:** one wrong name stops your whole program.

### 3. Run it

```python
def run_tool(slip: dict):
    """Runs the tool of one slip. A wrong slip becomes an error text, not a crash."""
    error = check_slip(slip)
    if error:
        return error
    # This is the only line in the program where something really happens in the shop.
    return LABELS[slip["name"]]["run"](**slip["args"])
```

**What it does:** it calls the function, only after the check. **Why one place:** every action of the agent goes through
this line, so here you can watch and limit it. **Without it:** the slip stays a piece of text.

### 4. Answer with the ID

```python
def answer(slip: dict) -> dict:
    """The message that goes back to the model: the result, marked with the ID of its call."""
    # With three slips on the way, only the ID says which result answers which request.
    return {"id": slip["id"], "result": run_tool(slip)}
```

**What it does:** it marks the result with the ID of its request. **Why:** results can arrive in another order.
**Without it:** the model may give Ana's status to Sam.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
