# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L20 trains: one level for each action, read by code before the tool runs."""
from shopkit.checks import check, equal
from shopkit.shop import REFUNDS

WORKS_NOW = "Stella has one level for each action: 50 dollars go out alone, 60 dollars wait on Emily's desk."


@check("Each action has its own level", hint="TODO 1: which mistake is small or easy to undo? Turn that one up.")
def table(task):
    equal(task.LEVELS, {"look_up": 4, "change_address": 3, "refund": 2, "delete_account": 1}, "the dial")


@check("Looking up runs alone", hint="TODO 2: what level does your rule give to look_up?")
def look(task):
    equal(task.ask("look_up A17"), "A17 was delivered on Monday.")


@check("Up to 50 dollars go out, 60 dollars lie as a draft", hint="TODO 2: the table says 2 for a refund. Small amounts are the exception.")
def desk(task):
    equal(task.ask("refund B20 50"), "Refund paid: 50 dollars.")
    REFUNDS.clear()
    equal(task.ask("refund B20 60"), "Prepared for Emily. Nothing is done yet.")
    equal(REFUNDS, [], "the money that went out")
    equal(task.DESK, [("refund", {"order_id": "B20", "amount": 60.0})], "Emily's desk")


@check("An action that is not in the table is refused", hint="TODO 2: LEVELS.get takes a second value for names that are not there.")
def unknown(task):
    equal(task.ask("change_price lamp 1"), "Refused: this action is not on the dial.")


@check("Without an undo there is no level three", hint="TODO 3: somebody turns delete_account to 3. What must happen?")
def no_undo(task):
    task.LEVELS["delete_account"] = 3
    equal(task.ask("delete_account sam"), "Prepared for Emily. Nothing is done yet.")
    equal(task.ask("change_address A17 Oak-Street-5"), "Address changed to Oak-Street-5.", "an action with an undo")
    task.undo()
    equal(task.ADDRESS["A17"], "Pine-Road-1", "the address after undo")
