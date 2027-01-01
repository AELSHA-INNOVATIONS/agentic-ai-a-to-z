# Lesson 7: How is an answer born?

- **You will build:** two clocks for an answer, and a diagnosis that says which part was slow.
- **Time:** 15 minutes
- **You need:** lesson 2 (a model writes token by token). You can read simple Python.

Three customers say that Stella, the AI agent of a small lamp shop, is slow. Emily, who owns the shop, wants to make the
page shorter. You look at the logs first, and find out whether that would help.

## Steps

1. Run `start.py`. Your two new clocks (the time to the first word, and the tokens for each second) still show 0.
2. **TODO 1:** Compute the time to the first word.
3. **TODO 2:** Compute the tokens for each second.
4. **TODO 3:** Say which part took most of the time.
5. **TODO 4:** Choose the repair that saves most. Then run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 7 --run      run your start.py
python check.py 7            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 7: How is an answer born?

case   first word  tokens/s  cause     repair            saved
Sam         9.0 s        50  reading   shorter page      4.5 s
Ana        12.5 s        50  thinking  less thinking     6.0 s
Omar        0.8 s        50  writing   shorter answer    5.0 s
Nina        0.6 s        50  none      -                 0.0 s

Omar, shorter page:   0.4 s saved
Omar, shorter answer: 5.0 s saved
```

## Hints

<details><summary>Hint for TODO 3</summary>

`parts(log)` returns a dictionary with three times. `max(times, key=times.get)` gives the name with the largest one.
</details>

<details><summary>Hint for TODO 4</summary>

`saved(log, repair)` already tells you how many seconds one repair saves. Use `max` again, over `REPAIRS`.
</details>

## Go further

Add a log of your own: a long page and a long answer. Which single repair wins, and how slow is it still after that?

## What this shows, and what it doesn't

It shows how two clocks and three lengths tell you where time goes. All times are invented and very regular. A real service
also has waiting lines and a network, and it may not tell you how long it was thinking.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The two clocks

```python
def clock_one(log: dict) -> float:
    """Time to first token: how long the customer sees nothing."""
    return log["first"] - log["sent"]
```

**What it does:** it measures the silence before the first word. **Why:** this is what the customer feels as waiting.
**Without it:** one total time hides whether the start or the rest was slow.

### 2. The speed

```python
def clock_two(log: dict) -> float:
    """Tokens written for each second, from the first word to the last."""
    return log["written"] / (log["last"] - log["first"])
```

**What it does:** it divides the tokens written by the writing time. **Why:** it tells you how long each extra token costs.
**Without it:** you cannot work out how much time the thinking took.

### 3. The three parts

```python
    speed = clock_two(log)
    thinking = log["thinking"] / speed if speed else 0.0
    return {"reading": clock_one(log) - thinking, "thinking": thinking, "writing": log["last"] - log["first"]}
```

**What it does:** it splits the total into reading, thinking and writing. **Why:** hidden thinking is written too, so it
takes time, although you see nothing. **What is assumed here:** thinking runs at the same speed as the answer.

### 4. The diagnosis

```python
def diagnose(log: dict) -> str:
    """"reading", "thinking" or "writing": the longest part. "none" if the answer was not slow."""
    # A fast answer needs no repair, however its time is divided.
    if log["last"] - log["sent"] < SLOW:
        return "none"
    times = parts(log)
    return max(times, key=times.get)
```

**What it does:** it names the longest part of a slow answer. **Why the first question:** a fast answer needs no repair.
**Without it:** every answer would get a "cause".

### 5. The repair

```python
def best_repair(log: dict) -> str:
    """The repair that saves the most seconds for this answer."""
    # Measure first, then repair: a repair of a short part can never save much.
    return max(REPAIRS, key=lambda repair: saved(log, repair))
```

**What it does:** it picks the repair that saves the most seconds. **Why:** half of a short part is very little.
**Without measuring:** Omar gets a shorter page, and waits almost as long as before.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
