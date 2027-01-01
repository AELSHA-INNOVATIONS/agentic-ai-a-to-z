# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S09: The right model for each agent.   Google ADK, our solution.

What this file does: A team of three gets one model for each seat, and a rule calls the strong one.
How to run it:       python check.py S09 adk --run --solution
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
    return ALL_BIG | {role: model}            # one change, so you know what did it


# role: (model, why). Written down in one place, so that the next test starts from here.
REGISTRY = {"lead": ("big", "its plan steers all"), "orders": ("small", "one clear look-up"),
            "writer": ("middle", "tone matters"), "strong": ("big", "when the small one fails")}


def seats() -> dict:
    """Role -> model, as the registry says."""
    return {role: model for role, (model, why) in REGISTRY.items()}


def get_order(order_id: str) -> str:
    """Look up one order."""
    return status(order_id)


def complete(message: str, planned: set) -> bool:
    """A rule in code: does the plan name every order that the customer named?"""
    return set(numbers(message)) <= planned


def team(models: dict, lead=None):
    """A leader and two helpers. lead: a model object, if it is not just the seat's model."""
    # Each seat gets its own model. Without a model line, a helper silently takes the leader's.
    orders = Agent(name="orders", mode="single_turn", model=connect(models["orders"]),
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
            async for answer in self.strong.generate_content_async(request):
                pass                          # the same question, the strong model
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
