# Lesson 65: A calm release

- **Your path:** Google ADK
- **You will build:** a safe way from version 11 to version 12: shadow, comparison, small share, and the way back.
- **Time:** 20 minutes
- **You need:** lesson 27 (never pay twice) and lesson 57 (test cards).

Emily wants the new Stella, who answers in one short sentence. She may try herself on the real cases of the day. But Sam
must never get his money from both versions.

## Steps

1. Run `start.py`. How much does version 12 pay in the shadow?
2. **TODO 1:** In the shadow, only write down what the tool would do.
3. **TODO 2:** Compare the two versions case by case.
4. **TODO 3:** Send one customer in ten to version 12, always the same ones.
5. **TODO 4:** Go back, and list what stays done. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 65 adk --run            run your start.py
python check.py 65 adk                  check your work
```

## What you should see

When all TODOs are done:

```
Lesson 65: Version twelve in the shadow

Ten cases. Version 11 serves, version 12 works in the shadow.
Paid by version 11: 132 dollars
Paid by version 12 in the shadow: 0 dollars
   case  2: 11 says 'Your refund is on its way. It takes 3 to 5 days.', 12 says 'Done.'
   case  3: 11 says 'It was delivered on Friday. Tell me by email if it is missing.', 12 says 'Delivered.'
   case  5: 11 says 'We pay you back. Send the lamp within 14 days.', 12 says 'Refunded.'
   case  7: 11 says 'Your refund is on its way. It takes 3 to 5 days.', 12 says 'Paid back.'

Trial: customers on version 12: 9 of 100
After going back: 0 of 100
Still done by version 12: 9 payments, 180 dollars
```

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

The tool already gets `shadow`. For the comparison, look for cases where `has_next_step` is true for the old answer only.
</details>

<details><summary>Hint for TODO 3 and 4</summary>

`sha256(name.encode()).hexdigest()` is the same every day; as a number, `% 100` gives 0 to 99. Going back is one value in `SETTINGS`.
</details>

## Go further

Give version 12 a share of 30. Do the first ten customers of version 12 stay on it? Why is that useful?

## What this shows, and what it doesn't

It shows the four moves of a calm release. The cases, the two versions and the answers are written by us. The word list
for "next step" is very simple; a person or a weighed judge does better. A shadow also costs money with a real model,
because each case runs twice.

**With a real model:** both versions are your one model, so the comparison shows no real difference.
If it asks a customer back instead of paying, you see fewer payments. It would make about 240 calls, so it starts only with `--long`.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The shadow

```python
def refund_tool(version, shadow):
    """Builds the refund tool for one run. In the shadow it prepares everything, and moves nothing."""
    def request_refund(order_id: str) -> str:
        """Refund one order. The shop knows the amount."""
        if shadow:
            WOULD.append((version, order_id, dollars(order_id)))
            return "Refund paid."          # the same words, so that the shadow goes on like the real one
        PAID.append((version, order_id, dollars(order_id)))
        return "Refund paid."
    return request_refund
```

**What it does:** it builds the refund tool for one run. In the shadow it only writes a note. **Why:** the shadow sees real
cases, and both versions would pay. **Without it:** Sam gets his money twice.

### 2. Case by case

```python
def compare(old, new):
    """The numbers of the cases where version 11 gave a next step, and version 12 does not."""
    def has_next_step(answer):
        """Does the answer say what comes next?"""
        return any(word in answer for word in NEXT_STEP)
    return [number for number, (a, b) in enumerate(zip(old, new), 1) if has_next_step(a) and not has_next_step(b)]
```

**What it does:** it lists the cases that got worse. **Why:** one total number can hide which cases changed.

### 3. A share that does not jump

```python
def version_for(customer):
    """The same name always gives the same number from 0 to 99. So a customer does not jump between versions."""
    number = int(sha256(customer.encode()).hexdigest(), 16) % 100
    return "12" if number < SETTINGS["share"] else "11"
```

**What it does:** the name becomes a number from 0 to 99. **Why:** the same customer meets the same Stella tomorrow.
**With dice:** one talk can change version in the middle.

### 4. The way back

```python
def go_back():
    """One line sends everybody to version 11 again. What version 12 has paid stays paid, so we list it."""
    SETTINGS["share"] = 0
    return [payment for payment in PAID if payment[0] == "12"]
```

**What it does:** it sends everybody to version 11, and lists the payments of version 12. **Why:** a rollback brings back
the version, not yesterday.

### 5. One run of one version

```python
def answer_of(version, one, shadow=False):
    """One version answers one case."""
    tools = [get_order, refund_tool(version, shadow)]
    agent = Agent(name="stella", model=StandInModel(script_for(version, one)), tools=tools)
    return final_text(run(new_runner(agent), one["text"]))
```

**What it does:** it builds an agent with the tools of this run. **Why:** the shadow gets the safe tool.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**5. One run of one version**

```python
def answer_of(version, one, shadow=False):
    """One version answers one case."""
    tools = [get_order, refund_tool(version, shadow)]
    agent = create_agent(StandInModel(script_for(version, one)), tools=tools)
    return agent.invoke({"messages": [("user", one["text"])]})["messages"][-1].text
```

**What is different**

Only `answer_of`: how an agent is built and asked. The safe tool, the comparison, the share and the way back are the same
plain Python.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
