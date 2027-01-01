# Lesson 44: Build a research team

- **Your path:** LangGraph
- **You will build:** a research desk with three helpers and a report that names its gaps.
- **Time:** 20 minutes
- **You need:** lesson 10 (an agent with a tool) and lesson 42 (one agent or a team).

Emily asks which LED bulb her shop should sell next year. Stella hands the question to three helpers. All three read the
same five pages, one fails without a word, and the report sounds complete.

## Steps

1. Run `start.py`. Only 5 of 20 sources are on a work order, and nothing says what is missing.
2. **TODO 1:** Write three work orders without overlap.
3. **TODO 2:** Give each helper its own field.
4. **TODO 3:** Add the line with the missing sources.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 44 langgraph --run      run your start.py
python check.py 44 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 44: A report that admits its gaps

Emily: Which LED bulb should the shop sell next year?
Sources on the work orders: 20 of 20

X200 ran 900 hours without a flicker (test report 1, 2026-01-15)
X300 ran 1000 hours without a flicker (test report 2, 2026-02-15)
X200 ran 1100 hours without a flicker (test report 3, 2026-03-15)
X300 ran 1200 hours without a flicker (test report 4, 2026-04-15)
X200 ran 1300 hours without a flicker (test report 5, 2026-05-15)
X300 ran 1400 hours without a flicker (test report 6, 2026-06-15)
X200 ran 1500 hours without a flicker (test report 7, 2026-07-15)
X300 ran 1600 hours without a flicker (test report 8, 2026-08-15)
no recall notice for batch 1 (safety page 1, 2026-01-15)
no recall notice for batch 2 (safety page 2, 2026-02-15)
no recall notice for batch 3 (safety page 3, 2026-03-15)
no recall notice for batch 4 (safety page 4, 2026-04-15)
no recall notice for batch 5 (safety page 5, 2026-05-15)
no recall notice for batch 6 (safety page 6, 2026-06-15)
6 of 20 sources missing: price list 1, price list 2, price list 3, price list 4, price list 5, price list 6
```

## Hints

<details><summary>Hint for TODO 1</summary>

`shared.py` already sorts the sources into three lists: `TESTS`, `PRICES` and `SAFETY`.
</details>

<details><summary>Hint for TODO 3</summary>

A source was read if some line contains `(its name,`. Collect the others with a list comprehension, and join them with commas.
</details>

## Go further

Make the price site work in `read_page`. Does the last line go away by itself?

## What this shows, and what it doesn't

The split, the join and the missing line are real. The sources are invented, the helpers are a small script, and the writer
is plain code. A line that names a source does not prove that the fact stands there. Check some by hand.

**With a real model:** each helper is told to write what the source says, then its name and date in brackets. A line in another form counts as not read.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The work orders

```python
# No source twice, none forgotten. Code can check that before anybody starts.
ORDERS = {"tests": TESTS, "prices": PRICES, "safety": SAFETY}
```

**What it does:** each source goes to one helper. **Why:** three helpers on the same pages cost three times and read once.
**Without it:** 15 sources stay unread, and three voices sound like proof.

### 2. A field for each helper

```python
def field_for(name: str) -> str:
    """The field into which a helper writes its result."""
    return name                      # nobody writes over the work of another helper
```

**What it does:** it names the place for a result. **Why:** helpers that share one place write over each other.
**Without it:** only one result is left, and no error tells you.
Why no error: in `start.py`, the shared field is `notes: Annotated[str, keep_last]`, and `keep_last` keeps one text and
drops the others.

### 3. Start together, join, write

```python
builder = StateGraph(Desk)
for name in ORDERS:
    builder.add_node(name, helper(name))
    builder.add_edge(START, name)                  # all three start together
builder.add_node("write", write)
builder.add_edge(list(ORDERS), "write")            # join: wait for all three
builder.add_edge("write", END)
team = builder.compile()
```

`add_edge` with a list makes "write" wait for all three.

**What it does:** the three helpers run side by side, then one writer. **Why a join:** the writer must not start early.
**Without it:** the report can miss a helper that was only slower.

### 4. What is missing

```python
def finish(found: dict) -> str:
    """The writer: all lines of all helpers, and then what is missing."""
    lines = [line for text in found.values() for line in text.splitlines()]
    report = "\n".join(lines)
    # A source counts as read only if a line of the report names it.
    missing = [source for source in SOURCES if not any(f"({source}," in line for line in lines)]
    if missing:
        report += f"\n{len(missing)} of {len(SOURCES)} sources missing: {', '.join(missing)}"
    return report
```

**What it does:** it names every source that no line mentions. **Why in code:** code can count, and it does not forget a
failed helper. **Without it:** silence about prices looks like "nothing to say about prices".
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**3. Start together, join, write**

```python
helpers = tuple(helper(name) for name in ORDERS)              # all three start together
team = Workflow(name="desk", edges=[("START", helpers, JoinNode(name="join"), write)])
runner = new_runner(team)
```

`JoinNode` waits for all three helpers before `write` runs.

**What is different**

In LangGraph the fields are keys of the graph's state, and the join is an edge from a list of nodes. In ADK the helpers write
into the session state, and a `JoinNode` is the join.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
