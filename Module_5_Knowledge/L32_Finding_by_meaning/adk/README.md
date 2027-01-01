# Lesson 32: Finding by meaning

- **Your path:** Google ADK
- **You will build:** a search that finds a shop page by meaning, and an answer that names its page.
- **Time:** 20 minutes
- **You need:** lesson 10 (an agent with a tool).

Sam's bulb is dead after 14 months. The answer is on page 7 of the warranty rules, but Stella, the agent of the lamp
shop, has no search. So she guesses.

## Steps

1. Run `start.py`. Stella says "Usually one year." She has not read any page.
2. **TODO 1:** Sort the pages by their nearness to the question.
3. **TODO 2:** Bring the text of the best page together with its name.
4. **TODO 3:** A near page can still lack the answer. Then say so.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 32 adk --run            run your start.py
python check.py 32 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 32: Stella gets a pantry

Sam: My bulb is dead after 14 months. Is that covered?
   0.99  warranty, page 7
   0.25  returns, page 4
   0.14  delivery, page 2
Stella: 2 years. Source: warranty, page 7.

Sam: The glass shade of my lamp is cracked. Can I buy a new one?
   0.99  warranty, page 7
   0.40  returns, page 4
   0.17  delivery, page 2
Stella: No page says that.
```

## Hints

<details><summary>Hint for TODO 1</summary>

`sorted(PAGES, key=..., reverse=True)` gives the names. The key is a small function: from a name to
`nearness(question numbers, page numbers)`.
</details>

<details><summary>Hint for TODO 3</summary>

The model is told to write `NOT ON THE PAGE` when the page does not help. You need one `if`, with `in`.
</details>

## Go further

Add a fourth page about gift cards to `shared.py`, with your own three numbers. Is it far from the bulb question?

## What this shows, and what it doesn't

The numbers are made by hand, three for each text. A real system gets hundreds of numbers from an embedding model, so no
model is downloaded here. The model that reads the page is a small script. `FOUND` is one list for the whole program: a
service with many customers keeps it in the state of each run.

**With a real model:** it writes its own search words, and our invented numbers were not made for them. The search can find
another page. If it forgets to write `NOT ON THE PAGE`, your code names a source that does not answer.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Nearness

```python
def nearness(a: list, b: list) -> float:
    """1.0 means: both lists of numbers point the same way."""
    return sum(x * y for x, y in zip(a, b)) / (hypot(*a) * hypot(*b))
```

**What it does:** it compares the direction of two lists of numbers. **Why:** texts about the same matter get numbers that
point the same way. **Without it:** you can only search for equal words, and the page never says "dead".

### 2. All pages, the nearest first

```python
def ranking(question: str) -> list:
    """The names of all pages, the nearest first."""
    q = embed(question)
    # Meaning, not words: the page never says "dead" or "covered", and still comes first.
    return sorted(PAGES, key=lambda name: nearness(q, embed(PAGES[name])), reverse=True)
```

**What it does:** it sorts the page names by nearness. **Why sorted and not only the best:** you can look at the whole list
and see how close the others are. **Without it:** the first page in the file wins, whatever the question.

### 3. Text and name travel together

```python
def search_rules(query: str) -> dict:
    """Find the page of the shop rules nearest to a question."""
    name = ranking(query)[0]
    # The name travels with the text, so that the answer can say where it comes from.
    found = {"page": name, "text": PAGES[name]}
    FOUND.append(found)
    return found
```

**What it does:** it is the tool of the agent. It returns the best page. **Why with the name:** the answer can then point to
a place that a person can open. **Without it:** nobody can check the answer.

### 4. The agent

```python
# A real model gets these rules. The script does not need them.
RULES = ("Answer only from the page you found, in one sentence. If the page does not answer the question, write "
         "exactly NOT ON THE PAGE and nothing else.")
stella = Agent(name="stella", model=llm, tools=[search_rules], instruction=RULES)
runner = new_runner(stella)


def read(question: str) -> str:
    """One question in its own session. Returns what the model read on the page."""
    return final_text(run(runner, question, session_id=str(uuid4())))
```

`Agent` gets the search as its only tool. Every question runs in a new session.

**What it does:** it connects the model and the search. **Why:** the page is ordinary text that the model gets to read.
**Without it:** the model has only what it already knows.

### 5. Near is not the same as true

```python
def ask(question: str) -> str:
    """The answer for the customer, with its source."""
    FOUND.clear()
    reply = read(question)
    if not FOUND or not FOUND[-1]:
        return reply
    # The nearest page is not always a page with the answer. Then there is no source to name.
    if "NOT ON THE PAGE" in reply:
        return NOTHING
    return f"{reply} Source: {FOUND[-1]['page']}."
```

**What it does:** it adds the source only if the page really answered. **Why in code:** a search always brings something,
also for a question that no page answers. **Without it:** Stella names a page that says nothing about the shade.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. The agent**

```python
# A real model gets these rules. The script does not need them.
RULES = ("Answer only from the page you found, in one sentence. If the page does not answer the question, write "
         "exactly NOT ON THE PAGE and nothing else.")
stella = create_agent(llm, tools=[search_rules], system_prompt=RULES)


def read(question: str) -> str:
    """One question, one run. Returns what the model read on the page."""
    return stella.invoke({"messages": [("user", question)]})["messages"][-1].text
```

`create_agent` gets the search as its only tool. The last message of the run is the answer.

**What is different**

Both frameworks take a plain Python function as a tool and read its name and first line. LangGraph gives back a list of
messages, and the last one is the answer. ADK gives back a list of events, and we take the last text from them.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
