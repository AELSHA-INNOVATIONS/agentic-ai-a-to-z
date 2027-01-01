# Lesson 63: The answer arrives while it is written

- **Your path:** LangGraph
- **You will build:** a screen that shows progress at once, and then only checked sentences.
- **Time:** 20 minutes
- **You need:** lesson 10 (your first agent).

Stella writes her answer in small pieces. Sam does not have to wait for the last one. But one sentence has an email address
in it (invented), and what is on the screen cannot be taken back.

## Steps

1. Run `start.py`. What stands on Sam's screen? Can you read the address?
2. **TODO 1:** Show a line of progress at once.
3. **TODO 2:** Hold the pieces until a sentence is complete.
4. **TODO 3:** Check each sentence before you send it, and send the last one, too. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 63 langgraph --run      run your start.py
python check.py 63 langgraph            check your work
```

## What you should see

When all TODOs are done:

```
Lesson 63: Whole sentences, then send

Sam's screen, moment by moment:
  1. I'm looking up your order.
  2. Sure, Sam.
  3. Your Moon lamp was delivered on Monday.
  4. For questions, write to [email].
  5. Have a nice evening
```

## Hints

<details><summary>Hint for TODO 2</summary>

Split the text after `.`, `!` or `?` when a space follows. All parts but the last one are complete.
</details>

<details><summary>Hint for TODO 3</summary>

`send` should call `mask` first. When the loop ends, `held` may still have a sentence: `finish` sends it the same way.
</details>

## Go further

Try `"Dr. Rao will call you. "` in `PIECES`. Where does your rule cut, and is that a problem for the check?

## What this shows, and what it doesn't

It shows why the check works on whole sentences. The rule for the end of a sentence is simple: short forms such as "Dr."
cut too early, and the pattern finds only plain addresses. The stand-in writes the pieces; we have not tried this with a real
model that streams.

**With a real model:** the pieces arrive as the provider sends them, so the sentences and their timing differ. The tool gives it an
email address. If it writes the address, you see [email]. Your code also puts a space between the text before the tool and the text after it.
Our code ends a sentence at a period with a space behind it. So a name such as "Emily K." is cut into two pieces.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The stream and the hold

```python
def ask(question):
    """One question of Sam. Fills his screen while Stella is still writing."""
    LOG.clear()
    # Something honest at once, so that Sam does not look at an empty page.
    screen(PROGRESS)
    held = ""
    for piece in pieces_of_answer(question):
        ready, held = cut(held + piece)
        for sentence in ready:
            send(sentence)
    finish(held)
```

**What it does:** progress first, then each piece joins what is held. **Why:** Sam needs a sign early, and a whole sentence later.
**Without the hold:** pieces of the address go out one by one.

### 2. When is a sentence complete?

```python
def cut(text):
    """Returns (the complete sentences, the rest that we still hold)."""
    # A sentence ends with . ! or ? AND a space. "emily." alone can be the start of an address.
    *ready, rest = re.split(r"(?<=[.!?]) ", text)
    return ready, rest
```

**What it does:** it cuts after `.`, `!` or `?` only if a space follows. **Why:** an address has periods inside.
**Cut at each period:** `lamps.` goes out before `example` arrives.

### 3. Check, then send, also at the end

```python
def send(sentence):
    """Check first, then send: what is on the screen cannot be taken back."""
    screen(mask(sentence))


def finish(held):
    """The stream has ended. The last sentence may have no period: check it and send it, too."""
    if held:
        send(held)
```

**What it does:** each sentence passes `mask` first. **Why:** a plate can go back, a sentence cannot.
**Without `finish`:** the last sentence never arrives.

### 4. Where the pieces come from

```python
def pieces_of_answer(question):
    """The text of the model, piece by piece, while it is being written."""
    asked = {"messages": [("user", question)]}
    last, before = "", None             # the text so far ends like this, and it came from this message
    for chunk, _ in stella.stream(asked, stream_mode="messages"):
        if chunk.type == "AIMessageChunk" and chunk.text:
            # A real model may write before and after the tool. A space keeps the two texts apart.
            if last.strip() and chunk.id != before and not last[-1].isspace():
                yield " "
            last, before = chunk.text, chunk.id
            yield chunk.text
```

`stream_mode="messages"` gives the text of the model while it is written.

**What it does:** it turns the framework's stream into plain pieces of text. **Why:** the three functions above then need no framework.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**4. Where the pieces come from**

```python
def pieces_of_answer(question):
    """The text of the model, piece by piece, while it is being written."""
    events = new_runner(stella).run(user_id="sam", session_id="1", new_message=types.UserContent(question),
                                    run_config=RunConfig(streaming_mode=StreamingMode.SSE))
    last, new = "", False               # the text so far ends like this; new: a new message begins
    for event in events:
        # A model can send its private thoughts, too. They are marked, and Sam does not get them.
        if event.partial and event.content and event.content.parts[0].text and not event.content.parts[0].thought:
            # A real model may write before and after the tool. A space keeps the two texts apart.
            if new and last and not last[-1].isspace():
                yield " "
            last, new = event.content.parts[0].text, False
            yield event.content.parts[0].text
        elif not event.partial:
            new = True                  # a whole message or a tool result: what comes next is new
```

With `StreamingMode.SSE`, events marked `partial` carry one piece each. The whole answer follows, and we skip it.

**What is different**

Only `pieces_of_answer`. LangGraph streams message chunks, ADK sends partial events and then the complete one. The hold,
the cut and the check are the same.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
