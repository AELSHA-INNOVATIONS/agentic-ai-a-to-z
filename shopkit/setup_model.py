# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""python check.py --setup: choose a model, paste your key, done. Nobody has to edit a file.

python check.py --backup does the same for a second model, which takes over when the first one has no answer.

You can run it as often as you want: for the first key, for another model, or for a new key.
"""
import getpass
import os
import re
import subprocess
import sys
from contextlib import suppress

from shopkit import real_model
from shopkit.real_model import PROVIDERS, ROOT

ENV, EXAMPLE = ROOT / ".env", ROOT / ".env.example"
# What a beginner wants to know about each model, and the page where the key is made.
CHOICES = {
    "script": ("no key, no account, no internet. The whole course works with it", ""),
    "gemini": ("Google. From 18 years. No payment to begin, a limit for each day", "https://aistudio.google.com/apikey"),
    "groq": ("very fast. From 18 years. No payment to begin, a small limit for each day", "https://console.groq.com/keys"),
    "openrouter": ("many models, one key. No payment to begin, a small limit for each day",
                   "https://openrouter.ai/keys"),
    "openai": ("GPT. You pay a little for each run", "https://platform.openai.com/api-keys"),
    "anthropic": ("Claude. You pay a little for each run", "https://platform.claude.com/settings/keys"),
    "ollama": ("a model on your own computer. No key, but a big download first: docs/API_KEYS.md", ""),
    "nvidia": ("many models, one key. For adults, and only to try things out. Often busy", "https://build.nvidia.com"),
}
SHORTEST_KEY = 20


def with_settings(text: str, new: dict) -> str:
    """The text of .env with the new values. All other lines stay. None puts a # in front of the line."""
    lines = text.splitlines()
    for name, value in new.items():
        ours = re.compile(rf"\s*(export\s+)?{name}\s*=", re.IGNORECASE)
        places = [place for place, line in enumerate(lines) if ours.match(line)]
        if value is None:
            for place in places:
                lines[place] = "# " + lines[place]
            continue
        if not places:
            lines.append("")
            places = [len(lines) - 1]
        lines[places[0]] = f"{name}={value}"
        for place in reversed(places[1:]):          # the same name twice: only one line may decide
            del lines[place]
    return "\n".join(lines) + "\n"


def ask_choice(place: str, first: str) -> str:
    """The list of models, and the learner's number. place: is it for MODEL or for BACKUP_MODEL?"""
    now, names = real_model.setting(place, "script").lower(), list(CHOICES)
    print("Which model should play Stella?\n" if place == "MODEL" else
          f"Your first model is {first}. Which one should take over when {first} has no answer for you?\n")
    for number, (name, (words, _)) in enumerate(CHOICES.items(), 1):
        if name == "script" and place != "MODEL":
            words = "no second model"
        print(f"  {number}  {name:<12}{words}{'   <- now' if name == now else ''}")
    while True:
        answer = input(f"\nType a number from 1 to {len(names)}, then press Enter: ").strip().lower()
        if answer.isdecimal() and 1 <= int(answer) <= len(names):
            answer = names[int(answer) - 1]
        if answer == first != "script" and place != "MODEL":
            print(f"{first} is your first model already. Take another one.")
            continue
        if answer in names:
            return answer
        print("I did not understand that. Type only the number, for example 1.")


def ask_key(provider: str) -> str:
    """The key, without showing it. Enter keeps the one that is there."""
    old = real_model.env_file().get(PROVIDERS[provider].key, "")
    print(f"\nYour key for {provider}:\n  1. Open {CHOICES[provider][1]}\n"
          "  2. Sign in, make a key and copy it.\n"
          "  3. Paste it here and press Enter. You will NOT see it on the screen. That is right: a key is a secret.\n"
          "     Windows: does Ctrl+V not work? Then paste with a click of the right mouse button.")
    if old:
        print("  You already have a key in .env. To keep it, only press Enter. A new key takes its place.")
    while True:
        key = getpass.getpass("Key: ").strip().strip("\"'")
        if not key and old:
            print("Your key stays as it is.")
            return old
        if len(key) >= SHORTEST_KEY and not re.search(r"\s", key):
            print(f"Key received: {len(key)} characters.")
            return key
        print(f"That was {len(key)} characters, and it does not look like a whole key. Copy it again, and paste it once.")


