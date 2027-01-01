# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L06 trains: a floor is look around, add, think alone, add; a transformer repeats the floor."""
import numpy as np

from shopkit.checks import check, equal

WORKS_NOW = "Your two floors turn learned numbers into the right answer to Sam's riddle."


@check("One floor is: row, plus looking around, plus thinking alone",
       hint="TODO 1: x = x + look_around(x, floor), and then the same with think_alone and the new x.")
def floor(task):
    x = task.rows("sam takes a lamp")
    seen = x + task.look_around(x, 1)
    assert np.allclose(task.one_floor(x, 1), seen + task.think_alone(seen, 1)), "one_floor() gives other numbers"


@check("The rows go through both floors",
       hint="TODO 2: for floor in range(FLOORS): give x to one_floor, and keep what comes back.")
def both(task):
    x = task.rows("sam takes a lamp")
    assert np.allclose(task.climb(x), task.one_floor(task.one_floor(x, 0), 1)), "climb() does not use both floors"


@check('After "too big" the first choice is "smaller", with more than 99 percent',
       hint="TODO 1 and 2: both additions and both floors are needed.")
def big(task):
    word, chance = task.guesses(task.RIDDLE.format("big"))[0]
    equal(word, "smaller", "the first choice")
    assert chance > 0.99, f"the chance is only {chance:.0%}"


@check('After "too small" the first choice is "bigger", with more than 99 percent',
       hint="TODO 1 and 2: both additions and both floors are needed.")
def small(task):
    word, chance = task.guesses(task.RIDDLE.format("small"))[0]
    equal(word, "bigger", "the first choice")
    assert chance > 0.99, f"the chance is only {chance:.0%}"
