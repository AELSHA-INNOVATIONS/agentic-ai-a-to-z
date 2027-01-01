# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Runs and checks your work.

    python check.py --room              before you install: does this terminal use your .venv?
    python check.py --path langgraph    choose your path: langgraph or adk. You can change it later
    python check.py 10 --run            run your start.py of lesson 10 and show what it prints
    python check.py 10                  check lesson 10
    python check.py --progress          show what you have built so far

    python check.py --setup                   choose a model and paste your key. Also to change them later
    python check.py 10 --run --model openai   run with a real model, once. See docs/REAL_MODEL.md
    python check.py 66 --run --long           lessons 65, 66 and S09 with a real model: hundreds of calls
    python check.py --model-test              ask your model one short question: do key, name and limit work?

    python check.py 10 adk              check one framework, whatever your path is
    python check.py 10 --solution       check our solution instead of your start.py
    python check.py --all --solution    check all our solutions
"""
import argparse
import ast
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

if sys.version_info < (3, 12):         # before anything that an older Python cannot read
    sys.exit("Please use Python 3.12, 3.13 or 3.14. You have " + sys.version.split()[0])
if sys.version_info >= (3, 15):        # we tested 3.12, 3.13 and 3.14; for newer ones, not every package is ready
    print("Note: you have Python " + sys.version.split()[0] + ". We tested with 3.12, 3.13 and 3.14. If something fails, please use 3.13.\n")

from shopkit import progress, real_model, setup_model

ROOT = Path(__file__).resolve().parent
KITS = {"langgraph": "LangGraph", "adk": "Google ADK", "python": "Python"}
NEEDS = {"langgraph": ["langgraph", "langchain"], "adk": ["google.adk"], "python": []}
PATIENCE = 180      # seconds for one file. A loop that never ends is stopped here
PATIENCE_REAL = 1800     # a real model is slower, and some plans allow only a few calls a minute
PATIENCE_LONG = 4 * 3600  # --long: up to 1,000 calls


def lessons() -> dict:
    """Number -> folder, in the order of the course: {"L02": .../L02_What_can_..., ...}"""
    found = {}
    for tests in sorted(ROOT.glob("Module_*/*/test_task.py"), key=lambda t: (t.parent.parent.name, t.parent.name)):
        found[tests.parent.name.split("_")[0]] = tests.parent
    return found


def title(folder: Path) -> str:
    """The first line of the README, for example "Lesson 10: Your first agent, built twice"."""
    readme = folder / "README.md"
    if not readme.exists():
        return folder.name.replace("_", " ")
    return readme.read_text(encoding="utf-8").splitlines()[0].lstrip("# ")


def works_now(folder: Path) -> str:
    """The line WORKS_NOW = "..." of test_task.py: what the learner has built."""
    for node in ast.parse((folder / "test_task.py").read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "WORKS_NOW":
            return ast.literal_eval(node.value)
    return ""


def number(text: str) -> str:
    """10, L10 and l10 mean the same lesson. S01 is the special."""
    match = re.fullmatch(r"([lLsS]?)(\d{1,2})", text)
    return f"{(match[1] or 'L').upper()}{int(match[2]):02d}" if match else text


def own_room() -> bool:
    """Does this Python belong to a virtual environment? If not, an install would land in the Python of your computer."""
    return sys.prefix != sys.base_prefix or bool(os.environ.get("CONDA_PREFIX"))


def show_room() -> int:
    """One clear answer before anything is installed."""
    if own_room():
        print(f"Good. Packages will go into {sys.prefix}\nNothing else on your computer changes.")
        return 0
    here = r".venv\Scripts\python" if os.name == "nt" else ".venv/bin/python"
    if os.environ.get("VIRTUAL_ENV") and (ROOT / ".venv").is_dir():
        print("Stop: your .venv is active, but on your computer the word python means another Python.\n"
              f"It is {sys.executable}\n"
              f"  Write {here} instead of python, in every command of this course. Now for example:\n"
              f"  {here} check.py --room")
        return 1
    first = ("Activate the .venv again (docs/HOW_TO_RUN.md, step 3) and repeat this command."
             if (ROOT / ".venv").is_dir() else
             "There is no .venv yet: step 3 in docs/HOW_TO_RUN.md. Then repeat this command.")
    print(f"Stop: this is not the Python of your .venv. It is {sys.executable}\n"
          "An install would now change the Python of your whole computer.\n"
          f"  1. {first}\n"
          f"  2. Still this message? Then your terminal has its own meaning for the word python.\n"
          f"     Write {here} instead of python, in every command of this course.")
    return 1


def installed(kit: str) -> bool:
    """Can Python find the packages of this framework?"""
    try:
        return all(importlib.util.find_spec(package) for package in NEEDS[kit])
    except ModuleNotFoundError:
        return False


def kits_for(folder: Path, wanted: str | None) -> list:
    """Which folders of this lesson are checked: the wanted one, or every installed one."""
    there = [kit for kit in KITS if (folder / kit).is_dir()]
    if wanted in there:
        return [wanted]
    if there == ["python"]:
        return there                    # plain Python belongs to both paths
    return [kit for kit in there if installed(kit)] or there


def model_settings(wanted: str | None, only_run: bool) -> dict:
    """The settings for the program that we start. A check always uses the script."""
    settings = {**os.environ, "PYTHONUTF8": "1"}
    if not only_run:
        settings["MODEL"] = "script"
    elif wanted:
        if wanted != real_model.setting("MODEL", "script").lower() and "MODEL_NAME" not in os.environ:
            # The name in .env belongs to the other provider. So take the usual model of this one.
            settings["MODEL_NAME"] = real_model.PROVIDERS[wanted].model if wanted in real_model.PROVIDERS else ""
        settings["MODEL"] = wanted
    return settings


def backup_for(settings: dict, kit: str) -> str | None:
    """The second model, if you chose one: it takes over when the first one has no answer."""
    backup = real_model.setting("BACKUP_MODEL").lower()
    first = settings.get("MODEL") or real_model.setting("MODEL")
    if not backup or backup == first.lower():
        return None
    if backup not in real_model.PROVIDERS or not real_model.can_start(kit, backup):
        print(f"  (Your second model, {backup}, can't start yet. This helps: python check.py --backup)", flush=True)
        return None
    return backup


def test_model(kit: str) -> int:
    """One short question to the chosen model, with the same class that the lessons use."""
    provider = real_model.chosen()
    if not provider:
        print("MODEL is script: a script plays the model. No key and no network are needed. All is ready.\n"
              "To use a real model: python check.py --setup")
        return 0
    print(f"Asking {provider} one short question, with {KITS[kit]} ...", flush=True)
    question = "Answer with one word: ready"
    if kit == "adk":
        from google.adk.agents import Agent

        from shopkit.for_adk import StandInModel, final_text, new_runner, run
        answer = final_text(run(new_runner(Agent(name="test", model=StandInModel(str))), question))
    else:
        from shopkit.for_langgraph import StandInModel
        answer = StandInModel(str).invoke(question).text
    if not answer.strip():
        print("The model answered with no text. Try again, or set another MODEL_NAME in .env.")
        return 1
    print(f"It works. The model answered: {answer.strip()[:200]}")
    return 0


def start_one(file: Path, only_run: bool, model: str | None) -> bool:
    """One file in its own Python process, so that nothing is left over for the next one."""
    kit = file.parent.name
    print(f"\n {KITS[kit]}: {kit}/{file.name}", flush=True)
    if not installed(kit):
        print(f"  {KITS[kit]} is not installed. Run: python -m pip install -r requirements-{kit}.txt")
        return False
    command = [str(file)] if only_run else [str(ROOT / "check.py"), "--file", str(file)]
    settings = model_settings(model, only_run)
    real = only_run and (settings.get("MODEL") or real_model.setting("MODEL", "script")).lower() != "script"
    seconds = PATIENCE if not real else PATIENCE_LONG if settings.get("LONG_RUN") else PATIENCE_REAL
    try:
        # Plain Python asks no model. And --long is so many calls that no second model starts them by itself.
        backup = backup_for(settings, kit) if real and kit != "python" and not settings.get("LONG_RUN") else None
        done = subprocess.run([sys.executable, *command], timeout=seconds,
                              env={**settings, "BACKUP_WAITS": backup or ""})
        if backup and done.returncode == real_model.NO_ANSWER:
            print(f"\n Your second model, {backup}, starts this lesson again from the beginning:", flush=True)
            done = subprocess.run([sys.executable, *command], timeout=seconds,
                                  env={**settings, "MODEL": backup, "IS_BACKUP": "yes",
                                       "MODEL_NAME": real_model.PROVIDERS[backup].model})
    except subprocess.TimeoutExpired:
        print(f"  Stopped after {seconds} seconds. Is there a loop that never ends?"
              + (" Or your model is very slow now: try --model script." if real else ""))
        return False
    return done.returncode == 0


def module_line(folder: Path, known: dict, done: set) -> str:
    """For example: Module 1: 4 of 10"""
    names = [name for name, other in known.items() if other.parent == folder.parent]
    return f"{' '.join(folder.parent.name.split('_')[:2])}: {len(done.intersection(names))} of {len(names)}"


def next_line(known: dict, done: set, after: str = "") -> str:
    """The next lesson that is still open: first those after the last one, then earlier ones."""
    names = list(known)
    place = names.index(after) + 1 if after in names else 0
    for name in names[place:] + names[:place]:
        if name not in done:
            return f"Next: {title(known[name])}\n      python check.py {name.lstrip('L').lstrip('0')} --run"
    return "You have built everything that is here."


def show_progress(known: dict, path: str | None):
    """The whole map."""
    done, module = progress.passed(path), None
    print("Your path:", KITS[path] if path else "not chosen yet. Choose with: python check.py --path langgraph")
    for name, folder in known.items():
        if folder.parent != module:
            module = folder.parent
            print(f"\n{module_line(folder, known, done)}   {' '.join(module.name.split('_')[2:])}")
        print(f"  {'[x]' if name in done else '[ ]'} {title(folder)}")
        if name in done and works_now(folder):
            print(f"        {works_now(folder)}")
    print(f"\n{next_line(known, done)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("lesson", nargs="?", help="the number of the lesson, for example 10")
    parser.add_argument("framework", nargs="?", choices=list(KITS), help="only if you want another one than your path")
    parser.add_argument("--room", action="store_true", help="before you install: does this terminal use your .venv?")
    parser.add_argument("--path", choices=["langgraph", "adk"], help="choose your path")
    parser.add_argument("--run", action="store_true", help="only run the file, without checks")
    parser.add_argument("--progress", action="store_true", help="show what you have built so far")
    parser.add_argument("--solution", action="store_true", help="use our solution.py")
    parser.add_argument("--all", action="store_true", help="every lesson")
    parser.add_argument("--model", choices=["script", *real_model.PROVIDERS], help="the model for this one run")
    parser.add_argument("--long", action="store_true", help="allow the hundreds of model calls of lessons 65, 66 and S09")
    parser.add_argument("--setup", action="store_true", help="choose a model and paste your key, step by step")
    parser.add_argument("--backup", action="store_true", help="choose a second model that takes over at a limit")
    parser.add_argument("--model-test", action="store_true", help="ask the chosen model one short question")
    parser.add_argument("--file", type=Path, help=argparse.SUPPRESS)
    wish = parser.parse_args()
    if wish.file:
        from shopkit.checks import run_checks
        return 0 if run_checks(wish.file) else 1

    if wish.room:
        return show_room()
    if wish.long:
        os.environ["LONG_RUN"] = "yes"
    if wish.model_test or wish.setup or wish.backup:
        kit = wish.framework or (wish.lesson if wish.lesson in ("langgraph", "adk") else None) or progress.my_path()
        kit = kit or ("adk" if installed("adk") and not installed("langgraph") else "langgraph")
        if not installed(kit) and (wish.setup or wish.backup or wish.model or real_model.chosen()):
            print(f"{KITS[kit]} is not installed. Run: python -m pip install -r requirements-{kit}.txt")
            return 1
        if wish.setup or wish.backup:
            return setup_model.setup(kit, own_room(), backup=wish.backup)
        if wish.model:
            os.environ.update(model_settings(wish.model, only_run=True))
        return test_model(kit)
    known = lessons()
    if wish.path:
        progress.choose_path(wish.path)
        print(f"Your path is {KITS[wish.path]}. You can change it at any time.")
        if not installed(wish.path):
            print(f"Now install it: python -m pip install -r requirements-{wish.path}.txt")
            if not own_room():
                print("But first: this terminal does not use your .venv. See: python check.py --room")
        elif not wish.lesson:
            print(next_line(known, progress.passed(wish.path)))
    if not wish.solution and progress.visit():
        print("Good to see you.")
    if wish.progress:
        show_progress(known, progress.my_path())
        return 0
    if not wish.lesson and not wish.all:
        if not wish.path:
            parser.print_help()
        return 0 if wish.path else 2
    chosen = known if wish.all else {n: f for n, f in known.items() if n == number(wish.lesson)}
    if not chosen:
        print(f"There is no practical task for {wish.lesson!r}. Tasks: {', '.join(known)}")
        return 2

    path = None if wish.all and wish.solution else progress.my_path()
    model = wish.model or real_model.setting("MODEL", "script").lower()
    asks_model = any(not (folder / "python").is_dir() for folder in chosen.values())     # plain Python asks no model
    if not wish.run and model != "script" and asks_model:
        print(f"MODEL is {model}. A check always uses the script, because it compares exact results. "
              "For your model: --run")
    good, bad = 0, []
    for name, folder in chosen.items():
        if not wish.run:                # start.py prints its own title
            print(f"\n{title(folder)}")
        open_here = len(bad)
        for kit in kits_for(folder, wish.framework or path):
            if not start_one(folder / kit / ("solution.py" if wish.solution else "start.py"), wish.run, wish.model):
                bad.append(f"{name} {kit}")
                continue
            good += 1
            if not wish.run and not wish.solution:
                progress.remember(name, kit)
        if len(bad) == open_here and not wish.run and not wish.solution:
            done = progress.passed(path)
            print(f"\nPassed. It works now: {works_now(folder)}\n{module_line(folder, known, done)}")
            if not wish.all:
                print(next_line(known, done, after=name))
    if wish.run:
        return 1 if bad else 0
    if bad:
        print(f"\nStill open: {', '.join(bad)}. One TODO at a time.")
        return 1
    if wish.solution:
        print(f"\nAll solutions passed: {good}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
