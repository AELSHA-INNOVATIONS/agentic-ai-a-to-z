# Lesson 38: Build a graph and keep it alive

- **Your path:** LangGraph
- **You will build:** the rules that keep a small map honest: join by number, end with a date, promise nothing.
- **Time:** 20 minutes
- **You need:** lesson 37 (the walk over the map).

The product page says Lumo, the supplier page says Lumo Lights. It is one company, but the map has two dots, and the way
to the recall is cut. Stella, the agent of the lamp shop, tells Sam that his lamp is safe.

## Steps

1. Run `start.py`. Sam hears "safe", and the old supplier is deleted from the map.
2. **TODO 1:** Decide about two names by the company number.
3. **TODO 2:** Give an old fact an end date.
4. **TODO 3:** Say what an empty result really means.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 38 langgraph --run      run your start.py
python check.py 38 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 38: One company, two names
   Lumo / Lumo Lights: join
   Lumo / Lumo Home: apart
   Lumo / Lumo Ltd: person

Sam: Is my A17 affected by the battery recall?
Before the night's repair, Stella said: Your lamp is safe.
   A17 contains Moon lamp (order page)
   Moon lamp comes from Lumo (product page)
   Lumo is Lumo Lights (company number 4471)
   Lumo Lights buys from Nord (supplier page)
   Nord has recalled its batteries (recall page)
Stella now: Warning: your lamp may be affected. A person checks the batch.

Old facts that the map still knows: ['Lumo Lights buys from Volt until 2026-05-01']
```

## Hints

<details><summary>Hint for TODO 1</summary>

Three answers, three lines. `NUMBERS.get(name)` gives `None` when there is no number.
</details>

<details><summary>Hint for TODO 3</summary>

Do not say what the world is like. Say what you did and what you found.
</details>

## Go further

Give Lumo Ltd the number 4471 in `shared.py`. What changes in the list of pairs, and in the way?

## What this shows, and what it doesn't

The rules are real code. The map, the numbers and the pairs are invented, and a script plays the model. A number from a
register is only as good as the register.

**With a real model:** Stella is told to pass on the note of the tool. It may still use other words.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The number decides

```python
def decide(a: str, b: str) -> str:
    """Two names that look alike: "join", "apart", or "person" (a person decides)."""
    if NUMBERS.get(a) is None or NUMBERS.get(b) is None:
        return "person"
    # A similar name only suggests. The number from the register decides.
    return "join" if NUMBERS[a] == NUMBERS[b] else "apart"
```

**What it does:** it joins only on an equal number, and it asks a person when a number is missing. **Why:** names that look
alike can be two companies. **Without it:** either the way stays cut, or a false way appears.

### 2. An end date, no delete

```python
def close_edge(edges: list, thing: str, link: str, other: str, day: str):
    """A fact is no longer true."""
    for edge in edges:
        if edge[:3] == [thing, link, other]:
            # The old fact stays, with an end date. So we can still say what was true last spring.
            edge[4] = day
```

**What it does:** it writes the day on which a fact ended. **Why:** somebody may ask about last spring. **Without it:** the
map forgets, and a wrong change cannot be undone.

### 3. What Stella may say

```python
def verdict(path: list) -> str:
    """What Stella may say about this way."""
    if any("has recalled" in line for line in path):
        return "Warning: your lamp may be affected. A person checks the batch."
    # An empty result can be a cut way, a missing page or an old map. It proves nothing.
    return "I found nothing. That does not prove that there is no recall."
```

**What it does:** it warns, or it says that it found nothing. **Why never "safe":** the map can be cut or old. **Without
it:** a missing edge becomes a promise to a customer.

### 4. The tool

```python
def find_connections(start: str) -> dict:
    """Follow the connections of an order."""
    joined = [pair for pair in CANDIDATES if decide(*pair) == "join"]
    path = walk(MAP, start, joined)
    return {"path": path, "note": verdict(path)}
```

**What it does:** it joins, walks and judges in one step. **Why in the tool:** the model gets the careful sentence, ready.
**Without it:** the model would read an empty list, and nothing would stop it from saying "safe".
`walk` is in `shared.py`. It treats two joined names (same company number) as one company, and it skips each fact that
has an end date.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**The agent**

```python
llm = StandInModel(script)
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[find_connections])
runner = new_runner(stella)


def ask(question: str) -> str:
    """One question, one answer. Each question has its own session."""
    return final_text(run(runner, question, session_id=str(uuid4())))
```

**What is different**

The three rules are plain Python in both. Only the agent around them differs: `create_agent` in LangGraph, `Agent` and a
runner in ADK.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
