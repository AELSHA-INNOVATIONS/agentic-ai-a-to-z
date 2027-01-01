# Using a real model: without paying first, or with a few dollars

Facts in this page were read on **29 December 2026**. Limits, model names and rules change. How to use a key in the
course tasks, and what we tested, is in [REAL_MODEL.md](REAL_MODEL.md).

## 1. You don't need a key for this course

Every task runs with a **stand-in model**. This is a small script that plays the model. You need no account, no key, and no money. You can finish the whole course this way.

Use this page only if you also want to see a real model answer. A real model may answer differently each time, and it may not pass the task checks.

## 2. Which way fits you?

| Way | Card or phone needed? | Works offline? | Tool calling? | Minimum age |
|---|---|---|---|---|
| **The script** (what you have now) | No | Yes | Yes | None |
| Google Gemini API, no-cost tier | The pages we read do not say | No | Check in your first test (below) | 18 |
| Groq | No statement about a card for the no-cost plan or about a phone | No | Yes | 18 |
| OpenRouter | We did not see a statement. Its plan without payment allows few calls a day | No | Yes, but each answer can come from another model | Read their terms |
| NVIDIA | The pages we read do not say | No | Yes, with the model that we take | Adults only |
| OpenAI or Anthropic | **You pay.** Credits first (section 6) | No | Yes | Read their terms |
| Ollama on your own computer | No account and no key for local models | Yes, after the download (we did not test this) | Yes, with a model marked "tools" | We did not check |

**Are you under 18?** The Gemini, Groq and NVIDIA terms do not allow you to use them. Use the stand-in model. Ollama needs no account, but ask an adult before you install software.

**Tool calling** means that the model can ask your program to run a function. Agents need it.

## 3. Our first choice: Google Gemini

**Why:** Google has a no-cost tier. Google ADK accepts the model name directly. LangChain needs one extra package. One key works for both.

**Read this before you start**

