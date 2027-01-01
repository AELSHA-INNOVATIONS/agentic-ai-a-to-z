# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S06: FinOps for AI agents.   LangGraph, our solution.

What this file does: Each call gets a label and a price, and a purse closes before the money is gone.
How to run it:       python check.py S06 langgraph --run --solution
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
    # The label starts with the case, so that every call inside can carry it.
    return {"customer": customer, "feature": feature, "environment": environment}


def price(use: dict) -> float:
    """Dollars for one call. use: input (cached included), cached, written, thinking."""
    new = use["input"] - use["cached"]        # the input number already holds the cached tokens
    out = use["written"] + use["thinking"]    # nobody sees the thinking, and it is on the bill
    return (new * PRICE["new"] + use["cached"] * PRICE["cached"] + out * PRICE["written"]) / 1_000_000


def bill(records: list, key: str) -> dict:
    """Add up the month by one label, for example "customer"."""
    total = {}
    for r in records:
        money = price(r["use"]) * r["cases"]
        name = r.get(key, "no label")         # a call without a label stays visible
        total[name] = total.get(name, 0) + money
    return {name: round(money, 2) for name, money in total.items()}


class Purse(Holdings):
    """A budget that holds the highest price before the call."""

    def room(self, worst: float) -> bool:
        """May a call start? If yes, its highest price is held."""
        with self.lock:                       # look and hold in one step
            if self.spent + self.held + worst > self.limit:
                return False
            self.held += worst                # calls that start at the same moment see this
            return True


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
