# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Your path and your progress. Two small files in the main folder, on your computer only.

.my_path            langgraph or adk
.my_progress.json   which lessons passed, and the last day you were here
"""
import json
from contextlib import suppress
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH_FILE = ROOT / ".my_path"
PROGRESS_FILE = ROOT / ".my_progress.json"
PAUSE = 3          # after so many days we say "Good to see you."


def my_path() -> str | None:
    """The chosen framework, or None."""
    text = PATH_FILE.read_text(encoding="utf-8").strip() if PATH_FILE.exists() else ""
    return text if text in ("langgraph", "adk") else None


def choose_path(kit: str):
    """Remembers the choice. It can be changed at any time."""
    PATH_FILE.write_text(kit + "\n", encoding="utf-8")


def read() -> dict:
    """{"passed": {"langgraph": ["L10"], ...}, "last": "2027-03-01"}. A broken file counts as empty."""
    try:
        data = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
        return {"passed": dict(data["passed"]), "last": str(data["last"])}
    except (OSError, ValueError, KeyError, TypeError):
        return {"passed": {}, "last": ""}


def _write(data):
    with suppress(OSError):          # no right to write here? Then the lesson still works
        PROGRESS_FILE.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")


def visit() -> bool:
    """Notes today. True if you were away for some days."""
    data, today = read(), date.today()
    try:
        away = (today - date.fromisoformat(data["last"])).days >= PAUSE
    except ValueError:
        away = False
    data["last"] = today.isoformat()
    _write(data)
    return away


def remember(lesson: str, kit: str):
    """This lesson passed in this framework."""
    data = read()
    data["passed"][kit] = sorted({*data["passed"].get(kit, []), lesson})
    _write(data)


def passed(path: str | None) -> set:
    """The lessons that passed on this path. Lessons in plain Python belong to both paths."""
    done = read()["passed"]
    kits = [path, "python"] if path else list(done)
    return {lesson for kit in kits for lesson in done.get(kit, [])}
