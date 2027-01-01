# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L44 trains: divide the sources without overlap, keep one field per helper, and name what is missing."""
import sys
from pathlib import Path

from shopkit.checks import check, equal

sys.path.append(str(Path(__file__).resolve().parent))
from shared import PRICES, SOURCES

WORKS_NOW = "Your research desk reads each source once and admits what is missing."


@check("Each of the twenty sources stands on exactly one work order", hint="TODO 1: three lists that do not overlap.")
def orders(task):
    given = [source for sources in task.ORDERS.values() for source in sources]
    equal(sorted(given), sorted(SOURCES), "the sources on the work orders")


@check("The report holds the findings of both helpers that worked",
       hint="TODO 2: three helpers, three fields. TODO 1: and the right sources for each.")
def fields(task):
    report = task.research()
    for source in ("test report 8", "safety page 6"):
        assert f"({source}, 2026-" in report, f"no line with source and date for {source}"


@check("The sources of the failed helper are named as missing, and no price is invented",
       hint="TODO 3: compare SOURCES with the lines that you have.")
def missing(task):
    last = task.research().splitlines()[-1]
    equal(last, f"6 of 20 sources missing: {', '.join(PRICES)}", "the last line")
    assert "dollar" not in task.research(), "a price has appeared"
