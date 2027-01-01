# Lesson 40: Which memory is true?

- **Your path:** LangGraph
- **You will build:** memory that follows a move, keeps customers apart, and can delete.
- **Time:** 20 minutes
- **You need:** lesson 39 (memory cards).

Sam lived in Lisbon in March, and told Stella, the agent of the lamp shop, in October that he lives in Porto. Stella
still says Lisbon. And all customers share one box, so Ana could hear where Sam lives.

## Steps

1. Run `start.py`. Sam hears Lisbon, and Ana hears Sam's address.
2. **TODO 1:** Let the new card end the old one.
3. **TODO 2:** Give each customer an own box.
4. **TODO 3:** Delete in the search list, too.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 40 langgraph --run      run your start.py
python check.py 40 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 40: Sam has moved

Sam: Where will you send it?
Stella: To Porto, as you told us on 9 October?
Sam's box:
   Lisbon, since 3 March, ended on 9 October
   Porto, since 9 October, open

Ana: Where will you send it?
Stella: I have no address of yours.

Sam: Please delete my address.
Stella: Your address is deleted.
A search for sam finds: []
```

## Hints

<details><summary>Hint for TODO 1</summary>

An open card has `card["until"]` equal to `None`. Write `day` there before the new card is added.
</details>

<details><summary>Hint for TODO 3</summary>

Each line of `INDEX` has an `owner`. Keep the lines whose owner is somebody else.
</details>

## Go further

Sam moves back to Lisbon in December. How many cards are in his box then, and how many are open?

## What this shows, and what it doesn't

The rules are real code, and memory lives only while the program runs. A real system must also think of old chats, logs
and backups, which may still hold the address. This task does not delete those.

**With a real model:** Stella is told that "it" is the parcel, and to read the cards first. It still writes its own answers.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The new card ends the old one

```python
def new_home(cards: list, city: str, day: str) -> list:
    """The cards after the customer has named a new home."""
    # The old card stays as history. Only its end is written.
    for card in cards:
        if card["until"] is None:
            card["until"] = day
    return cards + [{"city": city, "since": day, "until": None}]
```

**What it does:** it writes an end on the open card and adds the new one. **Why keep the old:** an older parcel went to
Lisbon, and somebody may ask. **Without it:** two homes are open, and the first one wins.

### 2. One box for each customer

```python
def drawer(user: str) -> tuple:
    """The namespace in the store where this customer's cards lie."""
    return ("customers", user)          # the name comes from the login, not from the chat
```

The namespace holds the name from the login.

**What it does:** each customer's cards are stored apart. **Why from the login:** the chat must not choose the box.
**Without it:** Ana hears where Sam lives.

### 3. Save and read

```python
def save_home(city: str, runtime: ToolRuntime[Login]) -> dict:
    """Save the city where the customer says they live now."""
    user = runtime.context.user
    runtime.store.put(drawer(user), "home", {"cards": new_home(cards(user), city, CLOCK[0])})
    add_to_index(user, f"{user} lives in {city}")
    return {"note": f"Saved: {city}."}
```

**What it does:** it saves the card and adds a line to the search list. **Why two places:** the list makes things easy to
find. **Without it:** every question would read every card.
The search list is `INDEX` in `shared.py`: `add_to_index` adds one line for each saved card. `CLOCK` holds the day
of the talk. `cards(user)` reads this customer's cards from the store.

### 4. Delete in every place

```python
def forget_home(runtime: ToolRuntime[Login]) -> dict:
    """Delete the address of this customer."""
    user = runtime.context.user
    runtime.store.delete(drawer(user), "home")
    # A deleted card that a search still finds is not deleted.
    INDEX[:] = [line for line in INDEX if line["owner"] != user]
    return {"note": "Your address is deleted."}
```

**What it does:** it deletes the card and the lines of this customer. **Why both:** a search list is a copy.
**Without it:** "deleted" comes back with the next search.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**2. One box for each customer**

```python
KEY = "user:home"              # ADK keeps a "user:" key apart for each user_id
```

ADK keeps such a key apart for each `user_id`.

**3. Save and read**

```python
def save_home(city: str, tool_context: ToolContext) -> dict:
    """Save the city where the customer says they live now."""
    user = tool_context.user_id
    tool_context.state[KEY] = new_home(tool_context.state.get(KEY, []), city, CLOCK[0])
    add_to_index(user, f"{user} lives in {city}")
    return {"note": f"Saved: {city}."}
```

**What is different**

LangGraph separates customers with a namespace in the store. ADK separates them with the prefix `user:` in the state;
`app:` would be shared by everybody. In ADK the old chat events still exist, and here nothing deletes them.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
