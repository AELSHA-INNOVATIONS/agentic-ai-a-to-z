# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 54: Who acts for whom?   LangGraph, our solution.

What this file does: A pass with two names: the office files open only if Stella may, and the person may.
How to run it:       python check.py 54 langgraph --run --solution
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
    # Two names: for whom (sub) and who acts (act). Not one big account for Stella.
    claims = {"sub": person, "act": "stella", "aud": "office files"}
    return sign_pass({**claims, "exp": time.time() + 300})


def open_file(token, name):
    """The office files. Returns the text of the file, or "401" or "403"."""
    claims = read_pass(token)
    if claims is None or claims["aud"] != "office files":
        return "401"
    # At the file, both need a yes: may Stella do this, and may this person?
    if name not in STELLA_MAY or name not in PERSON_MAY.get(claims["sub"], ()):
        return "403"
    return FILES[name]


def exchange(token, name):
    """Stands for the login server: swaps the pass for a smaller one, for the next door."""
    # Never pass the old one on. The new one: one file, one door, one minute. No yes, no new pass.
    if open_file(token, name) in ("401", "403"):
        return None
    claims = {"sub": read_pass(token)["sub"], "act": "office files", "aud": "archive", "scope": name}
    return sign_pass({**claims, "exp": time.time() + 60})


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
