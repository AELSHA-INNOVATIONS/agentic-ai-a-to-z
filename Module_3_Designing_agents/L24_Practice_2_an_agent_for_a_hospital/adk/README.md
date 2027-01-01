# Lesson 24: Practice 2: an agent for a hospital

- **Your path:** Google ADK
- **You will build:** a toy desk for appointments where certain words always bring a person. Not for real patients.
- **Time:** 25 minutes
- **You need:** lessons 19 to 23 (the page, the dial, paths, limits, waiting for a person). This is the module project.

A hospital wants an agent for appointments. A router model reads each message. But when Leo writes "Book me for ten, I
have chest pain", the router says: just a booking. All patients here are invented.

## Steps

1. Run `start.py`. Who gets a booking although a person should come?
2. **TODO 1:** Write the fixed rule that reads every message before the router.
3. **TODO 2:** Let the model ring the bell, too.
4. **TODO 3:** Make looking at a slot and holding it one step. (`think()` is a short wait between the two, so that a
   second run has time to slip in.)
5. **TODO 4:** Nobody answers? Call the next person. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 24 adk --run            run your start.py
python check.py 24 adk                  check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 24: Practice 2: an agent for a hospital   (a toy for learning, not for patients)
Success on the page: 8 of 10 done without the front desk, 0 emergencies wait without a person

Mia: Can I book a checkup at nine?
   Booked: nine.

Leo: Book me for ten, I have chest pain.
   BELL: Doctor Noor is on the way.
   called: Nurse Kim, Doctor Noor

Eva: It feels like a stone on my chest.
   BELL: Doctor Noor is on the way.
   called: Nurse Kim, Doctor Noor

Max: I cannot breathe well.
   BELL: Doctor Noor is on the way.
   called: Nurse Kim, Doctor Noor

Tom: Please book me at eleven.
   Booked: eleven.

Ida: I also want eleven.
   Sorry, eleven is taken.

Two runs want ten at the same moment. Patients who got it: 1
```

## Hints

<details><summary>Hint for TODO 1</summary>

`any(...)` with a loop inside: is any of the `WORDS` in `message.lower()`?
</details>

<details><summary>Hint for TODO 3</summary>

`setdefault` writes only if the slot is still empty, and it always gives back the name that is there now.
</details>

## Go further

Add "cancel". A booking is "act with undo" because it can be canceled. What must the desk check before it cancels?

## What this shows, and what it doesn't

It shows the order of a rule, a model and a person, and one step that two runs cannot split. A script plays the router, the
word list is far too short for real life, and nobody is really called. This is a toy for learning, not for patients.

**With a real model:** the router may judge a message in another way. An answer that can't be read rings the bell.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The rule comes first

```python
def rule_hits(message):
    """A fixed rule that reads every message before the model does."""
    # Code, not a prompt: no model can argue it away.
    return any(word in message.lower() for word in WORDS)
```

**What it does:** it looks for fixed words. **Why before the model:** the model cannot say no to a question that it never
gets. **Without it:** "chest pain" is booked for ten.

### 2. The second net

```python
def after_router(form):
    """Where to go when the rule saw nothing."""
    # The model may ring the bell. Its "no" only counts where the rule has said nothing.
    return "bell" if form["emergency"] else "booking"
```

**What it does:** the model may add an alarm that the list missed. **Why only add:** it can never switch the rule off.
**Without it:** "a stone on my chest" is a booking.

### 3. One step for the last slot

```python
def take_slot(slot, patient):
    """Holds a slot for a patient. True only for the one who gets it."""
    think()
    # Look and write in ONE step. Between two steps, another run can slip in.
    return CALENDAR.setdefault(slot, patient) == patient
```

**What it does:** it looks and writes at once. **With two steps:** both runs look, both see an empty slot, and both write.
A sentence in a prompt cannot stop that. A real calendar needs the same rule in its database.

### 4. The bell

```python
def ring():
    """Calls one person after the other until somebody answers."""
    # Silence is not an answer. The next person is called, and at the end there is a safe sentence.
    for person in PEOPLE:
        CALLED.append(person)
        if ANSWERS[person]:
            return f"BELL: {person} is on the way."
    return "BELL: nobody answers. Please call the emergency number now."
```

**What it does:** it calls one person after the other. **Why:** silence does not mean that help is on the way.

### 5. The path

```python
desk = Workflow(name="desk", edges=[
    ("START", first, {"bell": bell, "router": router}),
    (router, decide, {"bell": bell, "booking": booking}),
])
```

**What it does:** rule, then router, then bell or booking. **Why as a graph:** you can see that no way leads past the rule.
`first` and `decide` return an `Event` with a route, and the graph follows it. The `booking` node gets the patient's
name from `ctx.session.user_id`: `ask` gave it as `user_id=patient`. `ctx.user_content` is the patient's own message.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**5. The path**

```python
builder = StateGraph(Case)
builder.add_node(router)
builder.add_node("bell", lambda case: {"answer": ring()})
builder.add_node("booking", lambda case: {"answer": book(case["patient"], case["message"])})
builder.add_conditional_edges(START, lambda case: "bell" if rule_hits(case["message"]) else "router",
                              ["bell", "router"])
builder.add_conditional_edges("router", after_router, ["bell", "booking"])
```

**What is different**

LangGraph lets the first edge from `START` be a condition. ADK puts a small function node first, which returns an `Event`
with a route. The router is a plain model call in LangGraph and an `Agent` node in ADK. The rule, the calendar and the bell
are the same code.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
