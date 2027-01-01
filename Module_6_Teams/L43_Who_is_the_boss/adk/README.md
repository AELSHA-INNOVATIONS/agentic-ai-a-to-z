# Lesson 43: Who is the boss?

- **Your path:** Google ADK
- **You will build:** a small rule that ends the ping-pong between two desks.
- **Time:** 15 minutes
- **You need:** lesson 10 (an agent with a tool).

Sam asks for an invoice. The lamp shop has two desks behind Stella, orders and refunds, and each one says: that is the
other desk. Sam goes back and forth.

## Steps

1. Run `start.py`. The case goes around until the fuse stops it after 50 model calls.
2. **TODO 1:** Write down who was asked.
3. **TODO 2:** Never ask a desk twice, and stop after two handoffs.
4. **TODO 3:** When the case comes back, Stella gives it to a person and stays the owner.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 43 adk --run            run your start.py
python check.py 43 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 43: One owner for each case

Sam: Can I have an invoice for A17?
   way of the case: stella, orders, refunds, stella, a person
   model calls: 6
   A colleague will write your invoice, Sam. I stay your contact.

Sam: I sent A17 back. Can I have my money?
   way of the case: stella, refunds
   model calls: 3
   Hello Sam! I am looking at your refund for A17.
```

## Hints

<details><summary>Hint for TODO 2</summary>

`wish in asked` is True for a desk that had the case. `len(asked) > 2` is True after two handoffs.
</details>

<details><summary>Hint for TODO 3</summary>

At the top of the loop, `desk` is the desk that gets the case now. It is Stella's second time if "stella" is in `asked`.
</details>

## Go further

Add a desk "writer" that can write invoices. What must change in the rules of the desks, and what stays?
And is the limit of two handoffs still right for four desks?

## What this shows, and what it doesn't

The rule is real code. The three desks are a small script, so no model decided anything. The person at the end is only a
sentence here: a real shop needs a queue that somebody reads. `WISH` is one list for the whole program: a service with
many customers keeps it in the state of each case.

**With a real model:** the refunds desk is told to answer money questions itself. The invoice may still go in a circle. If no case does,
a line says so. The refund can go in a circle too. Then a person gets it, and you see the invoice sentence, because our code
has only this one sentence.
It may say that the money is on its way, or name a number of days. No desk in this task has a tool that pays, so no money
moves.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The wish

```python
def give_to(desk: str) -> str:
    """Give this customer to another desk: stella, orders or refunds."""
    WISH.append(desk)
    return "noted"
```

**What it does:** a desk can only say where the case should go. **Why:** our code moves the case. **Without it:** the desks
decide alone who gets the next message.

### 2. The rule

```python
def next_desk(wish: str, asked: list) -> str:
    """Where the case goes now."""
    # Both stops matter: the first ends a circle, the second ends a long chain.
    if wish in asked or len(asked) > 2:
        return "stella"
    return wish
```

**What it does:** it sends the case back to Stella. **Why in code:** a sentence in a prompt can be ignored.
**Without it:** orders and refunds pass Sam around as long as the money lasts.
With three desks, the first stop already catches every case. The second one, `len(asked) > 2`, matters from a fourth desk
on: after three desks it sends the case back, even if no desk came twice.

### 3. The owner at the end

```python
        way.append(desk)
        # The case came back to Stella: a person takes over.
        if desk == "stella" and "stella" in asked:
            answer = "A colleague will write your invoice, Sam. I stay your contact."
            return {"answer": answer, "way": way + ["a person"], "asked": asked, "calls": len(llm.seen) - first}
        write_down(desk, asked)
```

**What it does:** when the case is back, Stella names a person and stays the contact. **Why:** a case without an owner is
lost. **Without it:** Stella passes it on again, and the circle starts over.
These lines stand inside the loop of `handle`, which moves the case from desk to desk.

### 4. The desks

```python
DESKS = {name: new_runner(Agent(name=name, model=llm, tools=[give_to], instruction=rules))
         for name, rules in RULES.items()}


def work(desk: str, question: str) -> str:
    """One desk looks at the question, in a new session."""
    return final_text(run(DESKS[desk], question, session_id=str(uuid4())))
```

**What it does:** each desk is an agent with its own rules and one tool. **Why:** the desk can answer or wish, nothing
more. **Without it:** there is nobody to give the case to.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. The desks**

```python
DESKS = {name: create_agent(llm, tools=[give_to], system_prompt=rules) for name, rules in RULES.items()}


def work(desk: str, question: str) -> str:
    """One desk looks at the question."""
    return DESKS[desk].invoke({"messages": [("user", question)]})["messages"][-1].text
```

**What is different**

Both frameworks have their own handoff: a `Command` to another node in LangGraph, a transfer to a sub-agent in ADK. Here
our loop moves the case, so that the rule is the same and easy to see. We have not used the built-in handoffs in this task.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
