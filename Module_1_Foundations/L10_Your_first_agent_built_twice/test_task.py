# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L10 trains: an agent in code is a list and a loop, and each conversation needs its own list."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella looks up a real order, and she still knows it in the next message."
SAVE = "TODO 2: after each message, the list is thrown away. Who could keep it?"


@check("Stella looks up the order and answers",
       hint="TODO 1: who gives Stella her tool, and who brings her the result?",
       langgraph="You need two arrows.", adk="Look at the list tools=[...].")
def first_question(task):
    equal(task.ask("Where is A17?", "sam-1"), "It was delivered on Monday.")


@check("She still knows the order in the second message",
       hint=SAVE, langgraph="compile(...) accepts a checkpointer.", adk="You need one runner for all messages.")
def second_question(task):
    task.ask("Where is A17?", "sam-1")
    equal(task.ask("And who signed for it?", "sam-1"), "It was signed for by a neighbor.")


@check("The list grows: 1, 3, then 5 messages",
       hint=SAVE + " The question, the tool request and the result must stay in the list.")
def list_grows(task):
    task.ask("Where is A17?", "sam-1")
    task.ask("And who signed for it?", "sam-1")
    equal([len(talk) for talk in task.llm.seen], [1, 3, 5], "the number of messages in each call")


@check("Ana never hears about Sam's lamp",
       hint="TODO 3: use the session_id that ask() was given.")
def two_customers(task):
    task.ask("Where is A17?", "sam-1")
    equal(task.ask("Hi, where is my lamp?", "ana-1"), "What is your order number?", "Stella's answer to Ana")
    equal(task.ask("And who signed for it?", "sam-1"), "It was signed for by a neighbor.")
