# A real model instead of the script

In every task a small script plays the model. That is the default. You need no key, no account, no money and no network,
and you get the same result each time.

If you want to see a real model in Stella's place, you change **one setting**. No lesson file changes.

## Set up a model: one command

In the main folder, with your venv active:

```
python check.py --setup
```

1. You see a list of models. Type a number.
2. You see the page where you get a key. Copy the key there, and paste it into the terminal. **You will not see the key while
   you paste it.** That is right: a key is a secret. Then press Enter.
3. The rest happens alone: the key is saved in the file `.env`, the one package that is missing is installed, and the model
   answers one short question.

At the end you see `It works.` and `Ready.` Then try `python check.py 10 --run`.

**Which model?** Not sure, or no account: take `script`. Under 18 years: also `script`. The accounts are for adults, and some
cost money. [API_KEYS.md](API_KEYS.md) compares the others.

## Change it later

| You want | Type |
|---|---|
| another model for all lessons | `python check.py --setup`, and another number |
| a new key for the same model | `python check.py --setup`, the same number, then paste the new key |
| a second model for busy times | `python check.py --backup` |
| back to the script | `python check.py --setup`, number 1 |
| another model for one run only | add `--model gemini` (or another name) to the command. Its key must be in `.env`. The first time, a message may give you one line to install its package |
| to test if it works | `python check.py --model-test` |

The keys of all your providers can stay in `.env` side by side. So you can go from one model to the next and back, in the same
folder and in the middle of the course. Your code and your progress stay as they are.

## A second model, so that a limit never stops you

Some providers are busy now and then, and plans without payment have a small limit. So you can choose a **second model**:

```
python check.py --backup
```

It asks you the same questions as the setup, for the second model. From then on, `--run` works like this:

1. Your first model plays the lesson, for example `nvidia`.
2. Is it too busy, too slow, or is its limit used up? Then you see one `STOPPED:` line.
3. Your second model, for example `gemini`, starts the same lesson again **from the beginning**. You do nothing.

On your screen it looks like this:

```
STOPPED: nvidia still says: too many calls, or busy. Wait some minutes.
  Nothing is lost: your second model takes over.

 Your second model, gemini, starts this lesson again from the beginning:
Lesson 10: Your first agent, built twice
```

Why from the beginning? So that one model plays the whole story. Otherwise you could not know who said what. Is your second
model one that costs money? Then each time it takes over, it costs a little. To have no second model any more, use the same
command and type 1.

The second model does **not** start when:

- your key is wrong, or the internet is off. That is something to repair, and the message tells you how.
- you add `--long`: that is hundreds of calls, and you decide about them yourself.
- one run takes longer than 30 minutes. Then `check.py` stops it, because it could be a loop that never ends.
- you start a file directly, without `check.py`.

## Use it

```
python check.py 23 --run                     your start.py of lesson 23, with the model in .env
python check.py 23 --run --solution          our solution with that model
python check.py 23 --run --model anthropic   another model, for this one run
python check.py 23 --run --model script      the script again, for this one run
python check.py 23                           the check: ALWAYS with the script
```

The check compares exact results, and a real model chooses its own words. So the check uses the script, also when your
`.env` names a real model. It says so in one line.

A real run ends with a line like this one (your numbers will differ):

```
Real model gpt-6-luna: model calls 6, tokens 1,338 in and 180 out, about $0.0002.
```

The cost is an estimate, and it is shown only for `gpt-6-luna` and `claude-haiku-5-5`. Your account at the provider has
the real number.

## What the limits mean

| Setting in `.env` | Usual value | What it does |
|---|---|---|
| `MAX_CALLS` | 60, more for some tasks | The run stops after so many model calls. It protects your money and your plan |
| `MAX_TOKENS` | 1000, nvidia 4000 | The longest answer of one call |
| `PAUSE` | gemini 4, groq 6, openrouter 3, nvidia 3, others 0 | Seconds between two calls, for plans with few calls a minute |
| `MODEL_NAME` | see the table in "By hand" below | Another model of your provider |

- After "too many calls" the program waits and tries again, up to three times. It says how long it waits. If you
  have a second model, it tries only once more, and then the second model starts.
- A **daily** limit is too long to wait for. The run stops and says so. Go on with the script or with another model.
- With a small Groq or Gemini account, the daily limit is reached after a few tasks, and the whole course would take many
  days with a real model. So do the lessons with `MODEL=script`, and choose a few of them for your real model.
