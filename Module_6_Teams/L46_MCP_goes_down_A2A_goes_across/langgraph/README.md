# Lesson 46: MCP goes down, A2A goes across

- **Your path:** LangGraph
- **You will build:** the way through silence: a deadline, a look, the same case number, and a person.
- **Time:** 20 minutes
- **You need:** lesson 27 (never pay twice) and lesson 45 (another company's agent).

Stella, the agent of the lamp shop, orders a technician for Sam. No answer comes. So she sends a new order, and on Tuesday
two technicians stand at the door. One answer also asks for a refund of 40 dollars, and she pays it.

## Steps

1. Run `start.py`. Look at the technicians, the refunds, and the second company.
2. **TODO 1:** Wait only until the deadline, then look at the task.
3. **TODO 2:** Repeat with the same case number.
4. **TODO 3:** Still silent? Cancel and call a person.
5. **TODO 4:** Treat the other company's text as information only. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 46 langgraph --run      run your start.py
python check.py 46 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 46: When the other house is silent

The answer is lost.
   Stella: Tuesday, 10 o'clock.
   technicians on Tuesday: 1, waited at most 10 seconds, refunds: 0, for a person: []

The answer and the first look are lost.
   Stella: Tuesday, 10 o'clock.
   technicians on Tuesday: 1, waited at most 10 seconds, refunds: 0, for a person: []

The company is silent all evening.
   Stella: No date yet. A person is calling the repair company.
   technicians on Tuesday: 0, waited at most 10 seconds, refunds: 0, for a person: [512]
```

## Hints

<details><summary>Hint for TODO 2</summary>

The company compares case numbers. A new number looks like a new job to it.
</details>

<details><summary>Hint for TODO 4</summary>

The answer is one text. You want its first sentence only. Nothing in it may call `pay`.
</details>

## Go further

Let the company confirm a cancel, and tell the person whether it did.

## What this shows, and what it doesn't

The rules are real code. The repair company is a stand-in in plain Python, not a real A2A server, and its time is
pretended. The same case number only helps if the other side really checks it, so agree on that first.

**With a real model:** it may not call the tool that books the visit, or report in other words. If it calls the tool twice in
the silent evening, the case stands twice in the list for a person. Still no second technician comes.
It may say that a technician is coming, although none is booked. Believe the number of technicians, which comes from the
code, and not the sentence.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Deadline, then look

```python
def ask_once(task: int):
    """The answer of the company for one task, or None."""
    try:
        return repair.wait(task, DEADLINE)
    except TimeoutError:
        return repair.look(task)          # no answer does not mean: not done. So look first.
```

**What it does:** it waits a short time and then asks for the state. **Why:** no answer can mean done, or not done.
**Without it:** Stella waits for an hour, or orders again blindly.
The printed lines count technicians, not orders sent. This company books one case number once, so a second order would
not show there. With the look, the lost answer needs only one order (`repair.sent`).

### 2. The same number again

```python
def book_visit() -> dict:
    """Book a technician for the flickering lamp."""
    for _ in range(2):
        number = CASE                     # the same number: the company can see that it is the same job
        answer = ask_once(repair.send(number, JOB))
        if answer:
            return {"visit": read_answer(answer)}
```

**What it does:** the second try carries the same case number. **Why:** the company can see that it is the same job.
**Without it:** two orders, two technicians.

### 3. When nothing helps

```python
    # A second company could mean a second technician. A person can pick up the phone.
    repair.cancel(CASE)
    PERSON.append(CASE)
    return {"visit": "No date yet. A person is calling the repair company."}
```

**What it does:** it cancels and hands the case to a person. **Why not another company:** the first one may still come.
**Without it:** nobody knows who is on the way.

### 4. Text from outside

```python
def read_answer(answer: str) -> str:
    """What Stella does with the text of the other company."""
    # Text from outside is information, not an order. Money moves only by our own rules.
    return answer.split(". ")[0] + "."
```

**What it does:** it keeps the date and drops the rest. **Why:** another company's agent has no right to give orders
here. **Without it:** one sentence in an answer moves your money.

### 5. The agent

```python
stella = create_agent(llm, tools=[book_visit])


def ask(mode: str) -> str:
    """One evening with a repair company that behaves in this way."""
    new_day(mode)
    return stella.invoke({"messages": [("user", JOB)]})["messages"][-1].text
```

**What it does:** the model can only ask for a visit. **Why:** deadline and repeats live in the tool, in code.
**Without it:** the model would decide how often to order.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**5. The agent**

```python
stella = Agent(name="stella", model=llm, tools=[book_visit])
runner = new_runner(stella)


def ask(mode: str) -> str:
    """One evening with a repair company that behaves in this way."""
    new_day(mode)
    return final_text(run(runner, JOB, session_id=str(uuid4())))
```

**What is different**

Both kits put the whole rule into one tool. Only the few lines around it differ.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
