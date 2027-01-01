# Special: The security map of your agent

- **Your path:** Google ADK
- **You will build:** the floor plan of a small agent as data, and guards for three open doors.
- **Time:** 25 minutes
- **You need:** nothing from other lessons. It helps to know what a tool is.

Stella, the agent of a toy lamp shop, opens any link, shows any picture and uses a pass that never ends. Her "web" is two
small tables, the inside address is made up, and the play key opens nothing. Nothing goes to a network.

## Steps

1. Run `start.py`. Three doors of the plan are open.
2. **TODO 1:** Fill the empty boxes of the plan: a name as owner, a defense, a test.
3. **TODO 2:** Let `open_page` open only listed names with outside numbers, at every step.
4. **TODO 3:** Remove each picture and link that is not on the list, before Sam sees it.
5. **TODO 4:** Let Stella's own pass open the orders only while it is valid. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py S03 adk --run           run your start.py
python check.py S03 adk                 check your work
```

## What you should see

When all four TODOs are done:

```
Special: The security map of your agent

The floor plan:
   closed front door | customers -> Stella
   closed workroom   | Stella -> money
   closed workroom   | Stella -> orders
   closed back door  | Stella -> web pages
   closed back door  | answer -> Sam's screen
   closed the wall   | red switch

A link to a photo: I can't open that.
The real lamp page: The Moon lamp costs 40 dollars.
An answer with a picture: Here it is:  More in [our shop](https://lamps.example/moon).
Stella's pass in minute 1: opens
Stella's pass in minute 6: stays shut

A full plan is not a proof. A new tool is a new door.
```

The last line of the floor plan, `red switch`, is a stop switch: a check in code that can stop all of Stella. That line
is already filled in. You build no switch in this task.

## Hints

<details><summary>Hint for TODO 2</summary>

`NUMBERS[host]` gives the number behind a name. Python's `ipaddress.ip_address(...)` has `.is_global`, which is False for
inside numbers. Do not write your own rule for numbers. The check stands inside the loop, so a redirect is checked again.
</details>

<details><summary>Hint for TODO 3 and 4</summary>

The pattern is ready. You need `re.sub` with a function: give back `found[0]` to keep it, or an empty text. For the pass:
`AGENTS.get(name)` gives the job, or nothing when she is not on the list.
</details>

## Go further

Give Stella a new tool, for example one that writes to the repair company. Draw its door. What can go wrong there?

## What this shows, and what it doesn't

A plan shows where trust changes, and three guards close what these tests try. A full plan is not a proof. The web here is
pretend: real code must also connect to exactly the number that it checked, and the network should close the other ways.
`clean` handles only links in this one form, not plain addresses or HTML. A real pass is signed. A script plays the model.

**With a real model:** it may not open the bad links. It often sends no picture and asks for the order number, so the filter
has nothing to remove. Your three guards stay the same.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The floor plan

```python
    door("Stella -> orders", "workroom", "she uses another's rights", "Emily", "her own short pass", "minute six"),
    door("Stella -> web pages", "back door", "a link leads inside", "Emily", "name and number", "a link inside"),
    door("answer -> Sam's screen", "back door", "data leaves in a picture", "Emily", "our list", "a strange picture"),
```

**What it does:** one line for each place where trust changes: door, room, danger, owner, defense, test. **Why a name as
owner:** "the team" does not wake up at night. **Without the empty boxes filled:** nobody looks after that door.

### 2. Every address, every step

```python
def open_page(url: str) -> str:
    """Open a web page. Here the web is two small tables, and nothing goes to a network."""
    for _ in range(3):                                   # a page may send us on, but not for ever
        host = urlsplit(url).hostname
        # Before every step: is the name on our list, and is the number behind it an outside one?
        if host not in ALLOWED or not ipaddress.ip_address(NUMBERS[host]).is_global:
            return REFUSED
        if url not in REDIRECTS:
            return PAGES.get(url, "Not found.")
        url = REDIRECTS[url]
    return REFUSED
```

**What it does:** name on the list, number outside, and again after each redirect. **Why:** a friendly name can lead inside,
and so can the next page. **With a check of the first address only:** the redirect walks past it.

### 3. Before Sam sees the answer

```python
def clean(answer):
    """The door to Sam's screen: what may Stella's answer load or link to?"""
    # A picture loads by itself. So every picture and link in this form goes away if it is not on our list.
    pattern = r"!?\[[^\]]*\]\(([^)]*)\)"                    # [text](address) and ![text](address)
    return re.sub(pattern, lambda found: found[0] if urlsplit(found[1]).hostname in ALLOWED else "", answer)
```

**What it does:** pictures and links to other places disappear. **Why:** a picture loads by itself, and its address can carry
data. **Without it:** nobody has to click for the data to leave.

### 4. A pass of her own

```python
def door_orders(the_pass):
    """The door of the orders: does this pass open it now?"""
    # A name of her own, one job, a short time, and only while she stands on the list of agents.
    return AGENTS.get(the_pass["name"]) == the_pass["job"] == "orders" and CLOCK["now"] < the_pass["until"]
```

**What it does:** her name, one job, a short time, and only while she is on the list. **Why:** a retired agent must not keep
its rights. **With a person's password:** the record says that the person did it.

### 5. Where the guards hang

```python
def tool_guard(tool, args, tool_context):
    """ADK calls this before each tool."""
    if tool.name == "get_order" and not door_orders(new_pass()):
        return {"result": REFUSED}
    return None


def answer_guard(callback_context, llm_response):
    """ADK calls this after each model call."""
    for part in parts_of(llm_response):
        if part.text:
            part.text = clean(part.text)
    return llm_response
```

ADK calls `tool_guard` before each tool and `answer_guard` after each model call.

**What it does:** the framework calls the guards, not the model. **Why:** no text can talk the model out of calling them.
**Without it:** a guard runs only when somebody remembers it.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**5. Where the guards hang**

```python
@wrap_tool_call
def tool_guard(request, handler):
    """LangChain calls this before each tool."""
    call = request.tool_call
    if call["name"] == "get_order" and not door_orders(new_pass()):
        return ToolMessage(REFUSED, tool_call_id=call["id"])
    return handler(request)
```

LangChain calls `tool_guard` before each tool.

```python
@after_model
def answer_guard(state, runtime):
    """LangChain calls this after each model call."""
    last = state["messages"][-1]
    return {"messages": [last.model_copy(update={"content": clean(last.text)})]} if last.text else None
```

And it calls `answer_guard` after each model call.

**What is different**

LangChain's middleware replaces the last message with a cleaned copy. ADK's callback changes the parts of the model's answer.
The plan, the three guards and the checker are plain Python and the same in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
