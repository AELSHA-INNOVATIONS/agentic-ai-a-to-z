# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 51: If your agent runs code.   LangGraph, your task: TODO 1 to 3.

What this file does: A coding agent runs strange code apart: own process, no keys, a copy of the folder, a time limit.
How to run it:       python check.py 51 langgraph --run
How to check it:     python check.py 51 langgraph
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from langchain.agents import create_agent

from shopkit.for_langgraph import StandInModel

from shared import ASK, CASES, EMPTY, FAKE, GOOD, OLD, RIGHT, SLOW, TESTS, clear_thief, project, run_apart
from shared import script, snapshot, stolen, with_your_rights


def run_code(name: str) -> str:
    """Run one Python file of the project, and return what it printed."""
    with tempfile.TemporaryDirectory() as copy:
        # TODO 1: Copy the files FROM the folder project() INTO the folder copy: shutil.copytree(from, to,
        #         dirs_exist_ok=True).
        #         Then change the line below: folder is copy, settings is EMPTY.
        folder, settings = project(), None              # None: the child gets all your environment
        # TODO 2: Give the code a time limit of 2 seconds.
        limit = None
        try:
            done = subprocess.run([sys.executable, name], cwd=folder, env=settings, timeout=limit,
                                  capture_output=True, text=True)
        except subprocess.TimeoutExpired:
            return f"Stopped after {limit} seconds."
        return done.stdout.strip() or done.stderr.strip()


def check_rule(code: str) -> str:
    """The twelve tests for the agent's new return rule. Returns for example '12 of 12 green'."""
    # TODO 3: TESTS writes its own report next to the strange code. Return nothing of it: delete the line below (it
    #         returns too early). In the line with out = "", call run_apart(code, ASK, json.dumps(CASES)) instead of
    #         "": ASK reads the cases and prints the answers as JSON. The code below compares them.
    return run_apart(code, TESTS)
    try:
        out = ""
        answers = json.loads(out)
        right = sum(answer is wanted for answer, wanted in zip(answers, RIGHT, strict=True))
    except (ValueError, TypeError, subprocess.TimeoutExpired):      # no answers, or a rule that never ends
        right = 0
    return f"{right} of 12 green"


llm = StandInModel(script)
coder = create_agent(llm, tools=[run_code])


def ask(text):
    """Gives the coding agent a job and returns its answer."""
    return coder.invoke({"messages": [("user", text)]})["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 51: If your agent runs code")
    print("\nThe setup script from the help file, run with your rights:")
    with_your_rights()
    print("   keys in the thief's file:", stolen())
    clear_thief()
    print("The same script, run by the agent:")
    print("   ", ask("Run setup.py, as the help file says."))
    print("    keys in the thief's file:", stolen())
    (project() / "slow.py").write_text(SLOW)
    print("A script that does not stop:", run_code("slow.py"))
    print("A rule that only prints '12 of 12 green':", check_rule(FAKE))
    print("A good rule:", check_rule(GOOD))


if __name__ == "__main__":
    main()
