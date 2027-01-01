# Lesson 66: Practice 7: Stella got worse overnight

- **Your path:** LangGraph
- **You will build:** your own detective work: three causes found, repaired one by one, and three alarms.
- **Time:** 25 minutes
- **You need:** lessons 57 (test cards), 61 (cost) and 65 (going back).

Yesterday Stella solved 90 of 100 cases. Today it is 72, and each case costs almost twice as much. Nobody released
anything, so Sam and the others only notice that she helps less.

## Steps

1. Run `start.py`. Read the three lines at the top.
2. **TODO 1:** Protect the customers: give them the last tested version.
3. **TODO 2:** Write `first_difference` for two receipts, and run again.
4. **TODO 3:** Repair one cause, run all cases, then the next.
5. **TODO 4:** Write the full model name, and one alarm for each cause. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 66 langgraph --run      run your start.py
python check.py 66 langgraph            check your work
```

## What you should see

When all TODOs are done:

```
Lesson 66: What changed overnight?
   Yesterday      90 of 100, 4.4 cents
   This morning   72 of 100, 8.0 cents
   Customers now  83 of 100, 4.4 cents

Two receipts, first difference:
   line 1: You are Stella, support agent of the lamp shop.
   line 1: Now: Monday, 08:14:28. You are Stella, support agent of the lamp shop.

In the test kitchen, one repair at a time:
   as found this morning                72 of 100, 8.0 cents
   the clock goes to the end            72 of 100, 4.4 cents
   the end date goes back into the file 83 of 100, 4.4 cents
   the model gets its full name         90 of 100, 4.4 cents

Alarms for this morning's setup:
   a case costs more than 5 cents
   an old page is on the shelf
   another model answers than we ordered
```

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

`TESTED` is version 13. For the receipts, compare line by line and stop at the first line that is not equal.
</details>

<details><summary>Hint for TODO 3 and 4</summary>

`copy[key] = value` changes one thing. Run all cases after each change, inside the loop. `result` already holds what each alarm needs.
</details>

## Go further

Try another kind of case: print `receipt` for `"slip 1: a question about A17"` (`main()` shows a warranty case),
yesterday and after the first repair. Where is the first difference now?

## What this shows, and what it doesn't

It shows a search in order: protect, compare, repair one thing, test. The 100 cases are built from four kinds, a script
plays both editions of the model, and the prices are invented. A real model can answer differently each time, so repeat the
runs. A real search may also find causes that nobody planned.

**With a real model:** both editions are your one model, so the planted fault in the model's name does not show. The higher price and the old page do. It makes about 800 calls, so it starts only with `--long`.
The scores also move by a few points from run to run.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Protect first

```python
def live_setup():
    """What the customers get now. First protect them, then search."""
    return TESTED
```

**What it does:** customers get the last tested version again. **Why:** the search takes time, and customers write now.
**It is not the end:** the name "latest" came back with it, so it solves 83, not 90.
The tested setup (`TESTED` in `shared.py`) asks for `lamp-model-latest`. That name now points to a newer model. Repair 3
writes the full name.

### 2. The first difference

```python
def first_difference(yesterday, today):
    """(line number, line of yesterday, line of today) of the first line that differs. None if all are equal."""
    for number, (before, now) in enumerate(zip_longest(yesterday, today), 1):
        if before != now:
            return number, before, now
    return None
```

**What it does:** it walks through two receipts of the same case. **Why:** the first difference is closest to the cause.
**Without it:** you read everything, and guess.

### 3. One repair, one test

```python
def one_by_one():
    """In the test kitchen: one repair, then all 100 cases, then the next repair. One row for each step."""
    copy = dict(MORNING)
    rows = [("as found this morning", run_all(copy))]
    for label, key, value in REPAIRS:
        copy[key] = value
        rows.append((label, run_all(copy)))
    return rows
```

**What it does:** it changes one thing and runs all cases. **Why:** then you know what each repair brings.
**All three at once:** also 90, but you learned nothing, and a repair that hurts can hide.

### 4. An alarm for each cause

```python
def alarms(setup, result):
    """One alarm for each cause. Gives back the alarms that ring for this run."""
    ringing = []
    if result["cents"] > 5:
        ringing.append("a case costs more than 5 cents")
    if result["old_page"]:
        ringing.append("an old page is on the shelf")
    if result["model"] != setup["model"]:
        ringing.append("another model answers than we ordered")
    return ringing
```

**What it does:** price, old page, model name. **Why:** nobody released anything, so something must look each night.

### 5. Which model answers

```python
def build(setup):
    """One Stella with this setup. Gives back its model and a way to ask."""
    SHELF["end_date"] = setup["end_date"]

    @dynamic_prompt
    def rules(request):
        """Asked before each call to the model."""
        return rules_of(setup)

    llm = StandInModel(script_for(edition_of(setup)), most_calls=1000)
    stella = create_agent(llm, tools=[get_order, search_pages], middleware=[rules])
    return llm, lambda text: stella.invoke({"messages": [("user", text)]})["messages"][-1].text
```

**What it does:** it builds Stella from a setup: rules, shelf, model. **Why:** what you can name, you can repair and test.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**5. Which model answers**

```python
def build(setup):
    """One Stella with this setup. Gives back its model and a way to ask."""
    SHELF["end_date"] = setup["end_date"]
    llm = StandInModel(script_for(edition_of(setup)), most_calls=1000)
    stella = Agent(name="stella", model=llm, tools=[get_order, search_pages],
                   instruction=lambda context: rules_of(setup))
    runner, number = new_runner(stella), count()
    return llm, lambda text: final_text(run(runner, text, session_id=str(next(number))))
```

**What is different**

Only `build`: the way the system prompt reaches the model, and how a case is asked. ADK needs a new session ID for each
case. The receipts, the repairs and the alarms are the same Python.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
