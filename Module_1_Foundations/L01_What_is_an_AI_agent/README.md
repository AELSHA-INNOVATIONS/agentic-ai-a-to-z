# Lesson 1: What is an AI agent?

- **You will build:** a fixed path in plain code, which does the job of a small agent without a single model call.
- **Time:** 10 minutes
- **You need:** nothing yet. This is a good first task. You can read simple Python.

Five customers ask Stella, the AI agent of a small lamp shop, where their order is. She works as an agent and calls the
model two times for each question. Emily, who owns the shop, pays for each call, so you write the two steps yourself.

## Steps

1. Run `python check.py 1 --run`. The agent gets 5 right answers with 10 model calls. The workflow says nothing yet.
2. **TODO 1:** Look up the order and answer, in plain code.
3. **TODO 2:** Decide for four short jobs: workflow or agent?
4. Run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 1 --run      run your start.py
python check.py 1            check your work
```

## What you should see

When both TODOs are done:

```
Lesson 1: What is an AI agent?

agent     5 right answers, 10 model calls
workflow  5 right answers,  0 model calls

Sam asks about A71. The workflow says: "I can't find order A71. Can you check the number?"

Your decisions:
   workflow  Each new invoice: read the total, save it, send a thank-you.
   agent     A parcel is lost: what to check next depends on what turns up.
   workflow  Each return form: check the date, then print a label.
   agent     The till and the bank disagree: search until you find out why.
```

## Hints

<details><summary>Hint for TODO 1</summary>

One line is enough. `get_order(found[0])` gives the record, and `sentence(...)` turns the number and the record into words.
</details>

<details><summary>Hint for TODO 2</summary>

Ask about each job: could I write all its steps on a card before it starts? If yes, it is a workflow.
</details>

## Go further

Add a sixth customer who asks "Where is my lamp?" without a number. Compare what the workflow says with what the stand-in
agent does. Which one would you repair first?

## What this shows, and what it doesn't

It shows that a job with known steps needs no model to choose them. A small script plays the model here, so the answers of
the agent are always right. A real model also has to read the question, and a regular expression cannot read every question.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The same words for both

```python
def sentence(number: str, record: dict) -> str:
    """The words for Sam. The agent and the workflow use the same ones."""
    if "error" in record:
        return f"I can't find order {number}. Can you check the number?"
    return f"Order {number}: {record['status']}."
```

**What it does:** it turns a record into one sentence. **Why:** both ways should be compared by their steps, not by their
words. **Without the first two lines:** an unknown order would end in an error, or in an invented answer.

### 2. The agent: a list and a loop

```python
def agent(question: str) -> str:
    """The agent: a list and a loop. The model chooses the next step."""
    messages = [question]
    while True:
        reply = model(messages)
        if isinstance(reply, str):
            return reply
        messages.append(get_order(reply["order_id"]))
```

**What it does:** it asks the model, runs the tool that the model wants, and asks again. **Why:** the model chooses the next
step. **The price:** two calls here, to learn something that the code knew in advance.

### 3. The workflow: the path is in your code

```python
def workflow(question: str) -> str:
    """The workflow: your code has fixed the path in advance. No model call."""
    found = re.search(r"[A-Z]\d\d", question)
    if not found:
        return "What is your order number?"
    # Both steps are known in advance, so plain code takes them. No model has to choose.
    return sentence(found[0], get_order(found[0]))
```

**What it does:** it takes the number from the question, looks it up and builds the sentence. **Why:** the steps are always
the same. **Without the question back:** a message without a number would stop the program.

### 4. Four decisions

```python
# The rule of the lesson: if you can write the steps down in advance, you don't need an agent.
DECISIONS = ["workflow", "agent", "workflow", "agent"]
```

**What it does:** it stores your choice for each job. **Why:** choosing comes before building. **Without this step:** people
build an agent for a job that a few lines can do.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
