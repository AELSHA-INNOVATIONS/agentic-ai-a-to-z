# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special 5: OpenTelemetry for your agent.   Google ADK, our solution.

What this file does: Stella asks a second program, the parcel desk. Both write spans.
How to run it:       python check.py S05 adk --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from google.adk.agents import Agent
from opentelemetry.propagate import extract, inject

from shared import CUSTOMER, DESK, QUESTION, SHOP, ask_register, get_order, outcome, script, send
from shared import show, start_again, timed
from shopkit.for_adk import StandInModel, final_text, new_runner, run


def track_parcel(order_id: str) -> str:
    """Ask the parcel desk, a second program, where a parcel is."""
    with timed(SHOP, "execute_tool track_parcel"):
        message = {"method": "tools/call", "name": "track_parcel", "order_id": order_id}
        inject(message)                  # adds "traceparent": the number of the trace and of this span
        return send(desk_handle, message)


def desk_handle(message):
    """This runs in the parcel desk. All that it knows stands in the message."""
    context = extract(message)           # reads "traceparent", if it is there
    with timed(DESK, "parcel desk: track_parcel", context):
        for name in REGISTERS:
            found = ask_register(name)
            if found:
                return found
    return "No register answers."


llm = StandInModel(script)
stella = Agent(name="stella", model=llm, tools=[get_order, track_parcel])


def answer(question):
    """One case of Sam, inside one outer span."""
    start_again()
    with timed(SHOP, "invoke_agent stella") as span:
        span.set_attribute("shop.customer", CUSTOMER)
        said = final_text(run(new_runner(stella), question))
        span.set_attribute("shop.outcome", outcome(said))
    return said


REGISTERS = ["new-register"]             # the addresses that the desk tries, one after the other


def main():
    """One case, then its trace."""
    answer(QUESTION)
    show()


if __name__ == "__main__":
    main()
