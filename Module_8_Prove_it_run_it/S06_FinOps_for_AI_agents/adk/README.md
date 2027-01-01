# Special: FinOps for AI agents

- **Your path:** Google ADK
- **You will build:** a label and a price for each model call, a bill by shop, and a purse that closes in time.
- **Time:** 25 minutes
- **You need:** lesson 10 (an agent). The video "FinOps for AI agents" tells the story.

Stella, the agent of Emily's lamp shop, also works for a bike shop and a flower shop. At the end of December the bill for
the model says 564 dollars, and nothing else. Who spent them?

## Steps

1. Run `start.py`. One line, "no label", and it is not even the right sum.
2. **TODO 1:** Put a label on each case.
3. **TODO 2:** Price a call: new, cached and written tokens, thinking included.
4. **TODO 3:** Add up by any label.
5. **TODO 4:** Hold the highest price before the call. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py S06 adk --run            run your start.py
python check.py S06 adk                  check your work
```

## What you should see

When all four TODOs are done:

```
Special: FinOps for AI agents

December, the model: 564.00 dollars
   by customer: lamps 44, bikes 22, flowers 102, our own tests 396
   by feature: orders 484, card texts 80
   by environment: live 168, test 396

20 card calls at once, 50 cents left: 5 start, 15 get the honest sentence.
   spent 499.90 of 500 dollars
   flowers, one more card: No more card texts today. Your orders still work.
   flowers, an order:      Your order comes on Monday.
```

## Hints

<details><summary>Hint for TODO 2</summary>

`input` already contains `cached`. So take them out first, and price the two at their own rates.
</details>

<details><summary>Hint for TODO 4</summary>

Three numbers must fit under the limit together: what is spent, what is held for running calls, and this call.
</details>

## Go further

Let the purse ring a bell at 50 and at 80 percent. Then run the month with one try each night in `shared.py` (3000 test
cases). The total falls to 300 dollars. What do you give up?

## What this shows, and what it doesn't

The way of counting and holding is real. All prices, token numbers and shops are invented, and one call stands for all
cases of a row. The 20 calls are counted one after the other, as if they all asked before any had paid. The lock holds
inside one process only. With several workers, the purse belongs in one shared database, and looking and holding must
be one step there. Compare your meter with the real bill once a month.

**With a real model:** the bill still uses our invented token numbers and prices, not your provider's.
It answers in its own words, and it may ask for the order number, because it has no orders here.
This agent has no rules, so a small model may talk about shops in general.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The price of one call

```python
def price(use: dict) -> float:
    """Dollars for one call. use: input (cached included), cached, written, thinking."""
    new = use["input"] - use["cached"]        # the input number already holds the cached tokens
    out = use["written"] + use["thinking"]    # nobody sees the thinking, and it is on the bill
    return (new * PRICE["new"] + use["cached"] * PRICE["cached"] + out * PRICE["written"]) / 1_000_000
```

**What it does:** each kind of token has its own price. **Why thinking too:** you do not see it, and you pay it.
**Without it:** your meter shows 1.5 cents for a card that costs 8.

### 2. The bill by label

```python
def bill(records: list, key: str) -> dict:
    """Add up the month by one label, for example "customer"."""
    total = {}
    for r in records:
        money = price(r["use"]) * r["cases"]
        name = r.get(key, "no label")         # a call without a label stays visible
        total[name] = total.get(name, 0) + money
    return {name: round(money, 2) for name, money in total.items()}
```

**What it does:** it adds the money under one label. **Why any label:** the same records answer "which shop" and "which
feature". **Without it:** one long sum, and everybody guesses.

### 3. The purse

```python
    def room(self, worst: float) -> bool:
        """May a call start? If yes, its highest price is held."""
        with self.lock:                       # look and hold in one step
            if self.spent + self.held + worst > self.limit:
                return False
            self.held += worst                # calls that start at the same moment see this
            return True
```

**What it does:** it holds the highest price before the call. **Why before:** many calls can start in the same moment.
**Without it:** all of them see 50 cents and all of them spend it.
The lock makes looking and holding one step. A failed call gives the held money back (`release`).

### 4. In front of the model

```python
def before_model(callback_context, llm_request):
    """The purse stands in front of the model."""
    if not PURSES[callback_context.state["feature"]].room(WORST):
        return LlmResponse(content=types.Content(role="model", parts=[types.Part(text=SORRY)]))
```

`before_model_callback` can answer instead of the model. The label travels in the session state.

**What it does:** no room means no call. **Why here:** this is the one door to the money. **Without it:** the purse is a
number that nobody asks.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. In front of the model**

```python
        case = request.runtime.context
        purse = PURSES[case.feature]
        if not purse.room(WORST):
            return AIMessage(SORRY)           # the model is not called at all
        try:
            answer = handler(request)
        except Exception:
            purse.release(WORST)              # a failed call gives the held money back
            raise
```

A middleware stands around each model call. The label travels in the `context` of the run.

**What is different**

LangGraph uses one middleware around the call. ADK has two callbacks, one before and one after. LangChain reports
thinking inside the output tokens; ADK reports it in its own field, so a meter can easily forget it.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