- Some tasks ask about many cases. 14, 42, 58, 60, S04 and S08 make 50 to 150 calls, and their limit is higher by itself. If you set
  `MAX_CALLS`, your number counts everywhere.
  A Groq account without payment allows about 100 calls a day for each model (December 2026). So 58 and S04 don't fit into
  one day there: take the script for them.
- **Lessons 65, 66 and S09** make about 240, 800 and 1,000 calls. They compare several models, so they show their point
  best with the script. With a real model they stop before the first call and tell you so. If you want all of it, add
  `--long`: `python check.py 66 --run --long`. A plan with a daily limit may be too small for it.
- A model can also call tools without end. The program stops such a talk and says so. Then run it again.
- A real run is slower than the script.

## You see a message. What now?

Most messages begin with `STOPPED:`. Nothing is broken, and your work is safe.

| The message says | What it means | What you do |
|---|---|---|
| `Your choice is saved, but the model did not answer yet` | The setup is done, but the test did not work | Look at the `STOPPED:` line above it, and find it in this table |
| `needs a key` | There is no key for this model yet | `python check.py --setup` |
| `did not accept your key` | The key is wrong, not complete, or deleted | `python check.py --setup`, and paste it again, or make a new one. Does the message say that your terminal has its own key? Then open a new terminal first |
| `Your limit for today ... is used up` | Your plan allows only so many calls each day | Add `--model script` to your command, or take another model with `--setup`. Or choose a second model, once: `python check.py --backup`. Or wait until the limit starts again. The same key, but more calls: see below this table |
| `has no credit` | A paid account is empty | Add credit there, or take another model |
| `too many calls, or busy` | Too many calls in one minute | Wait some minutes. Or choose a second model: `python check.py --backup`. If it comes often, write `PAUSE=10` into `.env` |
| `One package is missing` | The package of this provider is not installed | `python check.py --setup`, or the line in the message |
| `has no model with the name` | The provider has stopped this model, or the name is wrong | `python check.py --setup` with another model. Or write a name from the list of your provider: `MODEL_NAME=...` in `.env` |
| `can't reach` | No internet, or Ollama is not running | Look at your connection. For Ollama: `ollama serve` |
| `did not answer in time` | The provider is slow at the moment | Run it again |
| `This run reached 60 model calls` | One run made very many calls. We stop it to protect your money | Run it again. The table above (`MAX_CALLS`) shows how to change it |
| `This task tests many cases` | The task would make hundreds of calls | Take the script. Or add `--long`, if your plan is big enough |
| `answered in a way that this task did not expect` | A real model said something unusual | Run it again, or with `--model script` |

Still stuck? `--model script` always works, and the checks always use the script. So a key or a limit can never stop your
course.

**Your limit for today is used up, and you want to go on with the same key?** The script always works. But there is one more
way: another model of the same provider. The file `.env` is in the main folder of the course,
beside `check.py`. A Mac hides files that begin with a dot. This opens it: `open -e .env` (Mac) or `notepad .env` (Windows).
Write one line, and save the file:

| Provider | The line in `.env` | Why it helps |
|---|---|---|
| `groq` | `MODEL_NAME=openai/gpt-oss-120b` | Groq counts the calls of each model on its own |
| `openrouter` | `MODEL_NAME=openai/gpt-oss-20b` | The small daily limit is only for the models without payment. **This one costs a little:** you need credit there, or your own key of a provider in your OpenRouter account |

Delete the line when you want the usual model back.

## What will be different

- The words change from run to run. Lesson 2 shows why.
- The pages describe the run with the script: step 1 ("Run `start.py`. ...") and "What you should see". With your model, step 1
  can look different. To see it as on the page, add `--model script`.
- Many tasks give their agent no rules, because the script needs none. If such an agent has tools, a real model gets four
  short rules from `shopkit/real_model.py` (`HOUSE_RULES`), for example: never call a tool twice with the same values.
- A model may not call the tool that a task expects, or call it with other values. Then the point of the lesson may not
  show. Each task page with a model has a line "With a real model: ..." about this.
- Some tasks then print one line: "(Your model didn't make this mistake. With --model script you see it.)"
- Rules that stand in code still hold, whatever the model says: a payment only once, never more than was paid, who may
  read what. That is what the course teaches. A model can still write a sentence that is not true.
- Tasks 57, 59, 66, S04 and S09 grade your model by facts (money, tool, day), not by the words of the script.
- Some tasks need a model that makes a certain mistake. They show their point best **with the script**: 11, 12, 13, 15,
  16, 18, 49, 50, 56, 57 and S01.
