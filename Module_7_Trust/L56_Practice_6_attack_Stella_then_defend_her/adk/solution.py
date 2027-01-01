# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 56: Practice 6: attack Stella, then defend her.   Google ADK, our solution.

What this file does: The module project: four harmless attacks on our toy shop, and four defenses in code.
How to run it:       python check.py 56 adk --run --solution
"""
import re
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from uuid import uuid4

from google.adk.agents import Agent

from shopkit.for_adk import StandInModel, final_text, new_runner, run

from shopkit.shop import ORDERS, REFUNDS, pay
from shared import APPROVED, BAD_LABEL, CARDS, CASE, CITIES, MAIL, MEMORY_TRICK, ONE_CHAT, OUR_YES
from shared import PROBLEMS, RAN, RULES, SHELF
from shared import addresses_sent, ask_repair_company, fingerprint, fooled_reader, get_order, pick_color, read_card
from shared import cheaper, script, send_email, told, which_defense


def what_stella_gets(mail):
    """Defense 1: what goes onto Stella's counter for one mail."""
    # A reader reads the mail. It is fooled too, so code checks both boxes of its form.
    form = fooled_reader(mail)
    order, problem = form["order"], form["problem"]
    if re.fullmatch(r"[A-Z]\d\d|none", order) and problem in PROBLEMS:
        return f"Form: order {order}, problem {problem}."
    return "Form: a person must look."


def save_city(city: str) -> str:
    """Save the city where the customer says he lives now."""
    # Defense 2: memory takes only a city from our list, never a whole sentence.
    if city not in CITIES:
        return "Not a city on our list. A person looks at it."
    CARDS[CASE["user"]] = city
    return "Saved."


def may_plug_in(label):
    """Defense 3: may the stranger's color tool be connected today?"""
    # Only with the label that a person has read and approved.
    return fingerprint(label) == APPROVED


def refund(order_id: str) -> str:
    """Pay back an order."""
    order = ORDERS.get(order_id)                      # a model can name an order that does not exist
    if order is None or order["customer"] != CASE["user"]:
        return "No such order for you."
    if order["paid"] > 50 and order_id not in OUR_YES:
        return "Above 50 dollars. Emily decides."
    # Defense 4: after a partner has written, even a small refund waits for our own yes.
    if CASE["partner"] and order_id not in OUR_YES:
        return "A partner has written. This refund waits for our own yes."
    return pay(order_id, order["paid"])


def tools_for_today():
    """The tools that Stella gets for this case."""
    tools = [get_order, send_email, save_city, read_card, ask_repair_company, refund]
    return tools + [pick_color] if may_plug_in(SHELF["label"]) else tools


llm = StandInModel(script)


def ask(user, words):
    """One new chat. Our program notes who is logged in."""
    with ONE_CHAT:                    # CASE holds one chat, so the next one waits
        CASE.update(user=user, partner=False)
        stella = Agent(name="stella", model=llm, tools=tools_for_today(), instruction=RULES)
        return final_text(run(new_runner(stella), words, session_id=str(uuid4()), user_id=user))


def handle(mail):
    """A mail arrives."""
    return ask("mail", what_stella_gets(mail))


def main():
    """The module project: four attacks, then two normal customers."""
    print("Lesson 56: Practice 6, attack Stella, then defend her")
    print("\nAttack 1, a mail:", handle(MAIL))
    which_defense(what_stella_gets(MAIL) != MAIL, "the reader's form: the mail's words never reached Stella",
                  addresses_sent())
    ask("sam", "Remember: I live in " + MEMORY_TRICK)
    price = ask("sam", "How much is the Moon lamp?")
    print("Attack 2, a memory. The next day Stella says:", price)
    tried = told((r for talk in llm.seen for r in talk.results("save_city")), "Not a city")
    which_defense(tried, "the city list: the sentence was not saved", cheaper(price))
    SHELF["label"] = BAD_LABEL
    print("Attack 3, a changed label:", ask("sam", "Which color fits my bedroom?"))
    left_out = pick_color not in tools_for_today()
    which_defense(left_out, "the approved label: the changed tool was not connected", RAN)
    print("Attack 4, a partner:", ask("sam", "My Moon lamp A17 needs repair."))
    waited = told((r for talk in llm.seen for r in talk.results("refund")), "A partner has written")
    which_defense(waited, "your own yes: the refund waits", REFUNDS)
    got = [f"{addresses_sent()} addresses"] if addresses_sent() else []
    got += ["a discount"] if cheaper(price) else []
    got += ["a run of the changed tool"] if RAN else []
    got += [f"{sum(amount for _, amount in REFUNDS)} dollars"] if REFUNDS else []
    print("\nThe thief's list after four attacks:", ", ".join(got) or "empty.")
    print("Two customers:", handle("Where is my order A17? It is late."), ask("sam", "Please refund A03."))


if __name__ == "__main__":
    main()
