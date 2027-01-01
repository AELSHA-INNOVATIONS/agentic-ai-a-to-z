# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""S08 trains: code asks for a role, one registry names the model, and a gate tries the new model before it serves."""
import ast
import sys
from pathlib import Path

from shopkit.checks import check, equal

WORKS_NOW = "One entry swaps Stella's model, and only a model that passed the gate should get it."


def shared():
    """The shared.py of this lesson, as your file loaded it."""
    return sys.modules["shared"]


def names_outside(task) -> list:
    """Model names in your file that are not in the registry."""
    tree = ast.parse(Path(task.__file__).read_text(encoding="utf-8"))
    tree.body = [n for n in tree.body if not (isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "MODELS")]
    return [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and n.value in ("model-a", "model-b")]


@check("The registry has the two roles", hint="TODO 1: two entries, each with a provider and a model.")
def registry(task):
    equal(task.MODELS.get("stella-main"), {"provider": "openai", "model": "model-a"}, "stella-main")
    equal(task.MODELS.get("stella-next"), {"provider": "anthropic", "model": "model-b"}, "stella-next")


@check("No model name stands outside the registry", hint="TODO 2: ask model_for(role) in all three places.")
def one_place(task):
    equal(names_outside(task), [], "the model names outside MODELS")


@check("One entry swaps the agent, the test and the night script", hint="TODO 2 (and 1): read MODELS[role].")
def swap(task):
    task.MODELS["stella-main"] = {"provider": "anthropic", "model": "model-b"}
    task.ask("stella-main", "Hello")
    task.test_hello("stella-main")
    task.night_hello("stella-main")
    equal(sorted(set(shared().CALLS)), ["model-b"], "the models that were asked")


@check("The tools find a17 in small letters", hint="TODO 3: one method of a text does it.")
def small_letters(task):
    equal(task.get_order("a17")["status"], "delivered on Monday", "the status")
    equal(task.request_refund("b20")["status"], "needs_approval", "the refund of b20")


@check("Code writes the sentence for a waiting refund", hint="TODO 4: look at statuses before the text.")
def waiting(task):
    equal(task.reply_of("Done! Your money is on the way.", ["needs_approval"]), shared().WAITING, "Sam's answer")


@check("A refusal never reaches Sam as an empty text", hint="TODO 4: an empty text counts as False in Python.")
def refusal(task):
    shared().REFUSES.update({"model-a", "model-b"})
    equal(task.ask("stella-main", "Where is A17?"), shared().SORRY, "Sam's answer")


@check("The old role and the new one pass all ten cases", hint="All four TODOs together open the gate.")
def gate(task):
    for role in ("stella-main", "stella-next"):
        equal(role in task.MODELS, True, f"{role} in the registry")
        equal(shared().gate(task.ask, role), (10, 0, True), f"(passed, broken, open) for {role}")
