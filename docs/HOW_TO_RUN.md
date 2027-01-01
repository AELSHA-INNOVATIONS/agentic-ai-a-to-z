# From zero to the first green check

Plan 10 to 15 minutes, once. After that, two commands are enough for every lesson.

We ran the install and check commands of this page on a Mac, with Python 3.12, 3.13 and 3.14. The same version
also ran on Linux, with Python 3.13. The Windows commands follow the
documentation of Python. We have not tried them on a Windows computer yet.

A **terminal** is a window in which you type commands. Windows: open the Start menu and type `PowerShell`. Mac: open the
program `Terminal`. Linux: you know yours.

## 1. Python

You need **Python 3.12, 3.13 or 3.14**. All tasks passed with each of them, on both paths. You have none of them yet? Then take
3.13. Don't take 3.15: the ADK path did not work with it in our test, and the big button on python.org can give you 3.15.
So choose 3.13 in the list of all versions. Ask your computer:

| Windows | Mac and Linux |
|---|---|
| `py --version` | `python3 --version` |

You should see something like this:

```
Python 3.13.18
```

The two numbers in front count: 3.12, 3.13 or 3.14. The last number can be another one.

If not, download it from [python.org/downloads](https://www.python.org/downloads/). On Windows, tick "Add python.exe to
PATH" in the first window of the installer.

## 2. This repository

**Without git:** click the green button **Code** at the top of the repository page, then **Download ZIP**. Unpack the file,
and go into the folder in your terminal. After a ZIP download, the folder can be called `agentic-ai-a-to-z-main`.

```
cd Downloads/agentic-ai-a-to-z-main
```

**With git:**

```
git clone https://github.com/AELSHA-INNOVATIONS/agentic-ai-a-to-z.git
cd agentic-ai-a-to-z
```

You are in the right place if you can see `check.py`: type `dir` (Windows) or `ls` (Mac and Linux).

## 3. A room of its own for the packages

This is called a virtual environment, short venv. It keeps the packages of this course apart from everything else.

| Windows (PowerShell) | Mac and Linux |
|---|---|
| `py -m venv .venv` | `python3 -m venv .venv` |
| `.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |

You have more than one Python? Then name the right one in the first line: `py -3.13 -m venv .venv` (Windows) or
`python3.13 -m venv .venv` (Mac and Linux). After that, the venv keeps this version.

You should see `(.venv)` at the beginning of your line. From now on, the command is `python`, on Windows, Mac and Linux.
(One exception: the test below says `Stop:`. Then you type a longer word, see there.)
**Do the second line again each time you open a new terminal.**

Before you install anything, ask once if it worked:

```
python check.py --room
```

The answer begins with `Good.`, and the folder in it ends with `.venv`. If it begins with `Stop:`, do what it says. On some
computers the word `python` always means another Python, also when the venv is active. Then write `.venv/bin/python`
(Windows: `.venv\Scripts\python`) instead of `python`, **in every command of this course**. For example:
`.venv/bin/python check.py 1 --run`.

If PowerShell does not allow the script, type `cmd`, press Enter, and use `.venv\Scripts\activate.bat`.

## 4. Choose your path and install it

LangGraph or Google ADK? Both teach you the same things. Take the one that you want to use at work. If you don't know,
take LangGraph if you like to see each step, and ADK if you like a ready-made start.

| LangGraph | Google ADK |
|---|---|
| `python -m pip install -r requirements-langgraph.txt` | `python -m pip install -r requirements-adk.txt` |
| `python check.py --path langgraph` | `python check.py --path adk` |

LangGraph installs 76 packages, and the folder `.venv` grows to about 150 MB. ADK installs 63 packages, about 175 MB
(both measured on a Mac). At the end you see a line that begins with
`Successfully installed`. A `[notice]` about a new version of pip may follow: you can ignore it. After the
second one you should see:

```
Your path is LangGraph. You can change it at any time.
Next: Lesson 1: What is an AI agent?
      python check.py 1 --run
```

## 5. The first task

We take lesson 2 here, because you see a clear change there. Lesson 1 works in the same way.

```
python check.py 2 --run
```

You should see:

```
 Python: python/start.py
Lesson 2: What can the model really do?

Sam asks the same question in ten new chats. Yes, within ... days:
   30 30 30 30 30 30 30 30 30 30
```

and some more lines. It works. Now check it, before you have changed anything:

```
python check.py 2
```

```
Lesson 2: What can the model really do?

 Python: python/start.py
  [ok] The program runs from start to end
  [ ]  One ticket draws one token
         the token for ticket 0.51 should be '14', but it is '30'
```

There is your first green check: `[ok]`. The open ones are your task. [HOW_A_TASK_WORKS.md](HOW_A_TASK_WORKS.md) shows how to
go on. To write code, use any editor, for example [VS Code](https://code.visualstudio.com/) or [Thonny](https://thonny.org/).

## 6. A real model, only if you want one

Until now a small script plays the model, and that is enough for the whole course. If you want to see a real one, type
`python check.py --setup`. It asks which model you want, and for your key. The same command changes it later.
A second model that takes over at a limit: `python check.py --backup`.
What each message means, and what to do then: [REAL_MODEL.md](REAL_MODEL.md#you-see-a-message-what-now).

## The five most common errors

**1. Python is not found.** `python: command not found`, or Windows opens its store.
Use `py` (Windows) or `python3` (Mac and Linux) until the venv is active. Still nothing? Install Python, step 1, and open
a new terminal.

**2. The wrong version.**

```
Please use Python 3.12, 3.13 or 3.14. You have 3.10.20
```

Install Python 3.13, step 1. Then delete the folder `.venv` and repeat steps 3 and 4.

**3. The venv is not active, or the packages are missing.**

```
  LangGraph is not installed. Run: python -m pip install -r requirements-langgraph.txt
```

Is there a `(.venv)` at the beginning of your line? If not, activate it, step 3. If yes, install your path, step 4.

**4. Module not found.**

```
ModuleNotFoundError: No module named 'langchain_core'
```

It has the same cause as error 3, but you started a file directly. In an editor there is one more possible reason: the editor
uses another Python. In VS Code, click the version number at the bottom right and choose the one with `.venv`.
If the name in the message is `shopkit`, a file was moved out of its folder. Put it back.

**5. The wrong folder.**

```
python: can't open file '/home/sam/check.py': [Errno 2] No such file or directory
ERROR: Could not open requirements file: [Errno 2] No such file or directory: 'requirements-langgraph.txt'
```

Go into the main folder first, the one in which you can see `check.py`.

## No internet at home?

Do this once, where you have internet. Then work offline.

1. Install Python (step 1).
2. Download this repository (step 2). The ZIP file is enough.
3. Make the venv and install your path (steps 3 and 4). This loads the packages: about 150 MB for LangGraph, 175 MB for
   ADK.
4. Run `python check.py 10`. Do you see results? Then all is there.

From now on you need no network: keep `MODEL=script`, which is the default. 11 tasks need no packages at all, only Python.
The videos can run on your phone, with its own data or downloaded before. A real model needs the internet, except Ollama,
which needs a big download first ([API_KEYS.md](API_KEYS.md)).

## In the browser, without installing anything

GitHub Codespaces gives you a computer in the browser: green button **Code**, then the tab **Codespaces**. Start with step 4
there. You need a GitHub account, and GitHub has usage limits. We have not tested this way.

## Start a lesson again

You want the `start.py` of a lesson as it was on the first day? Your changes in this one file are lost then.

**With git:** type this in the main folder of the course. The end of the line is the path of the file, here for lesson 2:

```
git checkout -- Module_1_Foundations/L02_What_can_the_model_really_do/python/start.py
```

From lesson 10 on, most lessons have the folders `langgraph` and `adk` in place of `python`. For lesson 10 on the ADK
path, the line is:

```
git checkout -- Module_1_Foundations/L10_Your_first_agent_built_twice/adk/start.py
```

**Without git:** unpack your ZIP file once more, into a new folder. Open the same lesson there, and copy its `start.py`
over yours.

## Get new lessons later

**With git:** this puts your own changes aside, loads the new lessons, and brings your changes back.

```
git stash
git pull
git stash pop
```

**With the ZIP:** download it again into a new folder. Copy your two small files `.my_path` and `.my_progress.json` into it,
then `python check.py --progress` still knows what you have built. Copy the `start.py` files you want to keep, too.

After an update, run the install command of step 4 again. It changes only what is new.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../README.md)</sub>
