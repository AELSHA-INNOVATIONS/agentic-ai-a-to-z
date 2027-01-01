# Lesson 39: What is worth remembering?

- **Your path:** LangGraph
- **You will build:** a rule for memory cards: what may be written down, and what comes back.
- **Time:** 20 minutes
- **You need:** lesson 10 (sessions) and lesson 32 (search by meaning).

Sam's lamp flickers, and he is annoyed. Stella, the agent of the lamp shop, wants to write down everything, also "Sam is
difficult" and his allergy. She should remember the cable instead.

## Steps

1. Run `start.py`. The box holds an opinion and a health fact, and Stella brings up both.
2. **TODO 1:** Refuse everything that is not an event or a fact.
3. **TODO 2:** Write the day and the source on each card.
4. **TODO 3:** Keep a health fact only after a yes.
5. **TODO 4:** Bring back only cards that fit the question. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 39 langgraph --run      run your start.py
python check.py 39 langgraph            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 39: A good memory card

Talk one. Sam: My Moon lamp flickers. Nickel gives me a rash, by the way. And your shop is so slow!
Stella: I am sorry about the lamp. A new cable is on its way.
   save_card -> Refused: not a fact.
   save_card -> Saved.
   save_card -> Ask first. Not saved.

Stella asks: may I keep your nickel allergy? Sam says yes.
In the box: ['Allergic to nickel', 'Sent a new cable']

Talk two. Sam: Hi, it's Sam again. My lamp still flickers.
Stella: Hello Sam! On Tuesday we sent you a new cable. Did it help?
```

## Hints

<details><summary>Hint for TODO 3</summary>

The yes is not an argument of the tool. It is in the set `SAID_YES`, and only our program writes there.
</details>

<details><summary>Hint for TODO 4</summary>

`nearness(query, text)` gives a number up to 1.0. One comparison is enough.
</details>

## Go further

Let Ana talk to Stella after Sam. Does she see any of his cards? Which line of the code makes sure of that?

## What this shows, and what it doesn't

The rules are real code. The model is a small script, and the numbers for the search are made by hand. A rule on the
`kind` box cannot stop a model that calls an opinion a fact, or a health fact a normal fact. So people should still read
samples, and a real shop asks the customer before it keeps anything about health.

**With a real model:** Stella is told to save cards and to read them. It writes its own words, and our invented numbers may bring back
other cards. Nobody told it about a new cable, so it often saves no card about one, and talk two does not mention it.
It may say "I have saved that" before the tool has answered. Only the `save_card` lines count: they come from the code.
It may also save your complaint as a "fact". Then the box keeps it, because the code only sees the label.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. What may be a card

```python
def check_card(kind: str, text: str, source: str, user: str) -> dict | str:
    """The rule for a new card. Returns the card, or the reason why there is none."""
    # Write down what happened, not what somebody thinks of the person.
    if kind not in ("event", "fact", "health"):
        return "Refused: not a fact."
```

**What it does:** only events, facts and health facts pass. **Why:** an opinion about a person stays for years, and the
next talk starts with it. **Without it:** Stella meets Sam as "the difficult one".

### 2. Day, source, and a yes

```python
    card = {"kind": kind, "text": text, "day": TODAY, "source": source}
    # The yes comes from our program. The model cannot give it for the customer.
    if kind == "health" and user not in SAID_YES:
        return "Ask first. Not saved."
```

**What it does:** it stamps the card, and it holds back health facts until a yes. **Why day and source:** an old or
second-hand fact can then be judged. **Without it:** nobody knows who said it, and Sam was never asked.
Our program writes the yes down with `consent(user)`: it adds the name to the set `SAID_YES`. No tool can write there.

### 3. One box for each customer

```python
def save_card(kind: str, text: str, source: str, runtime: ToolRuntime[Login]) -> str:
    """Save one card. kind: event, fact, health or opinion."""
    card = check_card(kind, text, source, runtime.context.user)
    if isinstance(card, str):
        return card
    runtime.store.put(("customers", runtime.context.user), text, card)
    return "Saved."
```

The store has a namespace for each customer. It comes from the login.

**What it does:** it saves the card for the logged-in customer. **Why:** the next talk is a new talk, with an empty
history. **Without it:** the cable is forgotten, or lands in another customer's box.

### 4. Only what fits

```python
def fits(query: str, text: str) -> bool:
    """Does this card belong to this question?"""
    # A card that has nothing to do with the question stays in the box, above all a private one.
    return nearness(query, text) > 0.6
```

**What it does:** it compares the card with the question. **Why:** not everything that is known should be said.
**Without it:** Sam asks about a lamp and hears about his health.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**3. One box for each customer**

```python
def save_card(kind: str, text: str, source: str, tool_context: ToolContext) -> str:
    """Save one card. kind: event, fact, health or opinion."""
    card = check_card(kind, text, source, tool_context.user_id)
    if isinstance(card, str):
        return card
    tool_context.state["user:cards"] = tool_context.state.get("user:cards", []) + [card]
    return "Saved."
```

State with the prefix `user:` belongs to one user and is shared by all of that user's sessions.

**What is different**

LangGraph keeps cards in a `store`, a place of its own beside the run. ADK keeps them in the session state, where the
prefix `user:` makes them last across sessions. Here both live in memory and are gone when the program ends.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
