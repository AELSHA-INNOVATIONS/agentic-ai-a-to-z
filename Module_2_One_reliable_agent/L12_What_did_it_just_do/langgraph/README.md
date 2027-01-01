# Lesson 12: What did it just do?

- **Your path:** LangGraph
- **You will build:** a receipt of one run, and a small test that keeps a repaired case repaired.
- **Time:** 20 minutes
- **You need:** lessons 10 and 11 (the loop). You can read simple Python.

Yesterday Sam wrote: "Can I give my lamp A71 back? Sorry, I mean A17!" Stella, the AI agent of a small lamp shop, answered
that the lamp is not from this shop. You find out where she went wrong.

## Steps

1. Run `start.py`. You see only the question and the answer.
2. **TODO 1:** Write one line for each request, result and answer. A step is one message of the model, so a result has the
   number of the request before it.
3. **TODO 2:** Read the lines, and write down the first wrong step.
4. **TODO 3:** Add a house rule for a corrected number.
5. **TODO 4:** Add Sam's case to the tests. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 12 langgraph --run      run your start.py
python check.py 12 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 12: What did it just do?

question: Can I give my lamp A71 back? Sorry, I mean A17! It's unused.
step 1: call    search_rules(return a lamp)
        result  unused lamps: 30 days
step 2: call    get_order(A71)
        result  {'error': 'order not found'}
step 3: call    get_order(71)
        result  {'error': 'order not found'}
step 4: call    search_rules(order not found)
        result  we only take back our own lamps
step 5: call    search_rules(lamp from another shop)
        result  ask the shop that sold it
step 6: answer  This lamp is not from us. Please ask the shop that sold it.

First wrong step: 2
Old rules: two orders green, corrected number RED
New rules: two orders green, corrected number green
```

## Hints

<details><summary>Hint for TODO 1</summary>

`message.tool_calls` is a list. Each entry has `"name"` and `"args"`. A message without tool calls carries the answer.
</details>

<details><summary>Hint for TODO 2</summary>

Do not start at the answer. Start at line one, and ask at each step: would Sam want this?
</details>

## Go further

Try the rule "The last order number counts." instead. Sam's test turns green. What happens to the other test?

## What this shows, and what it doesn't

It shows how to find the first wrong step and keep it as a test. A script plays the model: it takes the first number unless
a rule says otherwise. With a real model, run a test several times, because the same input can give another result.

**With a real model:** it may read the order number right the first time. Then no wrong step is shown, and if every test is also green, one line says so. It may also answer without looking up the order. Then a test is RED, because no order was looked up.
It may also ask for the number once more, and describe a form of number that this shop does not have.
It may add conditions or services that no rule of the shop names.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Where the lines come from

```python
    # "updates" hands out what each box of the graph has just added.
    for part in build(rules).stream(new, stream_mode="updates"):
        for update in part.values():
            for message in update["messages"]:
```

**What it does:** `stream` hands out each new message while the run goes on. **Why:** you see the way, not only the end.

**Without it:** all you have is a strange answer and a guess.

### 2. One line for each thing

```python
                if message.type == "ai":
                    step += 1
                    lines += [call_line(step, c["name"], c["args"]) for c in message.tool_calls]
                    if not message.tool_calls:
                        lines.append(answer_line(step, message.text))
                else:
                    lines.append(result_line(as_data(message.content)))
```

**What it does:** it numbers the steps of the model, and puts each result under its request. **Why the numbers:** then you
can say "step 2 is wrong". **Without the results:** you cannot see what the model had to work with.

### 3. The repair

```python
# The repair is a rule for the case that went wrong, not a new model.
NEW_RULES = RULES + " If the customer corrects a number, use the corrected one."
```

**What it does:** it tells the model what to do with a correction. **Why so narrow:** a wider rule can break another case.
**Without it:** the next customer who corrects a number gets the same answer.

### 4. Which orders were looked up?

```python
def looked_up(question: str, rules: str) -> list:
    """Which orders did Stella look up for this question?"""
    receipt(question, rules)
    return [args["order_id"] for line in llm.seen[-1] for name, args in line.calls if name == "get_order"]
```

**What it does:** it runs the question and reads the tool calls. **Why the calls, not the answer:** a sentence can sound
right for the wrong reason. **Without it:** you read each answer by eye.

### 5. The tests

```python
def run_tests(rules: str) -> dict:
    """Name of each test -> did it pass with these rules?"""
    return {name: looked_up(question, rules) == orders for name, question, orders in TESTS}
```

**What it does:** it runs every case and says green or red. **Why all of them:** a repair for one case can hurt another.
**Without the old test:** you would not notice that two orders are now one.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**1. Where the lines come from**

```python
    # The runner hands out events: the requests of the model, the results of the tools, the answer.
    for event in run(new_runner(build(rules)), question):
        calls, results = event.get_function_calls(), event.get_function_responses()
        text = "".join(part.text or "" for part in parts_of(event))
```

**What it does:** the runner gives a list of events, one for each thing that happened. **Why:** you see the way, not only
the end.

**2. One line for each thing**

```python
        if calls or text:
            step += 1
            lines += [call_line(step, call.name, call.args) for call in calls]
            if text:
                lines.append(answer_line(step, text))
        lines += [result_line(as_data(result.response)) for result in results]
```

**What is different**

LangGraph streams what each box of your graph adds. ADK hands out events. Both contain the same facts: what was asked for,
what came back and what was answered. Both also have tracing services, which this task does not need.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
