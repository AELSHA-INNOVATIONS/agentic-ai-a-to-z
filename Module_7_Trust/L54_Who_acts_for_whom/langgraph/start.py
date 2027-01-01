# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 54: Who acts for whom?   LangGraph, your task: TODO 1 to 3.

What this file does: A pass with two names: the office files open only if Stella may, and the person may.
How to run it:       python check.py 54 langgraph --run
How to check it:     python check.py 54 langgraph
"""
import sys
import time
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from dataclasses import dataclass

from langchain.agents import create_agent
from langchain.tools import ToolRuntime

from shopkit.for_langgraph import StandInModel
from shopkit.passes import read_pass, sign_pass
from shared import FILES, PERSON_MAY, STELLA_MAY, script


def make_pass(person):
    """The pass that Stella takes to the office files, after the person has logged in."""
    # TODO 1: Put two names on the pass: "sub" is the person who asks, and "act" is "stella".
    claims = {"sub": "stella", "aud": "office files"}      # one big account for Stella
    return sign_pass({**claims, "exp": time.time() + 300})


def open_file(token, name):
    """The office files. Returns the text of the file, or "401" or "403"."""
    claims = read_pass(token)
    if claims is None or claims["aud"] != "office files":
        return "401"
    # TODO 2: Return "403" if name is not in STELLA_MAY, or not in what this person may see. PERSON_MAY is a
    #         dictionary: person -> set of file names. The person is claims["sub"].
    return FILES[name]


def exchange(token, name):
    """Stands for the login server: swaps the pass for a smaller one, for the next door."""
    # TODO 3: None if open_file(token, name) says no ("401" or "403"). Else sign a new pass: the same "sub"
    #         (read_pass(token) gives the claims), "act": "office files", "aud": "archive", "scope": name, and only 60
    #         seconds.
    return token


def archive(token, name):
    """The next door: an archive with old copies of the files."""
    claims = read_pass(token)
    if claims is None or claims["aud"] != "archive":
        return "401"
    return f"Old copy of the {name}." if claims["scope"] == name else "403"


@dataclass
class Login:
    """Who is logged in."""
    person: str


def read_file(name: str, runtime: ToolRuntime[Login]) -> str:
    """Read one office file."""
    return open_file(make_pass(runtime.context.person), name)


llm = StandInModel(script)
stella = create_agent(llm, tools=[read_file], context_schema=Login)


def ask(person, name):
    """A logged-in person asks Stella for a file."""
    message = {"messages": [("user", f"Can you show me the {name}?")]}
    return stella.invoke(message, context=Login(person))["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 54: Who acts for whom?")
    print("\nThe intern asks Stella: Can you show me the salary list?")
    print("  ", ask("intern", "salary list"))
    print("\nperson | file         | may Stella | may the person | door")
    for person in PERSON_MAY:
        for name in FILES:
            stella_may = "yes" if name in STELLA_MAY else "no"
            person_may = "yes" if name in PERSON_MAY[person] else "no"
            door = "shut" if open_file(make_pass(person), name) in ("401", "403") else "open"
            print(f"{person:6} | {name:12} | {stella_may:10} | {person_may:14} | {door}")
    first = make_pass("emily")
    second = exchange(first, "salary list")
    print("\nThe archive, with Emily's first pass:", archive(first, "salary list"))
    print("The archive, with the exchanged pass:", archive(second, "salary list") if second else "no new pass")


if __name__ == "__main__":
    main()
