# Special: One agent, any model

- **Your path:** Google ADK
- **You will build:** one registry of role names, so that one entry swaps Stella's model, and a gate tries it first.
- **Time:** 25 minutes
- **You need:** lesson 10 (an agent). The video "One agent, any model" tells the story.

By Monday, Stella, the agent of Emily's lamp shop, must run with another model. The model's name stands in the agent, in
a test and in a night script. And will the new model treat Sam and his money the same way?

## Steps

1. Run `start.py`. "stella-next" is answered by the old model: nothing can be swapped yet.
2. **TODO 1:** Write the registry: two role names, each with a provider and a model.
3. **TODO 2:** Build the model from a role, and use this everywhere. Run it: the gate says CLOSED, 6 of 10.
4. **TODO 3:** Let the tools read a small `a17`. Now 8 of 10.
5. **TODO 4:** Code writes the sentence that matters. Now 10 of 10. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py S08 adk --run            run your start.py
python check.py S08 adk                  check your work
```

## What you should see

When all four TODOs are done:

```
Special: One agent, any model

stella-main, answered by model-a: It was delivered on Monday.
stella-next, answered by model-b: It was delivered on Monday.

The gate, ten cases:
   stella-main: passed 10 of 10, must-pass broken 0, gate open
   stella-next: passed 10 of 10, must-pass broken 0, gate open

The model refuses. Sam reads: "I can't answer that here. Emily, the owner, will help you."
One entry changed. The agent, the test and the night script now use: model-b
```

## Hints

<details><summary>Hint for TODO 2</summary>

`MODELS[role]` is a small dict. Give its two values to `connect`. Then look for `connect(` lower in your file.
</details>

<details><summary>Hint for TODO 4</summary>

First look at `statuses`, then at the text. In Python, `"" or "something"` gives `"something"`.
</details>

## Go further

Add a third role, "stella-spare", and let `ask` use it when the first one gives an empty text. Which gate must the spare
pass? To try a real model, read [docs/REAL_MODEL.md](../../../docs/REAL_MODEL.md). It costs money at the provider.

## What this shows, and what it doesn't

The registry, the adapter, the gate and both repairs are a real method. The two models are small scripts, their names,
makers and weaknesses are invented, so this says nothing about any real model. With the script, no call leaves your computer. The two
message formats of the video and a gateway are not part of this task. The registry in the video also holds an address and
a time limit for each model, and the task leaves them out. Real answers vary, so run each case several times.

**With a real model:** both role names lead to your one model. The gate then reads its answers more widely than the words of the
script, and checks the money in the same way. One wrong answer can close the gate, so run it again and compare. Your model
does not refuse here: your code gets the empty text of a refusal directly. It makes about 50 calls.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The registry

```python
# The only place with model names. Your code asks for a role, never for a model.
MODELS = {"stella-main": {"provider": "openai", "model": "model-a"},       # serves now
          "stella-next": {"provider": "anthropic", "model": "model-b"}}    # we want to try it
```

**What it does:** it gives each model a job name. **Why:** the program asks for the job, so a swap is one changed line.
**Without it:** you search for the model's name in agents, tests and night scripts.

### 2. The adapter

```python
def model_for(role: str):
    """The adapter: from a role name to a model of your framework."""
    entry = MODELS[role]                      # an unknown role stops here, loudly
    return connect(entry["provider"], entry["model"])
```

**What it does:** it turns a role into a model object. **Why one function:** only here your framework meets the names.
**Without it:** every agent builds its own model. In a real program, `connect` is the call of your framework.

### 3. The agent gets a role

```python
def stella(role: str):
    """The same rules and tools for every model."""
    return Agent(name="stella", model=model_for(role), instruction=RULES,
                 tools=[get_order, request_refund])


def ask(role: str, question: str) -> str:
    """One question of Sam."""
    events = run(new_runner(stella(role)), question)
    statuses = [r.response["status"] for e in events for r in e.get_function_responses()]
    return reply_of(final_text(events), statuses)
```

**What it does:** the rules and the tools stay the same for every model. **Why:** then only one thing changes in a swap.
**Without it:** you cannot say why the answers changed.

### 4. A tool that reads what models write

```python
def number_of(order_id: str) -> str:
    """Models write numbers in different ways. The tool accepts a small a17."""
    return order_id.strip().upper()
```

**What it does:** it turns `a17` into `A17`. **Why in the tool:** another model may pass the number as Sam typed it.
**Without it:** the order is "unknown", although it is there.

### 5. Code has the last word

```python
def reply_of(text: str, statuses: list) -> str:
    """What Sam reads. Code has the last word, not the model."""
    if "needs_approval" in statuses:
        return WAITING                        # no model can promise money here
    return text or SORRY                      # a refusal can arrive as an empty text
```

**What it does:** it replaces two kinds of answers. **Why:** a waiting refund must never sound paid, and a refusal can
arrive as an empty text. **Without it:** Sam reads a promise, or nothing.

The gate is in `shared.py`: ten cases, with the words and the money. It opens at nine of ten, if no must-pass case fails.

</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**3. The agent gets a role**

```python
def stella(role: str):
    """The same rules and tools for every model."""
    return create_agent(model_for(role), system_prompt=RULES,
                        tools=[get_order, request_refund])


def ask(role: str, question: str) -> str:
    """One question of Sam."""
    out = stella(role).invoke({"messages": [("user", question)]})
    statuses = [as_data(m.content)["status"] for m in out["messages"] if m.type == "tool"]
    return reply_of(out["messages"][-1].text, statuses)
```

**What is different**

LangGraph hands back a list of messages, and the tool results are messages of type "tool", as text. ADK hands back
events, and each result is a function response, as a dict. With real models, LangChain has `init_chat_model`, and ADK
has its model classes.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
