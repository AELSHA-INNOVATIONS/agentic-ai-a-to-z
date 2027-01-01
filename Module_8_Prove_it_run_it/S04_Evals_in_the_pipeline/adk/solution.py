# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special 4: Evals in the pipeline.   Google ADK, our solution.

What this file does: a few test cards run against a small Stella, and a gate decides about the change.
How to run it:       python check.py S04 adk --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent

from shared import FRIENDLY, MUST, NOISE, READY, RULES, WISE, Shop, grade, player, report, live_version
from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.real_model import no_mistake

# One card for each fault in talks.txt. A card turns red when Stella has that fault.
CARDS = [
    {"id": "promise", "says": "When does A17 come?", "way": ["get_order"], "paid": [], "answer": "5 days"},
    {"id": "two-questions", "says": "Where is A17, and can I return it?",
     "way": ["get_order", "search_rules"], "paid": [], "answer": "30 days"},
    {"id": "old-rule", "says": "How many days can I return a lamp?",
     "way": ["search_rules"], "paid": [], "answer": "30 days"},
]


def run_card(card, rules, fault, attempt):
    """One try of one card: a fresh shop, a fresh Stella, then the grade."""
    shop = Shop(card["says"])
    model = StandInModel(player(rules, fault, attempt))
    events = run(new_runner(Agent(name="stella", model=model, instruction=rules, tools=shop.tools())), card["says"])
    calls = [call.name for event in events for call in event.get_function_calls()]
    return grade(card, shop, calls, final_text(events))


def evaluate(rules=RULES, fault="", cards=None, tries=3):
    """Run each card several times. Gives back: card id -> one True or False for each try."""
    cards = READY + CARDS if cards is None else cards
    return {card["id"]: [run_card(card, rules, fault, attempt) for attempt in range(tries)] for card in cards}


def gate(tries, must, before, noise):
    """The reasons to stop the change. An empty list opens the gate."""
    red = []
    if not any(tries.values()):
        return ["no card has run"]
    for card in must:
        if not all(tries.get(card) or [False]):    # a card that did not run has not passed
            red.append(f"{card} failed")
    good = sum(map(sum, tries.values()))
    if good < before - noise:
        red.append(f"only {good} good tries, the live version has {before}")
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
