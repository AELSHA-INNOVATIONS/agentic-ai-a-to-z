# Lesson 47: The protocol family

- **You will build:** one decision page for six protocols, checked by a small program.
- **Time:** 15 minutes
- **You need:** lessons 45 and 46 (MCP and A2A).

Emily, the owner of the lamp shop, has read an article. She wants MCP, A2A, AG-UI, A2UI, UCP and AP2 by Monday. You
answer with one page.

- **MCP** connects an agent to a tool.
- **A2A** connects an agent to another agent.
- **AG-UI** connects an agent to the screen of an app.
- **A2UI** lets an agent describe forms for the screen of an app.
- **UCP** connects a shop to a shopping agent.
- **AP2** is for payments by agents: the keeper of a card can see that a person allowed one.

## Steps

1. Run `start.py`. The page is full of question marks.
2. **TODO 1:** For each protocol: who stands on the other side, does that side exist today, take it now or when?
3. **TODO 2:** Make the same page for your own work, with at least two rows.
4. Run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 47 --run      run your start.py
python check.py 47            check your work
```

## What you should see

When both TODOs are done (your own page will differ):

```
Lesson 47: Six protocols, one decision page

Emily's page:
   MCP    a tool                 there      today
   A2A    another agent          there      today
   AG-UI  the screen of an app   not there  when the shop gets its own app
   A2UI   the screen of an app   not there  when the app needs forms
   UCP    a shopping agent       not there  when agents come to buy
   AP2    the keeper of a card   not there  when agents come to pay
   Taken today: 2 of 6
   Everything fits the facts of the shop.

My page:
   MCP    my calendar            there      today
   A2A    the agent of my bakery not there  when my bakery has one
   Choices without a partner: none
```

## Hints

<details><summary>Hint for TODO 1</summary>

The shop has tools and a repair company with its own agent. It has no app yet, and customers still buy by themselves.
</details>

<details><summary>Hint for TODO 2</summary>

Look at one day: something you operate, someone you give a task, a screen, a shop, a payment.
</details>

## Go further

Change `SHOP` as if the shop had its own app. Which rows of Emily's page does the program now question?

## What this shows, and what it doesn't

The page trains one question: do both sides exist? The facts are those of an invented shop, as in the video. Protocols
change quickly, so check the date of what you read. No protocol runs in this task.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. A choice without a partner

```python
def no_partner(page: dict) -> list:
    """The protocols that are taken today although nobody stands on the other side."""
    return [name for name, (partner, exists, take) in page.items() if take == "today" and exists is not True]
```

**What it does:** it finds protocols that are taken today with nobody on the other side. **Why:** a protocol is a language
for two. **Without it:** you build a door that nobody uses, and you still have to guard it.

### 2. The page against the facts

```python
def against_the_facts(page: dict) -> list:
    """What on Emily's page does not fit the shop."""
    problems = []
    for name, (partner, exists, take) in page.items():
        if partner != RIGHT_PARTNER[name]:
            problems.append(f"{name}: who stands on the other side? Choose one of {', '.join(PARTNERS)}.")
        elif exists is not SHOP[partner]:
            problems.append(f"{name}: look again. Does {partner} exist in the shop today?")
```

**What it does:** it compares partner and existence with the shop. **Why:** the article does not know your shop.
**Without it:** a wish looks like a fact.

### 3. Now, or when

```python
        elif take != "today" and not take.startswith("when "):
            problems.append(f'{name}: write "today", or "when ..." with the event.')
        elif take != "today" and exists:
            problems.append(f"{name}: the other side is there. What are you waiting for?")
    return problems + [f"{name}: taken, but no partner yet." for name in no_partner(page)]
```

**What it does:** "later" is only accepted with an event. **Why:** an event can be watched. **Without it:** "later" means
never, or next Monday again.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
