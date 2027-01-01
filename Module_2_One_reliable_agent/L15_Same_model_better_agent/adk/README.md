# Lesson 15: Same model, better agent

- **Your path:** Google ADK
- **You will build:** a check in code that holds back a reply without the order number.
- **Time:** 20 minutes
- **You need:** lessons 11 and 13. You can read simple Python.

Sam has two orders and asks, "Has my order arrived?" Stella, the AI agent of a small lamp shop, answers that it was
delivered on Monday, and does not say which one. You leave the model and the prompt as they are.

## Steps

1. Run `start.py`. The reply that Sam gets has no order number.
2. **TODO 1:** Write the rule: each looked-up order number must be in the reply.
3. **TODO 2:** Hold back a draft that breaks the rule, and send it back with the reason.
4. **TODO 3:** Stop after 8 model calls, and let a person take over.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 15 adk --run            run your start.py
python check.py 15 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 15: Same model, better agent

Sam (he has two orders): Has my order arrived?
   held back: Your order was delivered on Monday.
   reason:    Write your whole answer again, and name the order number that you looked up.
Sam gets: Your order A17 was delivered on Monday.
Model calls: 3
```

The three calls: the model asks for the tool, writes the first draft, and writes the better one.

## Hints

<details><summary>Hint for TODO 1</summary>

`log` is a list of pairs: the name of the tool and its arguments. `any(... for _, args in log)` looks at each pair.
</details>

<details><summary>Hint for TODO 2</summary>

Build a `types.FunctionCall` with the name `"send_back"`, put it into a `types.Part`, and that into the `LlmResponse`.
</details>

## Go further

Write a second rule: the reply must not promise a day that is not in the order. How exact can this rule be?

## What this shows, and what it doesn't

It shows how a rule in code makes replies better with the same model. It checks that the number is there, not that the
sentence is true. A script plays the model; a real model may need other words for the reason.

**With a real model:** Stella gets two facts: the customer is Sam, and his newest order is A17. It often names A17 at once. Then your
check holds nothing back, and a line says so.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The rule

```python
def number_missing(reply: str, log: list) -> bool:
    """True if an order number that was looked up is not in the reply."""
    # An exact rule needs no model: code can see whether "A17" stands in a text.
    return any(args["order_id"] not in reply for _, args in log)
```

**What it does:** it compares the reply with what was looked up. **Why code:** this is exact, fast and the same each time.
**Without the log:** the rule would not know which number should be there.

### 2. Hold it back, with a reason

```python
def send_back(reason: str) -> str:
    """The check in code sends a draft back. The reason says what is missing."""
    return reason
```
```python
    # In ADK the hook can put a tool call in the place of the draft. Then the model is asked again.
    HELD.append(draft)
    again = types.FunctionCall(id=uuid4().hex, name="send_back", args={"reason": REASON})
    # Gemini signs its own tool calls. This word tells Gemini that the call comes from our code.
    part = types.Part(function_call=again, thought_signature=b"skip_thought_signature_validator")
    answer = LlmResponse(content=types.Content(role="model", parts=[part]))
```

**What it does:** the hook swaps the draft for a call of `send_back`. The result of that tool is the reason.

**Why a reason:** "try again" says nothing. **Without this part:** the first draft goes straight to Sam.

### 3. The limit

```python
    # A check that sends back for ever is a loop without end. After the limit, a person takes over.
    if sum(bool(event.content) and event.content.role == "model" for event in events) + 1 >= 8:
        answer = LlmResponse(content=types.ModelContent(PERSON))
```

**What it does:** after 8 calls, the reply is a hand-over. **Why:** the model may never learn it.
**Without it:** your check builds an endless loop.

### 4. Hanging it in

```python
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[get_order, send_back],
               after_model_callback=check_reply)
runner = new_runner(stella)
```

**What it does:** it puts your check between the model and Sam. **Why after the model:** there the draft exists, and Sam
has not seen it. **With streaming:** words can be on the screen before a check runs, so check first and show after.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**2. Hold it back, with a reason**

```python
    talk = read_talk(state["messages"])
    draft, log = talk[-1], [call for line in talk for call in line.calls]
    if draft.calls or not number_missing(draft.text, log):
        return None                              # a tool request, or a good reply
```
```python
    # The model gets the reason, so that the next draft can be better. Without a reason it only guesses.
    HELD.append(draft.text)
    answer = {"messages": [HumanMessage(REASON)], "jump_to": "model"}
```

**What it does:** `jump_to` sends the run back to the model, and the reason is the next message.

**4. Hanging it in**

```python
stella = create_agent(llm, tools=[get_order], system_prompt=RULES, middleware=[check_reply])
```

**What is different**

LangChain lets a hook after the model jump back with `jump_to`. ADK has no jump there, so this task turns the draft into a
tool call, and the loop of the agent does the rest. ADK can also draw such a path as a workflow graph.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
