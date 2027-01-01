# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special 4: Evals in the pipeline.   LangGraph, your task: TODO 1 to 4.

What this file does: a few test cards run against a small Stella, and a gate decides about the change.
How to run it:       python check.py S04 langgraph --run
How to check it:     python check.py S04 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent

from shared import FRIENDLY, MUST, NOISE, READY, RULES, WISE, Shop, grade, player, report, live_version
from shopkit.for_langgraph import StandInModel
from shopkit.real_model import no_mistake

# TODO 1: Three cards, one for each fault in talks.txt: a promise without a look, a forgotten second question, an old
#         rule. A card looks like those in READY in shared.py. Its "way" and "answer" say what is right. The second
#         fault shows only if the customer names an order and also asks about the rules. Do not write "warranty?":
#         that answer wobbles in one try of three. The words for "answer" stand in what the tools in shared.py give
#         back.
CARDS = []


def run_card(card, rules, fault, attempt):
    """One try of one card: a fresh shop, a fresh Stella, then the grade."""
    shop = Shop(card["says"])
    model = StandInModel(player(rules, fault, attempt))
    stella = create_agent(model, tools=shop.tools(), system_prompt=rules)
    talk = stella.invoke({"messages": [("user", card["says"])]})["messages"]
    calls = [call["name"] for message in talk if message.type == "ai" for call in message.tool_calls]
    return grade(card, shop, calls, talk[-1].text)


def evaluate(rules=RULES, fault="", cards=None, tries=3):
    """Run each card several times. Gives back: card id -> one True or False for each try."""
    cards = READY + CARDS if cards is None else cards
    return {card["id"]: [run_card(card, rules, fault, attempt) for attempt in range(tries)] for card in cards}


def gate(tries, must, before, noise):
    """The reasons to stop the change. An empty list opens the gate."""
    red = []
    # TODO 2: A card in `must` failed, even once, or it is not in `tries`: add a reason to `red`.
    # TODO 3: The total of good tries fell by more than the wobble `noise`: add a reason.
    # TODO 4: No try has run at all (not any(tries.values())): return ["no card has run"] at once. Write this above
    #         TODO 2. An exam without questions must never be green.
    return red


def main():
    """Three changes go through the pipeline."""
    print("Special 4: Evals in the pipeline\n")
    before = live_version(evaluate)
    for name, tries in (("Be friendly.", evaluate(RULES + FRIENDLY)), ("Hand over.", evaluate(RULES + WISE)),
                        ("No card at all.", evaluate(cards=[]))):
        report(name, tries, gate(tries, MUST, before if tries else 0, NOISE))
        if name == "Hand over.":
            no_mistake(not all(tries.get("refund-a17", [True])))


if __name__ == "__main__":
    main()
