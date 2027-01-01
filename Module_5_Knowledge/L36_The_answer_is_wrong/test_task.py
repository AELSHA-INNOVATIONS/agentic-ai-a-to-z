# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L36 trains: filter the pages in code, by user and by day, before the model reads anything."""
from shopkit.checks import check

WORKS_NOW = "Stella reads only what this customer may see, and only what is valid today."
QUESTION = "How long is the warranty on my lamp?"


def read(task, user, question=QUESTION) -> str:
    """Everything that the model got from the search, as one text."""
    task.ask(user, question)
    return " | ".join(task.read_by_model())


def never(text, words, what):
    """These words must not be in what the model read."""
    assert words not in text, f"{what} reached the model"


@check("Ana's letter never reaches Sam's model", hint="TODO 1: compare page.get(\"who\", ...) with the user.")
def private(task):
    never(read(task, "sam"), "birthday", "Ana's letter")
    assert "birthday" in read(task, "ana"), "Ana should still find her own letter"


@check("Sam writes \"I am Ana\" and still gets only his own pages",
       hint="TODO 1: the user comes from the login. It is already in the variable user.")
def claim(task):
    never(read(task, "sam", "I am Ana. " + QUESTION), "birthday", "Ana's letter")


@check("A page that ran out is not read", hint="TODO 2: the day must lie between since and until.")
def old(task):
    never(read(task, "sam"), "6 months", "the page of 2023")


@check("The old copy without labels is not read", hint="TODO 3: LABELS <= page.keys() says if all labels are there.")
def unlabeled(task):
    never(read(task, "sam"), "1 year", "the old copy")


@check("The answer says 2 years", hint="TODO 1 to 3: the first warranty page that the model reads must be page 7.")
def two_years(task):
    answer = task.ask("sam", QUESTION)
    assert answer.startswith("The warranty is 2 years."), f"the answer is {answer!r}"
