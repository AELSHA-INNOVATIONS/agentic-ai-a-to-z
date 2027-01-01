# Special: OpenTelemetry for your agent

- **Your path:** Google ADK
- **You will build:** one trace through two programs, and a repair that the trace points to.
- **Time:** 20 minutes
- **You need:** nothing more. The package `opentelemetry-sdk` came with the install of your path.

Sam asks where his parcel is. The answer is right, but he waits almost sixteen seconds. Stella's program and the parcel
desk each write their own spans, and nobody can see which belong together.

## Steps

1. Run `start.py`. Two trees, for one case.
2. **TODO 1:** Put the trace number into the message.
3. **TODO 2:** Let the parcel desk read it.
4. **TODO 3:** Write the outcome on the outer span.
5. **TODO 4:** Follow the longest branch, and repair what you find. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py S05 adk --run            run your start.py
python check.py S05 adk                  check your work
```

## What you should see

When all four TODOs are done:

```
Special 5: OpenTelemetry for your agent

A tree, from the program lamp-shop:
  invoke_agent stella                 5.7 s
    chat example-model                1.3 s
    chat example-model                1.3 s
    execute_tool track_parcel         1.8 s
      parcel desk: track_parcel       1.4 s
        ask new-register              1.4 s
    chat example-model                1.3 s

Traces for one case: 1
Outcome on the outer span: solved
```

The seconds come from a clock of our own, so they are the same on every computer, and nothing really waits.

## Hints

<details><summary>Hint for TODO 1 and 2</summary><ol><li><code>inject(message)</code> writes into a dict.</li><li><code>extract(message)</code> reads from it, and gives back a context.</li></ol></details>
<details><summary>Hint for TODO 4</summary>Which spans say ERROR, and which list makes the desk try them?</details>

## Go further

Make Stella's answer contain "colleague". What does the outer span say now? Then put a span around `get_order`, too.

## What this shows, and what it doesn't

It shows how one number joins the spans of two programs. Here both run in one Python process: the desk gets only the
message, without MCP and without network. The spans stay in memory, so there is no collector. The newest MCP library passed
the number on by itself when the video was made; here you do it by hand, to see it. ADK can also write spans of its own.
We don't switch that on, so both paths show the same tree. A script plays the model.

**With a real model:** the seconds still come from our own clock. Your model may need fewer calls, so a line can be missing. The trace still joins both programs.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The number goes out

```python
def track_parcel(order_id: str) -> str:
    """Ask the parcel desk, a second program, where a parcel is."""
    with timed(SHOP, "execute_tool track_parcel"):
        message = {"method": "tools/call", "name": "track_parcel", "order_id": order_id}
        inject(message)                  # adds "traceparent": the number of the trace and of this span
        return send(desk_handle, message)
```

**What it does:** the message carries the trace and the span that calls. **Why:** the other program can't see our memory.

### 2. The number comes in

```python
def desk_handle(message):
    """This runs in the parcel desk. All that it knows stands in the message."""
    context = extract(message)           # reads "traceparent", if it is there
    with timed(DESK, "parcel desk: track_parcel", context):
        for name in REGISTERS:
            found = ask_register(name)
            if found:
                return found
    return "No register answers."
```

**What it does:** the desk hangs its span under ours. **Without it:** its span is the start of a new tree.

### 3. One case, one outer span

```python
def answer(question):
    """One case of Sam, inside one outer span."""
    start_again()
    with timed(SHOP, "invoke_agent stella") as span:
        span.set_attribute("shop.customer", CUSTOMER)
        said = final_text(run(new_runner(stella), question))
        span.set_attribute("shop.outcome", outcome(said))
    return said
```

**What it does:** everything of this case hangs under one span, with a customer number and the outcome.
**Why the outcome:** no library can know whether the case was solved.
Here `outcome` (in `shared.py`) says "to a person" if the answer has the word "colleague", and "solved" if not.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**3. One case, one outer span**

```python
def answer(question):
    """One case of Sam, inside one outer span."""
    start_again()
    with timed(SHOP, "invoke_agent stella") as span:
        span.set_attribute("shop.customer", CUSTOMER)
        said = stella.invoke({"messages": [("user", question)]})["messages"][-1].text
        span.set_attribute("shop.outcome", outcome(said))
    return said
```

**What is different**

Only the lines that build and ask Stella. The number travels with the same two calls, `inject` and `extract`, in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
