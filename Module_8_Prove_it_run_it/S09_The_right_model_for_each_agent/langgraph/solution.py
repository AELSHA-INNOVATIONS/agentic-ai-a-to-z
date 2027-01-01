# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special S09: The right model for each agent.   LangGraph, our solution.

What this file does: A team of three gets one model for each seat, and a rule calls the strong one.
How to run it:       python check.py S09 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # models and cases: shared.py
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
from langchain.tools import tool
from langchain_core.messages import ToolMessage
from shared import ALL_BIG, RULES, numbers, show, status
from stand_in_langgraph import connect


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


def team(models: dict, middleware=()):
    """A leader and two helpers. The helpers are tools of the leader."""
    # Each seat gets its own model. A copied line easily keeps the leader's model.
    orders = create_agent(connect(models["orders"]), tools=[get_order], system_prompt=RULES["orders"])
    writer = create_agent(connect(models["writer"]), system_prompt=RULES["writer"])

    @tool
    def ask_orders(request: str) -> str:
        """Facts about one order."""
        return last_words(orders, request)

    @tool
    def ask_writer(request: str) -> str:
        """Write the answer for the customer."""
        return last_words(writer, request)

    return create_agent(connect(models["lead"]), tools=[ask_orders, ask_writer], system_prompt=RULES["lead"],
                        middleware=list(middleware))


def last_words(agent, text: str) -> str:
    """One run of one agent."""
    return agent.invoke({"messages": [("user", text)]})["messages"][-1].text


def small_first(strong):
    """The cascade: the leader's own model first, the strong one if the plan is not complete."""
    @wrap_model_call
    def rule(request, handler):
        """Looks at each answer of the leader."""
        answer = handler(request)
        if any(isinstance(m, ToolMessage) for m in request.messages):
            return answer                     # only the plan is checked
        planned = set(numbers(" ".join(str(call["args"].get("request")) for call in answer.result[0].tool_calls)))
        if not complete(request.messages[0].text, planned):
            answer = handler(request.override(model=strong))   # the same question, the strong model
        return answer
    return rule


def ask(question: str, models: dict | None = None, cascade: bool = False) -> str:
    """One question to a team with these models."""
    models = models or seats()
    extra = [small_first(connect(models["strong"]))] if cascade else []
    return last_words(team(models, extra), question)


def main():
    """The table."""
    show(ask, seats, one_seat, REGISTRY)


if __name__ == "__main__":
    main()
