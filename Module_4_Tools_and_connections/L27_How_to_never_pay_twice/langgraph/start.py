# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 27: How to never pay twice.   LangGraph, your task: TODO 1 to 4.

What this file does: Stella refunds an order, although the first answer of the bank gets lost.
How to run it:       python check.py 27 langgraph --run
How to check it:     python check.py 27 langgraph
"""
import sys
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
from langchain.agents import create_agent
from langchain.tools import ToolRuntime, tool

from shopkit.bank import Bank
from shopkit.for_langgraph import StandInModel
from shopkit.model import call_tool, say
from shopkit.shop import ORDERS
from shopkit.real_model import no_mistake

bank = Bank()        # a toy bank: it can lose an answer
BOOK = {}            # our own book: order ID -> one row. A real shop keeps it in a database


# A real model gets these rules: what the answers of the tool mean, and that it may try once more.
RULES = ("You are Stella of a lamp shop. To refund, call request_refund with the order number. If the status is "
         "unknown or failed, call it once more with the same number before you answer: a repeat is meant to be safe. "
         "unknown means: the bank did not answer, the money may be gone already. refused means: there is no such "
         "order for this customer. Then answer in one short sentence.")


def script(talk):
    """This script plays the model: it asks for the refund, and once more if there was no good answer."""
    answers = talk.results("request_refund")
    if not answers or (answers[-1]["status"] in ("failed", "unknown") and len(answers) < 2):
        return call_tool("request_refund", order_id=talk.question.split()[-1])
    return say({"refunded": "Your money is on the way.", "refused": "I cannot find this order.",
                "failed": "It did not work. Nothing was paid.",
                "unknown": "I do not know yet if it was paid. A colleague will look."}[answers[-1]["status"]])


def open_row(customer, order_id):
    """One row in our book for one intended refund. The amount comes from the shop, not from the model."""
    order = ORDERS.get(order_id)
    if order is None or order["customer"] != customer:
        return None
    if order_id not in BOOK:
        key = f"refund:{order_id}:request{len(BOOK) + 1}"
        BOOK[order_id] = {"key": key, "amount": order["paid"], "receipt": None}
    return BOOK[order_id]


def pay_once(row):
    """Pay this row. However often it is called, the money goes out once."""
    # TODO 1: One wish, one key. The line below makes a new key for every try. Repair it: use row["key"].
    key = f"{row['key']}:{uuid4().hex[:6]}"
    # TODO 2: Look first. If row["receipt"] is None, ask bank.find(key). Pay only if it is still None.
    row["receipt"] = bank.pay(key, row["amount"])
    return row["receipt"]


@dataclass
class Login:
    """Who is logged in. Our program fills this in, the model never sees it."""
    customer: str


@tool
def request_refund(order_id: str, runtime: ToolRuntime[Login]) -> dict:
    """Refund one order. The shop knows the amount."""
    # TODO 3: Who is asking? Take the customer from the login: runtime.context.customer
    customer = "sam"
    row = open_row(customer, order_id)
    if row is None:
        return {"status": "refused"}
    try:
        return pay_once(row)
    except TimeoutError:
        # TODO 4: Did it fail? We do not know that. Return the status "unknown".
        return {"status": "failed"}


llm = StandInModel(script)
stella = create_agent(llm, tools=[request_refund], system_prompt=RULES, context_schema=Login)


def ask(customer, text):
    """The logged-in customer writes one message. Returns Stella's answer."""
    out = stella.invoke({"messages": [("user", text)]}, context=Login(customer))
    return out["messages"][-1].text


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 27: How to never pay twice")
    print("\nThe bank pays, but its first answer gets lost.")
    bank.lose_answers = 1
    print("   Sam: Please refund A17\n   Stella:", ask("sam", "Please refund A17"))
    print("   the bank's book:", *[f"{amount} dollars" for _, amount in bank.ledger])
    print("\nNow Ana asks for the same order.")
    print("   Ana: Please refund A17\n   Stella:", ask("ana", "Please refund A17"))
    print("\nMoney that went out:", sum(amount for _, amount in bank.ledger), "dollars")
    # For a real model: did it try the payment a second time? Only then can a lesson in paying twice be seen.
    no_mistake(any(len(talk.results("request_refund")) > 1 for talk in llm.seen))


if __name__ == "__main__":
    main()
