# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L35 trains: grade against the customer's own question, search with other words, stop after three tries."""
import sys
from pathlib import Path

from shopkit.checks import check, equal

sys.path.append(str(Path(__file__).resolve().parent))
from shared import BULB, SAUNA

WORKS_NOW = "Stella tries other words, keeps Sam's question, and says when she finds nothing."


def shared():
    """The shared file that the task has just loaded."""
    return sys.modules["shared"]


@check("The grader gets Sam's question word for word",
       hint="TODO 1: call enough(asked, pages). The words of the search are not the question.")
def same_question(task):
    task.ask(BULB)
    equal(sorted({question for question, _ in shared().GRADES}), [BULB], "the questions that were graded")


@check("The search tries again, and the answer names the warranty page",
       hint="TODO 2: a result with next = again tells the model to try other words.")
def again(task):
    answer = task.ask(BULB)
    equal(shared().SEARCHES, ["dead bulb", "broken bulb help", "LED warranty period"], "the searches")
    equal(answer, "LED warranty period: 2 years from the day of purchase. (warranty, page 7)")


@check("The sauna question ends after 3 searches, honestly",
       hint="TODO 3: the stop must come before the 'again', and only when tries has reached LIMIT.")
def limit(task):
    answer = task.ask(SAUNA)
    equal(len(shared().SEARCHES), 3, "the number of searches")
    equal(answer, "I found nothing about a sauna in our pages.")
