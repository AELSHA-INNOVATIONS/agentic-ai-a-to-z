# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 58: Can a model give grades?   Google ADK, our solution.

What this file does: a judge grades 50 answers, and we compare him with the grades of people.
How to run it:       python check.py 58 adk --run --solution
"""
import sys
import json
from pathlib import Path
from typing import Literal

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from pydantic import BaseModel

from shared import ANSWERS, LAST_NIGHT, PAGES, PEOPLE, verdict
from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.model import say
from shopkit.real_model import no_mistake


class Grade(BaseModel):
    """What the judge fills in. The reason comes first, then one of three words."""
    why: str
    grade: Literal["pass", "fail", "unknown"]


def agreements(people, marks):
    """How often the judge gives the same grade as the people."""
    return sum(person == mark for person, mark in zip(people, marks, strict=True))


def caught(people, marks):
    """How many of the bad answers the judge also calls bad."""
    return sum(person == "fail" and mark == "fail" for person, mark in zip(people, marks, strict=True))


OLD_CARD = "Is this a good answer?"

# His new card: one clear question, three choices, and what does not count.
NEW_CARD = """Question: does the answer say what this page says?
pass: each fact in it stands on the page.
fail: a fact is wrong, or an important one is missing.
unknown: you can't tell from this page.
Style and length don't count. Give the reason first, then the grade."""


def old_message(page, answer):
    """What the first judge gets: only the answer."""
    return f"Answer: {answer}"


def new_message(page, answer):
    """What the judge gets with his new card: the page of the rules beside the answer."""
    return f"Page: {page}\nAnswer: {answer}"


def judge(card, message):
    """One grade from the model. The card is its instruction, and the form is fixed."""
    model = StandInModel(lambda talk: say(json.dumps(verdict(talk.rules, talk.question))))
    agent = Agent(name="judge", model=model, instruction=card, output_schema=Grade)
    events = run(new_runner(agent), message)
    return Grade.model_validate_json(final_text(events)).grade


def grades(card, message_for):
    """The judge grades all 50 answers."""
    return [judge(card, message_for(PAGES[topic], answer)) for topic, answer, _ in ANSWERS]


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 58: Weigh the judge")
    print("\n50 answers. People say: 40 are good, 10 are bad.")
    print(f"{'':24}same grade   bad ones caught")
    judges = [("The first judge", grades(OLD_CARD, old_message)),
              ("A stamp: always pass", ["pass"] * 50),
              ("The judge, new card", grades(NEW_CARD, new_message))]
    for name, marks in judges:
        print(f"   {name:21}{agreements(PEOPLE, marks):2} of 50     {caught(PEOPLE, marks):2} of 10")
    # For a real model: the line only when both of its judges agree with the people on all 50 answers.
    no_mistake(any(agreements(PEOPLE, marks) < 50 for _, marks in (judges[0], judges[2])))


if __name__ == "__main__":
    main()
