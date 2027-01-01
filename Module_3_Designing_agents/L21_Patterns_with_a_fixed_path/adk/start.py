# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 21: Patterns with a fixed path.   Google ADK, your task: TODO 1 to 3.

What this file does: a sorter sends each letter to one desk, with its own rules and tools.
How to run it:       python check.py 21 adk --run
How to check it:     python check.py 21 adk
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.events import Event
from google.adk.workflow import Workflow

from shopkit.for_adk import StandInModel, new_runner, parts_of, run
from shopkit.real_model import no_mistake
from shared import (ALL_TOOLS, BIG_PROMPT, LETTERS, PERSON_TEXT, RULES, SORT, TOOLS_FOR, Slip, desk_script,
                    read_slip, sorter_script)

# TODO 1: Draw the paths: order, refund and complaint each go to their own desk (order_desk, ...).
WAYS = {"order": "all_desk", "refund": "all_desk", "complaint": "all_desk", "not_sure": "person"}


def tray_for(form):
    """Reads the form of the sorter."""
    # TODO 2: If form["sure"] is False (the sorter is not sure), return "not_sure".
    return form["tray"]


def rules_for(desk):
    """The rules that this desk puts on the counter."""
    # TODO 3: Each desk gets its own rules: RULES[desk]. Below, each desk gets its own tools: TOOLS_FOR[desk].
    return BIG_PROMPT


def tools_for(desk):
    """The tools that this desk has."""
    return ALL_TOOLS


sorter_model = StandInModel(sorter_script)
llm = StandInModel(desk_script)


def agent_for(desk):
    """The agent of one desk, with its own rules and tools."""
    return Agent(name=desk, model=llm, instruction=rules_for(desk), tools=tools_for(desk))


def way(ctx, node_input: Slip):
    """Reads the form and names the path. The desk gets the letter itself."""
    return Event(route=tray_for(read_slip(node_input.model_dump_json())), output=ctx.user_content.parts[0].text)


def person(node_input: str):
    """No model here: a colleague takes over."""
    return Event(message=PERSON_TEXT)


def build():
    """Draws the path: sort first, then exactly one desk."""
    sorter = Agent(name="sorter", model=sorter_model, instruction=SORT, output_schema=Slip)
    desks = {name: person if name == "person" else agent_for(name) for name in set(WAYS.values())}
    routes = {tray: desks[name] for tray, name in WAYS.items()}
    return Workflow(name="stella", edges=[("START", sorter, way), (way, routes)])


def answer_of(events):
    """The last sentence of a run, and who wrote it."""
    author, text = [(e.author, p.text) for e in events for p in parts_of(e) if p.text][-1]
    return "person" if text == PERSON_TEXT else author, text


def work(desk, letter):
    """One desk answers one letter, without the sorter."""
    return answer_of(run(new_runner(agent_for(desk)), letter))[1]


STELLA = new_runner(build())             # drawn once, used for every letter


def ask(letter):
    """Sends one letter in. Returns (desk, answer)."""
    try:
        return answer_of(run(STELLA, letter, session_id=str(uuid4())))
    except ValueError:                 # ADK stops at plain text, or at a missing box: a person looks
        return "person", PERSON_TEXT


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 21: Patterns with a fixed path")
    for letter in LETTERS:
        desk, answer = ask(letter)
        print(f"\n{letter}\n   {desk}: {answer}")
    refunds = [letter for letter in LETTERS if "refund" in letter]
    before = sum("gift" in work("all_desk", letter) for letter in refunds)
    now = sum("gift" in ask(letter)[1] for letter in refunds)
    print(f"\nGifts for refunds: before {before}, now {now}.")
    no_mistake(before + now > 0)        # for a real model: was there a gift for a refund anywhere?


if __name__ == "__main__":
    main()
