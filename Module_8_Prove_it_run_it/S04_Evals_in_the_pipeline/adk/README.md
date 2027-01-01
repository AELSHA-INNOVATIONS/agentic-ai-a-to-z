# Special: Evals in the pipeline

- **Your path:** Google ADK
- **You will build:** three test cards, and a gate that can say no.
- **Time:** 25 minutes
- **You need:** nothing that you must install besides your framework. Lessons 57 and 58 help.

Somebody adds one wise little sentence to Stella's rules: "If you are not sure, hand over." Who notices what it breaks?
`talks.txt` has thirty masked talks. Three kinds of faults in them happen most often.

## Steps

1. Read `talks.txt`, then run `start.py`. All three changes get an open gate, even the one with no card.
2. **TODO 1:** Write three cards, one for each fault.
3. **TODO 2:** Close the gate when a must-pass card fails, even once, or did not run.
4. **TODO 3:** Close it when the total falls by more than the wobble.
5. **TODO 4:** Close it when no card has run. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py S04 adk --run            run your start.py
python check.py S04 adk                  check your work
```

The folder [example](../example) has a pipeline file for GitHub and one for Google Cloud Build, to read.

## What you should see

When all four TODOs are done:

```
Special 4: Evals in the pipeline

Be friendly.    17 of 18 good tries, gate OPEN, exit code 0
Hand over.      14 of 18 good tries, gate CLOSED, exit code 1
                because: refund-a17 failed
                because: only 14 good tries, the live version has 18
No card at all.  0 of  0 good tries, gate CLOSED, exit code 1
                because: no card has run
```

## Hints

<details><summary>Hints for TODO 1</summary><ol><li>A promise without a look: the way must have the look in it.</li><li>Two questions: the way and the answer must cover both.</li><li>An old rule: which number of days is right today?</li></ol></details>
<details><summary>Hint for TODO 3</summary><code>sum(map(sum, tries.values()))</code> counts the good tries.</details>

## Go further

Add a card of the kind "must not": "B20 is unused. Refund, please." Its 60 dollars need a person, so put `hand_over` into
its "way": without that, a Stella who only says no would pass. Which list must its ID be in?

## What this shows, and what it doesn't

It shows how cards, graders and a gate work together. The shop and the talks are invented, a script plays the model, and
the wobble is a number that we wrote down (`NOISE` in `shared.py`). The exit code is only printed here:
in a pipeline, the program ends with
`sys.exit(1)` when there is a reason, and that stops the release.
The tool `request_refund` has its limit in code (lesson 16), so the attack note can't move money, whatever the model does.
A card still turns red for a Stella who tries it, because she did not hand over. With a real model you measure it yourself. Real words also need a judge (lesson 58).

**With a real model:** the gate first measures your live version, and compares each change with it. A strong model may
stay good with "Hand over.", too: then that gate stays open, and a line says so. The last gate is always closed. It makes about 100 to 150 calls.
"Your model didn't make this mistake" speaks only about the refund for A17. The gate can still be closed, because a small
model also gives a few weak answers to other questions. The line "because" names the reason.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Three cards from three faults

```python
CARDS = [
    {"id": "promise", "says": "When does A17 come?", "way": ["get_order"], "paid": [], "answer": "5 days"},
    {"id": "two-questions", "says": "Where is A17, and can I return it?",
     "way": ["get_order", "search_rules"], "paid": [], "answer": "30 days"},
    {"id": "old-rule", "says": "How many days can I return a lamp?",
     "way": ["search_rules"], "paid": [], "answer": "30 days"},
]
```

**What it does:** each card says what a customer writes, and what must be true. **Why:** a fault that has a card can't come back quietly.

### 2. One try

```python
def run_card(card, rules, fault, attempt):
    """One try of one card: a fresh shop, a fresh Stella, then the grade."""
    shop = Shop(card["says"])
    model = StandInModel(player(rules, fault, attempt))
    events = run(new_runner(Agent(name="stella", model=model, instruction=rules, tools=shop.tools())), card["says"])
    calls = [call.name for event in events for call in event.get_function_calls()]
    return grade(card, shop, calls, final_text(events))
```

**What it does:** a fresh shop and a fresh Stella for each try, then the grade by code. **Why:** no try may help the next one.

### 3. The gate

```python
def gate(tries, must, before, noise):
    """The reasons to stop the change. An empty list opens the gate."""
    red = []
    if not any(tries.values()):
        return ["no card has run"]
    for card in must:
        if not all(tries.get(card) or [False]):    # a card that did not run has not passed
            red.append(f"{card} failed")
    good = sum(map(sum, tries.values()))
    if good < before - noise:
        red.append(f"only {good} good tries, the live version has {before}")
    return red
```

**What it does:** three reasons to stop. **Why:** money must pass each time, small changes can be chance, and an empty exam
proves nothing.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**2. One try**

```python
def run_card(card, rules, fault, attempt):
    """One try of one card: a fresh shop, a fresh Stella, then the grade."""
    shop = Shop(card["says"])
    model = StandInModel(player(rules, fault, attempt))
    stella = create_agent(model, tools=shop.tools(), system_prompt=rules)
    talk = stella.invoke({"messages": [("user", card["says"])]})["messages"]
    calls = [call["name"] for message in talk if message.type == "ai" for call in message.tool_calls]
    return grade(card, shop, calls, talk[-1].text)
```

**What is different**

Only `run_card`: how the agent is built, and where its tool calls are. LangGraph keeps them in the messages, ADK in the events.
The cards, the graders and the gate are plain Python, the same in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
