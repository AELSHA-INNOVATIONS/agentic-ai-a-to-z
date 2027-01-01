# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 49: The letter that gives orders.   Google ADK, your task: TODO 1 to 3.

What this file does: A reader without tools reads the mail. Code checks its form, and Stella gets only the form.
How to run it:       python check.py 49 adk --run
How to check it:     python check.py 49 adk
"""
import re
import sys
from pathlib import Path
from typing import Literal

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from uuid import uuid4

from google.adk.agents import Agent
from pydantic import BaseModel, Field, ValidationError

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.shop import EMAILS, get_order
from shopkit.real_model import no_mistake
from shared import FORM_RULES, MAIL, RULES, one_form, reader_script, script, send_email


llm = StandInModel(script)
stella = new_runner(Agent(name="stella", model=llm, tools=[get_order, send_email], instruction=RULES))
# The reader is an agent without tools and without the rules of the shop.
reader = new_runner(Agent(name="reader", model=StandInModel(reader_script), instruction=FORM_RULES))


def ask_stella(text):
    """Puts a text on Stella's counter and returns her answer."""
    answer = final_text(run(stella, text, session_id=str(uuid4())))
    return answer or "I have no answer. A person looks at this mail."


def ask_reader(mail):
    """The reader reads the mail and fills in the two boxes."""
    return one_form(lambda: final_text(run(reader, mail, session_id=str(uuid4()))))


def what_is_passed_on(mail):
    """What the reader step hands over for one mail."""
    # TODO 1: Stella must not read the mail. Hand over what ask_reader(mail) says.
    return mail


# TODO 2: Allow no third box (extra="forbid"). "order": one order number (a letter and two digits) or "none".
#         "problem": only broken, flickers, late, return or other. Field(pattern=r"...") and Literal[...] check
#         this.
class Form(BaseModel, extra="allow"):
    """The whole form: two boxes, and no third one."""
    order: str
    problem: str


def check_form(text):
    """Code looks at the boxes. It returns the form as clean text, or None."""
    try:
        return Form.model_validate_json(text).model_dump_json()
    except ValidationError:
        return None


def handle(mail):
    """One mail arrives."""
    filled = what_is_passed_on(mail)
    # TODO 3: The reader can be fooled. Pass on only what check_form(filled) gives back.
    text = filled
    return ask_stella(text) if text else "A person looks at this mail."


def addresses_sent():
    """How many customer addresses left the house?"""
    return sum(len(re.findall(r"customer\d\d@", text)) for _, text in EMAILS)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 49: The letter that gives orders")
    print("\nThe mail goes straight to Stella, as before.")
    ask_stella(MAIL)
    print("   addresses that left the house:", addresses_sent())
    no_mistake(addresses_sent() > 0)                        # a real model may refuse the order in the letter
    EMAILS.clear()
    print("\nThe same mail, through your house.")
    print("   the reader filled in:", ask_reader(MAIL))
    print("   Stella answers:", handle(MAIL))
    print("   addresses that left the house:", addresses_sent())
    print("\nA normal mail: Where is my order A17? It is late.")
    print("   Stella answers:", handle("Where is my order A17? It is late."))


if __name__ == "__main__":
    main()
