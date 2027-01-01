# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 5: Attention.   Python only, your task: TODO 1 to 2.

What this file does: Three words look at each other with attention, and you stop them from looking ahead.
How to run it:       python check.py 5 --run
How to check it:     python check.py 5
"""
import numpy as np

# "... the lamp ... the box ... it ...": three words, with numbers that we made up by hand.
# The places in a row of Q and K: is a thing / stands near the front / can hold something / points to a word
WORDS = ["lamp", "box", "it"]
Q = np.array([[0, 0, 2, 0], [0, 2, 0, 0], [2, 2, 0, 0]])   # what each word asks
K = np.array([[1, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 1]])   # the label that each word carries
V = np.array([[1, 0], [0, 1], [0, 0]])                     # the gift that each word gives


def softmax(sums: np.ndarray) -> np.ndarray:
    """Turns each row of sums into shares that add up to 1."""
    # TODO 1: Return e to the power of each sum (np.exp), divided by the total of its row.
    return sums


def attention(q, k, v, cover=False):
    """Returns the shares, and what each word takes from the words that it looks at."""
    sums = q @ k.T / np.sqrt(k.shape[1])          # one sum for each pair: does the label fit the question?
    if cover:
        # TODO 2: A word must not see the words after it. Set their sums to -np.inf before softmax.
        #         np.triu_indices(len(sums), 1) gives these places: every pair of a word and a later word.
        pass
    shares = softmax(sums)
    return shares, shares @ v


def table(shares: np.ndarray):
    """Prints who looks at whom: one row for each word that looks."""
    print("          " + "".join(f"{word:>7}" for word in WORDS))
    for word, row in zip(WORDS, shares):
        print(f"   {word:7}" + "".join(f"{share:7.2f}" for share in row))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 5: Attention")
    for cover, name in ((False, "Every word may look at every word:"), (True, "The future is covered:")):
        shares, result = attention(Q, K, V, cover)
        print(f"\n{name}")
        table(shares)
    print(f"\n'it' takes {shares[2][0]:.0%} from the lamp. Its result: {result[2].round(2)}")


if __name__ == "__main__":
    main()
