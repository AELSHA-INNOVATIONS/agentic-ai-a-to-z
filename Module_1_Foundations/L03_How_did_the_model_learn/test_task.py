# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L03 trains: learning changes numbers a little; a correction in a chat changes none of them."""
import copy
import math

from shopkit.checks import check, equal

WORKS_NOW = "Your tiny model learns from sentences, and you know what a chat does not change."


@check("One lesson makes the right word more likely",
       hint="TODO 1: (word == right) - chances[i] is positive for one word only. Add step times that.")
def one_step(task):
    model = task.new_model()
    before = task.chance(model, "within", "fourteen")
    task.learn(model, "within", "fourteen")
    assert task.chance(model, "within", "fourteen") > before, "the chance of the right word did not rise"
    assert task.chance(model, "within", "bulb") < before, "the chance of a wrong word did not fall"


@check("After training, the chance is over 90 percent and the error is small",
       hint="TODO 1: the step must change model[before][i], inside the loop over all words.")
def training(task):
    model = task.new_model()
    task.train(model)
    right = task.chance(model, "within", "fourteen")
    assert right > 0.9, f'after "within", the chance of "fourteen" is only {right:.0%}'
    assert -math.log(right) < 0.2, "the error is still big"


@check("You can see that the correction changed 0 numbers",
       hint="TODO 2: go through all words, and through both lists of numbers side by side with zip().")
def correction(task):
    model = task.new_model()
    task.train(model, 3)
    old = copy.deepcopy(model)
    task.chat(model, ["No, thirty days!"])
    equal(task.changed(old, model), 0, "the number of changed numbers")
    other = copy.deepcopy(old)
    task.learn(other, "within", "thirty")
    assert task.changed(old, other) > 0, "a real lesson changes numbers, but changed() counts none"


@check("A new chat is wrong without the page, and right with it",
       hint="TODO 3: the page is in PAGE. Give it to the new chat.")
def page(task):
    model = task.new_model()
    task.train(model)
    equal(task.chat(model, []), "fourteen", "the answer without the page")
    equal(task.new_chat(model), "thirty", "the answer of your new chat")
