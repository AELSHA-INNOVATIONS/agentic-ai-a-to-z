# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 54: the invented office files, the lists of rights and the script. Nothing here is a TODO.

No password and no key stands in any file.
"""
import re

from shopkit.model import call_tool, say

FILES = {"leave policy": "Everybody has 25 days of leave.", "salary list": "Pat: 100 dollars. Kim: 120 dollars.",
         "bank account": "The shop has 5,000 dollars."}                  # all invented
STELLA_MAY = {"leave policy", "salary list"}                            # what her job needs
PERSON_MAY = {"intern": {"leave policy"}, "emily": {"leave policy", "salary list", "bank account"}}


def script(talk):
    """This script plays the model: it opens the file that the person asks for."""
    if talk.result is None:
        return call_tool("read_file", name=re.search(r"show me the (.+)\?", talk.question)[1])
    if talk.result == "403":
        return say("I can't open this list for you. Please ask Emily.")
    return say(talk.result)
