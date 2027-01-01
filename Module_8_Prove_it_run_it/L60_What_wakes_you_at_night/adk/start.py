# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 60: What wakes you at night?   Google ADK, your task: TODO 1 to 4.

What this file does: Stella works through one night, and our record raises an alarm when the shelf is empty.
How to run it:       python check.py 60 adk --run
How to check it:     python check.py 60 adk
"""
import sys
import re
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent

from shared import ANSWER, FULL, NIGHT, PAGE, QUESTION, RULES, SHELF, handed_over, script, search_rules
from shopkit.for_adk import StandInModel, final_text, new_runner, run

RECORD = []                                      # what our program writes down, one dict for each step
CLOCK = {"time": ""}                             # the time of the case that runs now
ADDRESS = r"[A-Z][a-z]+ (Street|Road) \d+"        # finds an address such as "Rose Street 5"


def note_pages(entry, result):
    """Write down HOW MANY pages came, not what stands on them."""
    # TODO 1: Add entry["pages_found"]: the number of pages in result["pages"].
    pass


def count(cases):
    """How many cases were solved, and how many went to a person. A case is (time, outcome)."""
    # TODO 2: Count the cases with the outcome "person".
    person = 0
    return {"solved": len(cases) - person, "person": person}


def alarm_times(cases):
    """Ring when five cases in a row went to a person. One ring for each such row, not one for each case."""
    rings, in_a_row = [], 0
    for time, outcome in cases:
        in_a_row = in_a_row + 1 if outcome == "person" else 0
        # TODO 3: Ring (append time to rings) when in_a_row ("person" cases in a row) is exactly five, not at six.
        pass
    return rings


def mask(message):
    """Take the address out before anything is stored."""
    # TODO 4: Replace what ADDRESS finds by "[address]". re.sub does it.
    return message


def recorder(tool, args, tool_context, tool_response):
    """ADK calls this after every tool call. It writes the call into the record."""
    entry = {"time": CLOCK["time"], "tool": tool.name, "status": "ok"}
    note_pages(entry, tool_response)
    RECORD.append(entry)


stella = Agent(name="stella", model=StandInModel(script, most_calls=1000), tools=[search_rules], instruction=RULES,
               after_tool_callback=recorder)


def ask(text):
    """One customer, one message, one answer."""
    return final_text(run(new_runner(stella), text))


def run_night(bad=True):
    """All 20 cases. On a bad night, the shelf is empty from the ninth case on. Gives back (time, outcome)."""
    RECORD.clear()
    cases = []
    for number, time in enumerate(NIGHT):
        CLOCK["time"] = time
        SHELF["pages"] = [] if bad and number >= FULL else [PAGE]
        answer = ask(QUESTION)
        outcome = "person" if handed_over(answer) else "solved"
        RECORD.append({"time": time, "message": mask(QUESTION), "outcome": outcome})
        cases.append((time, outcome))
    return cases


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 60: The alarm for empty shelves")
    print("\nA quiet night:", "alarms at", alarm_times(run_night(bad=False)) or "no time")
    cases = run_night()
    searches = [entry for entry in RECORD if "status" in entry]
    print("The bad night, 20 cases. Server: green. Errors:", sum(entry["status"] != "ok" for entry in searches))
    print("   pages found, last search:", (searches or [{}])[-1].get("pages_found", "not recorded"))
    print("   solved and to a person:", count(cases))
    print("   alarm at:", alarm_times(cases) or "no time", "(12th case to a person: 02:55)")
    print("   stored message:", RECORD[-1]["message"])


if __name__ == "__main__":
    main()
