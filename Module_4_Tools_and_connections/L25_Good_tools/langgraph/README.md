# Lesson 25: Good tools

- **Your path:** LangGraph
- **You will build:** two tool labels that a model can tell apart, a small result, and an error that says what to do.
- **Time:** 15 minutes
- **You need:** lesson 9 (tool calls) and lesson 10 (your first agent).

Stella, the AI agent of a small lamp shop, has two parcel tools with nearly the same label. Sam asks where his parcel is, and
she reads him the general delivery rules.

## Steps

1. Run `start.py`. How many of the ten picks are right?
2. **TODO 1:** Rewrite both labels: one job, and when not to use the tool.
3. **TODO 2:** Return only the status and the day, not the whole record.
4. **TODO 3:** Give an unknown number a hint for the next step.
5. Run the checks. They ask ten more questions that you have not seen.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 25 langgraph --run      run your start.py
python check.py 25 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 25: Good tools

   right  Where is my parcel A17?                       get_parcel_status
   right  How long does delivery usually take?          get_delivery_rules
   right  Has A17 arrived?                              get_parcel_status
   right  Which countries do you ship to?               get_delivery_rules
   right  Who signed for my order A17?                  get_parcel_status
   right  Do you deliver on weekends, as a rule?        get_delivery_rules
   right  What is the status of B20?                    get_parcel_status
   right  How many days does shipping normally take?    get_delivery_rules
   right  Is B20 coming today?                          get_parcel_status
   right  What are your delivery rules?                 get_delivery_rules

Right picks before: 5 of 10. After: 10 of 10.
Result for A17: {'status': 'delivered', 'day': 'Monday'}
Sam types A71: No parcel A71. Ask Sam for the order number.
```

## Hints

<details><summary>Hint for TODO 1</summary>

A tool for one parcel is about *my* parcel and *where* it is *now*. The other one is about what happens *in general*, and
*usually*. The stand-in only compares words, so use words like these.
</details>

<details><summary>Hint for TODO 3</summary>

Return `{"hint": "..."}`. Write it for the model: what is wrong, and what to do now.
</details>

## Go further

Add an eleventh question of your own. Do your labels still pick right?

## What this shows, and what it doesn't

It shows that the label is what the choice is made from. The stand-in chooses by comparing a few words of the question with
your labels, and words after "not for" count against that tool. A real model chooses in another way, so with a real model you have to measure, too.

**With a real model:** Stella is told that A71 is a parcel number. It picks a tool by understanding your label. The score "before"
still comes from the script.
The hint "Ask Sam for the order number" is meant for Stella. A small model may repeat it to Sam, word for word.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. One job, and a "not for" line

```python
def get_delivery_rules() -> str:
    """General delivery rules: how long it usually takes, which countries we ship to. Not for one parcel."""
    return "Delivery takes 3 to 5 working days."
```

**What it does:** the text in quotes is the label that the framework sends to the model. **Why "Not for":** two tools that
sound alike need a border. **Without it:** the choice between them is a guess.

### 2. The second label

```python
def get_parcel_status(order_id: str) -> dict:
    """Where one parcel is now, and who signed for it. Not for general delivery rules."""
    record = PARCELS.get(order_id)
```

**What it does:** it says for which case this tool is the right one, in words that customers use. **Why:** the model sees
the label, not your code.

### 3. A small answer

```python
    if record is not None:
        # Only what Sam needs. The driver and the depot stay with the parcel company.
        return {"status": record["status"], "day": record["day"]}
```

**What it does:** two fields leave the tool. **Why:** every field fills the context and can be repeated to the customer.
**Without it:** Sam reads the name of the driver.

### 4. An error that says what next

```python
    # A hint says what to do next. An empty answer or a crash says nothing.
    return {"hint": f"No parcel {order_id}. Ask Sam for the order number."}
```

**What it does:** an unknown number gives one clear sentence. **With an empty result:** the model has nothing to work with,
and may invent an answer.

### 5. Which tool was picked?

```python
    messages = stella.invoke({"messages": [("user", question)]})["messages"]
    picked = next((call["name"] for m in messages if m.type == "ai" for call in m.tool_calls), "no tool")
```

**What it does:** it reads the tool call from the run. **Why:** you can only improve what you count.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**5. Which tool was picked?**

```python
    events = run(new_runner(stella), question)
    picked = next((call.name for event in events for call in event.get_function_calls()), "no tool")
```

**What is different**

Both frameworks take the label from the docstring of a plain function, so your labels work in both. LangGraph gives you a
list of messages with `tool_calls`. ADK gives you events with `get_function_calls()`.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
