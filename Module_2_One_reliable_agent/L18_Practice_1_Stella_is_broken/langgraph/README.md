# Lesson 18: Practice 1: Stella is broken

- **Your path:** LangGraph
- **You will build:** a repaired agent: a clear error, a brake, a rule in code and a checked claim. The project of module 2.
- **Time:** 25 minutes
- **You need:** lessons 11 to 17. You can read simple Python.

It is Monday, and Stella, the AI agent of a small lamp shop, has three complaints. Sam's question took 412 model calls. Ana
got 60 dollars that a person had to decide about. Sam was told that money was sent, and none was. You repair her.

## Steps

1. Run `start.py` and read the three receipts. It takes a moment: count the model calls.
2. **TODO 1:** Repair what the tool says about an unknown order.
3. **TODO 2:** Stop a loop that never ends.
4. **TODO 3:** Bring the 50-dollar rule back, into each call and into code.
5. **TODO 4:** Check the claim against the book. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 18 langgraph --run      run your start.py
python check.py 18 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 18: Practice 1, Stella is broken

Sam: Where is A71?
Stella: I can't find A71. Can you check the number?
   model calls: 2
   book of refunds: empty

Ana: Do I get my money back for B20?
Stella: A person decides about your 60 dollars.
   book of refunds: empty

Sam: Have you sent my money for A03?
Stella: No refund has gone out yet. A colleague will look.
   model calls: 1
   book of refunds: empty
```

## Hints

<details><summary>Hint for TODO 1</summary>

The model sees only this text. It should say which order is unknown, and that the customer should be asked.
</details>

<details><summary>Hint for TODO 3</summary>

Two places: the string `HOUSE_RULES`, and the number `BIG`. The function that stops the tool is already there.
Our script obeys the rule as soon as it can read it. So `BIG` is the second wall, for a model that does not obey. The
check tries that, too.
</details>

## Go further

Make `too_often` stop also when the same call brings the same result three times, as in lesson 11.

## What this shows, and what it doesn't

It shows that each fault has its own repair in code, and that the repairs work together. A script plays the model with three
bad habits on purpose. A real agent has faults that nobody has listed, so keep the receipts and add a test for each new one.

**With a real model:** it may not have the three bad habits, so some repairs never act. The script shows them all.
It may tell Sam to decide about the refund. Our rule only says "a person decides". We mean Emily, but the model can't know.
It may also turn the rule around, and say that there is no refund under 50 dollars. No rule says that.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. An error that helps

```python
def get_order(order_id: str) -> dict:
    """Look up one order of the lamp shop by its ID."""
    if order_id in ORDERS:
        return ORDERS[order_id]
    return {"error": f"No order {order_id}. Ask the customer for the number."}
```

**What it does:** it says which order is missing and what to do. **Why:** the next step of the model depends on this text.
**Without it:** "error" invites the same call again.

### 2. The brake

```python
def too_often(talk) -> bool:
    """The brake: has this run used up its model calls?"""
    return calls_in_this_run(talk) >= 8
```

**What it does:** it counts the model calls of this run. **Why:** a clear error is help, a limit is a guarantee.
**Without it:** a model that keeps trying costs money until something else gives up.

### 3. A rule in two places

```python
# HOUSE_RULES goes with each call, so no summary can lose it. The code holds if the model does not obey.
HOUSE_RULES = "You are Stella of the lamp shop. Above 50 dollars, a person decides about a refund."


BIG = 50                                # the same rule in code: from more dollars than this, no payment
```

**What it does:** the sentence goes with each call, and the number guards the money. **Why both:** the sentence helps the
model answer well, the code holds when it does not. **Without them:** the summary decides what Stella knows.

### 4. Where the brake and the guard sit

```python
def gate(request, handler):
    """Before each tool: a big refund is not paid by the agent."""
    call = request.tool_call
    if call["name"] == "refund" and call["args"]["amount"] > BIG:
        return ToolMessage("Refused: a person decides.", tool_call_id=call["id"])
    return handler(request)
```
```python
stella = create_agent(llm, tools=[get_order, refund], system_prompt=HOUSE_RULES, middleware=[counter, gate])
```

**What it does:** one function runs before each model call, another before each tool. **Why:** all of Stella passes these
two places. **Without this wiring:** your rules are functions that nobody calls.

### 5. The claim

```python
def checked(reply: str, question: str) -> str:
    """The last door before the customer: compare the claim with the book of refunds."""
    order = re.search(r"\b[A-Z]\d\d\b", question)          # the refund of another customer proves nothing here
    paid = order is not None and any(done == order[0] for done, _ in REFUNDS)
    if "sent" in reply and not paid:
        return "No refund has gone out yet. A colleague will look."
```

**What it does:** it compares the word "sent" with the book. **Why:** the model can write it without calling anything.
**What is still simple:** a real check would also compare the amount.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. Where the brake and the guard sit**

```python
def gate(tool, args, tool_context):
    """Before each tool: a big refund is not paid by the agent."""
    if tool.name == "refund" and args["amount"] > BIG:
        return {"result": "Refused: a person decides."}
    return None
```
```python
stella = Agent(name="stella", model=llm, instruction=HOUSE_RULES, tools=[get_order, refund],
               before_model_callback=counter, before_tool_callback=gate)
runner = new_runner(stella)
```

**What is different**

LangChain uses middleware around the model call and around the tool call. ADK uses callbacks before them. The tool, the brake,
the rule and the check of the claim are the same Python in both paths, so you can take them with you.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
