# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 64: The power goes out at step 14.   LangGraph, your task: TODO 1 to 3.

What this file does: a case of 20 steps loses power after the payment, and a second program goes on.
How to run it:       python check.py 64 langgraph --run
How to check it:     python check.py 64 langgraph
"""
import sys
from contextlib import nullcontext
import os
import subprocess
import tempfile
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import START, StateGraph

from shared import STEPS, bank_pay, folder, fresh, note, power_cut, report, write_down_key


def run_step(name):
    """One step of the case. Step 14 is the payment."""
    note(name)
    if name != "step14":
        return name
    # TODO 1: One key for the wish, written down before the first call: write_down_key("A17").
    key = f"refund:{os.getpid()}"        # now each program makes its own key
    bank_pay(key, "A17")
    power_cut()                  # right after the payment, before this step is saved
    return name


class Case(TypedDict):
    """What LangGraph saves after each step."""
    done: str


graph = StateGraph(Case)
graph.add_sequence([(name, lambda state, name=name: {"done": run_step(name)}) for name in STEPS])
graph.add_edge(START, "step1")


def work():
    """What a worker does: go on with the case A17, or start it."""
    # TODO 2: Save the steps in a file: SqliteSaver.from_conn_string(str(folder() / "steps.db")). Then you no longer
    #         need nullcontext and InMemorySaver.
    with nullcontext(InMemorySaver()) as saver:      # in the memory of this program only
        flow = graph.compile(checkpointer=saver)
        # TODO 3: Both workers must use the same case ID: make it from the order number only. The line below makes a
        #         new ID for each program.
        config = {"configurable": {"thread_id": f"A17-{os.getpid()}"}}
        start = None if flow.get_state(config).next else {"done": ""}
        flow.invoke(start, config, durability="sync")     # save each step before the next one begins


def saved_steps():
    """How many finished steps stand in the file on disk."""
    with SqliteSaver.from_conn_string(str(folder() / "steps.db")) as saver:
        done = [c.checkpoint["channel_values"].get("done") for c in saver.list(None)]
    return max([int(name[4:]) for name in done if name], default=0)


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
