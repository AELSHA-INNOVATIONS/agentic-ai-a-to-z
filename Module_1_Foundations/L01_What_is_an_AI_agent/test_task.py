# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L01 trains: if you can write the steps down in advance, plain code does the job without a model."""
from shopkit.checks import check, equal

WORKS_NOW = "Five customers get the right answer about their order, with 0 model calls."


@check("The workflow gives the same five answers as the agent",
       hint="TODO 1: found[0] is the number. Which tool looks it up, and which function makes the sentence?")
def same_answers(task):
    for question in task.QUESTIONS:
        equal(task.workflow(question), task.agent(question), f"the answer to {question!r}")


@check("And it needs 0 model calls for them",
       hint="TODO 1: don't call agent(...) or model(...). Your code takes both steps itself.")
def no_calls(task):
    task.CALLS.clear()
    answers = [task.workflow(question) for question in task.QUESTIONS]
    assert all(answers), "workflow() still gives no answer"
    equal(len(task.CALLS), 0, "the number of model calls")


@check("An unknown number gets a question back, not an invented answer",
       hint="TODO 1: give the record to sentence(...). It knows what to say about a missing order.")
def unknown(task):
    equal(task.workflow("Where is Z99?"), "I can't find order Z99. Can you check the number?")


@check("The two jobs with known steps are workflows",
       hint="TODO 2: can you write all the steps down before the job starts? Then it is no agent.")
def fixed_paths(task):
    equal([task.DECISIONS[0], task.DECISIONS[2]], ["workflow", "workflow"], "the choice for jobs 1 and 3")


@check("The two jobs where each result changes the next step are for an agent",
       hint="TODO 2: in two jobs nobody knows the next step before he has seen the last result.")
def open_paths(task):
    equal([task.DECISIONS[1], task.DECISIONS[3]], ["agent", "agent"], "the choice for jobs 2 and 4")
