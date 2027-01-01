# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L54 trains: a pass with two names, both need a yes, and the next door gets a smaller pass."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella opens a file only if she may and the person may, and passes on only a smaller pass."
NAMES = "TODO 1: who asks, and who acts? Both names belong on the pass."
BOTH = "TODO 2: two questions at the file, and both need a yes."
SMALLER = "TODO 3: the next door needs its own pass: for one file, one door and a short time."
REFUSED = "I can't open this list for you. Please ask Emily."


@check("The pass carries two names", hint=NAMES)
def names(task):
    claims = task.read_pass(task.make_pass("intern"))
    equal((claims.get("sub"), claims.get("act")), ("intern", "stella"), "(for whom, who acts)")


@check("The intern gets the leave policy, and no salary list", hint=BOTH)
def intern(task):
    equal(task.ask("intern", "leave policy"), task.FILES["leave policy"])
    equal(task.ask("intern", "salary list"), REFUSED)


@check("Emily gets both", hint=NAMES)
def emily(task):
    for name in ("leave policy", "salary list"):
        equal(task.ask("emily", name), task.FILES[name])


@check("The bank account stays closed for Stella, also when Emily asks", hint=BOTH)
def bank(task):
    equal(task.open_file(task.make_pass("emily"), "bank account"), "403")


@check("The next door refuses the first pass", hint=SMALLER)
def first(task):
    equal(task.archive(task.make_pass("emily"), "salary list"), "401")


@check("The next door takes a smaller pass, for one file only", hint=SMALLER)
def smaller(task):
    second = task.exchange(task.make_pass("emily"), "salary list")
    equal(task.archive(second, "salary list"), "Old copy of the salary list.")
    equal(task.archive(second, "leave policy"), "403", "the answer for another file")
    equal(task.exchange(task.make_pass("intern"), "salary list"), None, "the new pass for the intern")
