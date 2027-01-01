# Lesson 23: When a person must say yes

- **Your path:** Google ADK
- **You will build:** an agent that prepares a refund, waits for a person, and never takes silence for a yes.
- **Time:** 20 minutes
- **You need:** lesson 10 (sessions) and lesson 20 (how much an agent may do alone).

Ana wants 60 dollars back for her desk lamp. Over 50 dollars, Emily, the owner of the lamp shop, decides. But Emily is on a
train without a signal, and Stella, the agent, must wait correctly.

## Steps

1. Run `start.py`. The 60 dollars are gone before Emily was even asked.
2. **TODO 1:** Write the rule: over 50 dollars, Emily decides.
3. **TODO 2:** Pause before the payment, with the exact refund on Emily's screen.
4. **TODO 3:** Decide what happens when no answer comes. No answer is not a yes: nobody has agreed to pay.
5. Run the checks. Then follow the line "paid out so far" through the output.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 23 adk --run            run your start.py
python check.py 23 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 23: When a person must say yes

Sam wants 40 dollars back for A17.
   Refund paid: 40 dollars.

Ana wants 60 dollars back for B20. Emily is on a train.
   Waiting for Emily: refund B20, 60 dollars?
   paid out so far: [('A17', 40.0)]

Two days later. No answer from Emily.
   Still waiting. Emily gets a reminder.
   paid out so far: [('A17', 40.0)]

The train arrives. Emily says yes.
   Refund paid: 60 dollars.
   paid out so far: [('A17', 40.0), ('B20', 60.0)]
```

## Hints

<details><summary>Hint for TODO 2</summary>

You change nothing in `refund`. `FunctionTool` takes the function `needs_emily` itself, without brackets behind it.
</details>

<details><summary>Hint for TODO 3</summary>

There are two real answers: "yes" and "no". What are `None`, an empty text and "maybe"? You need one `if` with `not in`.
</details>

## Go further

Give Emily a third answer: a smaller amount. Then her new refund must be paid, not the old one.

## What this shows, and what it doesn't

The pause is real: the run is saved and goes on later. The model is a small script. And the saved run lives in memory here,
so it would not survive a restart. For two real days on a train, it belongs in a database.
The ADK documentation says that tool confirmation, as we use it here, does not support its database sessions. The video shows
another way for that case.

**With a real model:** Stella is told to call the refund tool and never to ask for Emily in words. If it does not call it, no question
appears, and nothing is paid.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The rule

```python
def needs_emily(order_id: str, amount: float) -> bool:
    """The rule of the shop: over 50 dollars, Emily decides."""
    # A rule in code, not in the prompt: the model cannot talk its way around it.
    return amount > 50
```

**What it does:** it says when a person is needed. **Why in code:** a sentence in the prompt is a request to the model.
This line is a rule: no customer can talk it away. **Without it:** the agent pays every amount alone.

### 2. The pause

```python
# ADK asks needs_emily BEFORE the tool starts. If it says True, the run pauses with a question.
stella = Agent(name="stella", model=llm, instruction=RULES,
               tools=[FunctionTool(refund, require_confirmation=needs_emily)])
```

The pause is a setting on the tool. ADK calls `needs_emily` with the same order and amount. If it says True, the function
`refund` does not start before the yes.

**What it does:** the run stops, and the question goes to our program. **Why before the payment:** what needs a yes must
come after the yes. **What would go wrong:** if the money moved first, Emily could only watch.

### 3. The text on Emily's screen

```python
    question = open_question(events)
    if question:
        QUESTIONS[order_id] = question
        slip = question.args["originalFunctionCall"]["args"]
        return f"Waiting for Emily: refund {slip['order_id']}, {slip['amount']:g} dollars?"
```

`open_question` is a small helper of ours. It looks for the question in the events of the run.

**What it does:** it reads the order and the amount from the paused request. **Why not from the model's own summary:** Emily
must see exactly what will be paid. **Without it:** she could approve one thing, and another thing happens.

### 4. Silence

```python
    # Silence is never a yes, and it is no "no" either. The run is saved, so it can wait.
    if answer not in ("yes", "no"):
        return "Still waiting. Emily gets a reminder."
```

**What it does:** everything that is not a clear "yes" or "no" leaves the case open. **Why:** the run is saved, so waiting
costs almost nothing. **Without it:** a dead phone battery approves your refunds.
That is so with `answer != "no"`, as in `start.py`. With `answer == "yes"` and no `if`, silence would count as "no".

### 5. The answer goes back into the same run

```python
    reply = answer_question(QUESTIONS.pop(order_id), answer == "yes")
    return final_text(run(runner, reply, session_id=order_id))
```

The answer carries the ID of the question, and it goes into the same session.

**What it does:** it opens the saved run and hands over True or False. **Why True only for "yes":** this is the one line
where money is released. **With a wrong ID:** the program does not find the paused refund, and nothing is paid.
`answer_question` is a small helper of ours. It puts the ID of the question and True or False into one reply for ADK.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**2. The pause**

```python
    # The question stands BEFORE the payment. After the answer, this function starts again from its first line.
    if needs_emily(order_id, amount):
        yes = interrupt({"order_id": order_id, "amount": amount})
        if yes is not True:
            return "Emily said no. Nothing was paid."
    return pay(order_id, amount)
```

`interrupt` stops the run and saves it. After the answer, the function starts again from its first line, and this time
`interrupt` gives back the answer. So above it, there may only be things that can happen twice.

**3. The text on Emily's screen**

```python
    if "__interrupt__" in out:
        slip = out["__interrupt__"][0].value
        return f"Waiting for Emily: refund {slip['order_id']}, {slip['amount']:g} dollars?"
```

**5. The answer goes back into the same run**

```python
    out = stella.invoke(Command(resume=(answer == "yes")), bookmark(order_id))
    return out["messages"][-1].text
```

`bookmark(order_id)` gives the thread ID. LangGraph finds the paused run by this name.

**What is different**

In LangGraph, the pause is a line inside your function, and the function runs again from its first line after the answer. In
ADK, the pause is a setting on the tool, and the function does not start before the yes. LangGraph finds the paused run by its
thread ID. In ADK, the answer must also carry the ID of the question.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
