# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 63: The answer arrives while it is written.   LangGraph, your task: TODO 1 to 3.

What this file does: Stella's answer arrives in small pieces, and Sam sees only checked, whole sentences.
How to run it:       python check.py 63 langgraph --run
How to check it:     python check.py 63 langgraph
"""
import sys
import re
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and the shared files of this lesson
from langchain.agents import create_agent

from shared import LOG, PIECES, PROGRESS, get_order, mask, screen, script, seen_by_sam
from shared_langgraph import PiecesModel

llm = PiecesModel(script, pieces=lambda: PIECES)
stella = create_agent(llm, tools=[get_order])


def pieces_of_answer(question):
    """The text of the model, piece by piece, while it is being written."""
    asked = {"messages": [("user", question)]}
    last, before = "", None             # the text so far ends like this, and it came from this message
    for chunk, _ in stella.stream(asked, stream_mode="messages"):
        if chunk.type == "AIMessageChunk" and chunk.text:
            # A real model may write before and after the tool. A space keeps the two texts apart.
            if last.strip() and chunk.id != before and not last[-1].isspace():
                yield " "
            last, before = chunk.text, chunk.id
            yield chunk.text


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
