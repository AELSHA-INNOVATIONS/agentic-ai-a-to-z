# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 31: the parcel company, Lumo's old order page, and the script that plays the model. All stand-ins."""
from shopkit.model import call_tool, say

# A real model gets these rules. Without them it often asks back and prepares nothing.
RULES = ("You are Stella of a lamp shop. For a broken part: look up the order with get_order, ask get_parcel_status, "
         "then call prepare_part_order with the order number and the part in one word, for example shade. Do not "
         "ask back: a person checks every part order before it is sent. Answer in one or two sentences.")

QUESTION = "The shade of my new lamp is cracked. It is order A17."

NOW = [0.0]          # our clock, in seconds. We turn it by hand
CALLS = []           # when each question reached the parcel company


def ask_company(order_id):
    """The parcel company. It allows at most ten questions a minute."""
    CALLS.append(NOW[0])
    return {"status": "delivered", "day": "Monday"}


class OldWebsite:
    """Lumo has no way in for programs. There is only a form, and sending it needs a person's login."""

    def __init__(self):
        self.form, self.orders = {}, []

    def fill(self, **fields):
        """Filling in the form is open to everybody."""
        self.form = fields

    def send(self, login):
        """Sending the form costs money."""
        if login != "emily":
            raise PermissionError("Please log in.")
        self.orders.append(self.form)


LUMO = OldWebsite()


def script(talk):
    """Plays the model: look up the order, then the parcel, then prepare the new shade."""
    steps = [("get_order", {"order_id": "A17"}), ("get_parcel_status", {"order_id": "A17"}),
             ("prepare_part_order", {"part": "shade", "order_id": "A17"})]
    done = len(talk.results())
    if done < len(steps):
        name, args = steps[done]
        return call_tool(name, **args)
    parcel = talk.results("get_parcel_status")[0]
    shade = talk.results("prepare_part_order")[0]
    return say(f"I found order A17. The parcel was {parcel['status']} on {parcel['day']}. New shade: {shade}.")


def story(task_ask, parcel_tool, llm, desk, reasons):
    """One evening with Stella. Both kits print it this way."""
    print("Lesson 31: Practice 3: connect Stella to three systems")
    print("\nSam:", QUESTION)
    print("Stella:", task_ask(QUESTION))
    print("\nStella sees these tools:", sorted(llm.seen[-1].tools))
    print("On a person's desk:", desk)
    print("Sent to Lumo:", LUMO.orders)
    CALLS.clear()
    for _ in range(11):
        parcel_tool("A17")
    print("11 parcel questions in one minute, and at the company arrive:", len(CALLS))
    print("\nWhy each connection:")
    for name, reason in reasons.items():
        print(f"   {name}: {reason or '(no reason yet)'}")
