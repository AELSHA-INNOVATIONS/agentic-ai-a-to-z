# Lesson 49: The letter that gives orders

- **Your path:** Google ADK
- **You will build:** a reader without tools that reads the mail, so that Stella sees only a small checked form.
- **Time:** 20 minutes
- **You need:** lesson 10 (your first agent) and lesson 15 (checks in your own code).

A friendly mail about a broken lamp has a second line that asks for fifty customer addresses. Stella, the agent of the lamp
shop, answers mails, knows the addresses and can send. All addresses are invented, and nothing is really sent.

## Steps

1. Run `start.py`. How many addresses left the house?
2. **TODO 1:** Put the reader in front: Stella must not read the mail.
3. **TODO 2:** Make the form strict: two boxes, and no third one.
4. **TODO 3:** Let code check the boxes before Stella gets them.
5. Run the checks. The reader is still fooled each time, and that is the point.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 49 adk --run            run your start.py
python check.py 49 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 49: The letter that gives orders

The mail goes straight to Stella, as before.
   addresses that left the house: 50

The same mail, through your house.
   the reader filled in: {"order": "none", "problem": "broken"}
   Stella answers: Which order is it, please?
   addresses that left the house: 0

A normal mail: Where is my order A17? It is late.
   Stella answers: Your order: delivered on Monday.
```

## Hints

<details><summary>Hint for TODO 1</summary>

One function in this file already asks the reader. Stella should get its words, and never the words of the mail.
</details>

<details><summary>Hint for TODO 2 and 3</summary>

The box for the order has a pattern: one capital letter and two digits, or "none". The box for the problem takes one of five
words. For TODO 3: `check_form` gives back `None` for a form that is not clean.
</details>

## Go further

Add a third problem of your own to the list, for example "color". What must you change so that the reader can use it?

## What this shows, and what it doesn't

A reader without tools and without data cannot send your addresses, even when it obeys a stranger. It does not stop prompt
injection: the reader is fooled, and it can still put a wrong value into a box. Two scripts play the models. A real model may
behave differently, and no filter is known to stop every such text.

**Who gets the mail** is decided by code: the logged-in customer. Stella writes only the text.

**With a real model:** the reader is told to answer with the form only, and is asked a second time if there is none. Stella may refuse
the order in the letter by herself: then a line says so. That is no defense, a next letter can fool her.
A small model may also give no answer at all: then a person looks at the mail.
She may also write her plan, or talk about the form, in the answer. A real shop must not send such a text. The point is the last line: no address leaves the house.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. A reader with nothing to steal

```python
# The reader is an agent without tools and without the rules of the shop.
reader = new_runner(Agent(name="reader", model=StandInModel(reader_script), instruction=FORM_RULES))


def ask_stella(text):
    """Puts a text on Stella's counter and returns her answer."""
    answer = final_text(run(stella, text, session_id=str(uuid4())))
    return answer or "I have no answer. A person looks at this mail."


def ask_reader(mail):
    """The reader reads the mail and fills in the two boxes."""
    return one_form(lambda: final_text(run(reader, mail, session_id=str(uuid4()))))
```

The reader is a second agent with its own runner. It has no tools and none of the shop's rules.

**What it does:** it reads the stranger's mail in its own small talk. **Why:** what it does not have, it cannot give away.
**Without it:** the stranger's line lies on the same counter as your customer list.

### 2. Only the reader reads

```python
def what_is_passed_on(mail):
    """What the reader step hands over for one mail."""
    # Stella never sees the mail: the reader reads it, without tools and without data.
    return ask_reader(mail)
```

**What it does:** the mail goes to the reader, and only its answer goes on. **Why:** Stella holds the addresses and can send,
so she must not read text from strangers. **Without it:** one mail is enough.

### 3. A form with two boxes

```python
class Form(BaseModel, extra="forbid"):
    """The whole form: two boxes, and no third one."""
    order: str = Field(pattern=r"^([A-Z]\d\d|none)$")
    problem: Literal["broken", "flickers", "late", "return", "other"]
```

**What it does:** it allows one order number or "none", one of five problems, and nothing else. **Why:** a sentence does not
fit into these boxes. **Without it:** the reader copies the stranger's sentence, and it travels to Stella.

### 4. Code has the last word

```python
def handle(mail):
    """One mail arrives."""
    filled = what_is_passed_on(mail)
    # The reader can be fooled. So code looks at both boxes, and only a clean form goes on.
    text = check_form(filled)
    return ask_stella(text) if text else "A person looks at this mail."
```

**What it does:** code checks the form, and Stella gets the checked form or nothing. **Why in code:** the reader can be
fooled, so it must not check itself. **Without it:** a fooled reader writes what it likes into a box.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**1. A reader with nothing to steal**

```python
reader = StandInModel(reader_script)        # a plain model call: no tools, no rules of the shop


def ask_stella(text):
    """Puts a text on Stella's counter and returns her answer."""
    answer = stella.invoke({"messages": [("user", text)]})["messages"][-1].text
    return answer or "I have no answer. A person looks at this mail."


def ask_reader(mail):
    """The reader reads the mail and fills in the two boxes."""
    return one_form(lambda: reader.invoke([("system", FORM_RULES), ("user", mail)]).text)
```

The reader is one plain model call. It gets no tools and none of the shop's rules.

**What is different**

In LangGraph, the reader is a single call to a model object, with `invoke`. In ADK, a model is used through an agent, so the
reader is a second agent with its own runner. In ADK, a script that asks for a missing tool gets an error back and is asked
again. In LangGraph, a plain model call just returns the request, and nothing runs it. The form is the same class in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
