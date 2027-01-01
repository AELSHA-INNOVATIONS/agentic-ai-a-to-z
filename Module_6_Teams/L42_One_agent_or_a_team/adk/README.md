# Lesson 42: One agent or a team?

- **Your path:** Google ADK
- **You will build:** a fair match between one agent and a team of four, with a table and a decision.
- **Time:** 20 minutes
- **You need:** lesson 10 (an agent with a tool).

Emily asks: should Stella, the agent of her lamp shop, become a team of four? There are two kinds of work. Sam's
flickering lamp needs one step after the other. Four suppliers can be compared side by side.

## Steps

1. Run `start.py`. The team seems to win everything, and it has four times the tokens.
2. **TODO 1:** Give both the same budget.
3. **TODO 2:** Count solved cases, clashing promises and tokens.
4. **TODO 3:** Choose a build for each kind of work.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 42 adk --run            run your start.py
python check.py 42 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 42: One Stella against a team

Work: lamp  (2 cases)
   one Stella  solved 2  clashes 0  tokens  3000  budget for each case 6000
   team        solved 0  clashes 2  tokens  2400  budget for each case 6000
   Take one Stella: it solved 2 of 2 within the budget.

Work: suppliers  (2 cases)
   one Stella  solved 0  clashes 0  tokens 21000  budget for each case 6000
   team        solved 2  clashes 0  tokens  9600  budget for each case 6000
   Take team: it solved 2 of 2 within the budget.
```

## Hints

<details><summary>Hint for TODO 2</summary>

Each result is a dict with `solved`, `promises` and `tokens`. `sum(r["solved"] for r in results)` counts the True values.
</details>

<details><summary>Hint for TODO 3</summary>

A key can be a pair: first the solved cases, then minus the tokens. `max` compares the first value, then the second.
</details>

## Go further

Set `BUDGET` to 12000. Which decision changes, and what would you pay for it each day?

## What this shows, and what it doesn't

The way of comparing is real: same cases, same budget, count, decide. The pages, the token prices and the behavior of the
script are invented. So this does not show that teams or single agents are better. Run your own cases.

**With a real model:** the readers are told how to write a promise and a price, so that code can count them. The token prices are
still invented. Your model often asks for all four pages at once. Then one Stella pays for the long pages only once, stays in
her budget, and can win both kinds of work. The script reads page after page, and shows when a team wins.
One Stella can also name both offers for the lamp. That counts as a clash, and then it can be that nobody solves a lamp case.
If she promises nothing, or in quite other words, the code finds no promise: the case is not solved, without a clash.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The same budget

```python
BUDGET = 6000                  # tokens for one case
TEAM_BUDGET = BUDGET           # a fair match: more money for one side would decide before the start
BUDGETS = {"one Stella": BUDGET, "team": TEAM_BUDGET}
```

**What it does:** it gives both builds the same tokens for a case. **Why:** more tokens can buy better answers on their own.
**Without it:** you measure the money, not the design.

### 2. One head or four

```python
def read(names: list) -> str:
    """One agent with its own, empty head reads these pages."""
    task = "Please read: " + ", ".join(names)
    return final_text(run(runner, task, session_id=str(uuid4())))
```

```python
    pages, first = CASES[kind][case], len(llm.seen)
    replies = [read(pages)] if build == "one Stella" else [read([name]) for name in pages]
    text = " ".join(replies)
```

**What it does:** one Stella reads all four pages in one talk. The team reads each page in its own talk. **Why it
matters:** in one talk each page is paid again and again, and in separate talks nobody knows the other pages.
Each call to the model sends the whole talk again. In `tokens` (`shared.py`), a call costs 100, plus 100 for each page
already in the talk, or 1000 for each long price list.

### 3. The count

```python
def count(results: list) -> dict:
    """The counts of one build for one kind of work."""
    return {"solved": sum(r["solved"] for r in results),
            "clashes": sum(len(r["promises"]) > 1 for r in results),
            "tokens": sum(r["tokens"] for r in results)}
```

**What it does:** three numbers for each build. **Why clashes:** two promises that don't agree are worse than one.
**Without it:** "the team wrote more" looks like success.

### 4. The decision

```python
def choose(table: dict) -> str:
    """The build for one kind of work. table: build -> counts."""
    # The reason is in the table: solved cases first, then the price.
    return max(table, key=lambda build: (table[build]["solved"], -table[build]["tokens"]))
```

**What it does:** most solved cases wins, then the lower price. **Why for each kind of work:** the two kinds give two
different answers. **Without it:** one demo decides for everything.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**2. One head or four**

```python
def read(names: list) -> str:
    """One agent with its own, empty head reads these pages."""
    task = "Please read: " + ", ".join(names)
    return agent.invoke({"messages": [("user", task)]})["messages"][-1].text
```

**What is different**

Here a "team member" is the same agent run again with an empty history. Both frameworks also have ready ways to connect
agents. For a fair count, this simple form is enough.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
