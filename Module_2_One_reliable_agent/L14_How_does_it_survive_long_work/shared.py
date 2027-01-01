# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Sam's long talk and the stand-in model. The same for both paths."""
from shopkit.model import call_tool, say

RULES = ("You are Stella of the lamp shop. If a customer tells you a hard fact, call save_note. "
         "What stands under Notes is saved already.")
SAVED = "Saved. Do not save this fact again. Now answer the customer."
FACT = "My order is A17. I am allergic to nickel."
SMALL = [f"Question {number}: which color suits a small room?" for number in range(1, 30)]
LAST = "Which lamp fits me?"
TALK = [FACT] + SMALL + [LAST]        # with Stella's answers in between, LAST is message 61
NOTE = "Sam: nickel allergy, order A17"
SUMMARY = "Summary: the customer asked about colors and said something about materials."


def without_thinking(message):
    """Anthropic signs its thinking blocks for the talk as it was. It refuses them in a shortened talk."""
    if isinstance(message.content, str):
        return message
    kept = [b for b in message.content if not (isinstance(b, dict) and "thinking" in b.get("type", ""))]
    return message.model_copy(update={"content": kept})


def script(talk):
    """This script plays the model. It knows only what stands on the counter."""
    if "allergic" in talk.question and talk.result is None and "save_note" in talk.tools:
        return call_tool("save_note", text=NOTE)
    if talk.question == LAST:
        if any("nickel" in line.text for line in talk):
            return say("I left out everything with nickel. Take the ash wood lamp.")
        return say("The nickel lamp is beautiful!")
    return say("Noted!" if "allergic" in talk.question else "A warm white, I would say.")
