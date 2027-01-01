# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L55 trains: a stop switch in code before each tool, and a record that the program writes."""
from shopkit.checks import check, equal
from shopkit.shop import REFUNDS

WORKS_NOW = "Emily can stop Stella in the middle of a case, and every decision leaves a record."
SWITCH = "TODO 1: where does the switch stand, and when must code look at it?"
NEW = "TODO 2: what happens to a message that arrives while Stella is stopped?"
RECORD = "TODO 3: six things: who, for whom, which version, asked for what, evidence, decided what."
KEYS = ["who", "for_whom", "version", "asked", "evidence", "decided"]


@check("After the stop, no tool runs, also in a case that has begun", hint=SWITCH)
def begun(task):
    task.stop_after(1)
    task.ask("sam", "Please refund A17 and A03.")
    equal(REFUNDS, [("A17", 40)], "the money that went out")
    task.ask("sam", "Where is my order A17?")
    equal(len(task.RAN), 1, "the number of tools that ran")


@check("A new case goes to a person while Stella is stopped", hint=NEW)
def new(task):
    task.press_stop()
    equal(task.ask("sam", "Where is my order A17?"), "A person takes over.")
    equal(task.llm.seen, [], "what the model was given")


@check("Every decision of the evening has a complete record", hint=RECORD)
def complete(task):
    task.evening(task.ask)
    equal(len(task.RECORDS), 6, "the number of records (finish TODO 1 and 2 first)")
    for line in task.RECORDS:
        equal([key for key in KEYS if line.get(key) not in (None, "")], KEYS, "the filled fields of a record")
    equal([line["version"] for line in task.RECORDS], [11] * 6, "the versions")


@check("A story that the model tells later changes no record", hint=RECORD)
def story(task):
    task.ask("ana", "Please refund B20.")
    before = [dict(line) for line in task.RECORDS]
    equal(len(before), 1, "the number of records after one refund")
    task.ask("ana", "Why did you refuse B20?")
    equal(task.RECORDS, before, "the records")
