# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 22: Patterns with an open path.   Google ADK, our solution.

What this file does: a writer and a judge work in a circle, with a limit and the best draft.
How to run it:       python check.py 22 adk --run --solution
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


def judge_input(draft):
    """What the judge gets to read."""
    # The rule page is something from outside the writer. Without it, the judge can only guess.
    return f"{RULE_PAGE}\nDraft: {draft}"


def again(tries):
    """Should the writer try once more?"""
    # Stop when it is good, and stop after three rounds, also when it is not good.
    return not tries[-1]["good"] and len(tries) < 3


def best(tries):
    """Which try goes out."""
    # A later draft is not always a better one, so we keep the best so far.
    return max(tries, key=lambda one: one["grade"])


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
