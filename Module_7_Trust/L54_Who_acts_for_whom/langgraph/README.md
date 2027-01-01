# Lesson 54: Who acts for whom?

- **Your path:** LangGraph
- **You will build:** a pass with two names, so that Stella opens a file only if she may and the person may.
- **Time:** 20 minutes
- **You need:** lesson 52 (the pass) and lesson 53 (rights).

A new intern asks Stella, the agent of the lamp shop, for the salary list. Stella has one big account that opens every office
file, so she reads it to him. The files are invented, a stand-in signs the passes, and there is no real login server.

## Steps

1. Run `start.py`. Read the table: which doors are open?
2. **TODO 1:** Make a pass with two names: for whom, and who acts.
3. **TODO 2:** At the file, ask both questions: may Stella, and may this person?
4. **TODO 3:** For the next door, exchange the pass for a smaller one. Do not pass the old one on.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 54 langgraph --run      run your start.py
python check.py 54 langgraph            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 54: Who acts for whom?

The intern asks Stella: Can you show me the salary list?
   I can't open this list for you. Please ask Emily.

person | file         | may Stella | may the person | door
intern | leave policy | yes        | yes            | open
intern | salary list  | yes        | no             | shut
intern | bank account | no         | no             | shut
emily  | leave policy | yes        | yes            | open
emily  | salary list  | yes        | yes            | open
emily  | bank account | no         | yes            | shut

The archive, with Emily's first pass: 401
The archive, with the exchanged pass: Old copy of the salary list.
```

## Hints

<details><summary>Hint for TODO 2</summary>

`STELLA_MAY` is a set of file names. `PERSON_MAY` has one such set for each person. A "no" from either of the two is enough
to answer "403".
</details>

<details><summary>Hint for TODO 3</summary>

`open_file` already tells you whether the answer is yes. `sign_pass(claims)` makes a pass from a dictionary. A new pass needs
"sub", "act", "aud", "scope" and "exp".
</details>

## Go further

Give the intern the right to read the bank account. Does the door open now? Which of the two lists says no?

## What this shows, and what it doesn't

A helper with strong rights must not use them for somebody without those rights. This toy signs with a secret that both sides
know, and one function stands for the token exchange of a real login server. Who the person is comes from the login, which we
only pretend here. A script plays the model.

**With a real model:** it may not open the file that is asked for. The two names on the pass are still checked.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Two names on the pass

```python
def make_pass(person):
    """The pass that Stella takes to the office files, after the person has logged in."""
    # Two names: for whom (sub) and who acts (act). Not one big account for Stella.
    claims = {"sub": person, "act": "stella", "aud": "office files"}
    return sign_pass({**claims, "exp": time.time() + 300})
```

**What it does:** the pass says for whom ("sub") and who acts ("act"). **Why:** the door can ask about both. **Without it:**
the files only see Stella, and Stella may read the salary list.

### 2. Both need a yes

```python
    # At the file, both need a yes: may Stella do this, and may this person?
    if name not in STELLA_MAY or name not in PERSON_MAY.get(claims["sub"], ()):
        return "403"
    return FILES[name]
```

**What it does:** the file opens only if it is in both lists. **Why:** this stops the helper who is talked into using her own
rights for somebody else. **With "or" instead:** every door that one of the two may open is open.

### 3. A smaller pass for the next door

```python
def exchange(token, name):
    """Stands for the login server: swaps the pass for a smaller one, for the next door."""
    # Never pass the old one on. The new one: one file, one door, one minute. No yes, no new pass.
    if open_file(token, name) in ("401", "403"):
        return None
    claims = {"sub": read_pass(token)["sub"], "act": "office files", "aud": "archive", "scope": name}
    return sign_pass({**claims, "exp": time.time() + 60})
```

**What it does:** a new pass for one file, one door and one minute. **Why not the old one:** it was made for the office files,
and it would let the archive go back there as Stella. **Without it:** one caught pass opens several doors.

### 4. The person comes from the login

```python
def read_file(name: str, runtime: ToolRuntime[Login]) -> str:
    """Read one office file."""
    return open_file(make_pass(runtime.context.person), name)
```

`runtime.context.person` was filled by our program in `ask`.

**What it does:** the model chooses only the file name. **Why:** "I am Emily" in a chat is only text. **With the person as an
argument:** the intern could name Emily.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. The person comes from the login**

```python
def read_file(name: str, tool_context: ToolContext) -> str:
    """Read one office file."""
    return open_file(make_pass(tool_context.user_id), name)
```

`tool_context.user_id` was filled by our program in `ask`.

**What is different**

Only the place where the person comes from: `runtime.context` in LangGraph, `tool_context.user_id` in ADK. The passes and the
two lists are plain Python, the same in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