- You must be **18 or older**.
- On the no-cost tier, Google uses what you send and what you get back to improve its products. **People may read it.** Google says not to send sensitive, confidential, or personal information. Use only the made-up shop data.
- In the European Economic Area, Switzerland, and the United Kingdom, Google applies its paid-service data rules, also to no-cost use. If you build an app for users there, you must use the paid service. Read the [terms](https://ai.google.dev/gemini-api/terms).
- Not every country is on the list. Check [available regions](https://ai.google.dev/gemini-api/docs/available-regions). For example, China, Russia, and Iran were not on the list that we read.

### Step 1: Create the key

1. Open <https://aistudio.google.com/apikey> and sign in with a Google account.
2. Click **Create API key**.
3. Copy the key. Do not show it to anyone.

If Google asks you to add billing or a card, and you do not want to, stop. Use Ollama instead.

Your limits are shown in your account: <https://aistudio.google.com/rate-limit>.

### Step 2: Put it into the course

In the main folder of the course, type:

```
python check.py --setup
```

Type the number of `gemini`, and paste your key. The command saves it, installs what is missing, and tests it. **It works in the
same way for every provider on this page**, and you can use it again at any time to change the model or the key.

What the messages mean, and the steps by hand: [REAL_MODEL.md](REAL_MODEL.md).

## 4. Another way: Groq

- You must be **18 or older**.
- Groq's terms say it may not use your inputs or outputs for training unless you allow it. Groq may access or keep them for some reasons, for example to run the service or to check its use rules. Read the [agreement](https://console.groq.com/docs/legal/services-agreement).
- Create a key at <https://console.groq.com/keys>.
- See your limits at <https://console.groq.com/settings/limits>.

Then `python check.py --setup`, and the number of `groq`. (`openai/gpt-oss-20b` is the name of the model on Groq. You do not need an OpenAI
account.)

**And OpenRouter?** It is one key for models of many companies. Its name `openrouter/free` picks a model without payment by
chance, so each answer can come from another model. Your texts go to OpenRouter and to the company of that model. Read their
data rules first. Create a key at <https://openrouter.ai/keys>, then `python check.py --setup`, and the number of
`openrouter`.

**And NVIDIA?** It is also one key for models of many companies.

- Its [terms](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf) (we read them
  on 31 December 2026) allow it only for **adults**, and only **to try things out**, not for a real shop.
- NVIDIA may use your texts to improve its products. Personal and secret data are not allowed. Use only the made-up shop data.
- It is **often busy**, above all in lessons with many calls. So choose a second model, too: `python check.py --backup`.
- Create a key: sign in at <https://build.nvidia.com>, open a model, and click **Get API Key**. Then `python check.py --setup`,
  and the number of `nvidia`.

## 5. A model on your own computer: Ollama

No account and no key. Your computer does the work, so it can be slow.

**What you need:** Ollama recommends 8 GB of graphics memory (VRAM), or unified memory on a Mac. With less, it can use normal memory (RAM), but answers may be slower. Our example model, `qwen3.5:4b`, is a download of about 3.3 to 4.0 GB. The smaller `qwen3.5:2b` is about 2.7 to 3.1 GB, and may make more mistakes with tools. We have not measured how much memory these two need.

### Install

- **Windows:** open <https://ollama.com/download>, choose Windows, and follow the installer.
- **Mac:** open <https://ollama.com/download>, choose macOS, and follow the steps.
- **Linux:** open <https://ollama.com/download>, choose Linux, and follow the command shown there. If Ollama is not running, run `ollama serve` in one terminal and keep it open.

### Get a model (all systems)

```
ollama pull qwen3.5:4b
ollama show qwen3.5:4b
ollama run qwen3.5:4b
```

In the output of `ollama show`, look for **tools** under Capabilities. In `ollama run`, type a question. Type `/bye` to leave. Do not choose a model with "cloud" in its name. Those do not run on your computer.

### Connect your agent

Type `python check.py --setup`, and the number of `ollama`. No key is needed. If you took another model, add `MODEL_NAME=` and
its name to the file `.env`.

The course reaches Ollama at `http://localhost:11434`. For another address, set `OLLAMA_API_BASE` in `.env`.

## 6. Ready to pay? GPT from OpenAI, Claude from Anthropic

You don't need this for the course. But perhaps you want to see how a GPT or a Claude model works in Stella's place. Then a few dollars are
enough for a long time, if you take the smallest model.

| | OpenAI (GPT) | Anthropic (Claude) |
|---|---|---|
| Cheapest current model that we found | `gpt-6-luna` | `claude-haiku-5-5` |
| Price for one million tokens, in / out | $0.10 / $0.50 | $0.10 / $0.50 (more for very long requests, see below) |
| Create a key | <https://platform.openai.com/api-keys> | <https://platform.claude.com/settings/keys> |
| Load credits | <https://platform.openai.com/settings/organization/billing/overview> | <https://platform.claude.com/settings/billing> |
| Name of the key | `OPENAI_API_KEY` | `ANTHROPIC_API_KEY` |

Prices read on 29 December 2026 ([OpenAI](https://developers.openai.com/api/docs/models/gpt-6-luna),
[Anthropic](https://platform.claude.com/docs/en/models/overview)). They change, and tax can be added. A small example: one million tokens
is roughly the text of several long novels. One run of lesson 10 needs a few thousand.

At Anthropic, the price of `claude-haiku-5-5` depends on the length of the request: over 100,000 tokens, it is $0.50 in and $2.50 out
([pricing page](https://platform.claude.com/docs/en/about-claude/pricing)). The tasks of this course stay far below that.

**A chat subscription is not enough.** ChatGPT Plus or Claude Pro is for the app. A program needs credits in the developer account.

**Before you pay, do these four things**

1. Load the smallest amount. At OpenAI, the page that we read names 5 dollars as the minimum.
2. **Turn automatic reload off.** At OpenAI, it is on by default when you set up payment. Look for it at Anthropic, too.
3. Set a spending limit, if your account offers one.
4. Know that credits can end: at OpenAI, credits that you bought expire after one year, and normally you don't get the money back.

Then `python check.py --setup`, and the number of `openai` or `anthropic`.

## 7. Keep your key safe

A key is like a password. Someone who has it can use your account, and you may have to pay.

**The `.env` file** is where the course looks for your key. It is in the main folder, and `.gitignore` tells Git not to
upload it. The file is plain text: anyone who can open your folder can read it.

If you don't want the key in a file, you can set it in your terminal with the same name. The course reads that too.

Windows (PowerShell): `$env:GEMINI_API_KEY = Read-Host "Paste your key"`

Mac or Linux: `read -rs GEMINI_API_KEY; export GEMINI_API_KEY`

**On a Mac, TextEdit makes a wrong file.** It saves `.env.rtf`, which is formatted text, and no program can read it. In TextEdit, choose
Format > Make Plain Text before you save.

**Never** put a key in code, screenshots, videos, chats, emails, or a question for help.

**If your key leaked:** delete it at the provider **at once** ([Google](https://aistudio.google.com/apikey), [Groq](https://console.groq.com/keys), [OpenAI](https://platform.openai.com/api-keys), [Anthropic](https://platform.claude.com/settings/keys)). Then make a new one. Removing the key from a file or a post is not enough. Then check your usage and bill.

**Before you add a card:** set a spending limit, if the provider offers one. A budget alert only warns you. It may not stop the costs.

## 8. When you get error 429, 401 or 403

| Error | What it usually means | What to do |
|---|---|---|
| **429** Too many requests | You reached a limit: per minute or per day | Wait one minute and try again. Still the same? Then the daily limit is used up: go on with `--model script`, or take another model with `python check.py --setup`. Do not run it again and again in a loop. |
| **401** Not signed in | The key is missing, wrong, or deleted | Type `python check.py --setup` and paste the key again. Make a new key if needed. |
| **403** Not allowed | The key is valid or known, but may not do this | Check your age and country rules, the model name, and the settings of your key or project. Do not use a VPN to get around a country rule. |

Google may report a wrong key with another number, such as 400. Read the full message. "Model not found" means that the model name changed. Look at the provider's model list: [Gemini](https://ai.google.dev/gemini-api/docs/models), [Groq](https://console.groq.com/docs/tool-use).

## 9. What we have checked, and what not

**Checked on 29 December 2026:** we read official pages for the facts above. Some pages came to us as stored copies from October or November 2026. The links in this page lead to those pages.

**Not tried:** signup screens (we do not know if a phone number or card is asked for there), and the steps on Windows.
What we tested in the course itself is at the end of [REAL_MODEL.md](REAL_MODEL.md).

Limits, prices, model names, and rules can change at any time. Check the provider's page before you rely on them.

**Other services:** we do not explain them here. This is not a judgment of their quality. Some we could not confirm well enough, one has ended, and one gave no monthly credit to accounts without a paid plan. We could not confirm whether OpenAI or Anthropic give new accounts starting credit. Do not count on it.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../README.md)</sub>
