# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special 5: OpenTelemetry for your agent.   LangGraph, your task: TODO 1 to 4.

What this file does: Stella asks a second program, the parcel desk. Both write spans.
How to run it:       python check.py S05 langgraph --run
How to check it:     python check.py S05 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from opentelemetry.context import Context
from opentelemetry.propagate import extract, inject

from shared import CUSTOMER, DESK, QUESTION, SHOP, ask_register, get_order, outcome, script, send
from shared import show, start_again, timed
from shopkit.for_langgraph import StandInModel


def track_parcel(order_id: str) -> str:
    """Ask the parcel desk, a second program, where a parcel is."""
    with timed(SHOP, "execute_tool track_parcel"):
        message = {"method": "tools/call", "name": "track_parcel", "order_id": order_id}
        # TODO 1: Put the number of this trace into the message. One line: inject(...)
        return send(desk_handle, message)


def desk_handle(message):
    """This runs in the parcel desk. All that it knows stands in the message."""
    # TODO 2: Read the number out of the message, with extract(...). Now the desk starts a tree of its own.
    context = Context()
    with timed(DESK, "parcel desk: track_parcel", context):
        for name in REGISTERS:
            found = ask_register(name)
            if found:
                return found
    return "No register answers."


llm = StandInModel(script)
stella = create_agent(llm, tools=[get_order, track_parcel])


def answer(question):
    """One case of Sam, inside one outer span."""
    start_again()
    with timed(SHOP, "invoke_agent stella") as span:
        span.set_attribute("shop.customer", CUSTOMER)
        said = stella.invoke({"messages": [("user", question)]})["messages"][-1].text
        # TODO 3: Write on the outer span how the case ended: "shop.outcome", with outcome(said).
    return said


# TODO 4: Your trace shows where Sam waits: follow the longest line in it. The list below holds the addresses that
#         the desk tries, one after the other. Repair what you find.
REGISTERS = ["old-register", "old-register", "new-register"]


def main():
    """One case, then its trace."""
    answer(QUESTION)
    show()


if __name__ == "__main__":
    main()
