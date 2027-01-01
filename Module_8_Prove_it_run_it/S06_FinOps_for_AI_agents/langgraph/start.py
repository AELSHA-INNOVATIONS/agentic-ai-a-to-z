# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S06: FinOps for AI agents.   LangGraph, your task: TODO 1 to 4.

What this file does: Each call gets a label and a price, and a purse closes before the money is gone.
How to run it:       python check.py S06 langgraph --run
How to check it:     python check.py S06 langgraph
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # prices and month: shared.py
from functools import partial

from langchain.agents import create_agent
from langchain.agents.middleware import AgentMiddleware
from langchain_core.messages import AIMessage
from shared import PRICE, SORRY, WORST, Books, Holdings, show
from stand_in_langgraph import Case, model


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


class Meter(AgentMiddleware):
    """Stands before and after each model call: the purse, then the line for the bill."""

    def wrap_model_call(self, request, handler):
        """One model call with its purse and its record."""
        case = request.runtime.context
        purse = PURSES[case.feature]
        if not purse.room(WORST):
            return AIMessage(SORRY)           # the model is not called at all
        try:
            answer = handler(request)
        except Exception:
            purse.release(WORST)              # a failed call gives the held money back
            raise
        use = answer.result[0].usage_metadata
        thinking = use["output_token_details"]["reasoning"]
        used = {"input": use["input_tokens"], "cached": use["input_token_details"]["cache_read"],
                "written": use["output_tokens"] - thinking, "thinking": thinking}
        RECORDS.append({**case.tags, "cases": case.cases, "use": used})
        purse.paid(WORST, price(used))        # the real price of this call
        return answer


stella = create_agent(model(), middleware=[Meter()], context_schema=Case)


def ask(customer: str, feature: str, environment: str = "live", cases: int = 1) -> str:
    """One case of one shop."""
    out = stella.invoke({"messages": [("user", f"Please help with {feature}.")]},
                        context=Case(label(customer, feature, environment), feature, cases))
    return out["messages"][-1].text


new_month, december, rush = books.new_month, partial(books.december, ask), books.rush


def main():
    """The bill of December, then the purse in February."""
    show(december(), bill, rush(), PURSES["card texts"], ask)


if __name__ == "__main__":
    main()
