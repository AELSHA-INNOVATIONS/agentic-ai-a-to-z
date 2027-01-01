# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L34 trains: count recall, precision and MRR, and repair the part where right pages get lost."""
import sys
from pathlib import Path

from shopkit.checks import check, equal

sys.path.append(str(Path(__file__).resolve().parent))
from shared import AFTER, CAME, FITTING, SHORTLISTS, TRAYS

WORKS_NOW = "You can put a number on the search, and see which part to repair."


@check("Recall of the small example is 4 of 6", hint="TODO 1: came & right are the right pages that came.")
def recall(task):
    equal(task.recall(CAME, FITTING), 4 / 6, "recall")


@check("Precision of the small example is 4 of 5", hint="TODO 2: the same count as recall, another divisor.")
def precision(task):
    equal(task.precision(CAME, FITTING), 4 / 5, "precision")


@check("MRR for places 3, 2 and 1", hint="TODO 3: enumerate(came, 1) gives the place. A list without a hit adds 0.")
def mrr(task):
    lists = [["x", "y", "a"], ["x", "a"], ["a"], ["x"]]
    equal(round(task.mrr(lists[:3], [{"a"}] * 3), 2), 0.61, "MRR")
    equal(task.mrr(lists[3:], [{"a"}]), 0, "MRR without a useful page")


@check("The right page: 48 times on the shortlist, 30 times on the tray", hint="TODO 1: hits() uses your recall.")
def counts(task):
    equal((task.hits(SHORTLISTS), task.hits(TRAYS)), (48, 30), "shortlist and tray")


@check("The chosen repair lifts the tray, the other one hardly does",
       hint="TODO 4: compare the pages that never came with the pages that came but not to the tray.")
def repair(task):
    equal(task.part_to_repair(48, 30), "reranker", "the part to repair today")
    equal(task.part_to_repair(30, 28), "search", "the part to repair if 20 pages never come")
    other = "search" if task.part_to_repair(48, 30) == "reranker" else "reranker"
    equal((task.hits(AFTER["reranker"][1]), task.hits(AFTER[other][1])), (40, 31), "the tray after each repair")
