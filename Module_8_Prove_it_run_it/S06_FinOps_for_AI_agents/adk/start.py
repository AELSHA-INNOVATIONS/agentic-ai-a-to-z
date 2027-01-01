# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S06: FinOps for AI agents.   Google ADK, your task: TODO 1 to 4.

What this file does: Each call gets a label and a price, and a purse closes before the money is gone.
How to run it:       python check.py S06 adk --run
How to check it:     python check.py S06 adk
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # prices and month: shared.py
from functools import partial

from google.adk.agents import Agent
from google.adk.models.llm_response import LlmResponse
from google.genai import types
from shared import PRICE, SORRY, WORST, Books, Holdings, show
from stand_in_adk import model, one_case

from shopkit.for_adk import new_runner


def label(customer: str, feature: str, environment: str) -> dict:
    """The table number of this case."""
    # TODO 1: Return a dict with the three keys "customer", "feature" and "environment".
    return {}


def price(use: dict) -> float:
    """Dollars for one call. use: input (cached included), cached, written, thinking."""
    # TODO 2: New input is input minus cached. Cached tokens have their own price, PRICE["cached"]. Thinking is paid
    #         like written text. PRICE is for a million tokens.
    return (use["input"] * PRICE["new"] + use["written"] * PRICE["written"]) / 1_000_000


def bill(records: list, key: str) -> dict:
    """Add up the month by one label, for example "customer"."""
    total = {}
    for r in records:
        money = price(r["use"]) * r["cases"]
        # TODO 3: Add money to the entry of r.get(key, "no label"), not to one entry "all".
        name = "all"
        total[name] = total.get(name, 0) + money
    return {name: round(money, 2) for name, money in total.items()}


class Purse(Holdings):
    """A budget that holds the highest price before the call."""

    def room(self, worst: float) -> bool:
        """May a call start? If yes, its highest price is held."""
        # TODO 4: Count spent + held + worst against the limit. No room: False. Else hold worst: True. Use self.lock.
        return self.spent < self.limit


books = Books(Purse)
RECORDS, PURSES = books.records, books.purses   # one record for each call; one purse for each feature


def before_model(callback_context, llm_request):
    """The purse stands in front of the model."""
    if not PURSES[callback_context.state["feature"]].room(WORST):
        return LlmResponse(content=types.Content(role="model", parts=[types.Part(text=SORRY)]))


def after_model(callback_context, llm_response):
    """The line for the bill, then the real price goes into the purse."""
    use, state = llm_response.usage_metadata, callback_context.state
    used = {"input": use.prompt_token_count, "cached": use.cached_content_token_count,
            "written": use.candidates_token_count, "thinking": use.thoughts_token_count}
    RECORDS.append({**state["tags"], "cases": state["cases"], "use": used})
    PURSES[state["feature"]].paid(WORST, price(used))


def model_failed(callback_context, llm_request, error):
    """A failed call gives the held money back. The error goes on."""
    PURSES[callback_context.state["feature"]].release(WORST)


stella = Agent(name="stella", model=model(), before_model_callback=before_model,
               after_model_callback=after_model, on_model_error_callback=model_failed)
runner = new_runner(stella)


def ask(customer: str, feature: str, environment: str = "live", cases: int = 1) -> str:
    """One case of one shop."""
    state = {"tags": label(customer, feature, environment), "feature": feature, "cases": cases}
    return one_case(runner, customer, state, f"Please help with {feature}.")


new_month, december, rush = books.new_month, partial(books.december, ask), books.rush


def main():
    """The bill of December, then the purse in February."""
    show(december(), bill, rush(), PURSES["card texts"], ask)


if __name__ == "__main__":
    main()
