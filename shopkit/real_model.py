# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""A real model in the place of the script. You choose it in the file .env (MODEL=openai). No lesson changes.

The two kits use this file. With MODEL=script, which is the default, no provider package is loaded and nothing
is sent anywhere. How to set up a model: docs/REAL_MODEL.md
"""
import asyncio
import atexit
import importlib.util
import json
import logging
import os
import re
import sys
import threading
import time
import traceback
import warnings
from contextlib import suppress
from pathlib import Path
from typing import NamedTuple, NoReturn

from shopkit.model import read_json

ROOT = Path(__file__).resolve().parent.parent


class Provider(NamedTuple):
    """What we must know about a provider."""
    key: str | None         # the name of the key in .env. None: no key needed
    model: str              # the model that we take
    package: str            # its package for LangGraph
    pause: float            # seconds between two calls, for plans with few calls a minute


PROVIDERS = {
    "openai": Provider("OPENAI_API_KEY", "gpt-6-luna", "langchain-openai==1.8.11", 0),
    "anthropic": Provider("ANTHROPIC_API_KEY", "claude-haiku-5-5", "langchain-anthropic==1.9.3", 0),
    "gemini": Provider("GEMINI_API_KEY", "gemini-3.1-flash-lite", "langchain-google-genai==4.6.1", 4),
    "groq": Provider("GROQ_API_KEY", "openai/gpt-oss-20b", "langchain-groq==1.2.1", 6),
    "openrouter": Provider("OPENROUTER_API_KEY", "openrouter/free", "langchain-openai==1.8.11", 3),
    "nvidia": Provider("NVIDIA_API_KEY", "nvidia/nemotron-3.5-super-vl-120b-a12b", "langchain-openai==1.8.11", 3),
    "ollama": Provider(None, "qwen3.5:4b", "langchain-openai==1.8.11", 0),      # on your computer: no key
}
# dollars for one million tokens (in, out), read on 29 December 2026. Other models: look at your account.
PRICES = {"gpt-6-luna": (0.10, 0.50), "claude-haiku-5-5": (0.10, 0.50)}
ADDRESSES = {"openrouter": ("OPENROUTER_API_BASE", "https://openrouter.ai/api/v1"),
             "nvidia": ("NVIDIA_API_BASE", "https://integrate.api.nvidia.com/v1"),
             "ollama": ("OLLAMA_API_BASE", "http://localhost:11434")}
USUAL_CALLS = 60                # the most model calls of one run
# These tasks ask about many cases. So many model calls does one run make:
MANY_CALLS = {"L14": 62, "L42": 52, "L58": 100, "L60": 80, "L65": 240, "L66": 804, "S04": 84, "S08": 60, "S09": 1020}
NO_ANSWER = 75                  # the program ends with this number when the provider can't answer now
SLIP_TRIES = 3                  # so often we ask when a tool call has a missing or a wrong value
LONGEST_TALK = 150              # messages in one talk. A model that never stops calling tools ends here
TRIES = 4                       # one call and up to three more after "too many calls"

# Many tasks give their agent no rules, because the script needs none. A real model gets these, if it has tools:
HOUSE_RULES = ("You are Stella of a lamp shop. An order number is one letter and two digits. Use only order numbers "
               "that the customer gave you. Do what the message asks. Use a tool when it helps, and never call a tool "
               "twice with the same values. Use only facts from the message and from tools. When you know enough, or a "
               "tool says no, stop and answer in one to three short sentences.")

USED = {"calls": 0, "in": 0, "out": 0, "next": 0.0}      # all models of one run count together
LOCK = threading.Lock()


# --------------------------------------------------------------------------- the settings
def env_file() -> dict:
    """The lines NAME=value of the file .env in the main folder."""
    file, values = ROOT / ".env", {}
    if file.exists():
        for line in file.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            name, equals, value = line.strip().removeprefix("export ").partition("=")
            if equals and not name.startswith("#"):
                values[name.strip().upper()] = value.split(" #")[0].strip().strip("\"'")
    return values


def setting(name: str, default: str = "") -> str:
    """A setting of your terminal wins over the file .env (check.py --model uses this). An empty one does not count."""
    return os.environ.get(name, "").strip() or env_file().get(name, "") or default


def number(name: str, default: float) -> float:
    """A setting that must be a number, for example MAX_CALLS."""
    try:
        return float(setting(name, str(default)))
    except ValueError:
        stop(f"{name} in .env must be a number, for example {name}={default}.")


def chosen() -> str | None:
    """The provider of this run, or None for the script."""
    name = setting("MODEL", "script").lower()
    if name == "script":
        return None
    if name not in PROVIDERS:
        stop(f"MODEL={name} is not known. Choose one of: script, {', '.join(PROVIDERS)}.\n"
             "  This command does it for you: python check.py --setup")
    return name


def model_name(provider: str) -> str:
    return setting("MODEL_NAME", PROVIDERS[provider].model)


def key_of(provider: str) -> str:
    """The key, only for the provider. It is never printed."""
    name = PROVIDERS[provider].key
    if name is None:
        return "ollama"                 # Ollama asks for no key, but the package wants a word
    key = setting(name) or (setting("GOOGLE_API_KEY") if provider == "gemini" else "")
    if not key:
        there = [file for file in (".env", ".env.txt", ".env.rtf") if (ROOT / file).exists()]
        wrong = there if ".env" not in there else []
        hint = f"\n  Your file is named {wrong[0]}. The right name is .env, without an ending." if wrong else ""
        stop(f"MODEL={provider} needs a key, and {name} is empty.\n"
             f"  This command asks you for it: python check.py --setup{hint}")
    return key


def address(provider: str) -> str:
    name, usual = ADDRESSES[provider]
    return setting(name, usual).rstrip("/")


def package_for(kit: str, provider: str) -> str | None:
    """The package that this path needs for this provider. ADK speaks to Gemini without one."""
    if kit == "adk":
        return None if provider == "gemini" else "litellm==1.116.0"
    return PROVIDERS[provider].package


def missing(package: str) -> bool:
    """True if this package is not installed yet."""
    return importlib.util.find_spec(package.split("==")[0].replace("-", "_")) is None


def longest_answer(provider: str) -> int:
    """The most tokens of one answer. The model of nvidia thinks before it writes, and that counts, too."""
    return int(number("MAX_TOKENS", 4000 if provider == "nvidia" else 1000))


def can_start(kit: str, provider: str) -> bool:
    """Is there a key for this provider, and its package?"""
    name, package = PROVIDERS[provider].key, package_for(kit, provider)
    has_key = name is None or setting(name) or (provider == "gemini" and setting("GOOGLE_API_KEY"))
    return bool(has_key) and not (package and missing(package))


def need(package: str | None):
    """Is the package of this provider installed? If not, say the exact line."""
    if package and missing(package):
        stop(f"One package is missing. Install it with: python -m pip install -c constraints.txt {package}\n"
             "  Or let the course do it: python check.py --setup")


# --------------------------------------------------------------------------- the two kinds of model
def extras(provider: str) -> dict:
    """What a provider needs besides the name and the key."""
    if provider == "openai" and model_name(provider).startswith(("gpt-5.", "gpt-6")):
        return {"reasoning_effort": "none"}            # without this, these models can't call tools here
    old = ("claude-3-5", "claude-3-haiku", "claude-3-opus")
    name = model_name(provider)
    if provider == "anthropic" and name.startswith("claude-") and not name.startswith(old):
        return {"thinking": {"type": "disabled"}}      # lesson 14 shortens a talk: thinking blocks would break it
    return {}


def start():
    """For a real model only: the last line, short error messages and no noise."""
    atexit.unregister(summary)
    atexit.register(summary)
    sys.excepthook = surprise
    warnings.filterwarnings("ignore")                  # provider packages warn about their own details
    for name in ("google_genai", "LiteLLM", "langchain_google_genai", "a2a", "asyncio"):     # noise after the run
        logging.getLogger(name).setLevel(logging.CRITICAL)


def for_langgraph(provider: str):
    """A chat model of LangChain."""
    need(package_for("langgraph", provider))
    start()
    from langchain.chat_models import init_chat_model

    kind = {"gemini": "google_genai", "openrouter": "openai", "nvidia": "openai", "ollama": "openai"}.get(provider, provider)
    more = {"api_key": key_of(provider), "max_tokens": longest_answer(provider), "timeout": 90,
            "max_retries": 1 if provider == "gemini" else 0, **extras(provider)}     # we do the waiting ourselves
    if provider in ADDRESSES:
        more["base_url"] = address(provider) + ("/v1" if provider == "ollama" else "")
    return init_chat_model(model_name(provider), model_provider=kind, **more)


def for_adk(provider: str):
    """A LiteLlm model of ADK. For Gemini only the name: ADK speaks to Gemini itself."""
    need(package_for("adk", provider))
    start()
    if provider == "gemini":
        os.environ["GOOGLE_API_KEY"] = key_of(provider)
        return model_name(provider)
    os.environ.setdefault("LITELLM_LOCAL_MODEL_COST_MAP", "True")      # no price list from the internet
    os.environ.setdefault("LITELLM_MODE", "PRODUCTION")                # else litellm copies .env into the environment
    import litellm
    from google.adk.models.lite_llm import LiteLlm

    litellm.suppress_debug_info = True
    more = {"api_key": key_of(provider), "max_tokens": longest_answer(provider), "timeout": 90,
            "max_retries": 0, **extras(provider)}
    if provider in ADDRESSES:
        more["api_base"] = address(provider) + ("/v1" if provider == "ollama" else "")
    kind = "openai" if provider in ("ollama", "nvidia") else provider
    return LiteLlm(model=f"{kind}/{model_name(provider)}", **more)


# --------------------------------------------------------------------------- one call
def needed_calls() -> int:
    """How many calls the task of this run needs, if it is a long one. The folder name says which task it is."""
    return MANY_CALLS.get(Path(sys.argv[0]).resolve().parent.parent.name.split("_")[0], 0)


def most_calls() -> int:
    """The limit of this run: MAX_CALLS of .env, or enough for the task. The longest tasks ask you first."""
    needed = needed_calls()
    if setting("MAX_CALLS"):
        return int(number("MAX_CALLS", USUAL_CALLS))
    if needed > 100 and not setting("LONG_RUN"):
        minutes = needed * max(1.5, number("PAUSE", PROVIDERS[chosen()].pause)) / 60
        stop(f"This task tests many cases. It would ask your model about {needed} times, for about {minutes:.0f} minutes.\n"
             "  Its story needs several different models, so it shows its point best with the script: --model script\n"
             "  You want all of it with your model? Add --long to the command. A plan with a daily limit may be too small.")
    return max(USUAL_CALLS, needed * 2)


def keep_notes(script, talk):
    """Stops a talk without end. And some scripts note who was asked, for main() (S08, S09): their answer is thrown away."""
    if len(talk) > LONGEST_TALK:
        stop("The model keeps calling tools in one talk and finds no end. We stop it, to protect your money.\n"
             "  Run it again, or with --model script.")
    with suppress(Exception):
        script(talk)


def next_call() -> float:
    """Counts a call, stops at the limit, and says how many seconds to wait before it."""
    provider, most = chosen(), most_calls()
    with LOCK:
        if USED["calls"] >= most:
            stop(f"This run reached {most} model calls, the limit that protects your money and your plan.\n"
                 "  Perhaps the model repeats itself: run it again. To allow more, write for example MAX_CALLS=100 into .env.")
        USED["calls"] += 1
        now = time.monotonic()
        wait = max(0.0, USED["next"] - now)
        USED["next"] = now + wait + number("PAUSE", PROVIDERS[provider].pause)
    return wait


def count(tokens_in, tokens_out):
    with LOCK:
        USED["in"] += tokens_in or 0
        USED["out"] += tokens_out or 0


def ask(call):
    """call() asks the model once. We wait and try again when the provider says so."""
    return list(pieces(lambda: [call()]))[0]


def pieces(call):
    """The same for a model that streams: call() gives the pieces."""
    time.sleep(next_call())
    for attempt in range(1, TRIES + 1):
        sent = False
        try:
            for piece in call():
                sent = True
                yield piece
            return
        except Exception as error:
            time.sleep(seconds_to_wait(error, TRIES if sent else attempt))


def readable(text: str) -> bool:
    """Is this an answer for a person? Some models send nothing, or write the inner form of a tool call as text."""
    return bool(text and text.strip()) and "to=functions." not in text


def fits_schema(text: str, schema) -> bool:
    """Can ADK read this text as the form that the agent must fill in?"""
    if not isinstance(schema, type):
        return True
    from pydantic import TypeAdapter
    try:
        TypeAdapter(schema).validate_json(text)
    except ValueError:
        return False
    return True


def slips_fit(calls: list, forms: dict) -> bool:
    """Does each tool call [(name, args)] fill in the form of its tool? "40" for a number becomes 40."""
    for name, args in calls:
        if forms and name not in forms:                 # some models write a tool name wrong
            return False
        form = forms.get(name) or {}
        if any(args.get(field) is None for field in form.get("required", [])):
            return False
        for field, box in form.get("properties", {}).items():
            if "enum" in box and field in args and args[field] not in box["enum"]:
                return False
            if box.get("type") in ("number", "integer") and isinstance(args.get(field), str):
                try:
                    value = float(args[field])
                except ValueError:
                    return False
                args[field] = int(value) if box["type"] == "integer" else value
    return True


async def ask_adk(real, request, stream):
    """One call of an ADK model, with the same waiting and counting."""
    if isinstance(real, str):                  # Gemini: a new object each time, one can't move between event loops
        from google.adk.models.google_llm import Gemini
        real = Gemini(model=real)
        request.config.max_output_tokens = longest_answer("gemini")
    request.model = real.model
    rules = str(request.config.system_instruction or "")
    own = re.sub(r"You are an agent\. Your internal name is.*", "", rules, flags=re.DOTALL)      # ADK adds this part
    if request.tools_dict and not own.strip():
        request.config.system_instruction = f"{rules}\n{HOUSE_RULES}".strip()
    forms = {d.name: d.parameters_json_schema for tool in request.config.tools or []
             for d in getattr(tool, "function_declarations", None) or []}
    for slip_try in range(1, SLIP_TRIES + 1):
        answers = []
        async for response in one_call(real, request, stream):
            if stream:
                yield response
            else:
                answers.append(response)
        calls = [(p.function_call.name, p.function_call.args) for answer in answers if answer.content
                 for p in answer.content.parts or [] if p.function_call and p.function_call.args is not None]
        text = "".join(p.text for answer in answers if answer.content
                       for p in answer.content.parts or [] if p.text and not p.thought)
        # Nothing to read, or a form that nobody can read? Then we ask again, too. A stream is already on its way.
        said = stream or calls or (readable(text) and fits_schema(text, request.config.response_schema))
        if slip_try == SLIP_TRIES or (said and slips_fit(calls, forms)):
            break
    for response in answers:
        yield response


async def one_call(real, request, stream):
    """Asks once, with the waits, and counts the tokens."""
    await asyncio.sleep(next_call())
    use = None
    for attempt in range(1, TRIES + 1):
        sent = False
        try:
            async for response in real.generate_content_async(request, stream=stream):
                sent, use = True, response.usage_metadata or use
                if request.config.response_schema and not response.partial:
                    bare_json(response)
                yield response
            break
        except Exception as error:
            await asyncio.sleep(seconds_to_wait(error, TRIES if sent else attempt))
    if use:
        count(use.prompt_token_count, (use.candidates_token_count or 0) + (use.thoughts_token_count or 0))


def bare_json(response):
    """A real model often puts words or a fence around JSON. ADK wants the bare form."""
    for part in (response.content.parts or []) if response.content else []:
        if part.text:
            with suppress(ValueError):
                part.text = json.dumps(read_json(part.text))


# --------------------------------------------------------------------------- when something goes wrong
def own_key_help(name: str) -> str:
    """A key that is set in the terminal wins over .env. Where does it come from, and how does it go away?"""
    return (f"Your terminal has its own {name}, and it wins over .env. Close this terminal and open a new one.\n"
            f"  Still the same? Then {name} is set for your whole computer. Remove it there:\n"
            "  Windows: search for \"environment variables\".\n"
            "  Mac and Linux: look into the file .zshrc or .bashrc in your home folder.")


def go_on() -> str:
    """What you can do at once when a model does not answer. Nobody has to stop learning."""
    if os.environ.get("BACKUP_WAITS"):             # check.py started us, and it starts the second model now
        return "  Nothing is lost: your second model takes over."
    folder = Path(sys.argv[0]).resolve().parent.parent.name.split("_")[0]
    lesson = folder.lstrip("L").lstrip("0") if re.fullmatch(r"[LS]\d\d", folder) else "10"
    second = "" if setting("BACKUP_MODEL") else \
        "    never stop here again:          python check.py --backup    (a second model takes over)\n"
    return ("  You can go on now:\n"
            f"    with the script:                python check.py {lesson} --run --model script\n"
            "    with another model or key:      python check.py --setup\n"
            f"{second}"
            "  The checks never ask your model. So you can finish every lesson without it.")


def seconds_to_wait(error: Exception, attempt: int) -> float:
    """Waits are worth it after "too many calls" or a busy provider. Everything else ends the run."""
    provider = chosen()
    key_name, said = PROVIDERS[provider].key, f"{type(error).__name__}: {error}"
    low = said.lower()
    status = getattr(error, "status_code", None) or getattr(error, "code", None)
    command = "--backup" if os.environ.get("IS_BACKUP") else "--setup"       # which of the two models speaks?
    second_waits = bool(os.environ.get("BACKUP_WAITS"))          # then we don't lose time with more tries

    def has(*words):
        return any(word in low for word in words)

    if status == 402 or has("insufficient_quota", "credit balance", "insufficient credits"):
        stop(f"Your account at {provider} has no credit.\n  Add credit there.\n{go_on()}", NO_ANSWER)
    if has("per day", "per-day", "perday", "daily limit", "(rpd)", "(tpd)"):
        again = re.search(r"(?:try again|retry) in ((?:\d+(?:\.\d+)?[hms]+)+)", low)
        if provider == "gemini":              # it names some seconds here, although its day is over
            again = None
        when = f"{provider} says: try again in {again[1]}." if again else "It starts again tomorrow."
        stop(f"Your limit for today at {provider} is used up. {when}\n{go_on()}", NO_ANSWER)
    if status in (401, 403) or has("api key not valid", "api_key_invalid", "invalid api key", "authentication",
                                   "unauthorized", "permission_denied"):
        place = own_key_help(key_name) \
            if os.environ.get(key_name or "") else f"Paste it again, or paste a new one: python check.py {command}"
        stop(f"{provider} did not accept your key ({key_name}).\n  {place}\n"
             "  The key is right? Then your account may not be allowed to use this model.")
    if status in (404, 410) or has("model_not_found", "end of life", "no longer available", "does not exist",
                                   "not a valid model", "decommissioned", "not found, try pulling",
                                   "is not found for api version"):
        if provider == "openrouter" and has("no endpoints"):
            stop(f"openrouter has no model ready for this task at the moment. Run it again in a minute.\n{go_on()}", NO_ANSWER)
        way = f"Get it with: ollama pull {model_name(provider)}" if provider == "ollama" else \
            "Take another model: python check.py --backup" if command == "--backup" else \
            "Take another model: python check.py --setup\n" \
            "  Or write a name from the list of your provider into .env: MODEL_NAME=..."
        stop(f"{provider} has no model with the name {model_name(provider)}.\n  {way}")
    if status == 504 or has("timed out", "timeout", "deadline"):
        if attempt < 3 and not second_waits:
            say(f"  ({provider} did not answer in time: asking again)")
            return 5.0
        stop(f"{provider} did not answer in time. Try again later.\n{go_on()}", NO_ANSWER)
    if has("connection error", "connecterror", "connectionerror", "connection refused", "cannot connect",
           "getaddrinfo", "name resolution"):
        way = "Is Ollama running? Start it with: ollama serve" if provider == "ollama" else \
            "Check your internet connection. Without internet, use MODEL=script."
        stop(f"I can't reach {provider}.\n  {way}")
    if status in (429, 500, 502, 503, 529) or has("429", "rate limit", "ratelimit", "rate_limit",
                                                  "resource_exhausted", "overloaded"):
        headers = getattr(getattr(error, "response", None), "headers", None) or {}
        try:
            wait = max(1.0, float(headers.get("retry-after")))
        except (TypeError, ValueError):
            wait = 20.0 * attempt
        most = 2 if second_waits else TRIES
        if attempt >= most or wait > 90:
            stop(f"{provider} still says: too many calls, or busy. Wait some minutes.\n"
                 f"  A larger PAUSE in .env (seconds between calls) can help.\n{go_on()}", NO_ANSWER)
        say(f"  (too many calls, or {provider} is busy: waiting {wait:.0f} seconds)")
        return wait
    if has("failed to parse tool call", "tool_use_failed", "output_parse_failed") and attempt < SLIP_TRIES:
        say("  (the model wrote something that nobody can read: asking again)")
        return 1.0
    if has("unsupportedparams", "unsupported param", "unsupported_param", "does not support param"):
        stop(f"{provider} does not take one of our settings for the model {model_name(provider)}.\n"
             "  Set another MODEL_NAME in .env, or delete that line.")
    stop(f"{provider} did not accept the request. It said:\n  {hide(said)[:300]}\n  --model script always works.")


def surprise(kind, error, trace):
    """A real model can say something that a task does not expect. One clear sentence, no long traceback."""
    if issubclass(kind, KeyboardInterrupt):
        sys.__excepthook__(kind, error, trace)
        return
    ours = [f for f in traceback.extract_tb(trace)
            if f.filename.startswith(str(ROOT)) and "shopkit" not in f.filename and ".venv" not in f.filename]
    place = f" in {Path(ours[-1].filename).name}, line {ours[-1].lineno}" if ours else ""
    first = (str(error).splitlines() or [""])[0]
    stop("The real model answered in a way that this task did not expect, so the task ended.\n"
         f"  ({kind.__name__}{place}: {hide(first)[:200]})\n"
         "  Run it again, or with --model script. If you changed the code, try the script first: it shows all of an error.")


def hide(text: str) -> str:
    """No key in any message."""
    for name in [*(provider.key for provider in PROVIDERS.values()), "GOOGLE_API_KEY"]:
        key = setting(name) if name else ""
        if key:
            text = text.replace(key, "(your key)")
    return text


# --------------------------------------------------------------------------- what you see
def no_mistake(made_it: bool = False):
    """For a lesson that shows a mistake of a model. A real model may not make it: then one line says so."""
    if chosen() and not made_it:
        print("(Your model didn't make this mistake. With --model script you see it.)")


def say(text: str):
    print(text, file=sys.__stdout__, flush=True)        # also when a task catches what it prints


def summary():
    """The last line of a real run."""
    provider = chosen()
    if not provider:
        return
    name = model_name(provider)
    if provider == "ollama":
        cost = "no bill, it runs on your computer"
    elif name in PRICES:
        cost = f"about ${(USED['in'] * PRICES[name][0] + USED['out'] * PRICES[name][1]) / 1e6:.4f}"
    else:
        cost = "cost: see your account at the provider"
    say(f"Real model {name}: model calls {USED['calls']}, tokens {USED['in']:,} in and {USED['out']:,} out, {cost}.")
    if Path(sys.argv[0]).name in ("start.py", "solution.py"):
        say("(The lesson page shows the run with the script. To see the same on your screen, add --model script.)")


def stop(message: str, code: int = 1) -> NoReturn:
    """Ends the program with a clear message. No traceback, also from deep inside a framework."""
    sys.stdout.flush()
    say(f"\nSTOPPED: {message}")
    if USED["in"] or USED["out"]:          # nothing was used? Then the message alone is clearer
        summary()
    os._exit(code)
