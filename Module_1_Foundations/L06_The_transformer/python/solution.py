# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 6: The transformer.   Python only, our solution.

What this file does: You put the parts of our own tiny model together, and it finishes Sam's sentence.
How to run it:       python check.py 6 --run --solution
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # so that Python finds shared.py
from shared import FLOORS, WORDS, look_around, roof, rows, think_alone

RIDDLE = "<end> the lamp does not fit into the box because it is too {} . so sam takes a"


def one_floor(x, floor: int):
    """One floor of the transformer: look around, add, think alone, add."""
    # "Add" keeps what the row already knew, and puts something new on top of it.
    x = x + look_around(x, floor)
    x = x + think_alone(x, floor)          # it thinks about what it has just heard
    return x


def climb(x):
    """All floors, one after the other."""
    # What leaves one floor is what enters the next one: the same kind of rows.
    for floor in range(FLOORS):
        x = one_floor(x, floor)
    return x


def guesses(sentence: str, how_many: int = 2) -> list:
    """The most likely next words, with their chances."""
    chances = roof(climb(rows(sentence)))
    best = chances.argsort()[::-1][:how_many]
    return [(WORDS[i], float(chances[i])) for i in best]


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 6: The transformer")
    for word in ("big", "small"):
        sentence = RIDDLE.format(word)
        print(f"\n...because it is too {word} . so sam takes a")
        for guess, chance in guesses(sentence):
            print(f"   {guess:10} {chance:6.1%}")
        size = guesses(sentence)[0][0]
        print(f"   and after that: {guesses(sentence + ' ' + size)[0][0]}")


if __name__ == "__main__":
    main()
