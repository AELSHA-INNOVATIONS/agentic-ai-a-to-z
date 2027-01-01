# Lesson 11: When is the agent finished?

- **Your path:** Google ADK
- **You will build:** two brakes for the agent loop, and a clean hand-over to a person.
- **Time:** 15 minutes
- **You need:** lesson 10 (the loop). You can read simple Python.

Sam asks Stella, the AI agent of a small lamp shop, about order A71, which does not exist. Her tool says "error", she asks
again, and again. Only the fuse of this exercise stops her after 50 calls. You give her brakes of her own.

## Steps

1. Run `start.py` and look at the number of model calls.
2. **TODO 1:** Set a limit of 8 model calls in one run.
3. **TODO 2:** Stop when the same call brings the same result for the third time.
   In the film, the brake acts when the same call brings the same result for the second time. Here you stop after three
   calls.
4. **TODO 3:** Hand the case to a person, with a note about what was tried.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 11 adk --run            run your start.py
python check.py 11 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 11: When is the agent finished?

Sam: Where is A17?
Stella: It was delivered on Monday.
   model calls: 2

Sam: Where is A71?
Stella: I can't find this order. A colleague will take over.
   model calls: 3

Sam: My lamp is lost, try every number.
Stella: I can't find this order. A colleague will take over.
   model calls: 8

Notes on the desk of a colleague: 2
```

## Hints

<details><summary>Hint for TODO 1</summary>

One line of `talk` with role `"assistant"` is one model call that has happened. `sum(...)` can count them.
</details>

<details><summary>Hint for TODO 2</summary>

`seen.count(one)` says how often one text stands in the list. Use `any(...)` over all texts in `seen`.
</details>

## Go further

Let `way_out` also return "slow" when the tool results together have more than 500 letters. Which other limit would you
want for a real agent?

## What this shows, and what it doesn't

It shows that the end of a loop can be decided by your code. A script plays the model and repeats on purpose. A real model
may not repeat itself word for word, and that is why the limit on the number of calls is needed too.

**With a real model:** it often asks for the order number and does not try on. Then your brakes are never needed, and a line says so.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. What has happened so far

```python
def way_out(talk) -> str:
    """Why the loop should end now. An empty text means: go on."""
    calls = [call for line in talk for call in line.calls]
    results = [line.result for line in talk if line.role == "tool"]
    seen = [f"{name}({args}) -> {result}" for (name, args), result in zip(calls, results)]
```

**What it does:** it writes one text for each call together with its result. **Why:** "no progress" means the same request
and the same answer. **Without the result in it:** a second look at a parcel that has moved would count as a repeat.

### 2. The two brakes

```python
    # A limit is the last safety net: it works also when nothing repeats.
    if sum(line.role == "assistant" for line in talk) >= 8:
        return "limit"
    # Same call and same result, three times: a fourth try will not teach her anything new.
    if any(seen.count(one) >= 3 for one in seen):
        return "stuck"
```

**What it does:** the first brake counts model calls, the second one finds repeats. **Why both:** a model that asks
something new each time never repeats. **Without them:** somebody pays for 50 calls, or for many more.

### 3. A person takes over

```python
def hand_over(talk) -> str:
    """The polite end: a note for a colleague, and one sentence for the customer."""
    # The colleague must not start from zero, so the note says what was asked and what was tried.
    DESK.append({"question": talk.question, "tried": [call for line in talk for call in line.calls]})
    return "I can't find this order. A colleague will take over."
```

**What it does:** it puts a note on the desk and tells Sam the truth. **Why:** a stop is not an answer. **Without the note:**
a colleague has to ask Sam everything again.

### 4. Where the brake sits

```python
def guard(callback_context, llm_request):
    """Runs before each model call. If it returns an answer, the model is not called."""
    talk = read_talk(llm_request)
    if way_out(talk):
        return LlmResponse(content=types.ModelContent(hand_over(talk)))
    return None
```
```python
# before_model_callback is the place where ADK lets your code look, before the next model call.
stella = Agent(name="stella", model=llm, instruction="You are Stella of a lamp shop. A17 and A71 are order numbers.",
               tools=[get_order], before_model_callback=guard)
```

**What it does:** before each model call, ADK asks this function. If it returns an answer, the model is not called.
**Why here:** you don't draw the loop, so you watch its door. **Without it:** the loop goes on until the model stops.

</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. Where the brake sits**

```python
def guard(state: MessagesState) -> str:
    """Sits on the arrow back: go to the model again, or leave the loop?"""
    return "hand_over" if way_out(read_talk(state["messages"])) else "model"
```
```python
# The arrow back has a question on it now: your two brakes answer it.
builder.add_conditional_edges("tools", guard, ["model", "hand_over"])
builder.add_edge("hand_over", END)
```

**What it does:** after each tool, this function chooses the next box. **Why here:** the result is in, and the next model
call has not happened yet. **Without it:** the arrow back goes to the model every time.

**What is different**

LangGraph puts the brake on an arrow that you draw yourself, and the way out is a box of its own. ADK puts it into a
function that runs before each model call. Both frameworks also have a general limit of their own. It ends the run with an
error, so your own brakes should work first.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
