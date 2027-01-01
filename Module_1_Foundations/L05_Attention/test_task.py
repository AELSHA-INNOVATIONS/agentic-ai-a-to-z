# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L05 trains: in a model that writes, each word looks only at itself and at the words before it."""
import numpy as np

from shopkit.checks import check, equal

WORKS_NOW = "Your attention gives shares, and no word can see the words that come after it."


@check("Each row of shares adds up to 1",
       hint="TODO 1: divide by powers.sum(axis=1, keepdims=True), the total of each row.")
def rows(task):
    for cover in (False, True):
        shares, _ = task.attention(task.Q, task.K, task.V, cover)
        equal([round(float(x), 2) for x in shares.sum(axis=1)], [1.0, 1.0, 1.0], "the three row totals")


@check("The word 'it' takes 67 percent from the lamp",
       hint="TODO 1: first np.exp of the sums, then divide by the total of the row.")
def it(task):
    shares, _ = task.attention(task.Q, task.K, task.V, True)
    equal([round(float(x), 2) for x in shares[2]], [0.67, 0.24, 0.09], "the shares of 'it'")


@check("Every share for a later word is exactly 0",
       hint="TODO 2: write -np.inf into sums[...] before softmax is called.")
def zeros(task):
    shares, _ = task.attention(task.Q, task.K, task.V, True)
    equal([float(shares[0][1]), float(shares[0][2]), float(shares[1][2])], [0.0, 0.0, 0.0], "the shares for later words")


@check("A change in a later word changes nothing before it",
       hint="TODO 2: a share of 0 means that the gift of that word is not taken.")
def later(task):
    k, v = task.K.copy(), task.V.copy()
    k[2], v[2] = [2, 2, 2, 2], [5, 5]
    _, before = task.attention(task.Q, task.K, task.V, True)
    _, after = task.attention(task.Q, k, v, True)
    assert np.array_equal(before[:2], after[:2]), "the results of 'lamp' and 'box' changed when only 'it' changed"
