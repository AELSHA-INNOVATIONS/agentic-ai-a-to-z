# Lesson 2: What can the model really do?

- **You will build:** a tiny toy model that picks tokens by chance, and the code that checks what it wrote.
- **Time:** 20 minutes
- **You need:** nothing yet. This is a good first task.

Sam asks Stella, the AI agent of a small lamp shop, the same question in ten new chats, and he gets different answers.
Later Stella fills in a form for him. Every box is filled, but order Z99 does not exist.

## Steps

1. Run `start.py`. Ten chats, ten times 30, and all four forms go through. That is not good enough.
2. **TODO 1:** Let the ticket decide which token is picked. Run it again and look at the ten answers.
3. **TODO 2:** Stop a day that is in no calendar.
4. **TODO 3:** Send a form with an empty box back to Sam.
5. **TODO 4:** Ask the order book whether the order exists. Then run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 2 --run      run your start.py
python check.py 2            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 2: What can the model really do?

Sam asks the same question in ten new chats. Yes, within ... days:
   30 60 14 14 90 30 30 14 30 30

The model fills in forms. What does our code say?
   order A17      bought on 2027-03-01  ->  go on
   order unknown  bought on 2027-03-01  ->  ask Sam: something is missing
   order A17      bought on 2027-04-31  ->  ask Sam: there is no such day
   order Z99      bought on 2027-03-01  ->  ask Sam: there is no such order

Eight order numbers that the toy model made up. All of them look right:
   B99 A17 A20 Z17 A17 Z99 A20 Z20
   really in the order book: 2 of 8
```

The ten numbers in the first part are ten answers: "within 30 days", "within 60 days", and so on. The toy model picks each one
by chance.

## Hints

<details><summary>Hint for TODO 1</summary>

Think of 100 tickets in a hat. "30" owns the first 50 of them, "14" owns the next 35. So keep a running sum of the
chances, and stop at the first token whose sum is above the ticket.
</details>

<details><summary>Hint for TODO 2</summary>

`date.fromisoformat("2027-04-31")` does not return a wrong day. It raises a `ValueError`. You can catch it with
`try` and `except`.
</details>

## Go further

Add a temperature. Raise each chance to the power of `1 / temperature`, divide by the new sum, and then pick.
What happens at 0.2? Compare with the numbers in the video.

## What this shows, and what it doesn't

It shows how picking by chance works, and why a filled form still needs a check. The chances here are numbers that we
invented. A real model calculates them new for each token, from the whole text, and with many more tokens to choose from.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. What fits, with its chance

```python
# A tiny toy model: for each place in the text, the tokens that fit there, with their chances.
# It knows what order numbers LOOK like. It has never seen the order book of the shop.
AFTER_WITHIN = {"30": 0.50, "14": 0.35, "60": 0.10, "90": 0.05}
FIRST_HALF = {"A": 0.40, "B": 0.30, "Z": 0.30}
SECOND_HALF = {"17": 0.40, "20": 0.30, "99": 0.30}
```

**What it does:** for three places in a text, it lists the tokens that fit there, and how likely each one is.
**Why:** this is all that our toy model knows. **What is missing:** no line here says which orders exist.

### 2. One ticket, one token

```python
    total = 0.0
    for token, chance in chances.items():
        total += chance
        if ticket < total:
            return token
    return token                 # rounding can leave a tiny gap at the very end
```

**What it does:** it adds up the chances until the sum is above the ticket. With ticket 0.6, the sum is 0.50 after "30",
which is not enough, and 0.85 after "14". So "14" wins. **Why:** a token with twice the chance should win twice as often.
**Without it:** if you always take the likeliest token, you get one answer only. It is steadier, but not more true.

### 3. Can this value exist?

```python
def can_exist(day: str) -> bool:
    """Is this a real day? The pattern can be right while the day is not in any calendar."""
    try:
        date.fromisoformat(day)
    except ValueError:
        return False
    return True
```

**What it does:** it asks the calendar of Python. **Why:** "2027-04-31" has the right pattern: four digits, two digits,
two digits. A check of the pattern would let it pass. **Without it:** somebody plans with a day that never comes.

### 4. Three questions to every form

```python
    # 1. Is it complete? "unknown" is an honest answer, so we ask the customer.
    if "unknown" in form.values():
        return "ask Sam: something is missing"
    # 2. Can it exist? A calendar is enough for this, no shop system needed.
    if not can_exist(form["bought_on"]):
        return "ask Sam: there is no such day"
    # 3. Is it true here? Only the real system knows.
    if form["order"] not in ORDERS:
        return "ask Sam: there is no such order"
    return "go on"
```

**What it does:** is the form complete, can its values exist, are they true in this shop? **Why in this order:** the
first two need no other system, the third one must ask the order book. **Without the third question:** Z99 goes on to the
next desk. It looks as good as A17, and only the order book knows the difference.

### 5. How a wrong number is born

```python
def invent_order(hat) -> str:
    """The form demands an order number, but Sam gave none. The model fills the box anyway."""
    return pick(FIRST_HALF, hat.random()) + pick(SECOND_HALF, hat.random())
```

**What it does:** it picks a first half and a second half, both by chance. **Why it is here:** both halves fit the box, so
the number always looks right. Six of the eight numbers in the output above are not in the order book.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
