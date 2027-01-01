# Lesson 22: Patterns with an open path

- **Your path:** Google ADK
- **You will build:** a writer and a judge that work in a circle, with a rule page, a limit, and the best letter at the end.
- **Time:** 20 minutes
- **You need:** lesson 21 (fixed paths).

Ana's desk lamp, order B20, came late, and it was a birthday present. Stella, the AI agent of the lamp shop, writes her a
letter, and a judge checks it. The two never stop, and the judge has nothing to check the letter against.

## Steps

1. Run `start.py`. How many rounds do you see?
2. **TODO 1:** Give the judge the rule page, beside the draft.
3. **TODO 2:** End after "good", or after three rounds.
4. **TODO 3:** Return the draft with the best grade.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 22 adk --run            run your start.py
python check.py 22 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 22: Patterns with an open path

The letter for Ana: 3 rounds, grades [5, 8, 6]
   on the table (grade 8): Happy birthday, Ana! Your new B20 lamp comes in 3 to 5 working days.
   a person must look

The letter for Ben: 2 rounds, grades [5, 10]
   on the table (grade 10): Happy birthday, Ben! Your new B20 lamp comes in 3 to 5 working days. Call us if it does not.
   ready to send
```

## Hints

<details><summary>Hint for TODO 2</summary>

`again` answers one question: once more? The answer is yes only if the last try is not good and there are fewer than three.
</details>

<details><summary>Hint for TODO 3</summary>

`max(tries, key=...)`, where the key is a small function that gives the grade of one try.
</details>

## Go further

Let the judge also say which rule is missing, and hand this to the writer in `wish`.

## What this shows, and what it doesn't

It shows the frame around a writer and a judge: something from outside, a limit, and the best so far. Both are small
scripts here. So the grades tell you nothing about how well a real model judges.

**With a real model:** the writer is told to name order B20. The grades are the opinion of your model. An answer that is not the form
counts as grade 0, and a person has to look.
The judge is only a model, too: it can give 9 points to a letter with a wrong delivery time. Compare the letter with the
rule page yourself.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. What the judge reads

```python
def judge_input(draft):
    """What the judge gets to read."""
    # The rule page is something from outside the writer. Without it, the judge can only guess.
    return f"{RULE_PAGE}\nDraft: {draft}"
```

**What it does:** it puts the rule page in front of the draft. **Why:** a judge needs something from outside the writer.
**Without it:** he gives every draft the same grade here, and "good" never comes.

### 2. The stop rule and the best so far

```python
def again(tries):
    """Should the writer try once more?"""
    # Stop when it is good, and stop after three rounds, also when it is not good.
    return not tries[-1]["good"] and len(tries) < 3


def best(tries):
    """Which try goes out."""
    # A later draft is not always a better one, so we keep the best so far.
    return max(tries, key=lambda one: one["grade"])
```

**What it does:** it ends the circle, and it picks the highest grade. **Why three:** our code fixes the end, not the model.
**Without "best":** the third draft goes out, although the second one was better.

### 3. The circle

```python
stella = Workflow(name="stella", edges=[
    ("START", order, writer, hand_to_judge, judge, taste),
    (taste, {"again": order, "done": finish}),
])
```

**What it does:** write, judge, and then either back or to the end. **Why in the graph:** you can see the only way out.

### 4. Nothing gets lost

```python
def taste(ctx, node_input):
    """Saves draft and grade together, and decides where to go."""
    tries = ctx.state.get("temp:tries", []) + [{"draft": ctx.state["draft"], **read_verdict(node_input)}]
    ctx.state["temp:tries"] = tries
    return Event(route="again" if again(tries) else "done", output=tries)
```

**What it does:** draft and grade are saved together. **Why:** to choose the best one later, you must still have it.
**Without it:** only the newest draft exists.
`ctx.state` is where the run keeps data between rounds. `temp:` in front of a name means: keep it for this run only.
The word in `route` picks the next arrow of the graph: "again" or "done".
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**3. The circle**

```python
builder.add_edge(START, "write")
builder.add_edge("write", "judge")
builder.add_conditional_edges("judge", lambda state: "write" if again(state["tries"]) else "finish",
                              ["write", "finish"])
builder.add_edge("finish", END)
```

**4. Nothing gets lost**

```python
def judge(state: Letter):
    """The judge grades it, and we save draft and grade together."""
    verdict = read_verdict(judge_llm.invoke([("system", FORM), ("user", judge_input(state["draft"]))]).text)
    return {"tries": [{"draft": state["draft"], **verdict}]}
```

**What is different**

LangGraph keeps the list of tries in its state, and `Annotated[list, add]` says that new entries are added. ADK keeps it in
`ctx.state["temp:tries"]`, and our code adds the entry itself. The route back is a conditional edge in LangGraph and an
`Event` with a route in ADK. The rules for the judge, the stop and the choice are the same.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
