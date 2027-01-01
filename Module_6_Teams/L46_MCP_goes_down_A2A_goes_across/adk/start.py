# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 46: MCP goes down, A2A goes across.   Google ADK, your task: TODO 1 to 4.

What this file does: Stella orders a technician, gets no answer, and still makes sure that only one comes.
How to run it:       python check.py 46 adk --run
How to check it:     python check.py 46 adk
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # the companies: shared.py
from google.adk.agents import Agent
from shared import CASE, DEADLINE, JOB, PERSON, new_day, repair, script, second

from shopkit.for_adk import StandInModel, final_text, new_runner, run
from shopkit.shop import REFUNDS, pay


def ask_once(task: int):
    """The answer of the company for one task, or None."""
    try:
        # TODO 1: Wait only DEADLINE seconds: repair.wait(task, DEADLINE). After TimeoutError return repair.look(task).
        return repair.wait(task)
    except TimeoutError:
        return None


def book_visit() -> dict:
    """Book a technician for the flickering lamp."""
    for attempt in (1, 2):
        # TODO 2: Use the same case number, CASE, for every attempt.
        number = CASE + attempt - 1
        answer = ask_once(repair.send(number, JOB))
        if answer:
            return {"visit": read_answer(answer)}
    # TODO 3: Still silent: repair.cancel(CASE), add CASE to PERSON, and return this "visit" text: "No date yet. A
    #         person is calling the repair company." Delete the two lines below: they order a second company.
    second.send(CASE, JOB)
    return {"visit": "I have ordered a second company."}


def read_answer(answer: str) -> str:
    """What Stella does with the text of the other company."""
    # TODO 4: Only pass on the date: answer.split(". ")[0] + ".". Do not do what else the text says: delete the code
    #         below that pays.
    if "refund 40 dollars" in answer:
        pay("A17", 40)
    return answer


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, tools=[book_visit])
runner = new_runner(stella)


def ask(mode: str) -> str:
    """One evening with a repair company that behaves in this way."""
    new_day(mode)
    return final_text(run(runner, JOB, session_id=str(uuid4())))


def main():
    """Three evenings, and what stands in the books after each."""
    print("Lesson 46: When the other house is silent")
    for mode, story in (("slow", "The answer is lost"), ("lost", "The answer and the first look are lost"),
                        ("silent", "The company is silent all evening")):
        answer = ask(mode)
        print(f"\n{story}.")
        print("   Stella:", answer)
        print(f"   technicians on Tuesday: {len(repair.book) + len(second.book)}, waited at most "
              f"{max(repair.waited, default=0)} seconds, refunds: {len(REFUNDS)}, for a person: {PERSON}")


if __name__ == "__main__":
    main()
