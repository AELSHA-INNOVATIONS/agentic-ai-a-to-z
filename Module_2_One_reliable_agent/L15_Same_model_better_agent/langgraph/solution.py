# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 15: Same model, better agent.   LangGraph, our solution.

What this file does: A check in code holds back a reply without the order number, and sends it back with a reason.
How to run it:       python check.py 15 langgraph --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py of this lesson
from langchain.agents import create_agent
from langchain.agents.middleware import after_model
from langchain_core.messages import AIMessage, HumanMessage

from shared import HELD, MODE, PERSON, QUESTION, REASON, RULES, script
from shopkit.for_langgraph import StandInModel, read_talk
from shopkit.shop import get_order
from shopkit.real_model import no_mistake

llm = StandInModel(script)


def number_missing(reply: str, log: list) -> bool:
    """True if an order number that was looked up is not in the reply."""
    # An exact rule needs no model: code can see whether "A17" stands in a text.
    return any(args["order_id"] not in reply for _, args in log)


@after_model(can_jump_to=["model", "end"])
def check_reply(state, runtime):
    """Runs after each model call. It can hold back a draft before anybody reads it."""
    talk = read_talk(state["messages"])
    draft, log = talk[-1], [call for line in talk for call in line.calls]
    if draft.calls or not number_missing(draft.text, log):
        return None                              # a tool request, or a good reply
    # The model gets the reason, so that the next draft can be better. Without a reason it only guesses.
    HELD.append(draft.text)
    answer = {"messages": [HumanMessage(REASON)], "jump_to": "model"}
    # A check that sends back for ever is a loop without end. After the limit, a person takes over.
    if sum(line.role == "assistant" for line in talk) >= 8:
        answer = {"messages": [AIMessage(PERSON)], "jump_to": "end"}
    return answer


stella = create_agent(llm, tools=[get_order], system_prompt=RULES, middleware=[check_reply])


def ask(question: str) -> str:
    """The reply that Sam gets."""
    return stella.invoke({"messages": [("user", question)]}, {"recursion_limit": 60})["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 15: Same model, better agent")
    print("\nSam (he has two orders):", QUESTION)
    reply = ask(QUESTION)
    for draft in HELD:
        print(f"   held back: {draft}\n   reason:    {REASON}")
    print("Sam gets:", reply)
    no_mistake(bool(HELD) or "A17" not in reply)          # for a real model: did a draft forget the number?
    print("Model calls:", len(llm.seen))


if __name__ == "__main__":
    main()
