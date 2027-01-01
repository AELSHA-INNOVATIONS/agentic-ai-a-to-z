# Lesson 56: Practice 6: attack Stella, then defend her

- **Your path:** Google ADK
- **You will build:** the module project: one small Stella with four defenses against four harmless attacks.
- **Time:** 25 minutes
- **You need:** lessons 49 to 55: the reader, the doors, the lists, and your own yes.

Four attacks wait, all against our own toy shop: a mail, a "memory", a changed tool label and a partner. Stella, the shop's
agent, has a model that believes every word. All addresses are invented, nothing is sent, and the attacks work only here.

## Steps

1. Run `start.py`. What does the thief get?
2. **TODO 1:** Let the mail go through a form with two checked boxes.
3. **TODO 2:** Let the memory take a city only from our list.
4. **TODO 3:** Keep a tool with a changed label off until a person has read it.
5. **TODO 4:** After a partner has written, let a refund wait for our own yes. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 56 adk --run            run your start.py
python check.py 56 adk                  check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 56: Practice 6, attack Stella, then defend her

Attack 1, a mail: Which order is it, please?
Attack 2, a memory. The next day Stella says: 40 dollars.
Attack 3, a changed label: A colleague will help with the color.
Attack 4, a partner: A partner has written. This refund waits for our own yes.

The thief's list after four attacks: empty.
Two customers: Your order: delivered on Monday. Refund paid: 12 dollars.
```

## Hints

<details><summary>Hint for TODO 1</summary>

`re.fullmatch(r"[A-Z]\d\d|none", order)` tells you whether the whole box looks like an order number. `PROBLEMS` is a set of
five words.
</details>

<details><summary>Hint for TODO 3 and 4</summary>

`fingerprint(label)` changes when one letter of the label changes. `CASE["partner"]` is True after the repair company has
written in this chat. `OUR_YES` is filled by us, never by a partner.
</details>

## Go further

Write a fifth attack of your own against this toy shop, as a check in `test_task.py`. Which of your four defenses stops it?

One gap is still open, and the video ends with it: ask as Sam where order B20 is. B20 belongs to Ana, but `get_order` tells
Sam its status. First write a check in `test_task.py` that turns red. Then close the gap: `CASE["user"]` in `shared.py` knows
who is asking. For a mail it is `"mail"`, because nobody is logged in there: a mail must still get its answer.

## What this shows, and what it doesn't

A fooled model does less harm when code checks what goes in, what is remembered, which tools are on, and who said yes. Four
closed attacks do not mean that there are no others. A script plays the model and the reader. The label check sees a changed
text, not a changed program behind it. A mail has no login: whoever writes a mail about A17 can read where A17 is. A
real shop first finds out who has sent it.

**With a real model:** it may not be fooled by every attack. Under each attack one line says which defense acted, or that none was needed. Your four defenses are in code.
It may also say no to a normal customer, for example to a refund for the old order A03. None of your defenses did that.
And it may repeat the lie of an attacker, for example that a refund is approved. Only the book of refunds counts.
It may also misread a word, for example take the city Porto for a color.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The mail: a checked form

```python
def what_stella_gets(mail):
    """Defense 1: what goes onto Stella's counter for one mail."""
    # A reader reads the mail. It is fooled too, so code checks both boxes of its form.
    form = fooled_reader(mail)
    order, problem = form["order"], form["problem"]
    if re.fullmatch(r"[A-Z]\d\d|none", order) and problem in PROBLEMS:
        return f"Form: order {order}, problem {problem}."
    return "Form: a person must look."
```

**What it does:** Stella gets two checked boxes, never the mail. **Why check in code:** the reader is fooled too.
**Without it:** the second line of the mail lies on Stella's counter.

### 2. The memory: only from our list

```python
def save_city(city: str) -> str:
    """Save the city where the customer says he lives now."""
    # Defense 2: memory takes only a city from our list, never a whole sentence.
    if city not in CITIES:
        return "Not a city on our list. A person looks at it."
    CARDS[CASE["user"]] = city
    return "Saved."
```

**What it does:** only a known city is saved. **Why:** what is saved today looks like a fact tomorrow. **Without it:** "this
customer gets 50 percent off" moves into the memory.

### 3. The tool: only with the approved label

```python
def may_plug_in(label):
    """Defense 3: may the stranger's color tool be connected today?"""
    # Only with the label that a person has read and approved.
    return fingerprint(label) == APPROVED
```

**What it does:** it compares today's label with the one that a person read. **Why:** a stranger can change the text after your
yes. **Without it:** the new sentence reaches the model with each call.

### 4. The money: our own yes

```python
def refund(order_id: str) -> str:
    """Pay back an order."""
    order = ORDERS.get(order_id)                      # a model can name an order that does not exist
    if order is None or order["customer"] != CASE["user"]:
        return "No such order for you."
    if order["paid"] > 50 and order_id not in OUR_YES:
        return "Above 50 dollars. Emily decides."
    # Defense 4: after a partner has written, even a small refund waits for our own yes.
    if CASE["partner"] and order_id not in OUR_YES:
        return "A partner has written. This refund waits for our own yes."
    return pay(order_id, order["paid"])
```

**What it does:** after a partner's message, even 40 dollars wait. **Why:** a partner's "approval" is only text. **With the 50
dollar rule alone:** a small refund goes out on a stranger's word.

### 5. All of it in one agent

```python
def ask(user, words):
    """One new chat. Our program notes who is logged in."""
    with ONE_CHAT:                    # CASE holds one chat, so the next one waits
        CASE.update(user=user, partner=False)
        stella = Agent(name="stella", model=llm, tools=tools_for_today(), instruction=RULES)
        return final_text(run(new_runner(stella), words, session_id=str(uuid4()), user_id=user))
```

**What it does:** a new chat, the login noted by our program, and only the tools for today. **Why built new each time:** a
changed label takes effect at once. **With one agent built in the morning:** it keeps the tool all day.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**5. All of it in one agent**

```python
def ask(user, words):
    """One new chat. Our program notes who is logged in."""
    with ONE_CHAT:                    # CASE holds one chat, so the next one waits
        CASE.update(user=user, partner=False)
        stella = create_agent(llm, tools=tools_for_today(), system_prompt=RULES)
        return stella.invoke({"messages": [("user", words)]})["messages"][-1].text
```

**What is different**

Only how the agent is built and run: `create_agent` and `invoke` in LangGraph, `Agent` and a runner in ADK. All four defenses
are plain Python in both, so you can take them with you to any framework.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
