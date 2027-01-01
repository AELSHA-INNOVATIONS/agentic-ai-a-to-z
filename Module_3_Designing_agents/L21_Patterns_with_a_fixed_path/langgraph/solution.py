# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 21: Patterns with a fixed path.   LangGraph, our solution.

What this file does: a sorter sends each letter to one desk, with its own rules and tools.
How to run it:       python check.py 21 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from typing import TypedDict

from langchain.agents import create_agent
from langgraph.graph import END, START, StateGraph

from shopkit.for_langgraph import StandInModel
from shopkit.real_model import no_mistake
from shared import (LETTERS, PERSON_TEXT, RULES, SORT, TOOLS_FOR, desk_script,
                    read_slip, sorter_script)

# Which tray leads to which desk.
WAYS = {"order": "order_desk", "refund": "refund_desk", "complaint": "complaint_desk", "not_sure": "person"}


def tray_for(form):
    """Reads the form of the sorter."""
    # "Sure" is only the model's own word, but "not sure" is a useful warning. A person looks.
    return form["tray"] if form["sure"] else "not_sure"


def rules_for(desk):
    """The rules that this desk puts on the counter."""
    # A desk reads its own rules only. So the sentence about gifts cannot reach a refund.
    return RULES[desk]


def tools_for(desk):
    """The tools that this desk has."""
    return TOOLS_FOR[desk]              # a desk that nobody wrote into the table gets no tools, only an error


sorter = StandInModel(sorter_script)
llm = StandInModel(desk_script)


class Case(TypedDict):
    """What travels along the path: the letter, the tray, the desk and the answer."""
    letter: str
    tray: str
    desk: str
    answer: str


def work(desk, letter):
    """One desk answers one letter, with its own rules and tools."""
    agent = create_agent(llm, tools=tools_for(desk), system_prompt=rules_for(desk))
    return agent.invoke({"messages": [("user", letter)]})["messages"][-1].text


def sort(case: Case):
    """The model fills in the form. Our code reads it."""
    return {"tray": tray_for(read_slip(sorter.invoke([("system", SORT), ("user", case["letter"])]).text))}


def build():
    """Draws the path: sort first, then exactly one desk."""
    builder = StateGraph(Case)
    builder.add_node("sort", sort)
    builder.add_edge(START, "sort")
    for desk in sorted(set(WAYS.values())):
        if desk == "person":
            builder.add_node(desk, lambda case: {"desk": "person", "answer": PERSON_TEXT})
        else:
            builder.add_node(desk, lambda case, desk=desk: {"desk": desk, "answer": work(desk, case["letter"])})
        builder.add_edge(desk, END)
    builder.add_conditional_edges("sort", lambda case: case["tray"], WAYS)
    return builder.compile()


STELLA = build()             # drawn once, used for every letter


def ask(letter):
    """Sends one letter in. Returns (desk, answer)."""
    out = STELLA.invoke({"letter": letter})
    return out["desk"], out["answer"]


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 21: Patterns with a fixed path")
    for letter in LETTERS:
        desk, answer = ask(letter)
        print(f"\n{letter}\n   {desk}: {answer}")
    refunds = [letter for letter in LETTERS if "refund" in letter]
    before = sum("gift" in work("all_desk", letter) for letter in refunds)
    now = sum("gift" in ask(letter)[1] for letter in refunds)
    print(f"\nGifts for refunds: before {before}, now {now}.")
    no_mistake(before + now > 0)        # for a real model: was there a gift for a refund anywhere?


if __name__ == "__main__":
    main()
