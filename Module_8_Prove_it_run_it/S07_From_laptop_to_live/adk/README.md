# Special: From laptop to live

- **Your path:** Google ADK
- **You will build:** a substitute model, an honest sentence, a waiting room, and a health check that stays calm.
- **Time:** 25 minutes
- **You need:** lesson 10 (an agent). The video "From laptop to live" tells the story.

It is night. The provider of the model falls silent, and a hundred customers arrive at once. Emily is asleep. What
does Stella say to them?

## Steps

1. Run `start.py`. Ninety errors, and ninety again.
2. **TODO 1:** Put a substitute behind the first model.
3. **TODO 2:** Nobody answers? A sentence that a person wrote, and the question is saved.
4. **TODO 3:** Ten seats and forty places to wait.
5. **TODO 4:** "Alive" does not ask the model. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py S07 adk --run            run your start.py
python check.py S07 adk                  check your work
```

## What you should see

When all four TODOs are done:

```
Special: From laptop to live

100 customers, no protection: 10 answers, 0 honest sentences, 90 errors
100 customers, your Stella:   50 answers, 50 honest sentences, 0 errors
   questions saved: 50

The first provider is silent (503).
   Sam reads: Your lamp comes on Monday.

The first line is dead.
   Sam reads: I can't answer right now. Your question is saved.

The providers are both silent.
   Sam reads: I can't answer right now. Your question is saved.
   alive? yes

A hundred customers, silent providers, and the night was boring. Wonderful.
```

**A limit of ADK.** Look at "the first line is dead". In the version that we use (2.17.1), `FallbackModel` starts the
substitute only for error numbers such as 429 or 503. A dead line has no number, so Sam gets the honest sentence and
not the substitute. It is also marked experimental. Set a time limit for each call, and try this case yourself.

## Hints

<details><summary>Hint for TODO 2</summary>

The customer must never read the text of an error. Save the question first, then answer.
</details>

<details><summary>Hint for TODO 3</summary>

A full room is a number: how many wait already. Look at it before you sit down to wait.
Two things must be given back, whatever happens: the place in the waiting room, and the seat. So you need `finally` two
times.
</details>

## Go further

Give each call a time limit. Then read the folder `deploy_to_read`: a container file and a Terraform file.
The Terraform syntax is checked, the container file is only compared with Docker's page, and neither was deployed by us.
Look for: the health address `/live`, ten requests at once, and a key that comes from a secret store. Before a build,
copy `dockerignore.example` to a file named `.dockerignore`, as the Dockerfile says, or your `.env` goes into the box.

## What this shows, and what it doesn't

The patterns are real. The providers are played: they take ten calls at once, a case lasts a moment, and "silent" is
an exception, not a cut network. Real providers count calls and tokens in each minute, and a substitute of another
company may see customer data. The saved questions live in memory here; in real life they go into a database.

**With a real model:** nothing changes: this task plays its own providers, so no real call is made.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The substitute

```python
def chosen_model():
    """The model of Stella."""
    return FallbackModel(models=[first, substitute])      # experimental in ADK 2.17.1
```

`FallbackModel` tries the models one after the other.

**What it does:** a second model answers. **Why:** one provider will be silent some day. **Without it:** no answer.

### 2. The honest sentence

```python
def nobody_there(callback_context, llm_request, error):
    """Called when the model call failed for good."""
    SAVED.append(callback_context.user_content.parts[0].text)     # so the sentence is true
    return LlmResponse(content=types.Content(role="model", parts=[types.Part(text=SORRY)]))
```

**What it does:** it saves the question, then says so. **Why:** the promise must be true. **Without it:** Sam reads
an error, and his question is lost.

### 3. The door

```python
async def handle(question: str) -> str:
    """The door: ten cases at once, forty wait, the next one hears the truth at once."""
    if DOOR.waiting >= PLACES:
        SAVED.append(question)
        return FULL
    DOOR.waiting += 1
    try:
        await DOOR.seats.acquire()            # waits here for one of the ten seats
    finally:
        DOOR.waiting -= 1                     # also when the customer gives up
    try:
        return await asyncio.wait_for(ask_stella(question), timeout=30)
    except TimeoutError:                      # a provider that never answers must not keep the seat
        SAVED.append(question)
        return SORRY
    finally:
        DOOR.seats.release()
```

**What it does:** ten work, forty wait, the rest hear the truth at once. `finally` gives the place and the seat back,
whatever happens. **Why a limit for waiting:** a long queue is
a slow error. **Without it:** the provider refuses ninety of a hundred.

### 4. Alive

```python
def alive() -> bool:
    """The health check "alive": does this program still run?"""
    return True                               # a restart does not repair a silent provider
```

**What it does:** it says that the program runs. **Why not ask the model:** a restart does not wake a provider.
**Without it:** a silent provider makes the machine restart good programs again and again.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**1. The substitute**

```python
def protections() -> list:
    """What stands around the model call. The first in the list is the outer one."""
    return [ModelFallbackMiddleware(substitute),
            ModelRetryMiddleware(max_retries=2, on_failure="error", initial_delay=0.01)]
```

The fallback stands outside, the retry inside. In the version that we use, the default `on_failure="continue"` hands
the text of the error back as the answer, so we say `"error"`.

**2. The honest sentence**

```python
    try:
        out = await stella.ainvoke({"messages": [("user", question)]})
        return out["messages"][-1].text
    except Exception:                         # both providers failed
        SAVED.append(question)                # so the sentence is true
        return SORRY
```

**What is different**

LangGraph protects the model call with two middlewares, and we catch the last error around the run. ADK has one model
that holds both, and a callback for the last error. They also differ in when the substitute starts: in the version that we
use, ADK needs an error number such as 429 or 503, and a dead line has none.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
