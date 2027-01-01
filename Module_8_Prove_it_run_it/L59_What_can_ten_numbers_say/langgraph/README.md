# Lesson 59: What can ten numbers say?

- **Your path:** LangGraph
- **You will build:** a test that runs each case three times and gives you two honest numbers.
- **Time:** 15 minutes
- **You need:** lesson 57 (test cards).

Emily asks how good Stella is. Stella is unsteady: sometimes she answers from memory and does not look anything up.
One try for each case tells you too little.

## Steps

1. Run `start.py`. How many tries does each case get?
2. **TODO 1:** Give each case three tries, each in a new session.
3. **TODO 2:** Count the cases with at least one good try, and the cases where all three are good.
4. **TODO 3:** Return the range for "6 of 10". Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 59 langgraph --run      run your start.py
python check.py 59 langgraph            check your work
```

## What you should see

When all TODOs are done:

```
Lesson 59: One good try, or all three?
   order     good good good
   price     good good good
   warranty  good BAD  good
   return    BAD  good BAD 

At least one good try: 4 of 4 cases = 100%
All tries good:        2 of 4 cases = 50%

Formulas, with 75 of 100 for each try: 98 and 42 percent
Six of ten customers solved: the true share is probably between 31 and 83 percent.
```

The 98 and 42 come from a formula. Say each try is good with a chance of 75 percent. Then 98 percent is the chance that
at least one of three tries is good (1 - 0.25 x 0.25 x 0.25), and 42 percent that all three are good (0.75 x 0.75 x 0.75).

## Hints

<details><summary>Hint for TODO 1</summary>

Build the session ID from the name of the case and the number of the try. With the same ID again, she reads her old answer.
</details>

<details><summary>Hint for TODO 2</summary>

`any(run)` is True if at least one try was good. `all(run)` is True if every try was good. A sum counts the True ones.
</details>

## Go further

Change one `good` pattern in `shared.py` to `(True, True, False)`. Which of the two numbers moves?
Try it with `order`, and then with `warranty`. Can you say why the two changes do not do the same?
Run it with the script, because a real model does not read these patterns: `python check.py 59 langgraph --run --model script`.

## What this shows, and what it doesn't

It shows that "at least once" and "every time" are different questions. The script decides which tries fail, so these
numbers are an example. The formulas for 98 and 42 percent only fit if all tries have the same chance. The range formula also
expects cases that do not influence each other.

**With a real model:** a good model often passes every try. Then both numbers are the same, for example 100%. The script shows how far apart they can be.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. One try, judged

```python
def passed(case, calls, answer):
    """A try is good if the right tool was used, and nothing else, and the answer is right."""
    return right_way(case, calls) and mentions(answer, case["fact"])
```

**What it does:** it looks at the way (`right_way` in `shared.py`) and at the fact in the answer. **Why:** a right answer
from memory is still luck.
**Without the way:** a guess that happens to be right counts as good.

### 2. Three new sessions

```python
def tries(case):
    """Run one case three times. Each try is a new session, so she cannot read her last answer."""
    return [one_try(case, f"{case['name']}-{number}") for number in (1, 2, 3)]
```

**What it does:** it runs the case three times, each time with a new ID. **Why:** in an old session she can read her last
answer and repeat it. **With one ID:** you measure one try three times.

### 3. One try in code

```python
def one_try(case, session_id):
    """Ask the question once in this session, and judge the way and the answer."""
    config = {"configurable": {"thread_id": session_id}}
    talk = stella.invoke({"messages": [("user", case["question"])]}, config)["messages"]
    turn = max(i for i, m in enumerate(talk) if m.type == "human")   # only what is new in this try
    calls = [(c["name"], c["args"]) for m in talk[turn:] if m.type == "ai" for c in m.tool_calls]
    return passed(case, calls, talk[-1].text)
```

The `thread_id` is the session. With a checkpointer, the same ID loads the old messages.

**What it does:** it asks once and collects the calls of this try only. **Why:** old calls must not count again.

### 4. Two ways to count

```python
def count(runs):
    """How many cases had at least one good try, and how many had only good tries."""
    return sum(any(run) for run in runs), sum(all(run) for run in runs)
```

**What it does:** `any` asks for one good try, `all` for every good try. **Why:** 4 of 4 and 2 of 4 describe the same Stella.
**With only one of them:** the reader does not know what was counted.

### 5. A range, not one number

```python
def true_range(good, total):
    """Between which two percentages does the true share probably lie? (Wilson, 95 percent)"""
    share, z = good / total, 1.96
    base = 1 + z * z / total
    middle = (share + z * z / (2 * total)) / base
    half = z * sqrt(share * (1 - share) / total + z * z / (4 * total * total)) / base
    # From the middle, go one half down and one half up. Then make percentages.
    return round(100 * (middle - half)), round(100 * (middle + half))
```

**What it does:** it gives the two ends of a 95 percent range. **Why:** ten cases are few, so the true share can be far from
6 of 10. **Without it:** a small test sounds like a fact.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**3. One try in code**

```python
def one_try(case, session_id):
    """Ask the question once in this session, and judge the way and the answer."""
    events = run(runner, case["question"], session_id=session_id)    # only the events of this try
    calls = [(c.name, dict(c.args)) for e in events for c in e.get_function_calls()]
    return passed(case, calls, final_text(events))
```

The `session_id` is the session. The same runner with the same ID keeps the old talk.

**What is different**

Only the way to a session: `thread_id` with a checkpointer in LangGraph, `session_id` with a runner in ADK. The counting
and the range are plain Python in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
