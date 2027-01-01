# Lesson 21: Patterns with a fixed path

- **Your path:** Google ADK
- **You will build:** a sorter that puts each letter into a tray, and desks with their own rules and tools.
- **Time:** 20 minutes
- **You need:** lesson 10 (your first agent).

Stella, the AI agent of a small lamp shop, reads every letter with one giant prompt. Somebody added a line for complaints,
and now Sam, who only wants his 40 dollars back, gets a gift that he never asked for.

## Steps

1. Run `start.py`. Who gets a gift? Who answers the question about clocks?
2. **TODO 1:** Draw the paths from the sorter to the three desks.
3. **TODO 2:** Add the tray for "not sure", which goes to a person.
4. **TODO 3:** Give each desk only its own rules and tools.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 21 adk --run            run your start.py
python check.py 21 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 21: Patterns with a fixed path

Where is my order A17?
   order_desk: A17 was delivered on Monday.

I want a refund of my 40 dollars for A17.
   refund_desk: I'm so sorry! Your 40 dollars are on the way.

My lamp arrived broken and I am angry!
   complaint_desk: I'm so sorry about that. And a gift on top.

Do you also repair clocks?
   person: A colleague reads this letter.

When did A17 arrive? And my bulb is dead. I am not happy!
   person: A colleague reads this letter.

Gifts for refunds: before 1, now 0.
```

## Hints

<details><summary>Hint for TODO 1</summary>

Only the table `WAYS` changes. The names of the desks are the keys of `RULES` in `shared.py`, one folder up.
</details>

<details><summary>Hint for TODO 3</summary>

Both functions get the name of the desk. `RULES[desk]` gives the desk's own rules. Do the same for the tools.
</details>

## Go further

Split the mixed letter: let the sorter fill one form for each problem, send each part to its desk, and join the two answers.

## What this shows, and what it doesn't

It shows routing: fixed paths, and rules that stay at their desk. Two small scripts play the model: the sorter looks for a
few words, and the desk follows each rule that it finds. A real sorter can be sure and wrong, so test it with real letters.

**With a real model:** the sorter may choose another tray, and the desks write their own answers. If the one big prompt gave no gift,
a line says so.
A small model may promise things that no tool did, such as a new lamp or a credit, or name a day that is wrong. A desk
only has the tools in the table, so nothing of that happens. In a real shop you would check the letter before it goes out.
A desk may also misunderstand a letter, or ask for a number that is already in it.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Trays, desks, doubt

```python
# Which tray leads to which desk.
WAYS = {"order": "order_desk", "refund": "refund_desk", "complaint": "complaint_desk", "not_sure": "person"}


def tray_for(form):
    """Reads the form of the sorter."""
    # "Sure" is only the model's own word, but "not sure" is a useful warning. A person looks.
    return form["tray"] if form["sure"] else "not_sure"
```

**What it does:** the table names the desk for each tray, and doubt has its own tray. **Why:** the model may choose a tray,
but we decide which trays exist. **Without "not sure":** the clock letter lands in a wrong tray, and nobody notices.

### 2. Each desk, its own page

```python
def rules_for(desk):
    """The rules that this desk puts on the counter."""
    # A desk reads its own rules only. So the sentence about gifts cannot reach a refund.
    return RULES[desk]


def tools_for(desk):
    """The tools that this desk has."""
    return TOOLS_FOR[desk]              # a desk that nobody wrote into the table gets no tools, only an error
```

**What it does:** a desk gets its own rules and tools. **Why:** what is not on the counter cannot change the answer, and a
tool that is not there cannot be used. **With one big prompt:** a rule for complaints changes a refund answer.

### 3. The sorter fills in a form

```python
def way(ctx, node_input: Slip):
    """Reads the form and names the path. The desk gets the letter itself."""
    return Event(route=tray_for(read_slip(node_input.model_dump_json())), output=ctx.user_content.parts[0].text)
```

**What it does:** the model writes the tray and "sure or not", and our code reads it. **Why a form:** code can branch on a
field, not on a long sentence.

### 4. The path

```python
def build():
    """Draws the path: sort first, then exactly one desk."""
    sorter = Agent(name="sorter", model=sorter_model, instruction=SORT, output_schema=Slip)
    desks = {name: person if name == "person" else agent_for(name) for name in set(WAYS.values())}
    routes = {tray: desks[name] for tray, name in WAYS.items()}
    return Workflow(name="stella", edges=[("START", sorter, way), (way, routes)])
```

**What it does:** one start, one sorter, then exactly one desk. In ADK this path is a `Workflow`. `edges` lists the steps.
`way` returns an `Event` with a `route`, the name of the tray, and the dictionary `routes` says which desk comes next. **Why fixed:** we know the steps, so we draw them. **What
would go wrong:** a tray without a path would leave a letter without an answer.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**3. The sorter fills in a form**

```python
def sort(case: Case):
    """The model fills in the form. Our code reads it."""
    return {"tray": tray_for(read_slip(sorter.invoke([("system", SORT), ("user", case["letter"])]).text))}
```
```python
def build():
    """Draws the path: sort first, then exactly one desk."""
    builder = StateGraph(Case)
    builder.add_node("sort", sort)
    builder.add_edge(START, "sort")
```

**4. The path**

```python
    for desk in sorted(set(WAYS.values())):
        if desk == "person":
            builder.add_node(desk, lambda case: {"desk": "person", "answer": PERSON_TEXT})
        else:
            builder.add_node(desk, lambda case, desk=desk: {"desk": desk, "answer": work(desk, case["letter"])})
        builder.add_edge(desk, END)
    builder.add_conditional_edges("sort", lambda case: case["tray"], WAYS)
    return builder.compile()
```

**What is different**

LangGraph draws the path with `add_conditional_edges` and a table from tray to node. ADK draws it with `Workflow`: the
sorter has an `output_schema`, the next node returns an `Event` with a route, and a dictionary leads to the desks. The
rules, the tools and the trays are the same.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
