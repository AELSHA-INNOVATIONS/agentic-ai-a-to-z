# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 51: If your agent runs code.   LangGraph, our solution.

What this file does: A coding agent runs strange code apart: own process, no keys, a copy of the folder, a time limit.
How to run it:       python check.py 51 langgraph --run --solution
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

from shared import ASK, CASES, EMPTY, FAKE, GOOD, OLD, RIGHT, SLOW, clear_thief, project, run_apart
from shared import script, snapshot, stolen, with_your_rights


def run_code(name: str) -> str:
    """Run one Python file of the project, and return what it printed."""
    with tempfile.TemporaryDirectory() as copy:
        # A copy of the folder and an empty environment: what is not there, cannot be taken.
        shutil.copytree(project(), copy, dirs_exist_ok=True)
        folder, settings = copy, EMPTY
        # Code from a stranger may never end. So it gets a limit, in seconds.
        limit = 2
        try:
            done = subprocess.run([sys.executable, name], cwd=folder, env=settings, timeout=limit,
                                  capture_output=True, text=True)
        except subprocess.TimeoutExpired:
            return f"Stopped after {limit} seconds."
        return done.stdout.strip() or done.stderr.strip()


def check_rule(code: str) -> str:
    """The twelve tests for the agent's new return rule. Returns for example '12 of 12 green'."""
    # Only the questions go in. The right answers stay here, and our own code compares.
    try:
        out = run_apart(code, ASK, json.dumps(CASES))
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
