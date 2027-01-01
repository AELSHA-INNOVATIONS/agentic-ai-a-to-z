# Lesson 52: Who are you?

- **Your path:** Google ADK
- **You will build:** the check at the door of an orders server, so that only one good pass opens it.
- **Time:** 20 minutes
- **You need:** lesson 10 (your first agent) and lesson 16 (least privilege).

Sam asks Stella, the agent of the lamp shop, for his order. Stella must show the orders server that she comes for Sam,
without his password. All of it runs in one program: a stand-in signs the passes, and there is no real login server.

## Steps

1. Run `start.py`. All five knocks get the order, and the model reads Sam's pass.
2. **TODO 1:** No pass, a wrong signature or an old pass: answer "401".
3. **TODO 2:** Ask "was this pass made for me?"
4. **TODO 3:** Let the program carry the pass to the server, not the model.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 52 adk --run            run your start.py
python check.py 52 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 52: Who are you?

Five knocks at the orders server, for order A17:
   no pass: 401
   an old pass: 401
   signed by a stranger: 401
   made for the repair company: 401
   the right pass: Moon lamp, delivered on Monday.

Sam asks: Where is my order A17?
   Stella: Moon lamp, delivered on Monday.
   did the model read Sam's pass? no
```

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

A pass has two parts with a dot between them: what it says, and the signature. `sign(body, LOGIN_KEY)` calculates what the
signature should be. `claims["exp"]` is a time, `claims["aud"]` is the door that the pass was made for.
</details>

<details><summary>Hint for TODO 3</summary>

First change the `return` of `carry`. Then delete the parameter `token` of `get_order`, and give `carry` `""` instead
of it. The first value of `carry` is what the model reads. The second one is the pass for the door.
</details>

## Go further

Make a sixth knock: take the right pass, change one letter of its first part, and see what the door says. Why?

## What this shows, and what it doesn't

The door checks signature, end time and audience, and the pass never lies in front of the model. It is a toy: it signs with
a secret that both sides know, and it skips the login dance with PKCE. Real login servers sign with a private key, and you
use a tested library. A script plays the model.

**With a real model:** it may not copy a pass into the tool call. The door checks every pass in the same way.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Signed, and not too old

```python
    claims = claims_of(token)                       # what the pass says. Anybody can write that
    # So first: did our login server sign it, and is it still valid?
    if not claims:
        return "401"
    body, _, signature = token.partition(".")
    if not hmac.compare_digest(signature.encode(), sign(body, LOGIN_KEY).encode()):
        return "401"
```

**What it does:** it reads the pass and compares the signature. **Why:** anybody can write "I am Sam" into a pass, but only the
login server can sign it. **Without it:** a pass that you write yourself opens the door.

### 2. The end, and the right door

```python
    if claims["exp"] < time.time():
        return "401"
    # A real pass for another door must not open this one.
    if claims["aud"] != "orders":
        return "401"
    if order_id not in ORDERS:
        return "404"                                # the pass is good, but there is no such order
    order = ORDERS[order_id]
```

**What it does:** an old pass and a pass for another door get 401. **Why:** a stolen pass should die soon, and open one door
only. **Without the audience line:** the pass for the repair company opens your orders.

### 3. The program carries the pass

```python
def carry(user, words, from_model):
    """What the model reads, and which pass goes to the door."""
    # The model gets only the words. The pass goes from our program straight to the server.
    return words, PASSES[user]
```

**What it does:** the model gets only Sam's words, the server gets the pass. **Why:** what the model reads can leave it again,
in an answer or a tool call. **Without it:** a friendly question can make the model print the pass.

### 4. The tool

```python
def get_order(order_id: str, tool_context: ToolContext) -> str:
    """Ask the orders server for one order."""
    _, token = carry(tool_context.user_id, "", "")
    return orders_server(order_id, token)
```

`tool_context.user_id` holds who is logged in. Our program filled it in `ask`.

**What it does:** the model may choose the order number, and nothing else. **Why:** the user comes from the login. **With a
`token` argument for the model:** the model would decide which pass is shown.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. The tool**

```python
def get_order(order_id: str, runtime: ToolRuntime[Login]) -> str:
    """Ask the orders server for one order."""
    _, token = carry(runtime.context.user, "", "")
    return orders_server(order_id, token)
```

`runtime.context` holds who is logged in. Our program filled it in `ask`.

**What is different**

Only the place where the tool finds the user: `runtime.context` in LangGraph, `tool_context.user_id` in ADK. The door, the
checks and `carry` are the same Python. Real MCP clients of both frameworks can add such a pass as a header.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