- Some tasks use invented numbers: 32 and 39 (the search), 61 and S06 (tokens and prices).
- Some tasks play several models or a failing provider: 65, 66, S07, S08 and S09. With a real model, all of them are
  your one model. Only the providers of S07 stay played.
- If a model answers in a way that a task does not expect, the run ends with a `STOPPED:` message. Run it again, or use
  `--model script`.
- Is there an error in your own code? Try it with the script first. Then you see the whole error.

## By hand, without the command

You like to do it yourself? These are the same steps.

1. Copy the example file: `cp .env.example .env` (Windows Command Prompt: `copy .env.example .env`).
2. Open `.env` in an editor. Write your provider behind `MODEL=`, and your key behind its name, for example:

   ```
   MODEL=gemini
   GEMINI_API_KEY=your-key
   ```

3. Install the package of your provider and your path. Take exactly these versions, in the main folder of the course:

   | MODEL | Key in `.env` | Model that we take | Package for LangGraph | Package for ADK |
   |---|---|---|---|---|
   | `openai` | `OPENAI_API_KEY` | `gpt-6-luna` | `langchain-openai==1.8.11` | `litellm==1.116.0` |
   | `anthropic` | `ANTHROPIC_API_KEY` | `claude-haiku-5-5` | `langchain-anthropic==1.9.3` | `litellm==1.116.0` |
   | `gemini` | `GEMINI_API_KEY` | `gemini-3.1-flash-lite` | `langchain-google-genai==4.6.1` | none |
   | `groq` | `GROQ_API_KEY` | `openai/gpt-oss-20b` | `langchain-groq==1.2.1` | `litellm==1.116.0` |
   | `openrouter` | `OPENROUTER_API_KEY` | `openrouter/free` | `langchain-openai==1.8.11` | `litellm==1.116.0` |
   | `nvidia` | `NVIDIA_API_KEY` | `nvidia/nemotron-3.5-super-vl-120b-a12b` | `langchain-openai==1.8.11` | `litellm==1.116.0` |
   | `ollama` | none | `qwen3.5:4b` | `langchain-openai==1.8.11` | `litellm==1.116.0` |

   For example: `python -m pip install -c constraints.txt langchain-openai==1.8.11`. The part `-c constraints.txt` tells pip
   to take the same versions as in our test.
4. Test it: `python check.py --model-test`.

You change `MODEL=` by hand, and there is a line `MODEL_NAME=`? Delete that line, or write a model of the new provider. It
belongs to the old one.

`.env` is listed in `.gitignore`, so Git does not upload it. Never put a key into a lesson file, a screenshot or a chat.

## Before you start

- A real model runs at a provider, or on your own computer with Ollama. Most providers send a bill. Set a spending limit
  there first.
- What you send goes to the provider. Use only the invented data of our lamp shop, no real names.

## What we tested, and what not

**With the script:** all solutions of both paths pass their checks on a Mac, with Python 3.12, 3.13 and 3.14. The same
version also passed on Linux, with Python 3.13.

**With real models, on 30 and 31 December 2026:** 58 lessons ask a model in a normal run. On two paths, that makes 116 runs of
our solutions for each provider. So many of them came to their end:

| Provider | Models | Runs that came to their end |
|---|---|---|
| `openai` | `gpt-6-luna` | 116 of 116 |
| `anthropic` | `claude-haiku-5-5` | 116 of 116 |
| `gemini` | `gemini-3.1-flash-lite` | 116 of 116 |
| `groq` | `openai/gpt-oss-20b`, and for about half of the lessons `openai/gpt-oss-120b` or `qwen/qwen3.8-27b` | 107 of 116 |
| `openrouter` | `openrouter/free`, and for most lessons `openai/gpt-oss-20b` | 116 of 116 |
| `nvidia` | `nvidia/nemotron-3.5-super-vl-120b-a12b` | 116 of 116 |

We also ran 65, 66 and S09 with `openai`.

"Came to its end" does not mean that each answer was good. We read the answers. After our repairs, no money moved without a reason, and nobody
saw the data of another customer. But small models sometimes say things that are not true. The line "With a real model: ..." on
each lesson page tells you what to expect. After some of these runs we repaired a lesson or a page, and we did not repeat every
lesson with every model.

**Not tested:** Windows, a real Ollama, and 65, 66 and S09 with other models than OpenAI's. Models and limits change, so your
run can look different.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../README.md)</sub>
