# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L64 trains: a checkpoint alone can still pay twice; save each step, and give the wish one key."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella goes on at step 14 after a power cut, and Sam gets his 40 dollars exactly once."


@check("Although step 14 runs twice, the bank pays 40 dollars once",
       hint="TODO 1: the key must be the same in both programs, so it must come from our book on disk.")
def once(task):
    result = task.evening()
    equal(sum(step == "step14" for worker in result["ran"] for step in worker), 2, "how often step 14 ran")
    equal(result["paid"], [40], "the payments in the bank's book")


@check("After the power cut, the 13 finished steps are still on disk",
       hint="TODO 2: what a program keeps in its memory is gone with the program.")
def saved(task):
    equal(task.evening(workers=1)["saved"], 13, "the number of saved steps")


@check("Worker two does not begin at step 1, but at step 14",
       hint="TODO 2 and 3: the steps must be on disk, and both workers must ask for the same case.")
def goes_on(task):
    two = task.evening()["ran"][1]
    equal((two[0], two[-1]), ("step14", "step20"), "(first, last) step of worker two")


@check("Without the key there are two payments, also with saved steps",
       hint="This shows the mistake on purpose: NO_KEY gives each program its own key.")
def without(task):
    equal(task.evening(NO_KEY="1")["paid"], [40, 40], "the payments without a shared key")
