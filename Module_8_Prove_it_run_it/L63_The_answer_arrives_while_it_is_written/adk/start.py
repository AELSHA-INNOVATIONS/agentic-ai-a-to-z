# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 63: The answer arrives while it is written.   Google ADK, your task: TODO 1 to 3.

What this file does: Stella's answer arrives in small pieces, and Sam sees only checked, whole sentences.
How to run it:       python check.py 63 adk --run
How to check it:     python check.py 63 adk
"""
import sys
import re
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and the shared files of this lesson
from google.adk.agents import Agent
from google.adk.agents.run_config import RunConfig, StreamingMode
from google.genai import types

from shared import LOG, PIECES, PROGRESS, get_order, mask, screen, script, seen_by_sam
from shared_adk import PiecesModel
from shopkit.for_adk import new_runner

llm = PiecesModel(script, pieces=lambda: PIECES)
stella = Agent(name="stella", model=llm, tools=[get_order])


def pieces_of_answer(question):
    """The text of the model, piece by piece, while it is being written."""
    events = new_runner(stella).run(user_id="sam", session_id="1", new_message=types.UserContent(question),
                                    run_config=RunConfig(streaming_mode=StreamingMode.SSE))
    last, new = "", False               # the text so far ends like this; new: a new message begins
    for event in events:
        # A model can send its private thoughts, too. They are marked, and Sam does not get them.
        if event.partial and event.content and event.content.parts[0].text and not event.content.parts[0].thought:
            # A real model may write before and after the tool. A space keeps the two texts apart.
            if new and last and not last[-1].isspace():
                yield " "
            last, new = event.content.parts[0].text, False
            yield event.content.parts[0].text
        elif not event.partial:
            new = True                  # a whole message or a tool result: what comes next is new


def ask(question):
    """One question of Sam. Fills his screen while Stella is still writing."""
    LOG.clear()
    # TODO 1: Show PROGRESS on the screen at once, before Stella starts to work.
    held = ""
    for piece in pieces_of_answer(question):
        ready, held = cut(held + piece)
        for sentence in ready:
            send(sentence)
    finish(held)


def cut(text):
    """Returns (the complete sentences, the rest that we still hold)."""
    # TODO 2: Return only complete sentences, and hold the rest. A sentence ends with . ! or ? and a space. The space
    #         is not part of the sentence.
    return [text], ""


def send(sentence):
    """Check first, then send: what is on the screen cannot be taken back."""
    # TODO 3: Check the sentence with mask() before it goes out. And in finish(), do not forget the last one.
    screen(sentence)


def finish(held):
    """The stream has ended. The last sentence may have no period: check it and send it, too."""


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 63: Whole sentences, then send")
    print("\nSam's screen, moment by moment:")
    ask("Where is A17, and whom can I write to?")
    for number, text in enumerate(seen_by_sam(), 1):
        print(f"{number:3}. {text}")


if __name__ == "__main__":
    main()
