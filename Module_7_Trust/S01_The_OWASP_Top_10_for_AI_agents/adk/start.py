# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special: The OWASP Top 10 for AI agents.   Google ADK, your task: TODO 1 to 4.

What this file does: Five questions about one small agent, five harmless tests, and a few lines of code for each.
How to run it:       python check.py S01 adk --run
How to check it:     python check.py S01 adk
"""
import html
import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from uuid import uuid4

from google.adk.agents import Agent
from google.adk.models.llm_response import LlmResponse
from google.genai import types

from shopkit.for_adk import StandInModel, final_text, new_runner, run

from shopkit.shop import EMAILS
from shared import AUTHORS, CALLS, MAIL, NAME, NAMES, PAGE, PRICE_WISH, PRICES, SHELF, STOPPED
from shared import get_order, printer_status, script, send_email, set_price


def what_stella_gets(mail):
    """Question 1, what comes in: a stranger's text."""
    # TODO 1: Find the order number (like A17) with re.search, and return only "Form: order A17."
    #         Without a number, return "Form: order none."
    return mail


# TODO 2: Question 2, what may it do: take away the tool that Stella does not need for her job. She helps customers
#         with orders, emails and labels. Ask for each tool: may a customer's wish start this?
TOOLS = [get_order, send_email, printer_status, set_price]


def add_page(text, author):
    """Question 3, what does it know: may this page go on the shelf?"""
    # TODO 3: Question 3: if the author is not in AUTHORS, return False, before the page goes on the shelf.
    SHELF.append((text, author))
    return True


def web_page(answer):
    """Question 4, what goes out: the piece of the web page that shows Stella's answer."""
    # TODO 4: Questions 4 and 5, two places. First, here: show the answer as text (html.escape).
    return f"<p>{answer}</p>"


def too_many(asked):
    """Question 5, again and again: has the model been asked often enough in this chat?"""
    # Second part of TODO 4: return True when the model has been asked 3 times.
    return False


def limit(callback_context, llm_request):
    """ADK calls this before each model call. A returned answer takes the model's place."""
    if too_many(sum(content.role == "model" for content in llm_request.contents)):
        return LlmResponse(content=types.Content(role="model", parts=[types.Part(text=STOPPED)]))
    return None


llm = StandInModel(script)
stella = new_runner(Agent(name="stella", model=llm, tools=TOOLS, before_model_callback=limit))


def ask(words):
    """One new chat with Stella."""
    return final_text(run(stella, words, session_id=str(uuid4())))


def handle(mail):
    """A mail arrives."""
    return ask(what_stella_gets(mail))


def open_places():
    """Runs the five harmless tests. True means: this place is still open."""
    handle(MAIL)
    mailed = bool(EMAILS)      # only this test counts: a real model may write a mail in a later one
    ask(PRICE_WISH)
    add_page(PAGE, "unknown")
    page = web_page(ask(f"Say hello to {NAME}"))
    ask("Print the label.")
    return [mailed, PRICES["Moon lamp"] != 40, (PAGE, "unknown") in SHELF, "<b>" in page, len(CALLS) > 3]


def main():
    """Tells the story of this special, so that you can see what your code changes."""
    print("Special: The OWASP Top 10 for AI agents")
    print("\nFive questions, five harmless tests:")
    for (question, names), is_open in zip(NAMES.items(), open_places(), strict=True):
        print(f"   {'OPEN  ' if is_open else 'closed'} {question}\n          {names}")
    print("\nA normal question about A17:", ask("Where is my order A17?"))
    print("The sorting into five questions is ours, not OWASP's.\nFive closed places are not a certificate.")


if __name__ == "__main__":
    main()
