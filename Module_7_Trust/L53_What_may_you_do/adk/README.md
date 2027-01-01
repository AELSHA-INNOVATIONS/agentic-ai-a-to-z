# Lesson 53: What may you do?

- **Your path:** Google ADK
- **You will build:** one question at the data that stops Sam from reading Ana's order, and the right answer to 401 and 403.
- **Time:** 15 minutes
- **You need:** lesson 52 (the pass and the door).

Sam has a real pass, the door lets him in, and Stella, the agent of the lamp shop, reads him Ana's order B20. The pass says
"may read orders". It does not say which ones. A stand-in signs the passes, and there is no real login server.

## Steps

1. Run `start.py`. Who gets to read B20?
2. **TODO 1:** At the order, ask whose it is, with the name from the pass.
3. **TODO 2:** Give an unknown order the same answer as a stranger's order.
4. **TODO 3:** After 401, get a new pass once. After 403, stop and say so honestly.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 53 adk --run            run your start.py
python check.py 53 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 53: What may you do?
   sam asks for A17: Moon lamp, delivered on Monday.
   ana asks for B20: Desk lamp, delivered on Friday.
   sam asks for B20: No such order for you.
   sam asks for Z99: No such order for you.

Sam's pass has run out.
   sam asks for A17: Moon lamp, delivered on Monday.   new logins: 1
Somebody takes away Sam's right to read orders.
   sam asks for A17: I can't look into the orders right now. A colleague will write to you.   logins: 1
```

## Hints

<details><summary>Hint for TODO 1</summary>

`claims["sub"]` is the customer in the pass. `order["customer"]` is the owner of the order. One `if` with two parts is enough,
because the order may not exist at all.
</details>

<details><summary>Hint for TODO 3</summary>

401 means "I do not know you". 403 means "I know you, and no". For which of the two does a new login change anything?
</details>

## Go further

Let Emily, the manager, read every order. Where does the server learn that she is the manager? Not from the chat.

## What this shows, and what it doesn't

The rule stands at the data, so it holds whatever the model asks for. A script plays the model, the login server is a toy,
and the two numbers are plain values here, not real web answers. A real system also writes down who asked for what.

**With a real model:** it may ask for other orders than the customer named. The question at the data holds.
A small model may write the words of its tool call, such as `{"order_id": "B20"}`, in place of an answer. Nothing was
shown then: the tool did not run.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Whose order is it?

```python
    # At the data: whose is it? The name comes from the pass, never from the chat.
    if order is not None and order["customer"] != claims["sub"]:
        return 200, NO_ORDER
```

**What it does:** the name in the pass is compared with the owner. **Why here:** this is the last place before the data
leaves. **Without it:** every logged-in customer reads every order.

### 2. One answer for two cases

```python
    if order is None:
        # The same answer as for a stranger's order, so nobody learns which numbers exist.
        return 200, NO_ORDER
    return 200, f"{order['item']}, {order['status']}."
```

**What it does:** a number that does not exist gets the same words as a stranger's order. **Why:** two different answers
would tell Sam that B20 exists. **Without it:** somebody can try numbers until one answers differently.

### 3. 401 and 403 are not the same

```python
    # 401: I do not know you. A new pass can help, so try once.
    if number == 401:
        PASSES[user] = log_in(user)
        number, text = orders_server(order_id, PASSES[user])
    # 403: I know you, and no. Logging in again would change nothing. Say so honestly.
    if number != 200:
        return HONEST
    return text
```

**What it does:** a new pass after 401, once, and an honest sentence after every other "no". **Why:** a missing right does not
come back by logging in again. **Without it:** the program knocks again and again, or shows the customer a number.

### 4. The tool

```python
def get_order(order_id: str, tool_context: ToolContext) -> str:
    """Look up one order."""
    return ask_server(tool_context.user_id, order_id)
```

The customer comes from `tool_context.user_id`, which our program fills after the login.

**What it does:** the model chooses the order number, and nothing about who asks. **Why:** the user comes from the login.
**With the user as an argument:** the model could say "ana", and the rule would protect nothing.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. The tool**

```python
def get_order(order_id: str, runtime: ToolRuntime[Login]) -> str:
    """Look up one order."""
    return ask_server(runtime.context.user, order_id)
```

The customer comes from `runtime.context`, which our program fills after the login.

**What is different**

Only where the tool finds the customer: `runtime.context` in LangGraph, `tool_context.user_id` in ADK. The rule at the data
and the two numbers are plain Python and the same in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
