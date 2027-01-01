# Lesson 37: When the answer is between the pages

- **Your path:** LangGraph
- **You will build:** a walk over a small map, from an order to a battery recall, with a page for each step.
- **Time:** 20 minutes
- **You need:** lesson 32 (search) and lesson 10 (an agent with a tool).

Sam asks: is my A17 affected by the recall? No single page knows it. Stella, the agent of the lamp shop, has a small map,
but her tool looks only one step far.

## Steps

1. Run `start.py`. One line comes back, and Stella cannot say anything.
2. **TODO 1:** Walk up to `limit` steps.
3. **TODO 2:** Say it when the way goes on behind the limit.
4. **TODO 3:** Name the page of each step.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 37 langgraph --run      run your start.py
python check.py 37 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 37: Four steps to the recall

Sam: Is my A17 affected by the battery recall?
   A17 contains Moon lamp (order page)
   Moon lamp comes from Lumo (product page)
   Lumo buys from Nord (supplier page)
   Nord has recalled its batteries (recall page)
Stella: It looks like it. A person checks the batch and the date.

The same walk with only three steps:
   A17 contains Moon lamp (order page)
   Moon lamp comes from Lumo (product page)
   Lumo buys from Nord (supplier page)
   Step limit reached. There is more.
```

## Hints

<details><summary>Hint for TODO 1</summary>

The loop already does one step correctly. Each round starts from `here`, where the last round ended.
</details>

<details><summary>Hint for TODO 2</summary>

After the loop, `here` holds the things you reached last. Does any edge start with one of them?
</details>

## Go further

Add an edge from Nord back to Lumo in `shared.py`. The two now buy from each other. What does the limit do then?

## What this shows, and what it doesn't

The walk is real code. The map is five lines drawn by hand, and a script plays the model. A path is not a proof: it says
what the pages say, and a person still checks the batch.

**With a real model:** Stella is told to use the tool, and writes her answer in her own words. It may even invent a web link
for a page. The lines above her answer come from your code: only they are sure.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The walk

```python
    steps, here = [], {start}
    for _ in range(limit):
        step = [edge for edge in EDGES if edge[0] in here]
        steps += step
        here = {edge[2] for edge in step}          # the next step starts where this one ended
```

**What it does:** each round follows all edges that start where the last round ended. **Why a limit:** a map can have
circles. **Without it:** one step finds the lamp, and never the recall.

### 2. The honest end

```python
    tail = []
    # A cut way must not look like a finished way.
    if any(edge[0] in here for edge in EDGES):
        tail = [MORE]
```

**What it does:** it notes that the way goes on. **Why:** a cut list looks complete. **Without it:** "no recall found"
can mean "I stopped too early".

### 3. A page for each step

```python
    # With the page, a person can check each step.
    lines = [f"{a} {link} {b} ({page})" for a, link, b, page in steps]
    return lines + tail
```

**What it does:** each line carries its source. **Why:** a person can check every step. **Without it:** the path is only a
claim.

### 4. The tool and the agent

```python
def find_connections(start: str) -> dict:
    """Follow the connections of an order or a product."""
    return {"path": walk(start, LIMIT)}


llm = StandInModel(script)
stella = create_agent(llm, system_prompt=RULES, tools=[find_connections])
```

**What it does:** the walk becomes a tool. **Why a ready walk:** we write and test it once. The model only names the
start. **Without it:** the model would have to guess the way.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. The tool and the agent**

```python
def find_connections(start: str) -> dict:
    """Follow the connections of an order or a product."""
    return {"path": walk(start, LIMIT)}


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[find_connections])
```

**What is different**

The walk is plain Python in both. Only the last lines differ: `create_agent` in LangGraph, `Agent` and a runner in ADK.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
