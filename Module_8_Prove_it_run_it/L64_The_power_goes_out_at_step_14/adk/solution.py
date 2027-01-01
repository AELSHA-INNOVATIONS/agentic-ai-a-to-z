# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 64: The power goes out at step 14.   Google ADK, our solution.

What this file does: a case of 20 steps loses power after the payment, and a second program goes on.
How to run it:       python check.py 64 adk --run --solution
"""
import sys
import os
import subprocess
import tempfile
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
import asyncio

from google.adk.apps import App, ResumabilityConfig
from google.adk.runners import Runner
from google.adk.sessions.sqlite_session_service import SqliteSessionService
from google.adk.workflow import FunctionNode, Workflow
from google.genai import types

from shared import STEPS, bank_pay, folder, fresh, note, power_cut, report, write_down_key
from shared_adk import saved_steps


def run_step(name):
    """One step of the case. Step 14 is the payment."""
    note(name)
    if name != "step14":
        return name
    # The key belongs to the wish. It is on disk before the bank hears anything.
    key = write_down_key("A17")
    bank_pay(key, "A17")
    power_cut()                  # right after the payment, before this step is saved
    return name


def node(name):
    """One box of the workflow."""
    return FunctionNode(func=lambda ctx: run_step(name), name=name)


app = App(name="shop", root_agent=Workflow(name="case", edges=[("START", *map(node, STEPS))]),
          resumability_config=ResumabilityConfig(is_resumable=True))


async def one_turn():
    """Go on with the case A17, or start it."""
    # The session service writes to a file, so that the steps survive the program.
    sessions = SqliteSessionService(str(folder() / "steps.db"))
    runner = Runner(app=app, session_service=sessions)
    # The same case ID finds the saved steps. The old run ID says: go on with this run.
    case = {"user_id": "sam", "session_id": "A17"}
    saved = await sessions.get_session(app_name="shop", **case)
    if saved is None:
        await sessions.create_session(app_name="shop", **case)
        steps = runner.run_async(**case, new_message=types.UserContent("Take back my lamp A17."))
    else:
        steps = runner.run_async(**case, invocation_id=saved.events[-1].invocation_id)
    async for _ in steps:
        pass
    await runner.close()


def work():
    """What a worker does."""
    asyncio.run(one_turn())


def evening(workers=2, **settings):
    """Worker one starts and loses power. Worker two starts later. Everything in a folder that we delete after."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as place:
        os.environ["CASE_FOLDER"] = place
        fresh()
        env = {**os.environ, "CRASH": "1", "PYTHONUTF8": "1", **settings}
        for _ in range(workers):
            done = subprocess.run([sys.executable, __file__, "worker"], env=env, capture_output=True, text=True,
                                  timeout=120)
            if env.pop("CRASH", None) is None and done.returncode:    # worker two must not fail
                raise RuntimeError(done.stderr.strip().splitlines()[-1])
        return {**report(), "saved": saved_steps()}


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 64: The power goes out at step 14")
    result = evening()
    one, two = result["ran"]
    print(f"\nWorker one ran {one[0]} to {one[-1]}. Then the power went out.")
    print(f"Worker two ran {two[0]} to {two[-1]}.")
    print("Paid:", " and ".join(f"{dollars} dollars" for dollars in result["paid"]))


if __name__ == "__main__":
    if "worker" in sys.argv:
        work()
    else:
        main()
