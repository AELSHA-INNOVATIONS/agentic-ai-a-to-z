# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The checks behind `python check.py`. A lesson writes its checks in test_task.py like this:

    from shopkit.checks import check, equal

    @check("Stella answers the first question", hint="TODO 1: ...")
    def first_question(task):
        equal(task.ask("Where is A17?", "sam-1"), "It was delivered on Monday.")

`task` is the learner's file (or our solution), loaded new for every single check. So no check
can disturb the next one. The same checks are used for both frameworks.
"""
import contextlib
import importlib.util
import io
import sys
import traceback
from pathlib import Path

from shopkit import shop

CHECKS = []


def check(title, hint, **only):
    """Marks a function as a check. The hint is shown when it does not pass.

    A part of the hint can be for one framework only: check("...", hint="TODO 1: ...", adk="Look at tools=[...].")
    """
    def keep(function):
        CHECKS.append((title, hint, only, function))
        return function
    return keep


def equal(got, want, what="the answer"):
    """Like assert got == want, but with a message that a beginner can read."""
    if got != want:
        raise AssertionError(f"{what} should be {want!r}, but it is {got!r}")


def printed(task) -> str:
    """Runs main() of the task and gives back what it prints."""
    text = io.StringIO()
    with contextlib.redirect_stdout(text):
        task.main()
    return text.getvalue()


def load(file: Path):
    """Loads a Python file as a new module, with a clean shop."""
    shop.reset()
    lesson = file.parent.parent
    for name, module in list(sys.modules.items()):      # also forget shared files of the lesson
        if lesson in Path(getattr(module, "__file__", None) or "/").parents:
            del sys.modules[name]
    spec = importlib.util.spec_from_file_location("task", file)
    task = importlib.util.module_from_spec(spec)
    sys.modules["task"] = task
    spec.loader.exec_module(task)
    task.framework = file.parent.name                   # "langgraph", "adk" or "python"
    return task


def explain(error: BaseException, file: Path) -> str:
    """One or two short lines instead of a long traceback."""
    if isinstance(error, AssertionError):
        return str(error) or "a check did not pass"
    if isinstance(error, SyntaxError):
        return f"Python cannot read line {error.lineno}: {error.msg}"
    if isinstance(error, AttributeError) and getattr(error.obj, "__name__", "") == "task":
        return f"your file has no {error.name} any more, and the check needs it. Put it back, also if it is only an import."
    place = [f.lineno for f in traceback.extract_tb(error.__traceback__) if Path(f.filename) == file]
    where = f" (line {place[-1]} of {file.name})" if place else ""
    return f"{type(error).__name__}: {str(error).splitlines()[0] if str(error) else ''}{where}"


def run_checks(file: Path) -> bool:
    """Runs all checks of the lesson against one file and prints a friendly report."""
    CHECKS.clear()
    tests = file.parent.parent / "test_task.py"
    spec = importlib.util.spec_from_file_location("test_task", tests)
    spec.loader.exec_module(importlib.util.module_from_spec(spec))

    def runs(task):
        printed(task)
    everything = [("The program runs from start to end", "Read the line number above and look there.", {}, runs), *CHECKS]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            load(file)
    except (Exception, SystemExit) as error:            # then no check can work, so we say it once
        print(f"  [ ]  Python can read the file\n         {explain(error, file)}")
        print("  The checks start when this is repaired. Look at the line with this number.")
        return False
    passed, first_hint = 0, None
    for title, hint, only, function in everything:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                function(load(file))
        except (Exception, SystemExit) as error:
            print(f"  [ ]  {title}\n         {explain(error, file)}")
            first_hint = first_hint or f"{hint} {only.get(file.parent.name, '')}".strip()
        else:
            passed += 1
            print(f"  [ok] {title}")
    print(f"  {passed} of {len(everything)} checks passed.")
    if first_hint:
        print(f"  Hint: {first_hint}")
    return passed == len(everything)
