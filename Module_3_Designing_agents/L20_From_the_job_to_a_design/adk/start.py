# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 20: From the job to a design.   Google ADK, your task: TODO 1 to 3.

What this file does: Stella has one level for each action, and code reads it before a tool runs.
How to run it:       python check.py 20 adk --run
How to check it:     python check.py 20 adk
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shared import ADDRESS, TOOLS, script, undo, Desk
from shopkit.shop import REFUNDS

# The dial: 1 suggest, 2 prepare, 3 act with undo, 4 act alone. One level for each action.
# TODO 1: One level for all is too simple. Set look_up 4, change_address 3, refund 2, delete_account 1.
LEVELS = {"look_up": 4, "change_address": 4, "refund": 4, "delete_account": 4}
CAN_UNDO = {"change_address"}        # only here we have built an undo
DESK = Desk()                        # drafts that wait for Emily


def level_for(action, args):
    """Which level the dial shows for this one action. 0 means: there is no such key."""
    # TODO 2: Read the table (not there: 0). One exception beats the table: a refund up to and including 50 dollars
    #         gets level 4.
    level = 4
    # TODO 3: Level 3 needs an undo. If the action is not in CAN_UNDO, make it level 2.
    return level


def gate(action, args):
    """Reads the dial BEFORE a tool runs. Returns None to let it run, or the answer instead of it."""
    level = level_for(action, args)
    if level == 0:
        return "Refused: this action is not on the dial."
    if level == 1:
        return "I can only suggest this. A person does it."
    if level == 2:
        DESK.append((action, args))
        return "Prepared for Emily. Nothing is done yet."
    return None


def door(tool, args, tool_context):
    """ADK calls this before every tool. If it returns a value, the tool does not run."""
    answer = gate(tool.name, args)
    return None if answer is None else {"result": answer}


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, tools=TOOLS, before_tool_callback=door)


def ask(command):
    """Gives Stella one command. Returns her answer."""
    return final_text(run(new_runner(stella), command))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 20: From the job to a design")
    print("\nStella's dial:", LEVELS)
    for command in ("look_up A17", "change_address A17 Oak-Street-5", "refund A17 40", "refund B20 60",
                    "delete_account sam", "change_price lamp 1"):
        print(f"   {command:32} -> {ask(command)}")
    print("\nMoney that went out:", REFUNDS)
    print("On Emily's desk:", *[f"{args['order_id']}, {args['amount']:g} dollars" for action, args in DESK
                                if action == "refund"] or ["nothing"])


if __name__ == "__main__":
    main()
