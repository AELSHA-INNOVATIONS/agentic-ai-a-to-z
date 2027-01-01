# Lesson 19: From "we need an agent" to a clear job

- **You will build:** a one-page brief for a job that you know, with a small program that looks for gaps in it.
- **Time:** 20 minutes
- **You need:** lesson 1 (agent or fixed steps). You only fill in texts, almost no code.

Emily, the owner of a small lamp shop, asks for an AI agent by Friday. Before anybody writes code, six questions need an
answer: job, success, damage, reach, limits, and person.

## Steps

1. Run `start.py`. Six lines are empty. Read Emily's page at the top of the file.
2. **TODO 1:** Choose a job that you know. Fill in job, damage and reach.
3. **TODO 2:** Write success as two numbers.
4. **TODO 3:** Write the limits and the person.
5. **TODO 4:** Write three cases, with the verdict that your page gives for each. Then run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 19 --run      run your start.py
python check.py 19            check your work
```

## What you should see

With our page for a dog-walking service. Yours will look different:

```
Lesson 19: Six lines before any code

Your page:
   Job     : The dog had a walk and is home again.
   Success : 20 of 20 booked walks done each week, 0 dogs lost
   Damage  : A late walk is forgiven. A lost dog may never come back.
   Reach   : A key to the front door, not to the safe.
   Limits  : 1 hour for each walk, 3 dogs at most
   Person  : The dog is ill: the walker calls the owner.

Three cases:
   Rex pulls toward a busy road.  ->  she does it
   Luna is limping.  ->  a person decides
   A neighbor asks for the key.  ->  she does not do it

No gaps found.
This program cannot judge if your plan is wise. Show the page to a person.
```

"She" is your agent. Each verdict comes from a line of the page: limping is close to "ill", so a person decides. A key for
the neighbor is outside of "Reach", so she does not do it.

## Hints

<details><summary>Hint for TODO 2</summary>

Emily's numbers are "9 of 10 cases without a person" and "0 wrong refunds". The first asks for action, the second asks for
care. The check knows that your second number holds back if it has `0`, `no`, `at most` or `never` in it.
</details>

<details><summary>Hint for TODO 4</summary>

Take one easy case, one hard case, and one that must never happen. A verdict is one of the three texts in `VERDICTS`.
</details>

## Go further

Give your page and your three cases, without the verdicts, to another person. Do you reach the same verdicts? If not, which
line is not clear?

## What this shows, and what it doesn't

It shows which lines are empty, too vague by a short word list, or without a number. It cannot judge if your plan is wise,
and a vague idea in other words passes.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. An example page

```python
EMILY = {
    "job": "Answer order questions, prepare refunds. All other letters go to a person.",
    "success": ["9 of 10 cases without a person", "0 wrong refunds"],
    "damage": "A wrong date can be corrected. Paid money hardly comes back.",
    "reach": "Reads orders and shop rules. Changes only refunds.",
    "limits": "8 steps for each run, 60 seconds, 5 cents",
    "person": "Above 50 dollars Emily decides. Ben takes the hard cases.",
}
```

**What it does:** it keeps the six lines as six texts, and success as a list of two. **Why:** a program can then look at
each line by itself. **Without it:** one long text hides the line that is missing.

### 2. Words that cannot be tested

```python
def vague_words(text):
    """The words in a line that two people would read in two ways."""
    return [word for word in VAGUE if re.search(rf"\b{word}\b", text, re.I)]
```

**What it does:** it looks for words such as "careful". **Why:** two testers would not agree on what "careful" means.
**Without it:** "the agent should be helpful and careful" looks like a finished line.

### 3. Two numbers for success

```python
        if line == "success":
            if len(value) != 2 or not re.search(r"\d", value[0]):
                found.append((line, "the first part needs a number that pushes"))
            elif not re.search(r"\b0\b|\bno\b|at most|no more than|never", value[1], re.I):
                found.append((line, "the second part needs a number that holds back, such as 0 wrong refunds"))
```

**What it does:** the first part needs a number, the second one must hold it back. **Why:** one number alone can be reached
the wrong way, for example by paying every refund. **Without it:** a bad agent looks like a good one.

### 4. Cases and verdicts

```python
def case_gaps(cases):
    """Three different cases, and each one has one verdict."""
    if len({case.strip() for case, _ in cases if case.strip()}) != 3:
        return ["write three different cases"]
    return [f"'{case}' needs one of these verdicts: {', '.join(VERDICTS)}"
            for case, verdict in cases if verdict not in VERDICTS]
```

**What it does:** it wants three different cases, each with one of three verdicts. **Why:** a page is clear when a case has
one answer. **Without it:** you find out on the first real day that the page says nothing about it.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
