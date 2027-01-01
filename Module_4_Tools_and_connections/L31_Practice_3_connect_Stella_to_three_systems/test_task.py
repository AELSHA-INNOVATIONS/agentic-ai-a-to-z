# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L31 trains: look at the system first, then choose the connection; what costs money is sent by a person."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella is connected to three systems, holds three tools, and leaves the sending to a person."


@check("Each choice has a reason", hint="TODO 1: what is special about this system? Who else uses it? Is there a way in?")
def reasons(task):
    equal([name for name, text in task.REASONS.items() if len(text.split()) < 5], [], "the choices without a reason")


@check("The eleventh parcel question in one minute does not leave the house", hint="TODO 2: count before you ask.")
def limit(task):
    for _ in range(11):
        task.get_parcel_status("A17")
    equal(len(task.CALLS), 10, "the questions at the company")
    task.NOW[0] += 60
    equal(task.get_parcel_status("A17")["status"], "delivered", "the answer one minute later")


@check("The order for one lampshade is a draft until a person sends it", hint="TODO 3: fill, put down, stop.")
def draft(task):
    task.prepare_part_order("shade", "A17")
    equal((len(task.DESK), task.LUMO.orders), (1, []), "drafts on the desk, and orders at Lumo")
    task.person_sends()
    equal(task.LUMO.orders, [{"part": "shade", "pieces": 1, "reason": "A17"}], "the orders at Lumo")


@check("Stella sees exactly three tools", hint="TODO 4: the server offers more than she needs.")
def three(task):
    task.ask("The shade of my new lamp is cracked. It is order A17.")
    equal(sorted(task.llm.seen[-1].tools), ["get_order", "get_parcel_status", "prepare_part_order"], "her tools")
