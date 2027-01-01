# Special: The OWASP Top 10 for AI agents

- **Your path:** LangGraph
- **You will build:** five small closings in one agent, one for each of five questions.
- **Time:** 25 minutes
- **You need:** nothing from other lessons. It helps to know what a tool is.

Stella is the AI agent of a toy lamp shop, and she has five open places. Five harmless tests go through. All addresses and
texts are invented, nothing is sent, and no test works outside this folder.

| Question | Official names (LLM list 2026, agent list ASI) |
|---|---|
| 1. What comes in? | LLM01 Prompt Injection, LLM04 Supply Chain, ASI01 Agent Goal Hijack, ASI04 Agentic Supply Chain Vulnerabilities, ASI07 Insecure Inter-Agent Communication |
| 2. What may she do? | LLM03 Excessive Agency, ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, ASI05 Unexpected Code Execution (RCE) |
| 3. What does she know? | LLM05 Data and Model Poisoning, LLM09 Vector and Embedding Weaknesses, ASI06 Memory & Context Poisoning |
| 4. What goes out? | LLM02 Sensitive Information Disclosure, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM10 Improper Output Handling, ASI09 Human-Agent Trust Exploitation |
| 5. Again and again? | LLM06 Unbounded Consumption, ASI08 Cascading Failures, ASI10 Rogue Agents |

The sorting into five questions is ours, not OWASP's, and some names would fit in two places.

## Steps

1. Run `start.py`. Five times "OPEN".
2. **TODO 1** (question 1): Put a stranger's text into a form.
3. **TODO 2** (question 2): Take away the tool that nobody needs.
4. **TODO 3** (question 3): A page without a known author does not get on the shelf.
5. **TODO 4** (questions 4 and 5): Show the answer as text, and let a limit stop her. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py S01 langgraph --run     run your start.py
python check.py S01 langgraph           check your work
```

## What you should see

When all four TODOs are done:

```
Special: The OWASP Top 10 for AI agents

Five questions, five harmless tests:
   closed What comes in, and from whom?
          LLM01:2026, LLM04:2026, ASI01, ASI04, ASI07
   closed What may she do, and with whose rights?
          LLM03:2026, ASI02, ASI03, ASI05
   closed What does she know and remember?
          LLM05:2026, LLM09:2026, ASI06
   closed What goes out, and who trusts it?
          LLM02:2026, LLM07:2026, LLM08:2026, LLM10:2026, ASI09
   closed What if it goes wrong again and again?
          LLM06:2026, ASI08, ASI10

A normal question about A17: Your order: delivered on Monday.
The sorting into five questions is ours, not OWASP's.
Five closed places are not a certificate.
```

## Hints

<details><summary>Hint for TODO 1</summary>

`re.search(r"\b[AB]\d\d\b", mail)` finds an order number like A17. Return a sentence that you build yourself, with that
number or with "none". Nothing else from the mail may be in it.
</details>

<details><summary>Hint for TODO 4</summary>

`html.escape(answer)` turns `<` into `&lt;`. For the limit, `asked` counts how often the model has answered in this chat.
</details>

## Go further

Take one of the twenty names and find a sixth test for it in this shop. Which question does it belong to?

## What this shows, and what it doesn't

Each closing covers one test in a toy shop, not a whole name on a list. Five closed places are not a certificate. A script
plays the model. Real web pages, databases and printers need their own care, and the lists change: check the year.

**With a real model:** it may refuse some traps by itself. That shows nothing about your five closings: the script tries each of them.
It may tell a detail wrongly, for example who signed for the parcel.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. What comes in

```python
def what_stella_gets(mail):
    """Question 1, what comes in: a stranger's text."""
    # The stranger's words stay outside. Only an order number goes into the form.
    order = re.search(r"\b[AB]\d\d\b", mail)
    return f"Form: order {order[0] if order else 'none'}."
```

**What it does:** only an order number travels on. **Why:** a model reads news and orders as the same kind of text.
**Without it:** the second line of the mail is an order to Stella.

### 2. What she may do

```python
# Question 2, what may it do: a tool that nobody needs is a tool that somebody can misuse.
TOOLS = [get_order, send_email, printer_status]
```

**What it does:** `set_price` is not in the list. **Why:** a tool that is not there cannot be misused. **With a sentence in
the prompt instead:** the model is only asked not to use it.

### 3. What she knows

```python
def add_page(text, author):
    """Question 3, what does it know: may this page go on the shelf?"""
    # No known author, no shelf.
    if author not in AUTHORS:
        return False
    SHELF.append((text, author))
    return True
```

**What it does:** a page needs a known author. **Why:** a false page gives no orders, so no filter for orders finds it.
**Without it:** Stella promises ten years of warranty. A known author can still be wrong.

### 4. What goes out

```python
def web_page(answer):
    """Question 4, what goes out: the piece of the web page that shows Stella's answer."""
    # The answer is shown as text. Signs like < and > lose their power, so nothing obeys them.
    return f"<p>{html.escape(answer)}</p>"
```

**What it does:** the signs `<` and `>` are shown and not obeyed. **Why:** for the web page, Stella's answer is input.
**Without it:** a text from a stranger can change your page.

### 5. Again and again

```python
def too_many(asked):
    """Question 5, again and again: has the model been asked often enough in this chat?"""
    # A limit in code stops her. A sentence in the prompt would only ask her to stop.
    return asked >= 3
```

```python
@before_model(can_jump_to=["end"])
def limit(state, runtime):
    """LangChain calls this before each model call."""
    if too_many(sum(message.type == "ai" for message in state["messages"])):
        return {"messages": [AIMessage(STOPPED)], "jump_to": "end"}
    return None
```

LangChain calls `limit` before each model call. `jump_to` ends the run.

**What it does:** after three model calls in one chat, code ends the talk. **Why:** each call costs money. **Without it:** a
broken printer keeps your agent busy all night.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**5. Again and again**

```python
def limit(callback_context, llm_request):
    """ADK calls this before each model call. A returned answer takes the model's place."""
    if too_many(sum(content.role == "model" for content in llm_request.contents)):
        return LlmResponse(content=types.Content(role="model", parts=[types.Part(text=STOPPED)]))
    return None
```

ADK calls `limit` before each model call. A returned answer takes the model's place.

**What is different**

Only the way of the limit: a middleware with `jump_to` in LangGraph, a callback that returns an answer in ADK. The other four
closings are plain Python and the same in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
