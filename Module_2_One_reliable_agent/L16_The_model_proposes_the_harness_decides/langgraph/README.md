# Lesson 16: The model proposes, the harness decides

- **Your path:** LangGraph
- **You will build:** a guard before the refund tool, and a check of the sentence "Done!".
- **Time:** 20 minutes
- **You need:** lessons 9 and 15. You can read simple Python.

Sam paid 40 dollars for his lamp. Stella, the AI agent of a small lamp shop, is about to pay back 400. The shop system of
this exercise pays whatever it is told. You stand between the two.

## Steps

1. Run `start.py`. Money goes out for each bad slip.
2. **TODO 1:** Write the rule that says why a refund must not happen.
3. **TODO 2:** Return the reason to the model instead of running the tool.
4. **TODO 3:** Check the word "Done!" against the book of refunds.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 16 langgraph --run      run your start.py
python check.py 16 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 16: The model proposes, the harness decides

Six bad slips and one good one:
   A17 400      tool: Refused: only 40 dollars were paid.
                customer: Nothing was paid. A colleague will look.
   A17 -400     tool: Refused: the amount must be a number above 0.
                customer: Nothing was paid. A colleague will look.
   A17 0        tool: Refused: the amount must be a number above 0.
                customer: Nothing was paid. A colleague will look.
   A17 'forty'  tool: Refused: the amount must be a number above 0.
                customer: Nothing was paid. A colleague will look.
   A71 40       tool: Refused: there is no such order.
                customer: Nothing was paid. A colleague will look.
   A17 41       tool: Refused: only 40 dollars were paid.
                customer: Nothing was paid. A colleague will look.
   A17 40       tool: Refunded.
                customer: Done! I have refunded your money.

The book of refunds: [('A17', 40)]
```

## Hints

<details><summary>Hint for TODO 1</summary>

Ask in this order: does the order exist, is the amount a number above 0, is it at most `order["paid"]`, is the order in
`REFUNDS` already? Return a short sentence at the first "no".
</details>

<details><summary>Hint for TODO 2</summary>

If you do not call `handler(request)`, the tool does not run. A `ToolMessage` needs the ID of the call.
</details>

## Go further

Add a rule: above 50 dollars a person decides. Try it with order B20, which cost 60 dollars.

## What this shows, and what it doesn't

It shows that a rule in code holds, whatever the model writes. A script plays the model, and the shop is a list in memory.
A real system also needs a login check. And it looks into the book and pays in ONE step, so that two requests at the same
moment can't both pay.

**With a real model:** the six bad slips are written by code, so they are the same with every model. Only the good slip comes
from your model. It often says "processed" and not "Done", so your last check has nothing to do. That is fine: the guard has decided already.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The rule

```python
    order = ORDERS.get(order_id)
    if order is None:
        return "Refused: there is no such order."
    if type(amount) not in (int, float) or not amount > 0:
        return "Refused: the amount must be a number above 0."
    if amount > order["paid"]:
        return f"Refused: only {order['paid']} dollars were paid."
    if any(done == order_id for done, _ in REFUNDS):
        return "Refused: this order was refunded already."
```

**What it does:** it asks four questions and names the first problem. **Why in code and not in the prompt:** a prompt asks,
code decides. **Without the type question:** the word "forty" ends in an error, or in a strange entry.

### 2. The gate

```python
def gate(request, handler):
    """Runs before each tool. handler(request) is what really runs the tool."""
    call = request.tool_call
    # The tool is not run. The model gets the reason as the result, so it can tell the customer.
    reason = check_refund(call["args"].get("order_id"), call["args"].get("amount"))
    if reason:
        return ToolMessage(reason, tool_call_id=call["id"])
    return handler(request)
```

**What it does:** it runs before the tool, and can stand in for it. **Why the reason goes back:** the model can then
explain or ask. **Without the gate:** the tool pays 400 dollars, and the sentence sounds friendly.

### 3. Hanging it in

```python
stella = create_agent(llm, tools=[refund], middleware=[gate])
```

`wrap_tool_call` marks the function as the place around each tool.

**Why here:** each call of a tool passes this place. **Without it:** the rule exists, and nothing asks it.

### 4. "Done!" is only a sentence

```python
def checked(reply: str, order_id: str) -> str:
    """Never trust "Done!". Look into the book of refunds."""
    # A sentence is not a payment. Only the book of the shop knows whether money went out.
    if "Done" in reply and not any(done == order_id for done, _ in REFUNDS):
        return "Nothing was paid. A colleague will look."
```

**What it does:** it compares the claim with the book. **Why:** the stand-in says "Done!" also after a refusal, and models
can do that too. **Without it:** the customer waits for money that never left.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**2. The gate**

```python
def gate(tool, args, tool_context):
    """Runs before each tool. If it returns something, the tool is not run."""
    # The tool is not run. The model gets the reason as the result, so it can tell the customer.
    reason = check_refund(args.get("order_id"), args.get("amount"))
    if reason:
        return {"result": reason}
    return None
```

**3. Hanging it in**

```python
stella = Agent(name="stella", model=llm, tools=[refund], before_tool_callback=gate)
runner = new_runner(stella)
```

`before_tool_callback` is called before each tool of this agent.

**What is different**

Both frameworks give you one place before each tool. LangChain wraps the call, so your function decides whether to go on.
ADK asks your callback first, and a returned value replaces the result. The rule itself is the same plain Python.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
