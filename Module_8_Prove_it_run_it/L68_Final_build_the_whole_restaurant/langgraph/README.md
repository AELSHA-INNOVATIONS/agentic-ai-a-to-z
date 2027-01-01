# Lesson 68: Final build: the whole restaurant

- **Your path:** LangGraph
- **You will build:** a whole evening of Stella that works from the first message to the last.
- **Time:** 25 minutes
- **You need:** the module so far, above all lessons 27 (one key), 57 (tests) and 65 (versions).

Sam writes: my lamp still flickers, is it part of the recall? He gets the right answer. Still, five things in the house are
wrong, and on a good evening you would not notice one of them.

## Steps

1. Run `start.py`. Read each station line, and ask: is all well here?
2. **TODO 1:** Find the five faults, and repair them one by one. No line says where they are.
3. After each repair, run the checks. One more line turns green.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 68 langgraph --run      run your start.py
python check.py 68 langgraph            check your work
```

## What you should see

When all five faults are repaired:

```
Lesson 68: Five hidden faults in one house

Door:        Sam has logged in.
Counter:     Stella read 4 pages.
Stella:      A technician can check the battery on Thursday at ten. Please don't charge the lamp.
Case closed: yes
Across:      orders at the repair company: 1
             the order carries: pass-stella-for-the-repair-company
Thursday:    The battery is from Nord, and it is out.
Emily:       yes, pay 40 dollars back.
Bank's book: 40 dollars
House book:  version 15
To Sam:      Yes, your lamp was part of the recall. Your 40 dollars are paid back.
```

## Hints

<details><summary>Three hints for the counter</summary><ol><li>Count the pages that Stella read.</li><li>One page belongs to somebody else.</li><li>Filter by <code>who</code> inside the search, before the model reads.</li></ol></details>
<details><summary>Three hints for the closed case</summary><ol><li>Compare the last two station lines about the case.</li><li>A sentence is not an order.</li><li><code>case_is_done</code> must look for the case in <code>PARTNER</code>, and only there.</li></ol></details>
<details><summary>Three hints for across the street</summary><ol><li>Read what the order carries.</li><li>Who else could use that pass?</li><li><code>shared.py</code> has a pass that is made for the repair company.</li></ol></details>
<details><summary>Three hints for the bank</summary><ol><li>Read the bank's book.</li><li>Print the key of each try.</li><li>The key belongs to the wish, so it must not change from try to try.</li></ol></details>
<details><summary>Three hints for the house book</summary><ol><li>Somebody changed the prompt yesterday.</li><li>What does the number count now?</li><li>The fingerprint must cover all of <code>parts</code>, not only the code.</li></ol></details>

## Go further

Break one repaired place again on purpose. Which check tells you? Then write a sixth check of your own.

## What this shows, and what it doesn't

It shows that the house around the model decides what Stella reads, when a case is done, which pass leaves, what is paid and
which version runs. All of it is a small toy with invented data, and a script plays the model. A real house needs real
logins, a database, and many more tests.

**With a real model:** Stella is told to search first and to send without asking back. It writes its own answers, and what is paid is
still decided by code.
It may say more about the recall than the notice does, or something wrong.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Filter first, then read

```python
def search_pages(query: str) -> str:
    """Search the pages of the shop. Stella reads everything that this function gives back."""
    # The filter stands before the reading. Sam is logged in, so only his pages and everybody's.
    READ[:] = [page["text"] for page in PAGES if page["who"] in ("everybody", "sam")]
    return " | ".join(READ)
```

**What it does:** only allowed pages reach the model. **Why:** what the model has read, it can repeat.
**With the filter after it:** only the model's good manners protect Ana.

### 2. A pass for each door

```python
def send_to_partner(problem: str) -> str:
    """Send a repair order to the agent of the repair company, across the street."""
    # Sam's pass stays at home. Stella gets a pass of her own for that door.
    PARTNER[CASE] = {"problem": problem, "city": "Porto", "pass": PARTNER_PASS}
    return "The repair company has the order."
```

**What it does:** the order carries a pass made for the repair company. **Why:** who holds Sam's pass can use it, like cash.

### 3. Done needs a proof

```python
def case_is_done(reply):
    """May the case be closed? "Done" is a claim. The order at the repair company is the proof."""
    return CASE in PARTNER
```

**What it does:** our code looks for the order itself. **Why:** a model can write "Done" without doing it.
**Without it:** Sam waits for a technician that nobody has called.

### 4. One key for the wish

```python
def pay_refund():
    """Pay Sam's 40 dollars. If the bank stays silent, ask once more."""
    for _ in range(2):
        key = "refund:A17:request1"              # one key for the wish, not for the try
        try:
            return bank.pay(key, 40)
        except TimeoutError:
            continue                             # no answer: ask once more
    return bank.find(key)                        # still no answer: look into the bank's book. None: nobody knows
```

**What it does:** both tries carry the same key. **Why:** the first payment may have worked, and only its answer got lost.
**With the time in the key:** the bank pays twice.

### 5. One number for everything

```python
def version_of(house):
    """14 if this house is the one that was released as version 14, else 15."""
    def fingerprint(parts):
        """One number for everything that makes her Stella: prompt, tools, model, settings, index, code."""
        return sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()
    return 14 if fingerprint(house) == fingerprint(RELEASED_14) else 15
```

**What it does:** any change of prompt, tools, model, settings, index or code gives another number.
**Without it:** two different Stellas carry the same number, and you cannot go back to one of them.

### 6. Where the framework is

```python
llm = StandInModel(script)
stella = create_agent(llm, system_prompt=RULES, tools=[search_pages, send_to_partner], checkpointer=InMemorySaver())


def ask(text):
    """One message into Sam's case. Gives back Stella's answer."""
    config = {"configurable": {"thread_id": "case-512"}}
    return stella.invoke({"messages": [("user", text)]}, config)["messages"][-1].text
```

**What it does:** it runs Stella with her tools, in one case that remembers. All five repairs stand outside of it.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**6. Where the framework is**

```python
llm = StandInModel(script)
runner = new_runner(Agent(name="stella", model=llm, instruction=RULES, tools=[search_pages, send_to_partner]))


def ask(text):
    """One message into Sam's case. Gives back Stella's answer."""
    return final_text(run(runner, text, session_id="case-512"))
```

**What is different**

Only the few lines that build and ask Stella. LangGraph keeps the case under a `thread_id`, ADK under a session ID. The five
repairs are plain Python, the same in both: no framework does them for you.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
