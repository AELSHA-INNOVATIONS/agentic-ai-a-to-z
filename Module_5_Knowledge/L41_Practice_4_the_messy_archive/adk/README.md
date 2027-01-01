# Lesson 41: Practice 4: the messy archive

- **Your path:** Google ADK
- **You will build:** the module project: a warranty check that plans its search over a messy archive.
- **Time:** 25 minutes
- **You need:** lessons 36 (filter) and 38 (company number). This task joins the pieces of module 5.

Ana bought a K4 lamp in 2019. The lamp shop took over the promises of a closed shop, and its archive. Stella, the agent,
reads the catalog, says the warranty ended, and is wrong.

## Steps

1. Run `start.py`. Stella says the warranty ended in May 2024.
2. **TODO 1:** Fetch the day of purchase from the table, for the email of the login only.
3. **TODO 2:** Read all promises that were valid on that day.
4. **TODO 3:** Check that the sender is the same company.
5. **TODO 4:** Take the later promise for this lamp. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 41 adk --run            run your start.py
python check.py 41 adk                  check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 41: The letter from January 2019

Ana: My lamp K4: is it still covered?

The first evening, only the catalog came:
   The warranty ended on 14 May 2024. Sources: customer table (bought 14 May 2019), catalog 2018.

The second evening, with a plan:
   Stella: Covered until 14 May 2029. Sources: customer table (bought 14 May 2019), letter January 2019.
   promises read: catalog 2018, letter January 2019, letter March 2019, leaflet April 2019
   pages in the archive: 40
```

## Hints

<details><summary>Hint for TODO 2</summary>

`since` and `until` are dates as text, so `p["since"] <= day <= p["until"]` works. `who` is "everybody" or one email.
</details>

<details><summary>Hint for TODO 4</summary>

A page for "K2" lamps does not fit a K4. From the pages that fit, `max` with `key=lambda page: page["since"]` gives the
later one.
</details>

## Go further

Delete Ana's row in `shared.py` and run it again. Then write what Stella should ask Ana to send.

## What this shows, and what it doesn't

The plan is real code over an invented archive of 40 pages. The model is a small script, and no real search engine runs
here. The rule "the later promise counts" is the rule of this story. Real warranty law can differ.

**With a real model:** it may answer without the check, or repeat its result in other words. It may leave out
the sources. The line "promises read" comes from the code and still shows what was read.
It may also give the tool a wrong lamp name, and then find no purchase date.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The day, from the table

```python
def purchase_day(email: str, lamp: str):
    """The day on which this customer bought this lamp, from the table. None if there is no row."""
    row = DB.execute(QUERY, (email, lamp)).fetchone()     # one exact row, not a few similar pages
    return row[0] if row else None
```

**What it does:** one ready query with two values. **Why not from the chat:** people remember wrongly, and a name is only a
hint. **Without it:** a date that nobody checked decides about money.
`DB` is a small database with our customer table, and `QUERY` is the question to it.
Each `?` in `QUERY` takes one value. Both are
in `shared.py`, and so are `years_later` (adds years to a day) and `nice` (writes a day as text).

### 2. All promises of that day

```python
def promises(email: str, day: str) -> list:
    """All warranty promises that this customer may see and that were valid on that day."""
    found = [page for page in PAGES if page["years"]]
    # The day of purchase counts, not today: today the old shop is closed and nothing is valid.
    return [p for p in found if p["who"] in ("everybody", email) and p["since"] <= day <= p["until"]]
```

**What it does:** it keeps every promise that was valid and that Ana may see. **Why all of them:** the first page that fits
is not the last word. **Without it:** the catalog answers, and the letter never comes.

### 3. Sender and lamp

```python
def which_counts(found: list, lamp: str):
    """The one promise that counts for this lamp. None if there is none."""
    ours = [page for page in found if same_company(page)]
    fitting = [page for page in ours if page["lamp"] in (lamp, "K")]
    return max(fitting, key=lambda page: page["since"], default=None)
```

**What it does:** it drops other companies, then takes the latest page for this lamp. **Why by number:** "Old Town Lights"
sounds right and is another company. **Without it:** its 15 years would count.

### 4. An answer that shows its ground

```python
def judge(day: str, promise) -> str:
    """The answer, with both sources, or with the part that is missing."""
    if day is None:
        return "I cannot say yet: the day of purchase is missing in the customer table."
    if promise is None:
        return "I cannot say yet: I found no promise for this lamp."
    bought = date.fromisoformat(day)
    end = years_later(bought, promise["years"])
    verdict = "Covered until" if end >= date.fromisoformat(TODAY) else "The warranty ended on"
    return f"{verdict} {nice(end)}. Sources: customer table (bought {nice(bought)}), {promise['page']}."
```

**What it does:** it computes the last day and names both sources. **Why also the missing part:** then a person knows what
to fetch. **Without it:** a confident date can come from nothing.

### 5. The tool, with the login

```python
def check_warranty(lamp: str, tool_context: ToolContext) -> dict:
    """Is this lamp of the logged-in customer still covered?"""
    return look_up(tool_context.user_id, lamp)              # the email comes from the login


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, tools=[check_warranty])
```

`tool_context.user_id` is the email that our program gave to the runner.
`look_up` is in `solution.py`: it runs the steps of sections 1 to 4, one after the other.

**What it does:** it runs the plan for the person who is logged in. **Why:** the model names only the lamp.
**Without it:** a chat message could ask for somebody else's bill.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**5. The tool, with the login**

```python
@dataclass
class Login:
    """Who is logged in."""
    email: str


def check_warranty(lamp: str, runtime: ToolRuntime[Login]) -> dict:
    """Is this lamp of the logged-in customer still covered?"""
    return look_up(runtime.context.email, lamp)          # the email comes from the login


llm = StandInModel(script)
stella = create_agent(llm, tools=[check_warranty], context_schema=Login)
```

The email travels in the context of the run. The model does not see it.

**What is different**

In LangGraph the email travels in the `context` of one run. In ADK it is the `user_id` of the session. The plan itself is the
same plain Python in both.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
