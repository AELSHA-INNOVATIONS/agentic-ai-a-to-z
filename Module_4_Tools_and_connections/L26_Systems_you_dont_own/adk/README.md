# Lesson 26: Systems you don't own

- **Your path:** Google ADK
- **You will build:** one place that repeats a failed web call, with rules for when to wait and when to stop.
- **Time:** 15 minutes
- **You need:** lesson 25 (good tools).

Stella, the AI agent of a small lamp shop, asks a parcel company where Sam's parcel is. The company is busy. The web call
tries three times, the tool tries three times, and the agent tries three times.

## Steps

1. Run `start.py`. How many questions reach the company?
2. **TODO 1:** Leave the repeating in one place.
3. **TODO 2:** After 429, wait as long as they say. After 403, stop at once.
4. **TODO 3:** After the last try, give the model one honest sentence.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 26 adk --run            run your start.py
python check.py 26 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 26: Systems you don't own

The parcel company is busy the whole time.
   Questions at their window: before 27, now 3.

The company says 403, not allowed.
   Questions: 1

Busy once, and they say: wait 20 seconds.
   waited: [20] seconds
   Stella: A17 was delivered on Monday.
```

## Hints

<details><summary>Hint for TODO 1</summary>

The numbers multiply: every try of the agent starts three tries of the tool, and each of those starts three web calls.
</details>

<details><summary>Hint for TODO 2</summary>

`raise Refused` leaves the loop at once. The tool below already knows what to do with it.
</details>

## Go further

Add a little chance to the pause when they name no time, so that many programs do not come back at the same moment.

## What this shows, and what it doesn't

It shows how tries multiply, and two rules for answers from outside. The company and the clock are stand-ins: nothing
waits, and no network is used. A real library may repeat by itself, so look for its setting.
A real client also stops at other errors that stay, such as 400 and 404. It sets a longest wait, and it adds a little
chance to each wait, so that a thousand programs don't all come back in the same second.

**With a real model:** it may stop asking after the first error, so the tries may not multiply as in the script.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. One place that repeats

```python
# Three layers. How often does each one try? They multiply.
TRIES = {"web": 3, "tool": 1, "agent": 1}
```

**What it does:** only the web call tries again. **Why one place:** tries in layers multiply. **With three everywhere:** one
question of Sam becomes 27 questions at their window.

### 2. Wait or stop

```python
def web_call(order_id):
    """Layer 1: asks the company. Only this layer repeats."""
    for number in range(TRIES["web"]):
        status, seconds, parcel = ask_company(order_id)
        if status == 200:
            return parcel
        # "Not allowed" stays not allowed. "Busy" comes with a time, and we take exactly that time.
        if status == 403:
            raise Refused
        if number < TRIES["web"] - 1:
            sleep(seconds or 2 ** number)
    return None
```

**What it does:** 403 ends at once, a busy answer leads to a pause, and their number of seconds wins over ours.
**Why:** asking again does not give you a right that you do not have. **Without the pause:** a busy company gets busier.
If they name no time, `2 ** number` gives 1 second, then 2: each wait is twice as long, so the company gets more room.

### 3. One honest sentence

```python
def get_parcel_status(order_id: str) -> dict:
    """Where one parcel is now."""
    # Layer 2: the tool
    for _ in range(TRIES["tool"]):
        try:
            parcel = web_call(order_id)
        except Refused:
            return {"error": "I am not allowed to see this parcel."}
        if parcel:
            return parcel
    # One honest sentence: the model can pass it on, and it does not have to guess.
    return {"error": BUSY}
```

**What it does:** the tool gives the model a sentence that it can pass on. **With "error 429":** Sam reads a code, or the
model guesses what happened.

### 4. The third layer

```python
llm = StandInModel(script_for(TRIES))
stella = Agent(name="stella", model=llm, tools=[get_parcel_status])          # layer 3: the agent
```

**What it does:** the agent calls the tool once for one question. **Why look here, too:** the loop of an agent can repeat a
call without a single `for` in your code.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. The third layer**

```python
llm = StandInModel(script_for(TRIES))
stella = create_agent(llm, tools=[get_parcel_status])          # layer 3: the agent
```

**What is different**

The repeating is plain Python in both: the web call and the tool are the same lines. Only the agent around them differs,
`create_agent` in LangChain and `Agent` in ADK. Both frameworks also offer their own retry settings. We did not use them
here, so that you can count the tries yourself.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
