# Lesson 64: The power goes out at step 14

- **Your path:** LangGraph
- **You will build:** a case that survives a power cut: it goes on at step 14 and pays once.
- **Time:** 25 minutes
- **You need:** lesson 27 (never pay twice).

Stella takes back Sam's lamp in twenty steps. Step 14 pays him 40 dollars. Right after the payment the power goes out: we
stop the first program hard, and start a second one.

## Steps

1. Run `start.py`. Where does worker two begin, and how much is paid?
2. **TODO 1:** Give the wish one key, written down before the first call.
3. **TODO 2:** Save each finished step in a file.
4. **TODO 3:** Let worker two go on with the same case ID. Then run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 64 langgraph --run      run your start.py
python check.py 64 langgraph            check your work
```

## What you should see

When all TODOs are done:

```
Lesson 64: The power goes out at step 14

Worker one ran step1 to step14. Then the power went out.
Worker two ran step14 to step20.
Paid: 40 dollars
```

## Hints

<details><summary>Hint for TODO 1</summary>

`shared.py` has `write_down_key`. A key that is made inside a program differs from program to program.
</details>

<details><summary>Hint for TODO 2 and 3</summary>

The saved steps are found by the case ID. A file that nobody asks for by the right name helps nobody.
</details>

## Go further

Move `power_cut()` to the line before `bank_pay`. What runs again, and what does the bank's book say?

## What this shows, and what it doesn't

It shows that saved steps and one key do different jobs: the saved steps say where to go on, and the key stops the second
payment. The power cut is a child program that ends at once, not a real power cut. The bank is a toy in a small database file.
A real system uses a database server, and needs a rule for two workers that run at the same moment.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. One key, before the call

```python
def run_step(name):
    """One step of the case. Step 14 is the payment."""
    note(name)
    if name != "step14":
        return name
    # The key belongs to the wish. It is on disk before the bank hears anything.
    key = write_down_key("A17")
    bank_pay(key, "A17")
    power_cut()                  # right after the payment, before this step is saved
    return name
```

**What it does:** step 14 reads the key from our book, pays, and only then is finished. **Why:** the power can go out between
the payment and the save, so step 14 runs again. `write_down_key` (in `shared.py`) saves
the key once, so worker two gets the same key back, and the bank moves no money for a key that it knows.
**With a new key in each program:** the bank pays twice, 40 dollars and 40 dollars.

### 2. Save each step in a file

```python
def work():
    """What a worker does: go on with the case A17, or start it."""
    # The checkpointer writes to a file, so that the steps survive the program.
    with SqliteSaver.from_conn_string(str(folder() / "steps.db")) as saver:
        flow = graph.compile(checkpointer=saver)
        # The same case ID finds the saved steps. None means: go on where it stopped.
        config = {"configurable": {"thread_id": "A17"}}
        start = None if flow.get_state(config).next else {"done": ""}
        flow.invoke(start, config, durability="sync")     # save each step before the next one begins
```

**What it does:** the checkpointer writes each finished step to disk. `durability="sync"` saves before the next step begins.
**Why the same `thread_id`:** it is the name under which the steps are found. **Without it:** worker two starts at step 1.

### 3. A power cut that you can repeat

```python
def evening(workers=2, **settings):
    """Worker one starts and loses power. Worker two starts later. Everything in a folder that we delete after."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as place:
        os.environ["CASE_FOLDER"] = place
        fresh()
        env = {**os.environ, "CRASH": "1", "PYTHONUTF8": "1", **settings}
        for _ in range(workers):
            done = subprocess.run([sys.executable, __file__, "worker"], env=env, capture_output=True, text=True,
                                  timeout=120)
            if env.pop("CRASH", None) is None and done.returncode:    # worker two must not fail
                raise RuntimeError(done.stderr.strip().splitlines()[-1])
        return {**report(), "saved": saved_steps()}
```

**What it does:** it runs worker one, which stops hard, then worker two, in a folder that is deleted after.
**Why:** a test that you can repeat every evening is worth more than hope.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows Google ADK.</summary>

**2. Save each step in a file**

```python
async def one_turn():
    """Go on with the case A17, or start it."""
    # The session service writes to a file, so that the steps survive the program.
    sessions = SqliteSessionService(str(folder() / "steps.db"))
    runner = Runner(app=app, session_service=sessions)
    # The same case ID finds the saved steps. The old run ID says: go on with this run.
    case = {"user_id": "sam", "session_id": "A17"}
    saved = await sessions.get_session(app_name="shop", **case)
    if saved is None:
        await sessions.create_session(app_name="shop", **case)
        steps = runner.run_async(**case, new_message=types.UserContent("Take back my lamp A17."))
    else:
        steps = runner.run_async(**case, invocation_id=saved.events[-1].invocation_id)
    async for _ in steps:
        pass
    await runner.close()
```

**What is different**

In LangGraph a checkpointer saves the state, and `invoke(None, ...)` goes on. In ADK a session service saves events, the
app must be resumable, and you pass the `invocation_id` of the old run. The key and our book are the same in both: no
framework does that part for you.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
