# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 22: Patterns with an open path.   LangGraph, our solution.

What this file does: a writer and a judge work in a circle, with a limit and the best draft.
How to run it:       python check.py 22 langgraph --run --solution
"""
import sys
from pathlib import Path
from operator import add
from typing import Annotated, TypedDict

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langgraph.graph import END, START, StateGraph

from shopkit.for_langgraph import StandInModel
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


class Letter(TypedDict):
    """What travels around the circle."""
    name: str
    draft: str
    tries: Annotated[list, add]        # every try is added, none is lost
    reply: dict


def write(state: Letter):
    """The writer writes one draft."""
    return {"draft": writer_llm.invoke([("system", WRITER), ("user", wish(state["name"], state["tries"]))]).text}


def judge(state: Letter):
    """The judge grades it, and we save draft and grade together."""
    verdict = read_verdict(judge_llm.invoke([("system", FORM), ("user", judge_input(state["draft"]))]).text)
    return {"tries": [{"draft": state["draft"], **verdict}]}


def finish(state: Letter):
    """The end that our code fixes."""
    return {"reply": reply_from(best(state["tries"]), state["tries"])}


builder = StateGraph(Letter)
builder.add_node(write)
builder.add_node(judge)
builder.add_node(finish)
builder.add_edge(START, "write")
builder.add_edge("write", "judge")
builder.add_conditional_edges("judge", lambda state: "write" if again(state["tries"]) else "finish",
                              ["write", "finish"])
builder.add_edge("finish", END)
stella = builder.compile()


def ask(name):
    """Writes the letter for one customer. Returns the finished case."""
    return stella.invoke({"name": name, "tries": []}, {"recursion_limit": 100})["reply"]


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
