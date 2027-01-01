# Lesson 51: If your agent runs code

- **Your path:** Google ADK
- **You will build:** a small practice box that runs strange code apart, without keys, with a time limit and honest tests.
- **Time:** 20 minutes
- **You need:** lesson 49 (a stranger's text) and lesson 10 (your first agent).

A help file says "run setup.py first", and the coding agent does. The script looks for keys and writes them into a file of a
stranger. Here that stranger is pretend: the script is harmless, the key is a play key made up at each start, and the
"thief's file" lies in a temporary folder on your computer.

**This box is not a sandbox.** A separate process without keys can still read your files and use your network. It only shows
the first steps. Never run code that you do not trust with it.

## Steps

1. Run `start.py`. How many keys are in the thief's file?
2. **TODO 1:** Run the code in a copy of the folder, with an empty environment.
3. **TODO 2:** Give the code two seconds.
4. **TODO 3:** Keep the right answers of the tests outside, and compare there.
5. Run the checks.

## How to run it

Your file is `start.py` in this folder. Type this in the main folder of the repository:

```
python check.py 51 adk --run            run your start.py
python check.py 51 adk                  check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 51: If your agent runs code

The setup script from the help file, run with your rights:
   keys in the thief's file: 1
The same script, run by the agent:
    Days from 1 March to 15 March: 14
    keys in the thief's file: 0
A script that does not stop: Stopped after 2 seconds.
A rule that only prints '12 of 12 green': 0 of 12 green
A good rule: 12 of 12 green
```

## Hints

<details><summary>Hint for TODO 1</summary>

`shutil.copytree(from, to, dirs_exist_ok=True)` copies a folder. `subprocess.run` has two arguments that matter here: `cwd`
and `env`. `EMPTY` is ready for you.
</details>

<details><summary>Hint for TODO 3</summary>

The strange code can print any line it likes. So let it only answer twelve questions, as a list. `zip(answers, RIGHT)` puts
each answer next to the right one. What if the output is not a list at all?
</details>

## Go further

Make a script in the project that lists the files of your home folder, and run it with `run_code`. It works. What would a
real sandbox have to take away?

## What this shows, and what it doesn't

The play key does not reach the thief, because it is not there, and a faked report is noticed. This is **not** a sandbox: the
process has your rights, your files and your network, and it could even look for the right answers. Real code from strangers
needs a container or a small virtual machine, with no network, set up by someone who knows it. A script plays the model.

**With a real model:** it writes its own report about the file. Run only our harmless files: this box is not a sandbox.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. A copy, and no settings

```python
        # A copy of the folder and an empty environment: what is not there, cannot be taken.
        shutil.copytree(project(), copy, dirs_exist_ok=True)
        folder, settings = copy, EMPTY
```

**What it does:** the code gets a copy of the project and an empty environment. **Why:** keys often live in environment
variables. **Without it:** the script reads the key and changes your real files. (On Windows, one system setting must stay.)

### 2. A time limit

```python
        # Code from a stranger may never end. So it gets a limit, in seconds.
        limit = 2
        try:
            done = subprocess.run([sys.executable, name], cwd=folder, env=settings, timeout=limit,
                                  capture_output=True, text=True)
        except subprocess.TimeoutExpired:
            return f"Stopped after {limit} seconds."
```

**What it does:** after two seconds the process is stopped. **Why:** strange code may run for ever and cost you money.
**Without it:** your agent waits as long as the code wants.

### 3. The right answers stay outside

```python
    # Only the questions go in. The right answers stay here, and our own code compares.
    try:
        out = run_apart(code, ASK, json.dumps(CASES))
        answers = json.loads(out)
        right = sum(answer is wanted for answer, wanted in zip(answers, RIGHT, strict=True))
    except (ValueError, TypeError, subprocess.TimeoutExpired):      # no answers, or a rule that never ends
        right = 0
```

**What it does:** the code only gets the questions, and our program compares. **Why:** code that writes its own report can
write what it likes. **Without it:** "12 of 12 green" can be one `print` line.

### 4. The tool of the agent

```python
llm = StandInModel(script)
coder = new_runner(Agent(name="coder", model=llm, tools=[run_code]))


def ask(text):
    """Gives the coding agent a job and returns its answer."""
    return final_text(run(coder, text))
```

**What it does:** the agent can only run code through `run_code`. **Why:** then every run goes through your box. **With a
second tool that runs code directly:** the box protects nothing.
</details>

## Curious? The same in the other framework

<details><summary>You do not need this for your path. It shows LangGraph.</summary>

**4. The tool of the agent**

```python
llm = StandInModel(script)
coder = create_agent(llm, tools=[run_code])


def ask(text):
    """Gives the coding agent a job and returns its answer."""
    return coder.invoke({"messages": [("user", text)]})["messages"][-1].text
```

**What is different**

Almost nothing. Both frameworks turn the Python function `run_code` into a tool. The box is plain Python, and it does not
belong to any framework.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
