# How a task works

## The parts

```
Module_1_Foundations/
  L10_Your_first_agent_built_twice/     one folder for each video, with the same name
    README.md                           what you build. Choose your path here
    langgraph/                          everything for the LangGraph path
      README.md                         the task: steps, hints, and the code explained
      start.py                          YOUR file. It runs, but something is missing
      solution.py                       our solution. Look at it when you are done, or stuck
    adk/                                the same for the Google ADK path
    test_task.py                        the checks for this lesson
```

Some lessons need no framework. They have one folder, `python`, and it is the same for both paths.

- **start.py** runs from the first second. The places for you are marked `# TODO 1:`, `# TODO 2:` and so on, at most four.
- **solution.py** is the same file with the TODOs done. The comments say why. Your way may look different and still be right.
- **check.py** in the main folder runs your file and checks it. It never changes your code.
- **shopkit** is our small toolbox: the lamp shop with its orders, a toy bank, and the script that plays the model. You
  don't have to read it, but you may. It is short.

**Why does a script play the model?** So that you need no key and no money, and so that your result is the same each time.
You learn to build the kitchen around the cook. The cook himself can be exchanged, with one setting and no change in a
lesson file: [REAL_MODEL.md](REAL_MODEL.md).

**Is the code in the video a little different?** Yes, in some lessons. The video shows the heart of it. The code here can
have some lines more: short rules for the agent (`system_prompt` or `instruction`), and a check that also understands an
answer in other words. The script doesn't need them, a real model does. The idea is the same.

## Green is not the goal. Understanding is

A green check says that your code works. It does not say that you know why. So after each lesson, take five more minutes:

1. **Change one thing.** A number, a rule, or take one line away. For example, set a limit of 3 to 1.
2. **Guess first.** What will the program print now? Say it, then run it with `python check.py N --run`.
3. **Compare.** You were right? Then you have understood it. You were wrong? That is the best moment to learn: read "The code,
   explained" on the page again.
4. **Tell a friend**, or the wall: which problem does this lesson solve, why does the solution work, and what goes wrong without
   it?

You can't break anything. Put the line back, or start the file again:
[Start a lesson again](HOW_TO_RUN.md#start-a-lesson-again) shows how.

## One task from the first run to "passed"

We take lesson 2, because it is the same for both paths. Everything below is real output.

**1. Run it.** `python check.py 2 --run`

```
Sam asks the same question in ten new chats. Yes, within ... days:
   30 30 30 30 30 30 30 30 30 30
```

Ten chats, always the same answer. The task says that this is not how a model works.

**2. Check it.** `python check.py 2`

```
  [ok] The program runs from start to end
  [ ]  One ticket draws one token
         the token for ticket 0.51 should be '14', but it is '30'
```

`[ok]` works, `[ ]` is still open. Under each open check you see what was expected and what came. At the end there is one hint:

```
  1 of 6 checks passed.
  Hint: TODO 1: start with a sum of 0. For each token, add its chance, then compare the sum with the ticket.
```

**3. Do one TODO.** Open `start.py`, find `# TODO 1`, write the few lines, and save. Only this one. Then run it again:

```
Sam asks the same question in ten new chats. Yes, within ... days:
   30 60 14 14 90 30 30 14 30 30
```

Now the chats give different answers. And the check says:

```
  [ok] One ticket draws one token
  [ok] In many chats, each token comes about as often as its chance says
  [ ]  The 31st of April is stopped
         the answer should be 'ask Sam: there is no such day', but it is 'go on'
```

```
  3 of 6 checks passed.
  Hint: TODO 2: put date.fromisoformat(day) into try, and return False in except ValueError.
```

**4. One TODO after the other,** until this comes:

```
  6 of 6 checks passed.

Passed. It works now: Your code catches order Z99 before anybody pays for it.
Module 1: 1 of 10
Next: Lesson 3: How did the model learn?
      python check.py 3 --run
```

**5. Read "The code, explained"** at the end of the task. Compare it with your own code. Open the README in the
browser, on GitHub: there this part stays hidden until you click. In a code editor it is plain text.

## If you are stuck

1. Read the line under the open check. It says what came instead.
2. Open the hints in the README of the task, one at a time.
3. Watch that part of the video again.
4. Look into `solution.py`, close it, and write it yourself. That is allowed. It is how most people learn.

## Your map

`python check.py --progress` shows what you have built. It is stored in two small files on your computer, `.my_path` and
`.my_progress.json`. There is no account, and nothing is sent anywhere. Take the pause you need. Everything waits for you.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../README.md)</sub>
