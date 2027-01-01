# Lesson 27: How to never pay twice

- **Your path:** LangGraph
- **You will build:** a refund tool that pays once, even if the bank gives no answer and the agent tries again.
- **Time:** 25 minutes
- **You need:** lesson 9 (tool calls) and lesson 10 (your first agent).

Sam wants 40 dollars back for his lamp. The bank pays, but its answer gets lost, so Stella, the agent of the lamp shop, tries
again. Now 80 dollars are gone. And when Ana asks for the same order, money goes out again.

## Steps

1. Run `start.py`. How much money went out?
2. **TODO 1:** Give both tries the same key, so that the bank recognizes the second one.
3. **TODO 2:** Look first, then pay. This helps when the bank has forgotten the key. `bank.pay(key, amount)` pays and
   returns a receipt. `bank.find(key)` returns the receipt of an earlier payment with this key, or `None`.
4. **TODO 3:** Take the customer from the login.
5. **TODO 4:** Say honestly what you know after a timeout. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 27 langgraph --run      run your start.py
python check.py 27 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 27: How to never pay twice

The bank pays, but its first answer gets lost.
   Sam: Please refund A17
   Stella: Your money is on the way.
   the bank's book: 40 dollars

Now Ana asks for the same order.
   Ana: Please refund A17
   Stella: I cannot find this order.

Money that went out: 40 dollars
```

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

The row in our book already has a key, and it is made only once for each refund. After that you need two `if` lines, both with
`row["receipt"] is None`. The first one looks, the second one pays.
</details>

<details><summary>Hint for TODO 4</summary>

What do you really know when nobody answers? Not that it worked, and not that it failed. The script that plays Stella
already has a sentence for this status.
</details>

## Go further

Add the second rule of the video: for one customer, automatic refunds may add up to at most 50 dollars in 30 days. Sam's bulb
A03 costs 12 dollars. What should happen after A17?

## What this shows, and what it doesn't

It shows how a stable key, a look and our own book stop a double payment. The bank is a toy with a few lines of Python, and a
script plays the model. Real banks have their own rules for keys. A real shop also needs a database, and a lock for two
requests at the same moment.

**With a real model:** Stella is told to try once more after "unknown". If it does not, a line says so. The rule for one payment stays
in your code.
It may name another currency, such as euros. Only the book of the bank counts, and it counts in dollars.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. One row for one wish

```python
def open_row(customer, order_id):
    """One row in our book for one intended refund. The amount comes from the shop, not from the model."""
    order = ORDERS.get(order_id)
    if order is None or order["customer"] != customer:
        return None
    if order_id not in BOOK:
        key = f"refund:{order_id}:request{len(BOOK) + 1}"
        BOOK[order_id] = {"key": key, "amount": order["paid"], "receipt": None}
    return BOOK[order_id]
```

**What it does:** it writes one row into our own book, with a key and the amount. It does this before any money moves.
**Why:** a second try finds the same row, and so the same key. The amount comes from the order, not from the model.
**Without it:** nobody knows that try one and try two belong together.

### 2. Look first, then pay with the same key

```python
    # The key belongs to the wish, not to the try. So a repeat carries the same one.
    key = row["key"]
    # Look first: in our own book, then at the bank. Looking moves no money.
    # It can still come too early, when a slow payment is on its way. Then the key helps.
    if row["receipt"] is None:
        row["receipt"] = bank.find(key)
    if row["receipt"] is None:
        row["receipt"] = bank.pay(key, row["amount"])
    return row["receipt"]
```

**What it does:** our book first, then a look at the bank, and only then the payment. **Why both, the look and the key:** the
look can come too early, while a slow payment is on its way. Then the key helps. And the bank can forget the key. Then the
look helps. **With a new key for each try:** the bank sees two different wishes, and pays twice.
Real banks may delete old keys after a while. The toy bank does it with `bank.forget_keys()`, and one check uses that.

### 3. Who is asking?

```python
@tool
def request_refund(order_id: str, runtime: ToolRuntime[Login]) -> dict:
    """Refund one order. The shop knows the amount."""
    customer = runtime.context.customer      # from the login: the model cannot write it
```

LangGraph fills in `runtime`. Inside is the `Login` that our own program hands over in `ask`, with `context=Login(customer)`.

**What it does:** the customer comes from the login. The model never sees this argument. **Why:** what the model writes can be
wrong, or can come from a stranger's message. **Without it:** Ana's request moves the money of Sam's order.

### 4. No answer is not a no

```python
    try:
        return pay_once(row)
    except TimeoutError:
        # No answer is not a no. The money may be gone already, so we say what we know: nothing.
        return {"status": "unknown"}
```

**What it does:** a timeout becomes the status "unknown". **Why:** the timeout ended our waiting, but perhaps not the work of
the bank. **With "failed":** Stella tells Sam that nothing was paid, although the money may already be on its way.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**3. Who is asking?**

```python
def request_refund(order_id: str, tool_context: ToolContext) -> dict:
    """Refund one order. The shop knows the amount."""
    customer = tool_context.user_id          # from the login: the model cannot write it
```

ADK fills in `tool_context`. Inside is the user ID that our own program hands over in `ask`, with `user_id=customer`.

**What is different**

Only the way of the customer's name. In LangGraph you describe a small class `Login`, pass it as `context`, and read it from
`runtime.context`. In ADK each run already has a user ID, and the tool reads it from `tool_context`. The book, the look and the
key are the same code in both. The protection against paying twice is not a feature of the framework. It is your code.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
