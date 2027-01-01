# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L41 trains: plan the search: the exact day, every promise of that day, the right sender, or what is missing."""
import sys
from pathlib import Path

from shopkit.checks import check, equal

sys.path.append(str(Path(__file__).resolve().parent))
from shared import ANA, QUESTION

WORKS_NOW = "Stella finds the letter that still protects Ana, and shows both sources."


@check("No row in the table: she names the missing part and gives no date",
       hint="TODO 1: ask the table with the email of the login.")
def missing(task):
    answer = task.ask("new@example.com", QUESTION)
    equal(answer, "I cannot say yet: the day of purchase is missing in the customer table.")


@check("Both promises of that day are read, and no bill of a stranger",
       hint="TODO 2: two conditions, who may see it and whether it was valid on the day.")
def both(task):
    names = [page["page"] for page in task.promises(ANA, "2019-05-14")]
    assert "letter January 2019" in names and "catalog 2018" in names, f"the pages are {names}"
    assert "bill of a stranger" not in names and "catalog 2015" not in names, f"the pages are {names}"


@check("A company with another number does not count", hint="TODO 3: look at the number, not at the name.")
def sender(task):
    equal([task.same_company(page) for page in task.PAGES[:5]], [True, True, True, True, False], "same company")


@check("Covered until 14 May 2029, with the table and the letter",
       hint="TODO 4: max(..., key=..., default=None) over the pages that fit this lamp.")
def covered(task):
    equal(task.ask(ANA, QUESTION),
          "Covered until 14 May 2029. Sources: customer table (bought 14 May 2019), letter January 2019.")
