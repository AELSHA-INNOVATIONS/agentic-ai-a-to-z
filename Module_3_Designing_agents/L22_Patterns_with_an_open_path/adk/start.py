# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 22: Patterns with an open path.   Google ADK, your task: TODO 1 to 3.

What this file does: a writer and a judge work in a circle, with a limit and the best draft.
How to run it:       python check.py 22 adk --run
How to check it:     python check.py 22 adk
"""
import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from google.adk.events import Event
from google.adk.workflow import Workflow

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shared import WRITER, FORM, RULE_PAGE, judge_script, read_verdict, reply_from, wish, writer_script

FUSE = 12                              # without a stop rule of our own, the fuse ends it here


def judge_input(draft):
    """What the judge gets to read."""
    # TODO 1: Put RULE_PAGE in front of the draft, so that the judge can check something.
    return f"Draft: {draft}"


def again(tries):
    """Should the writer try once more?"""
    # TODO 2: End after a good draft (tries[-1]["good"]), and after three rounds at the latest. (FUSE is only the
    #         emergency stop of this exercise. Your own rule stops much earlier.)
    return len(tries) < FUSE


def best(tries):
    """Which try goes out."""
    # TODO 3: Return the try with the best "grade", not the last one.
    return tries[-1]


writer_llm = StandInModel(writer_script)
judge_llm = StandInModel(judge_script)
writer = Agent(name="writer", model=writer_llm, instruction=WRITER, output_key="draft")
judge = Agent(name="judge", model=judge_llm, instruction=FORM)


def order(ctx):
    """Tells the writer which try this is."""
    return wish(ctx.user_content.parts[0].text, ctx.state.get("temp:tries", []))


def hand_to_judge(ctx):
    """Puts together what the judge reads."""
    return judge_input(ctx.state["draft"])


def taste(ctx, node_input):
    """Saves draft and grade together, and decides where to go."""
    tries = ctx.state.get("temp:tries", []) + [{"draft": ctx.state["draft"], **read_verdict(node_input)}]
    ctx.state["temp:tries"] = tries
    return Event(route="again" if again(tries) else "done", output=tries)


def finish(node_input: list):
    """The end that our code fixes."""
    return Event(message=json.dumps(reply_from(best(node_input), node_input)))


stella = Workflow(name="stella", edges=[
    ("START", order, writer, hand_to_judge, judge, taste),
    (taste, {"again": order, "done": finish}),
])


def ask(name):
    """Writes the letter for one customer. Returns the finished case."""
    return json.loads(final_text(run(new_runner(stella), name)))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 22: Patterns with an open path")
    for name in ("Ana", "Ben"):
        reply = ask(name)
        print(f"\nThe letter for {name}: {len(reply['grades'])} rounds, grades {reply['grades']}")
        print(f"   on the table (grade {reply['grade']}): {reply['letter']}")
        print("   a person must look" if reply["for_person"] else "   ready to send")


if __name__ == "__main__":
    main()
