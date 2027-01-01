# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L04 trains: words that are used in the same places get rows that point the same way."""
from shopkit.checks import check, equal

WORKS_NOW = "Your own three lines find the neighbors of a word in a model that learned them."


@check("A row is 1.00 near to itself, also when it is twice as long",
       hint="TODO 1: sum(x * y for x, y in zip(a, b)) is the top. Divide it by both lengths.")
def itself(task):
    lamp = task.ROWS["lamp"]
    equal(round(task.nearness(lamp, lamp), 2), 1.0, "the nearness of lamp to itself")
    equal(round(task.nearness(lamp, [2 * x for x in lamp]), 2), 1.0, "the nearness of lamp to a longer lamp")


@check("Lamp and candle are close, lamp and monday are far apart",
       hint="TODO 1: check both lengths. Each one is math.sqrt of the sum of x * x.")
def close_and_far(task):
    rows = task.ROWS
    assert task.nearness(rows["lamp"], rows["candle"]) > 0.7, "lamp and candle should be over 0.70"
    assert task.nearness(rows["lamp"], rows["monday"]) < 0.25, "lamp and monday should be under 0.25"


@check("The nearest word to hot is cold",
       hint="TODO 2: the key of sorted() is the nearness of ROWS[word] and ROWS[other].")
def opposite(task):
    equal(task.neighbors("hot")[0], "cold", "the nearest word to hot")


@check("Candle and torch are the nearest words to lamp",
       hint="TODO 2: the largest nearness must come first. Did you write reverse=True?")
def lamp(task):
    equal(sorted(task.neighbors("lamp")[:2]), ["candle", "torch"], "the two nearest words to lamp")
    near = [task.nearness(task.ROWS["lamp"], task.ROWS[other]) for other in task.neighbors("lamp")]
    assert any(near) and near == sorted(near, reverse=True), "all words should come from near to far, not only the first two"
