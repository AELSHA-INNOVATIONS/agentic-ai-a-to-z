# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 25: Good tools.   Google ADK, our solution.

What this file does: two parcel tools get clear labels, a small result and a helpful error.
How to run it:       python check.py 25 adk --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shared import SHOP_RULES, PARCELS, QUESTIONS, WEAK, pick, script_for


def get_delivery_rules() -> str:
    """General delivery rules: how long it usually takes, which countries we ship to. Not for one parcel."""
    return "Delivery takes 3 to 5 working days."


def get_parcel_status(order_id: str) -> dict:
    """Where one parcel is now, and who signed for it. Not for general delivery rules."""
    record = PARCELS.get(order_id)
    if record is not None:
        # Only what Sam needs. The driver and the depot stay with the parcel company.
        return {"status": record["status"], "day": record["day"]}
    # A hint says what to do next. An empty answer or a crash says nothing.
    return {"hint": f"No parcel {order_id}. Ask Sam for the order number."}


TOOLS = [get_delivery_rules, get_parcel_status]

llm = StandInModel(script_for(TOOLS))
stella = Agent(name="stella", model=llm, instruction=SHOP_RULES, tools=TOOLS)


def ask(question):
    """One question. Returns the tool that was picked, and Stella's answer."""
    events = run(new_runner(stella), question)
    picked = next((call.name for event in events for call in event.get_function_calls()), "no tool")
    return picked, final_text(events)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 25: Good tools")
    print()
    right = 0
    for question, wanted in QUESTIONS:
        name = ask(question)[0]
        right += name == wanted
        print(f"   {'right' if name == wanted else 'WRONG'}  {question:45} {name}")
    before = sum(pick(question, WEAK) == wanted for question, wanted in QUESTIONS)
    print(f"\nRight picks before: {before} of 10. After: {right} of 10.")
    print("Result for A17:", get_parcel_status("A17"))
    print("Sam types A71:", ask("Where is A71?")[1])


if __name__ == "__main__":
    main()
