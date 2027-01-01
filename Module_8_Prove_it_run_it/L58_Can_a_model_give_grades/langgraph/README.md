# Lesson 58: Can a model give grades?

- **Your path:** LangGraph
- **You will build:** a fair test of a judge: two numbers for each judge, and a better card.
- **Time:** 20 minutes
- **You need:** lesson 57 (test cards) and lesson 9 (tool calls).

A model grades Stella's answers. It likes long and warm answers, so Sam's wrong answer about 14 days got a top grade.
People have graded 50 answers (invented), and you weigh the judge against them.

## Steps

1. Run `start.py`. What do the two numbers say now?
2. **TODO 1:** Count how often the judge gives the same grade as the people.
3. **TODO 2:** Count how many of the 10 bad answers he caught.
4. **TODO 3:** Write his new card, and put the page beside the answer (here a page is
   the text of the shop's rules, not a web page). Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 58 langgraph --run      run your start.py
python check.py 58 langgraph            check your work
```

## What you should see

When all TODOs are done:

```
Lesson 58: Weigh the judge

50 answers. People say: 40 are good, 10 are bad.
                        same grade   bad ones caught
   The first judge      43 of 50      4 of 10
   A stamp: always pass 40 of 50      0 of 10
   The judge, new card  47 of 50      9 of 10
```

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

`zip(people, marks)` gives you the pairs. A sum over `True` and `False` counts the `True` ones.
</details>

<details><summary>Hint for TODO 3</summary>

Ask one question: does the answer say what this page says? Name the three words that he may use. The page starts with `Page:`, on its own line, before the answer.
</details>

## Go further

Find the one bad answer that the new card still misses. Which word did the judge not read?

## What this shows, and what it doesn't

It shows why you count the caught bad answers. The judge here is a script that follows what stands on the card: it
compares numbers, and nothing more. So 47 and 9 are numbers of this example. A real model must be weighed again.

**With a real model:** the grades are its own opinion and can change. The first judge sees no page, so a careful model often says "unknown". Then it
agrees with people only seldom, and catches few of the bad answers or none. With the page and the new card, both numbers go up.
It makes about 100 calls.
With `nvidia` it can take 10 to 15 minutes. That is normal: let it run.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. A form with three words

```python
class Grade(BaseModel):
    """What the judge fills in. The reason comes first, then one of three words."""
    why: str
    grade: Literal["pass", "fail", "unknown"]
```

**What it does:** it fixes what the judge may answer: a reason, then pass, fail or unknown. **Why:** a number from 1 to 10
means nothing clear. **Without unknown:** he has to guess when the page does not help.

### 2. Two numbers

```python
def agreements(people, marks):
    """How often the judge gives the same grade as the people."""
    return sum(person == mark for person, mark in zip(people, marks, strict=True))


def caught(people, marks):
    """How many of the bad answers the judge also calls bad."""
    return sum(person == "fail" and mark == "fail" for person, mark in zip(people, marks, strict=True))
```

**What it does:** the first counts equal grades, the second the bad answers that he caught. **Why:** the stamp that always
says pass agrees 40 times, and catches nothing. **With only the first number:** the stamp looks good.

### 3. The card and the page

```python
NEW_CARD = """Question: does the answer say what this page says?
pass: each fact in it stands on the page.
fail: a fact is wrong, or an important one is missing.
unknown: you can't tell from this page.
Style and length don't count. Give the reason first, then the grade."""
```

**What it does:** it asks one question and says what each grade means. **Why:** "Is this a good answer?" can mean anything.
**Without the line on style:** long and warm may win again.

### 4. Ask the judge

```python
def judge(card, message):
    """One grade from the model. The card is its system message, and the form is fixed."""
    model = StandInModel(lambda talk: call_tool("Grade", **verdict(talk.rules, talk.question)))
    form = model.with_structured_output(Grade)
    return form.invoke([("system", card), ("user", message)]).grade
```

`with_structured_output(Grade)` makes the model fill in the form. The card is the system message.

**What it does:** one call for each answer, each one new. **Why:** he must not see the answer before.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. Ask the judge**

```python
def judge(card, message):
    """One grade from the model. The card is its instruction, and the form is fixed."""
    model = StandInModel(lambda talk: say(json.dumps(verdict(talk.rules, talk.question))))
    agent = Agent(name="judge", model=model, instruction=card, output_schema=Grade)
    events = run(new_runner(agent), message)
    return Grade.model_validate_json(final_text(events)).grade
```

`output_schema=Grade` makes the model fill in the form. The card is the instruction. The answer comes as JSON text.

**What is different**

Only `judge`. LangChain gives the model a form with `with_structured_output`, ADK with `output_schema`. The card, the
page and both counts are the same.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
