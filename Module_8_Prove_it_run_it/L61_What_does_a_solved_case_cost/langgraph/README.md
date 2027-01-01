# Lesson 61: What does a solved case cost?

- **Your path:** LangGraph
- **You will build:** a cheaper case: the same five calls, for almost half the price.
- **Time:** 15 minutes
- **You need:** lesson 10 (your first agent).

A colleague wanted Stella to know the time, and wrote it into the first line of her house rules. Nothing broke. Only
Emily's bill for each case nearly doubled.

## Steps

1. Run `start.py`. How much is the same as in the call before? What is the bill?
2. **TODO 1:** Measure the same beginning of two calls.
3. **TODO 2:** Move the time from the first line to the end, beside the question.
4. **TODO 3:** Add people's help to the price of a solved case. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 61 langgraph --run      run your start.py
python check.py 61 langgraph            check your work
```

## What you should see

When all TODOs are done:

```
Lesson 61: The line that costs money

One case, 5 calls, about 30,000 tokens read.
   same beginning as in the call before: about 20,000 tokens
   the bill if nothing comes from the cache: 8.0 cents
   your bill:                                4.4 cents

One solved case, with people's help:
   small model, 3 tries:  62 cents
   strong model, 1 try:   23 cents
```

## Hints

<details><summary>Hint for TODO 1</summary>

Walk through both texts with one number that grows while the letters are equal. Stop at the end of the shorter text.
</details>

<details><summary>Hint for TODO 2</summary>

Two small functions change: `house_rules` returns only the rules. `with_time` returns the question and then `now()`.
</details>

## Go further

Let each tool give back 4,000 letters instead of 2,000. How much more does one case cost, with the cache and without?

## What this shows, and what it doesn't

It shows that the order of the text decides the price. One letter counts as one token here, the prices are invented, and
we left out the extra price for filling a cache. Real providers have their own rules: read theirs. A script plays the model.

**With a real model:** the model may ask for two tools at once, and then there are fewer calls. The table counts letters with invented prices. What you really pay depends on your provider's cache, and the saving can be much smaller than here.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The same beginning

```python
def same_beginning(before, this):
    """How many letters at the start are the same. Only this part can come from the cache."""
    same = 0
    while same < min(len(before), len(this)) and before[same] == this[same]:
        same += 1
    return same
```

**What it does:** it counts equal letters from the start. **Why:** a prompt cache reuses only an identical beginning.
**Without it:** you pay, and do not know why.

### 2. What never changes comes first

```python
def house_rules():
    """The first thing on the counter. It never changes, so the provider can reuse its work."""
    return HOUSE_RULES


def with_time(question):
    """The time stands at the end, beside the question. It is written once and then stays."""
    return f"{question}\n{now()}"
```

**What it does:** the rules stay as they are, and the time goes to the end. **Why:** after the first difference, nothing fits
the cache any more. **With the time in line one:** each call is read at full price, and no error appears.
What counts is that the time changes between calls: `house_rules` is asked before each call, and `now()` counts up.
`with_time` runs once for each case, so its time stays the same in all 5 calls.

### 3. How the rules reach the model

```python
@dynamic_prompt
def rules(request):
    """LangChain asks for the system prompt before each call."""
    return house_rules()


def run_case():
    """One case with five calls. Gives back what the model was given in each call."""
    llm = StandInModel(script)
    stella = create_agent(llm, tools=TOOLS, middleware=[rules])
    stella.invoke({"messages": [("user", with_time(QUESTION))]})
    return llm.seen
```

`dynamic_prompt` is asked for the system prompt before each call.

**What it does:** it runs one case with five calls. **Why:** each call reads everything again.

### 4. People are part of the price

```python
def solved_case(tries, cents_per_try, help_of_100, help_cents=300):
    """Cents for one solved case: all tries, plus the people who help with some of 100 cases."""
    # The help is spread over all cases: 20 of 100 cases that need 3 dollars cost 60 cents for each case.
    return tries * cents_per_try + help_of_100 / 100 * help_cents
```

**What it does:** it adds the help of people to the tries. **Why:** the small model is cheap for each try, but more of its
cases go to a person. **Without that line:** the wrong model looks cheap.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**3. How the rules reach the model**

```python
def rules(context):
    """ADK asks for the instruction before each call."""
    return house_rules()


def run_case():
    """One case with five calls. Gives back what the model was given in each call."""
    llm = StandInModel(script)
    stella = Agent(name="stella", model=llm, instruction=rules, tools=TOOLS)
    run(new_runner(stella), with_time(QUESTION))
    return llm.seen
```

A function as `instruction` is asked before each call.

**What is different**

Only the way of the system prompt: `dynamic_prompt` in LangGraph, a function as `instruction` in ADK. ADK also adds one
line of its own after your rules; `counter` leaves it out, so that both paths count the same.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
