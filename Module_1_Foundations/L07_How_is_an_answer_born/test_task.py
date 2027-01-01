# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L07 trains: measure where the time goes, reading, thinking or writing, before you repair."""
from shopkit.checks import check, equal

WORKS_NOW = "Your program reads the two clocks and says why an answer was slow."


@check("Clock one is right for all four logs",
       hint='TODO 1: log["first"] - log["sent"].')
def one(task):
    equal([round(task.clock_one(log), 1) for log in task.LOGS.values()], [9.0, 12.5, 0.8, 0.6], "the four first words")


@check("Clock two is right for all four logs",
       hint='TODO 2: log["written"] divided by the seconds from log["first"] to log["last"].')
def two(task):
    equal([round(task.clock_two(log)) for log in task.LOGS.values()], [50, 50, 50, 50], "the four speeds")


@check("Three slow cases get three causes, the fast one gets none",
       hint='TODO 3: first ask whether it was slow. Then max(times, key=times.get) gives the longest part.')
def causes(task):
    equal([task.diagnose(log) for log in task.LOGS.values()], ["reading", "thinking", "writing", "none"],
          "the four causes")


@check("Each slow case gets the repair that saves most",
       hint="TODO 4: max(REPAIRS, key=...), and the key returns saved(log, repair).")
def repairs(task):
    logs = task.LOGS
    equal([task.best_repair(logs[n]) for n in ("Sam", "Ana", "Omar")],
          ["shorter page", "less thinking", "shorter answer"], "the three repairs")


@check("For Omar, a shorter page saves under half a second, a shorter answer about five",
       hint="TODO 1 and 2: parts() uses your two clocks. Are both right?")
def omar(task):
    log = task.LOGS["Omar"]
    assert 0 < task.saved(log, "shorter page") < 0.5, "a shorter page should save less than half a second"
    equal(round(task.saved(log, "shorter answer")), 5, "the seconds saved by a shorter answer")
