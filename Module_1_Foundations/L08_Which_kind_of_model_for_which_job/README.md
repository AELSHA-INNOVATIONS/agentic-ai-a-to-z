# Lesson 8: Which kind of model for which job?

- **You will build:** a small test for each job, and a choice of the cheapest model that passes it.
- **Time:** 15 minutes
- **You need:** lesson 7 (time and length cost money). You can read simple Python.

Emily, who owns a small lamp shop, lets Stella, her AI agent, use the biggest model for every job. All answers are right,
and the bill is high. You choose again, job by job, and measure as you go.

## Steps

1. Run `start.py`. Everything goes to the thinker, and no test is counted.
2. **TODO 1:** Count the delivery days in plain code.
3. **TODO 2:** Run the ten test letters and count the right answers.
4. **TODO 3:** Choose the cheapest model that passes them all.
5. Run the checks, and compare the two bills.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
The test letters and the stand-ins are in `shared.py`, in the folder above your file.
Type this in the main folder of the repository:

```
python check.py 8 --run      run your start.py
python check.py 8            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 8: Which kind of model for which job?

sort    small    10 of 10 tests     10 cents
answer  big      10 of 10 tests    100 cents
days    code     10 of 10 tests      0 cents

Delivery day for an order of 2027-03-25, 3 working days: Wednesday
Model calls for this count: 0

Bill before: 1200 cents. Bill now: 110 cents.
```

## Hints

<details><summary>Hint for TODO 1</summary>

Start with `day = date.fromisoformat(ordered)`. In a `while working_days > 0` loop, go one day on, and count it only if
`day.weekday() < 5` and the day is not in `HOLIDAYS`.
</details>

<details><summary>Hint for TODO 3</summary>

`PRICES` is written from cheap to expensive. Loop over it, and `return` the first model with 10 of 10.
</details>

## Go further

Add an eleventh hard letter that the big model gets wrong, in `shared.py`. What does your plan choose now, and what does it
cost?

## What this shows, and what it doesn't

It shows how to choose with tests instead of by name. The three models are scripts: we invented their prices and decided what
they get wrong. It says nothing about real models. Ten letters is also a very small test.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The same test for everybody

```python
    for number, (letter, want) in enumerate(TESTS[job]):
        # The same tests for every model and for plain code: only then can they be compared.
        got = delivery_day(*letter) if model == "code" else ask(model, job, number)
        right += got == want
    return right
```

**What it does:** it counts the right answers of one model, or of your code, on one job. **Why:** a choice needs a number.
**Without it:** people pick the biggest model to be safe.

### 2. The cheapest that passes

```python
    if job == "days" and passed("code", job) == len(TESTS[job]):
        return "code"
    # Not the best one, and not the newest one: the cheapest one that is good enough for THIS job.
    for model in PRICES:
        if passed(model, job) == len(TESTS[job]):
            return model
    return "thinker"                                    # nothing else was good enough
```

**What it does:** code first where code can do it, then the models. `PRICES` is written from cheap to expensive, so
the first model that passes is the cheapest one. `thinker` is the most expensive one. **Why:** you pay for every call.
**Without the "all tests" rule:** the small model would answer hard letters, and be wrong half of the time.

### 3. Counting days is for code

```python
def delivery_day(ordered: str, working_days: int) -> str:
    """The day of delivery, for example "Friday". Weekends and holidays don't count."""
    # date.weekday() is 0 for Monday and 6 for Sunday. A calendar needs no model: code counts the same every time.
    day = date.fromisoformat(ordered)
    while working_days > 0:
        day += timedelta(days=1)
        if day.weekday() < 5 and day.isoformat() not in HOLIDAYS:
            working_days -= 1
    return day.strftime("%A")
```

**What it does:** it walks through the calendar and skips weekends and holidays. **Why:** the rule is fully known.
**Without it:** you pay for a count, and a model can get it wrong.

### 4. The bill

```python
def bill(plan: dict) -> int:
    """Cents for ten letters of each job. Plain code costs no model call."""
    return sum(PRICES.get(model, 0) * 10 for model in plan.values())
```

**What it does:** it adds the price of ten letters for each job. **Why:** the saving must be visible. **What is left out:**
real prices depend on the length of the text, so read them at your provider.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