def install(package: str, own_room: bool) -> bool:
    """The one package of this provider, only into the .venv of the course."""
    if not real_model.missing(package):
        return True
    command = ["-m", "pip", "install", "-q", "--disable-pip-version-check", "-c", "constraints.txt", package]
    if not own_room:
        print("\nOne package is missing, and this terminal does not use your .venv. First: python check.py --room\n"
              f"Then: python {' '.join(command)}")
        return False
    print(f"\nInstalling one package, {package}. This can take a minute ...", flush=True)
    if subprocess.run([sys.executable, *command], cwd=ROOT).returncode:
        print("The install did not work. Is your internet on? Then run the same command again.")
        return False
    return True


def save(new: dict):
    """Writes the new values into .env. The first time, .env begins as a copy of .env.example."""
    try:
        text = (ENV if ENV.exists() else EXAMPLE).read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:                       # some Windows programs write files in another way
        os.replace(ENV, ENV.with_name(".env.old"))
        print("\nYour old .env was written in a way that Python can't read. It is now called .env.old.\n"
              "We begin a new one. Your keys from before are still in .env.old: look into it if you need them.")
        text = EXAMPLE.read_text(encoding="utf-8-sig")
    # First a second file, then one step: a power cut can't leave you with half a file.
    fresh = ENV.with_name(".env.new")
    fresh.touch(mode=0o600)                          # only you can read it
    fresh.write_text(with_settings(text, new), encoding="utf-8")
    os.replace(fresh, ENV)


def offer_old_key(name: str, old: str):
    """A new key that does not work must not cost you the old one."""
    with suppress(KeyboardInterrupt, EOFError):
        answer = input(f"\nYou had another {name} before. Put it back? Type y or n, then press Enter: ")
        if answer.strip().lower().startswith("y"):
            save({name: old})
            print("Your old key is back.")
        else:
            print("The new key stays in .env, and the old one is gone.")


def setup(kit: str, own_room: bool, backup: bool = False) -> int:
    """All steps. Nothing is written before the last question is answered. backup: for the second model."""
    before = real_model.setting("MODEL", "script").lower()
    if backup and before == "script" and not real_model.setting("BACKUP_MODEL"):
        print("The script always answers, so it needs no second model.\n"
              "Choose your first model, then come back: python check.py --setup")
        return 1
    place = "BACKUP_MODEL" if backup else "MODEL"
    try:
        provider = ask_choice(place, before)
        new = {place: None if backup and provider == "script" else provider}
        key_name = PROVIDERS[provider].key if provider in PROVIDERS else None
        old = real_model.env_file().get(key_name, "")
        if key_name:
            new[key_name] = ask_key(provider)
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. Nothing was changed.")
        return 1
    if not backup and provider != before:
        new["MODEL_NAME"] = None                    # that name belongs to the model from before
    save(new)
    if backup and provider == "script":
        print("\nSaved. You have no second model now.")
        return 0
    print(f"\nSaved in the file .env: {place}={provider}" + ("" if provider == "script" else ". Now comes a test."))
    for name, value in new.items():
        if value and os.environ.get(name, "").strip() not in ("", value):
            print("But: " + real_model.own_key_help(name))
            return 1
    if provider == "script":
        print("Ready. Go on with your lesson, for example: python check.py 10 --run")
        return 0
    package = real_model.package_for(kit, provider)
    if package and not install(package, own_room):
        return 1
    print(flush=True)
    if subprocess.run([sys.executable, str(ROOT / "check.py"), "--model-test", kit, "--model", provider],
                      cwd=ROOT, env={**os.environ, "IS_BACKUP": "yes" if backup else ""}).returncode:
        print("\nYour choice is saved, but the model did not answer yet. The message above says why.")
        if old and new[key_name] != old:
            offer_old_key(key_name, old)
        if backup:
            print("Try again, or take another one:   python check.py --backup")
            return 1
        print(f"Your lessons ask {provider} until you choose again.\n"
              "Another key or another model:     python check.py --setup\n"
              "Go on without a model for now:    python check.py --setup    and type 1")
        return 1
    if backup:
        print(f"\nReady. When {before} has no answer, {provider} starts the lesson again for you.\n"
              "No second model any more:         python check.py --backup    and type 1")
        return 0
    print("\nReady. Lesson 10 is the first one that asks your model:\n"
          "                                  python check.py 10 --run\n"
          "The same with the script:         python check.py 10 --run --model script\n"
          "Another model, at any time:       python check.py --setup\n"
          "A second model for busy times:    python check.py --backup")
    return 0
