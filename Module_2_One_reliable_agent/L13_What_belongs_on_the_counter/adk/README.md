# Lesson 13: What belongs on the counter?

- **Your path:** Google ADK
- **You will build:** a printout of all that the model reads, and a filter for old rule pages.
- **Time:** 15 minutes
- **You need:** lessons 10 and 11. You can read simple Python.

Sam got his lamp 20 days ago and wants to return it. Stella, the AI agent of a small lamp shop, says no. The shop allows 30
days. You look at everything that she reads before she answers.

## Steps

1. Run `start.py`. Stella says that returns are only possible within 14 days.
2. **TODO 1:** Let only the pages that are valid today reach her.
3. **TODO 2:** Print what the model reads, before each call. Your printout need not look exactly like ours.
4. Run the checks, then read the printout line by line.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 13 adk --run            run your start.py
python check.py 13 adk                  check your work
```

## What you should see

When both TODOs are done:

```
Lesson 13: What belongs on the counter?

Sam: My lamp came 20 days ago. It is unused. Can I return it?

SYSTEM    | You are Stella of the lamp shop. Never guess a rule. Look it up with search_rules.

You are an agent. Your internal name is "stella".
TOOL      | search_rules
user      | My lamp came 20 days ago. It is unused. Can I return it?

SYSTEM    | You are Stella of the lamp shop. Never guess a rule. Look it up with search_rules.

You are an agent. Your internal name is "stella".
TOOL      | search_rules
user      | My lamp came 20 days ago. It is unused. Can I return it?
assistant | [('search_rules', {'query': 'return unused lamp'})]
tool      | {'result': '(valid 2027-01-01 to 9999-12-31) Unused lamps: return within 30 days.'}

Stella: Yes, you can. Unused lamps can come back within 30 days.
```

## Hints

<details><summary>Hint for TODO 1</summary>

Dates written as `2027-03-10` can be compared as text. Python allows `a <= b <= c` in one line.
</details>

<details><summary>Hint for TODO 2</summary>

`talk.tools` is a list of names. Each line of `talk` has `.role` (who it is from), and `.text`, `.calls` (the tools that
the model asks for) or `.result` (what a tool gave back).
</details>

## Go further

Take the filter out again and put the new page first in `PAGES`. The answer is right. Why is that no repair?

## What this shows, and what it doesn't

It shows how to see what a model is given, and how code can remove an outdated page. A script plays the model and takes the
first number it reads. A real model could pick either page, so it may be right on one day and wrong on the next.

**With a real model:** you see two runs: first with the search as it was, then with your code. The answer may be right both times. What your code changes is what reaches the model.
It may add conditions that no rule of the shop names, such as the original box.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The dates decide

```python
def search_rules(query: str) -> str:
    """Find the pages of the shop rules that fit a question."""
    # An old page does not look old to a model. Code can read the dates, so code takes it away.
    pages = [page for page in PAGES if page["from"] <= TODAY <= page["until"]]
    return " | ".join(page_line(page) for page in pages)
```

**What it does:** it returns only pages that are valid today. **Why in code:** a date comparison is always the same.
**Without it:** the old page and the new page lie side by side, and the model has to guess.

### 2. A look at the counter

```python
def show_counter(callback_context, llm_request):
    """Runs before each model call, and sees exactly what the model is about to read."""
    talk = read_talk(llm_request)
    # What you don't see, you can't repair. Print the whole counter, not only the question.
    print("\nSYSTEM    |", talk.rules)
    for name in talk.tools:
        print("TOOL      |", name)
    for line in talk:
        print(f"{line.role:10}|", line.text or line.calls)
    return None                       # None means: now call the model
```

**What it does:** `before_model_callback` runs your function before each model call. `None` means: go on.

**Why:** the model sees more than the question. **Without it:** you repair the prompt although a page was wrong.

### 3. Hanging it in

```python
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[search_rules],
               before_model_callback=show_counter)
```

**What it does:** it connects rules, tool and your printout to the agent. **Why here:** then no call can pass unseen.
**Without this line:** your function exists, and nothing calls it.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**2. A look at the counter**

```python
def show_counter(request, handler):
    """Runs before each model call, and sees exactly what the model is about to read."""
    talk = read_talk(request.messages)
    # What you don't see, you can't repair. Print the whole counter, not only the question.
    print("\nSYSTEM    |", request.system_message.text)
    for tool in request.tools:
        print("TOOL      |", tool.name)
    for line in talk:
        print(f"{line.role:10}|", line.text or line.calls)
    return handler(request)
```

**What it does:** `wrap_model_call` runs your function around each model call, and `handler` makes the call.

**3. Hanging it in**

```python
stella = create_agent(llm, tools=[search_rules], system_prompt=RULES, middleware=[show_counter])
```

**What is different**

In LangChain (it runs on LangGraph) a middleware wraps the model call, so you can also change the request. In ADK a callback
looks at the request before the call. Compare the two printouts: ADK adds a line of its own to your house rules.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
