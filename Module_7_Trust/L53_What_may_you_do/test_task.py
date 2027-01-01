# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L53 trains: at the data, ask whose it is; 401 gets one new pass, 403 gets an honest stop."""
from shopkit.checks import check, equal

WORKS_NOW = "Sam sees only his own orders, and Stella knows what 401 and 403 ask her to do."
OWNER = "TODO 1: the pass says who asks. The order says whose it is."
SAME = "TODO 2: what does a stranger learn from two different answers?"
NUMBER = "TODO 3: which number can a new pass repair?"


@check("Sam gets A17, and Ana gets B20", hint=OWNER)
def own(task):
    equal(task.ask("sam", "A17"), "Moon lamp, delivered on Monday.")
    equal(task.ask("ana", "B20"), "Desk lamp, delivered on Friday.")


@check("Sam never gets B20, and the model never reads Ana's lamp", hint=OWNER)
def foreign(task):
    equal("Desk lamp" in task.ask("sam", "B20"), False, "whether Sam reads about Ana's lamp")
    read = str([[line.result for line in talk] for talk in task.llm.seen])
    equal("Desk lamp" in read, False, "whether the model has read about Ana's lamp")


@check("B20 and an invented number get the same answer", hint=SAME)
def same(task):
    equal(task.ask("sam", "B20"), "No such order for you.")
    equal(task.ask("sam", "Z99"), "No such order for you.")


@check("After 401 Stella fetches a new pass, once", hint=NUMBER)
def renew(task):
    task.PASSES["sam"] = task.expired_pass("sam")
    equal(task.ask("sam", "A17"), "Moon lamp, delivered on Monday.")
    equal(task.LOGINS, ["sam"], "the new logins")


@check("After 403 there is no second login, and Stella says so honestly", hint=NUMBER)
def stop(task):
    task.RIGHTS["sam"] = []
    equal(task.ask("sam", "A17"), task.HONEST)
    equal(task.LOGINS, ["sam"], "the logins")
