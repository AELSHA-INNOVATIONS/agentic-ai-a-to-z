# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L60 trains: a healthy server can hide a sick agent; record what it found, and watch what happens to cases."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella's record now shows an empty shelf, and one alarm tells you before the night is over."


@check("The record shows how many pages each search found", hint="TODO 1: len(...) of the list of pages.")
def pages(task):
    task.run_night()
    found = [entry.get("pages_found") for entry in task.RECORD if "status" in entry]
    equal(found, [1] * 8 + [0] * 12, "the pages found, case by case")


@check("Bad night: 8 cases solved, 12 given to a person", hint="TODO 2: count the outcomes that are person.")
def cases(task):
    equal(task.count(task.run_night()), {"solved": 8, "person": 12}, "the count")


@check("Quiet on the good night, one ring on the bad night, at the fifth case",
       hint="TODO 3: the row has its length in in_a_row. At which length, exactly, do you ring?")
def alarm(task):
    equal(task.alarm_times(task.run_night(bad=False)), [], "the alarms on the good night")
    equal(task.alarm_times(task.run_night()), ["01:45"], "the alarms on the bad night")
    broken_row = ["person"] * 4 + ["solved"] + ["person"] * 4
    equal(task.alarm_times(list(enumerate(broken_row))), [], "the alarms when one solved case breaks the row")


@check("No address is stored", hint="TODO 4: mask(message) must give the message back without the address.")
def address(task):
    equal(task.mask("I live at Rose Street 5."), "I live at [address].", "the masked message")
    task.run_night()
    equal("Rose Street" in str(task.RECORD), False, "an address stands in the record")
