# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L47 trains: take a protocol only when both sides exist, and write down what would change the answer."""
import sys
from pathlib import Path

from shopkit.checks import check, equal

sys.path.append(str(Path(__file__).resolve().parent))
from shared import RIGHT_PARTNER

WORKS_NOW = "You can answer a list of protocols with one page: what now, what later, and why."


@check("Each protocol has the right partner", hint="TODO 1: ask who stands on the other side.")
def partners(task):
    equal({name: row[0] for name, row in task.PAGE.items()}, RIGHT_PARTNER, "the partners")


@check("MCP and A2A are taken today, and nothing else", hint="TODO 1: take only what has both sides.")
def today(task):
    equal([name for name, row in task.PAGE.items() if row[2] == "today"], ["MCP", "A2A"], "taken today")


@check("Each other protocol has the event that would change the answer", hint='TODO 1: "when ..." in the third box.')
def events(task):
    equal(task.against_the_facts(task.PAGE), [], "the problems on the page")


@check("Your own page has two rows or more, and no choice without a partner",
       hint='TODO 2: a row with "today" needs True in the second box.')
def own(task):
    assert len(task.MY_PAGE) >= 2, "your page needs at least two rows"
    assert set(task.MY_PAGE) <= set(RIGHT_PARTNER), "use the six protocol names"
    equal(task.no_partner(task.MY_PAGE), [], "choices without a partner")
