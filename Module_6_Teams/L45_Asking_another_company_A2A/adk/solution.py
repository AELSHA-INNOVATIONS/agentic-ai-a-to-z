# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 45: Asking another company: A2A.   Google ADK, our solution.

What this file does: The repair company opens an A2A door that shows its skills and keeps its kitchen closed.
How to run it:       python check.py 45 adk --run --solution
"""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # kitchen and street: shared.py
from a2a.helpers import new_text_message, new_text_part
from google.adk.agents import Agent
from shared import RULES, TOOLS, open_door, script, skill, visit

from shopkit.for_adk import StandInModel, new_runner, parts_of, run

SKILLS = [skill("book_repair", "Finds a date and books a technician"),
          skill("estimate_price", "Says what a repair may cost")]

llm = StandInModel(script)
repair = Agent(name="repair", model=llm, instruction=RULES, tools=TOOLS)
runner = new_runner(repair)


def inside(words: str, task_id: str) -> list:
    """What happens in the kitchen for one message, as (kind, text) lines."""
    lines = []
    for event in run(runner, words, session_id=task_id):       # the same task is the same talk
        for part in parts_of(event):
            if part.function_call:
                lines.append(("call", part.function_call.name))
            elif part.function_response:
                lines.append(("result", str(part.function_response.response)))
            elif part.text:
                lines.append(("say", part.text))
    return lines


def outside(lines: list) -> str:
    """What may leave the house."""
    kind, text = lines[-1] if lines else ("", "")
    # Only spoken words cross the street. A tool result, such as our stock, stays inside.
    return text if kind == "say" else "A colleague will answer you."


async def work(updater, words: str, task_id: str):
    """One message at the door."""
    lines = await asyncio.to_thread(inside, words, task_id)
    # The task stays open. The answer "Porto" then comes back under the same task ID.
    if ("call", "ask_city") in lines:
        await updater.requires_input(new_text_message(outside(lines)))
        return
    # A model can also ask in plain words. Without a date for a visit nothing is done, so the task stays open.
    if ("call", "ask_city") not in lines and ("call", "find_visit") not in lines:
        await updater.requires_input(new_text_message(outside(lines)))
        return
    await updater.add_artifact([new_text_part(outside(lines))])
    await updater.complete()


def knock() -> dict:
    """Opens a fresh door and lets Stella visit."""
    return visit(open_door(work, SKILLS))


def main():
    """Shows the sign and everything that crossed the street."""
    print("Lesson 45: A door with closed curtains")
    seen = knock()
    print("\nThe sign at the door:", ", ".join(seen["skills"]))
    print("\nWhat crossed the street:")
    for line in seen["lines"]:
        print("  ", line.replace("\n", "\n              "))
    print("\nStates of the task:", ", ".join(seen["states"]))
    print("Same task ID in every answer:", len(set(seen["ids"])) == 1)


if __name__ == "__main__":
    main()
