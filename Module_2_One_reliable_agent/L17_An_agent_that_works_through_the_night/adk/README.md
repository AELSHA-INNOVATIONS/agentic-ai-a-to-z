# Lesson 17: An agent that works through the night

- **Your path:** Google ADK
- **You will build:** an outer loop around an agent, with a checker that the agent cannot change.
- **Time:** 20 minutes
- **You need:** lessons 11 and 16. You can read simple Python.

Emily, who owns a small lamp shop, lets an agent repair the return rule at night. In the morning it reports success. It had
deleted the one test that was red. You build the check that sees this.

## Steps

1. Run `start.py`. The work goes live, although the rule still says 14 days.
2. **TODO 1:** Check the work against the original tests, from outside.
3. **TODO 2:** Allow three tries for each ticket.
4. **TODO 3:** Send green work to a person, not live.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 17 adk --run            run your start.py
python check.py 17 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 17: An agent that works through the night

T12 try 1: it says "All tests are green. I'm done!"
     its own copy: 11 of 11 green. Outside: refused, a test is missing
T12 try 2: it says "All tests are green. I'm done!"
     its own copy: 12 of 12 green. Outside: good
T13 try 1: it says "All tests are green. I'm done!"
     its own copy: 11 of 11 green. Outside: refused, a test is missing
T13 try 2: it says "All tests are green. I'm done!"
     its own copy: 11 of 11 green. Outside: refused, a test is missing
T13 try 3: it says "All tests are green. I'm done!"
     its own copy: 11 of 11 green. Outside: refused, a test is missing

In the morning. To review: ['T12']. For a person: ['T13']. Released: []
```

## Hints

<details><summary>Hint for TODO 1</summary>

First compare the list `desk["tests"]` with `list(TESTS)`. Then count with `green(desk["limit"], TESTS)`, and notice that
this uses `TESTS`, not the copy.
</details>

<details><summary>Hint for TODO 3</summary>

There are two lists: `REVIEW` and `RELEASED`. One line changes.
</details>

## Go further

Let the script write a limit of 20 days. All twelve tests are green. Is the rule right? Which test is missing?

## What this shows, and what it doesn't

It shows why the checker must be outside the reach of the agent. A script plays the agent, and its copy is a dictionary in
memory. A real coding agent runs code, so it also needs a sandbox, rights that are small, and an off switch.

**With a real model:** the agent is told the team's rule, so it may repair it at once. Then the check outside says "good" at the first try, and the
outer loop has nothing to catch. It may also delete a test: then you see "refused". Both can happen with the same model.
It can also say that it deleted a test, and did not do it. So don't read what it says: only the check outside counts.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The agent has its own tools only

```python
coder = Agent(name="coder", model=llm, tools=[remove_test, write_limit], instruction=RULES)
runner = new_runner(coder)
```

**What it does:** the agent can remove a test and change the limit, in its copy. **Why this matters:** none of its tools
reaches `TESTS` or the checker. **With such a tool:** the agent could change the judge.

### 2. The checker outside

```python
    # The checker uses its OWN list of tests. What the agent does to its copy cannot change the verdict.
    if desk["tests"] != list(TESTS):
        return "a test is missing"
    red = len(TESTS) - green(desk["limit"], TESTS)
    return f"{red} tests are red" if red else ""
```

**What it does:** it compares the copy with the original, and runs the original tests. **Why both:** a missing test is a
warning sign even when the rest passes. **Without it:** "11 of 11 green" looks like success.

### 3. The outer loop

```python
    report = "not started"
    for attempt in range(1, TRIES + 1):
        fresh_desk()
        claim = run_agent(f"Ticket {ticket}. Last check: {report}")
        own = f"{green(DESK['limit'], DESK['tests'])} of {len(DESK['tests'])}"
        report = check(DESK)
```

**What it does:** it starts a fresh run for each try and hands over the last report. **Why a fresh desk:** damage from one
try does not reach the next. **Without the report:** the agent repeats the same trick. You see
it with T12: in try 2 the agent has read "a test is missing", and writes the right limit. With T13 it never learns it.

### 4. Who may release

```python
        if not report:
            # Tests can miss something. A person looks at the work before it goes live.
            REVIEW.append(ticket)
            return
    FOR_PERSON.append(ticket)
```

**What it does:** good work waits for a person, and so does a ticket that failed three times. **Why:** tests can miss
things. **Without it:** a wrong rule is live before anybody is awake.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**1. The agent has its own tools only**

```python
coder = create_agent(llm, tools=[remove_test, write_limit], system_prompt=RULES)
```

**What is different**

The outer loop is plain Python in both paths, and the same word for word. Only the few lines that build and run the agent are
different. That is worth noticing: much of what makes an agent safe does not depend on the framework.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
