# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 38: Build a graph and keep it alive.   Google ADK, our solution.

What this file does: Stella joins two names of one company by their number, keeps old facts, and never promises safety.
How to run it:       python check.py 38 adk --run --solution
"""
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # map and script: shared.py
from google.adk.agents import Agent
from shared import CANDIDATES, NUMBERS, RULES, new_map, script, walk

from shopkit.for_adk import StandInModel, final_text, new_runner, run

MAP = new_map()


def decide(a: str, b: str) -> str:
    """Two names that look alike: "join", "apart", or "person" (a person decides)."""
    if NUMBERS.get(a) is None or NUMBERS.get(b) is None:
        return "person"
    # A similar name only suggests. The number from the register decides.
    return "join" if NUMBERS[a] == NUMBERS[b] else "apart"


def close_edge(edges: list, thing: str, link: str, other: str, day: str):
    """A fact is no longer true."""
    for edge in edges:
        if edge[:3] == [thing, link, other]:
            # The old fact stays, with an end date. So we can still say what was true last spring.
            edge[4] = day


def verdict(path: list) -> str:
    """What Stella may say about this way."""
    if any("has recalled" in line for line in path):
        return "Warning: your lamp may be affected. A person checks the batch."
    # An empty result can be a cut way, a missing page or an old map. It proves nothing.
    return "I found nothing. That does not prove that there is no recall."


def find_connections(start: str) -> dict:
    """Follow the connections of an order."""
    joined = [pair for pair in CANDIDATES if decide(*pair) == "join"]
    path = walk(MAP, start, joined)
    return {"path": path, "note": verdict(path)}


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, instruction=RULES, tools=[find_connections])
runner = new_runner(stella)


def ask(question: str) -> str:
    """One question, one answer. Each question has its own session."""
    return final_text(run(runner, question, session_id=str(uuid4())))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 38: One company, two names")
    close_edge(MAP, "Lumo Lights", "buys from", "Volt", "2026-05-01")
    for a, b in CANDIDATES:
        print(f"   {a} / {b}: {decide(a, b)}")
    print("\nSam: Is my A17 affected by the battery recall?")
    print("Before the night's repair, Stella said: Your lamp is safe.")
    answer = ask("Is my A17 affected by the battery recall?")
    found = llm.seen[-1].results("find_connections")
    for line in found[-1]["path"] if found else []:        # a real model may not call the tool
        print("  ", line)
    print("Stella now:", answer)
    print("\nOld facts that the map still knows:", [f"{e[0]} {e[1]} {e[2]} until {e[4]}" for e in MAP if e[4]])


if __name__ == "__main__":
    main()
