# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L42 trains: compare one agent and a team on the same cases with the same budget, then decide by the count."""
from shopkit.checks import check, equal

WORKS_NOW = "You can compare one agent with a team, fairly, and decide by the count."


@check("Both builds get the same budget", hint="TODO 1: one number for both.")
def budget(task):
    equal(task.TEAM_BUDGET, task.BUDGET, "the budget of the team")


@check("For Sam's lamp, the team promises two things that don't agree",
       hint="TODO 2: a clash is a case with two or more promises.")
def clashes(task):
    team, one = task.run_case("team", "lamp", "Sam"), task.run_case("one Stella", "lamp", "Sam")
    equal((len(team["promises"]), len(one["promises"])), (2, 1), "promises of team and of one Stella")
    equal(task.count([team, one])["clashes"], 1, "the number of cases with a clash")


@check("The count has solved cases and tokens", hint="TODO 2: sum(...) over the results, three times.")
def counted(task):
    rows = [{"solved": True, "promises": [], "tokens": 5}, {"solved": False, "promises": [], "tokens": 7}]
    equal(task.count(rows), {"solved": 1, "clashes": 0, "tokens": 12})


@check("Each decision follows the table", hint="TODO 3: max(table, key=...) with two values in the key.")
def decide(task):
    found = {}
    for kind, cases in task.CASES.items():
        table = {build: task.count([task.run_case(build, kind, case) for case in cases]) for build in task.BUDGETS}
        found[kind] = task.choose(table)
    equal(found, {"lamp": "one Stella", "suppliers": "team"}, "the decisions")
