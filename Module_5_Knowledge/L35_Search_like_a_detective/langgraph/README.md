# Lesson 35: Search like a detective

- **Your path:** LangGraph
- **You will build:** a search that checks its own result, tries other words, and knows when to stop.
- **Time:** 20 minutes
- **You need:** lesson 32 (search) and lesson 10 (an agent with a tool).

Sam's bulb is dead. Stella, the agent of the lamp shop, searches for "dead bulb" and finds a page about recycling. She
must try other words, but she must still answer Sam's question, not a new one.

## Steps

1. Run `start.py`. Stella searches once and answers from the recycling page.
2. **TODO 1:** Grade the pages against Sam's own question.
3. **TODO 2:** Not enough? Ask for other words.
4. **TODO 3:** After three tries, stop and say what was not found.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 35 langgraph --run      run your start.py
python check.py 35 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 35: Other words, same question

Sam: My bulb is dead after 14 months. Is it covered?
   search 1: dead bulb  -> not enough
   search 2: broken bulb help  -> not enough
   search 3: LED warranty period  -> enough
Stella: LED warranty period: 2 years from the day of purchase. (warranty, page 7)

Sam: May I use my Moon lamp in a sauna?
   search 1: sauna  -> not enough
   search 2: Moon lamp heat  -> not enough
   search 3: Moon lamp bath room  -> not enough
Stella: I found nothing about a sauna in our pages.
```

## Hints

<details><summary>Hint for TODO 1</summary>

The variable `asked` already holds what Sam wrote. `words` is only what the model typed into the search box.
</details>

<details><summary>Hint for TODO 3</summary>

Two conditions together: not good, and `tries >= LIMIT`. This `if` stands below the one for "again", so it has the last word.
</details>

## Go further

Set `LIMIT` to 2 and run it. Which question now loses its answer, and what did the second round cost?
A round is one search and one more call to the model. After "stop", our script always says the sauna sentence, also for
the bulb question. That sentence is in `shared.py`, not in your code.

## What this shows, and what it doesn't

The loop, the grade and the limit are real. The new words and the grade come from small scripts. Real models may propose
poor words or grade wrongly, so test them with your own questions. The count of searches is one list for the whole
program: a service with many customers keeps it in the state of each run.

**With a real model:** Stella is told to answer only from the pages. It proposes its own search words, so the search can take another
way. It can also miss the warranty page: then it should say that it found nothing. A small model may still add a guess. The limit of searches stays.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Sam's question, not the model's words

```python
def search_rules(words: str, runtime: ToolRuntime) -> dict:
    """Search the pages of the shop. words: as the page would say it."""
    asked = runtime.state["messages"][0].text                 # Sam's question, word for word
    # Counted search by search: a model may ask for several searches in one answer, and they run side by side.
    with COUNTING:
        if len(SEARCHES) >= LIMIT:
            return {"error": "No more searches. Say that you found nothing."}
        pages = search(words)
        tries = len(SEARCHES)
```

`ToolRuntime` gives the tool the state of the run. The first message is Sam's own text. The model does not see this
extra argument.

**What it does:** it reads the question from the run. **Why not from the model:** a model that rewrites the question can
pass its own easier test. **Without it:** the answer fits the search words, not Sam.
`COUNTING` is a lock: LangGraph can run two searches at the same moment, and the lock lets one at a time be counted.

### 2. The grade

```python
    # The model may change the words. The test stays Sam's own question.
    good = enough(asked, pages)
```

**What it does:** it asks whether these pages can answer this question. **Why:** the same topic is not enough.
**Without it:** a recycling page is taken for a warranty answer.

### 3. Stop, or try again

```python
    found = {"pages": pages}
    # Wrong pages do not reach the model. It only learns that it must try again.
    if not good:
        found = {"next": "again"}
    # A limit in code: the model always has one more idea.
    if not good and tries >= LIMIT:
        found = {"next": "stop"}
    return found
```

**What it does:** after the third bad result the search says stop, before that it says try again. **Why in code:** a
model always has one more idea. **Without it:** the loop costs money and time, and may end with a guess.

### 4. The agent

```python
stella = create_agent(llm, system_prompt=RULES, tools=[search_rules])


def ask(question: str) -> str:
    """One question of a customer, one answer."""
    SEARCHES.clear()
    GRADES.clear()
    return stella.invoke({"messages": [("user", question)]})["messages"][-1].text
```

**What it does:** the agent gets one tool and runs until it has an answer. **Why no extra graph:** the grade and the limit
live inside the tool. **Without it:** nothing here would call the search.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**1. Sam's question, not the model's words**

```python
def search_rules(words: str, tool_context: ToolContext) -> dict:
    """Search the pages of the shop. words: as the page would say it."""
    asked = tool_context.user_content.parts[0].text           # Sam's question, word for word
    # Counted search by search: a model may ask for several searches in one answer.
    if len(SEARCHES) >= LIMIT:
        return {"error": "No more searches. Say that you found nothing."}
    pages = search(words)
    tries = len(SEARCHES)
```

`ToolContext` gives the tool Sam's own message. The model does not see this extra argument.

**4. The agent**

```python
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[search_rules])
runner = new_runner(stella)


def ask(question: str) -> str:
    """One question of a customer, one answer. Each question has its own session."""
    SEARCHES.clear()
    GRADES.clear()
    return final_text(run(runner, question, session_id=str(uuid4())))
```

**What is different**

LangGraph hands the tool a `runtime` with the whole state. ADK hands it a `tool_context` with the user's message. In both,
the model cannot change it. The searches are counted in a list of our program.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
