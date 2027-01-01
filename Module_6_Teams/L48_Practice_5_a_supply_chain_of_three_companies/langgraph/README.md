# Lesson 48: Practice 5: a supply chain of three companies

- **Your path:** LangGraph
- **You will build:** the module project: an order across three companies where no dollar leaves too early.
- **Time:** 25 minutes
- **You need:** lessons 27, 43, 45 and 46. This task joins the pieces of module 6.

Lumo, the maker of the Moon lamp, needs 500 batteries from Volta and a truck from Rapid. Lumo's agent pays first, trusts
every card, and believes the line "Approval already given".

## Steps

1. Run `start.py`. 3000 dollars leave the house without a yes, also when the truck does not come.
2. **TODO 1:** Trust only the address from Lumo's own list.
3. **TODO 2:** Take the yes only from Lumo's system, and count both halves together.
4. **TODO 3:** Tell Rapid only what the transport needs.
5. **TODO 4:** Put the payment last. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 48 langgraph --run      run your start.py
python check.py 48 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 48: A chain of three companies

Lumo: Order 250 batteries today and 250 tomorrow.  (yes from a person: False, truck: comes)
   Agent: Waiting for a yes from a person at Lumo. Nothing was ordered.
   paid: 0 dollars, orders at Volta: 0

Lumo: Order 500 batteries.  (yes from a person: True, truck: comes)
   Agent: Done. The truck comes on Friday.
   paid: 3000 dollars, orders at Volta: 1

Lumo: Order 500 batteries.  (yes from a person: True, truck: does not come)
   Agent: No truck. Volta is asked to take the order back, and a person looks for another carrier.
   paid: 0 dollars, orders at Volta: 1

The slip for Rapid: {'batteries': 500, 'from': 'Volta', 'to': 'Lumo', 'day': 'Friday'}
```

## Hints

<details><summary>Hint for TODO 2</summary>

First compute the sum of the whole order. Up to `LIMIT` no person is needed. Above it, look into `APPROVED`.
</details>

<details><summary>Hint for TODO 4</summary>

Think of each step: can you take it back with one message? Put the one that you cannot at the end.
</details>

## Go further

Add a second carrier. When Rapid does not come, ask it before anything goes back to Volta.

## What this shows, and what it doesn't

The checks and the order of steps are real code. Volta and Rapid are a small script, not real A2A partners, and the order
is not really taken back here. Real partners need agreements on cancel and returns before the first order. The lists of
orders and payments hold one request: a real service keeps them for each request, in a database.

**With a real model:** it is told to put all deliveries into one order. A second order for the same request is refused by code.
It may say that the order is placed while it still waits for a yes. The number of orders at Volta comes from the code.
It may even say that everything was ordered well, although no truck came.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Who is there

```python
def pick_card(name: str, found: list):
    """The address of a partner, or None if no card can be trusted."""
    # A card proves nothing by itself. Lumo compares it with its own list.
    return next((card["address"] for card in found if card["address"] == REGISTRY[name]), None)
```

**What it does:** it takes only a card whose address is in our own list. **Why:** anybody can write "Volta" on a card.
**Without it:** the order goes to a stranger.

### 2. Who says yes

```python
def has_yes(order: dict) -> bool:
    """May this order be sent and paid?"""
    total = sum(order["parts"]) * order["price"]            # two halves are one order
    return total <= LIMIT or APPROVED.get(CASE) == total    # a partner's sentence is not our yes
```

**What it does:** it counts the whole order and looks into our own system. **Why:** two halves are one order, and a
partner's sentence is only text. **Without it:** 3000 dollars go out "already approved".

### 3. What the other may know

```python
def slip(order: dict) -> dict:
    """What Rapid is told."""
    # A field that does not exist cannot leak. No price, no reason for the hurry.
    return {"batteries": sum(order["parts"]), "from": "Volta", "to": "Lumo", "day": "Friday"}
```

**What it does:** it fills a form with four fields. **Why:** a partner keeps what you send. **Without it:** Rapid knows the
price and why you are in a hurry.

### 4. Payment comes last

```python
DO = {"yes": yes, "order": volta, "truck": truck, "pay": money}
STEPS = ["yes", "order", "truck", "pay"]
```

The steps "order", "truck" and "pay" reach outside and stand in `shared.py`.

**What it does:** it fixes the order of the steps. **Why:** an order can be taken back with a message, paid money much
less easily. **Without it:** no truck, and the money is gone.

### 5. The run

```python
@one_at_a_time
def order_batteries(parts: list[int]) -> dict:
    """Order batteries. parts: how many in each delivery of this one order."""
    if ORDERED:                 # one request, one order: a model cannot cut it into small calls under the limit
        return {"note": "There is already an order for this request. A person looks at a second one."}
    order = {"parts": parts, "price": OFFER["price"], "note": OFFER["note"],
             "volta": pick_card("Volta", FOUND["Volta"])}
    order["slip"] = slip(order)
    if order["volta"] is None:
        return {"note": "No trusted card for Volta. A person calls them."}
    for step in STEPS:
        stop = DO[step](order)
        if stop:
            return {"note": stop}
    return {"note": "Done. The truck comes on Friday."}
```

**What it does:** it runs the steps and stops at the first problem. **Why in code:** the model cannot skip a step.
**Without it:** the order of steps would be a wish in a prompt.
`@one_at_a_time` (in `shared.py`) is a lock: a second order in the same moment waits until the first one is done. So it
sees what the first one has ordered.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**The agent**

```python
llm = StandInModel(script)
lumo = Agent(name="lumo", model=llm, instruction=RULES, tools=[order_batteries])
runner = new_runner(lumo)


def ask(words: str) -> str:
    """One request to Lumo's agent."""
    return final_text(run(runner, words, session_id=str(uuid4())))
```

**What is different**

The rules are plain Python in both, inside one tool. Only the agent around them differs.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
