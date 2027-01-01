# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S09: The right model for each agent.   Google ADK, your task: TODO 1 to 4.

What this file does: A team of three gets one model for each seat, and a rule calls the strong one.
How to run it:       python check.py S09 adk --run
How to check it:     python check.py S09 adk
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # models and cases: shared.py
from google.adk.agents import Agent
from google.adk.models.base_llm import BaseLlm
from shared import ALL_BIG, RULES, numbers, show, status
from stand_in_adk import connect, first_text, planned, request_has_results

from shopkit.for_adk import final_text, new_runner, run


def one_seat(role: str, model: str) -> dict:
    """The all-big team with one seat changed."""
    # TODO 1: Return the all-big team with this one seat changed. Then read the table.
    return dict(ALL_BIG)


# TODO 2: Mixed team: orders small, writer middle. Give each seat a reason in your words. Fix "orders" in team()
#         too.
REGISTRY = {"lead": ("big", ""), "orders": ("big", ""), "writer": ("big", ""), "strong": ("big", "")}


def seats() -> dict:
    """Role -> model, as the registry says."""
    return {role: model for role, (model, why) in REGISTRY.items()}


def get_order(order_id: str) -> str:
    """Look up one order."""
    return status(order_id)


def complete(message: str, planned: set) -> bool:
    """A rule in code: does the plan name every order that the customer named?"""
    # TODO 3: planned is a set of order numbers (one per request). Is every number of numbers(message) in it?
    return True


def team(models: dict, lead=None):
    """A leader and two helpers. lead: a model object, if it is not just the seat's model."""
    # TODO 2 also here: this helper has no model line, so it takes the leader's. Give it its seat.
    orders = Agent(name="orders", mode="single_turn",
                   description="Facts about one order.", instruction=RULES["orders"], tools=[get_order])
    writer = Agent(name="writer", mode="single_turn", model=connect(models["writer"]),
                   description="Writes the answer for the customer.", instruction=RULES["writer"])
    return Agent(name="stella", model=lead or connect(models["lead"]), instruction=RULES["lead"],
                 sub_agents=[orders, writer])


class SmallFirst(BaseLlm):
    """The cascade. To ADK this is one model: the first one tries, the strong one repairs."""
    first: BaseLlm
    strong: BaseLlm

    async def generate_content_async(self, request, stream=False):
        """One answer, checked in code."""
        async for answer in self.first.generate_content_async(request):
            pass
        if not request_has_results(request) and not complete(first_text(request), planned(answer)):
            # TODO 4: Ask self.strong the same way as self.first above, and keep its answer.
            pass
        yield answer


def ask(question: str, models: dict | None = None, cascade: bool = False) -> str:
    """One question to a team with these models."""
    models = models or seats()
    lead = None
    if cascade:
        lead = SmallFirst(model="small-first", first=connect(models["lead"]), strong=connect(models["strong"]))
    return final_text(run(new_runner(team(models, lead)), question))


def main():
    """The table."""
    show(ask, seats, one_seat, REGISTRY)


if __name__ == "__main__":
    main()
