# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The finished parts of our own tiny model. Read them; you don't need to change them.

A toy with whole words as tokens: 241 words, 128 numbers for each word, 4 heads, 2 floors.
The numbers in model.npz were learned from a small practice text that we wrote.
"""
from pathlib import Path

import numpy as np

with np.load(Path(__file__).parent / "model.npz") as file:
    N = {name: file[name].astype(np.float32) for name in file.files if name != "words"}
    WORDS = [str(word) for word in file["words"]]
FLOORS, HEADS = 2, 4


def norm(x, stretch, shift):
    """Brings the numbers of each row back to a normal size."""
    spread = np.sqrt(x.var(-1, keepdims=True) + 1e-5)
    return (x - x.mean(-1, keepdims=True)) / spread * stretch + shift


def softmax(x):
    """Turns each row of sums into shares that add up to 1."""
    x = np.exp(x - x.max(-1, keepdims=True))
    return x / x.sum(-1, keepdims=True)


def rows(sentence: str) -> np.ndarray:
    """One row for each word: the row of the word plus the row of its place."""
    ids = [WORDS.index(word) for word in sentence.split()]
    return N["tok"][ids] + N["pos"][:len(ids)]


def look_around(x, floor: int) -> np.ndarray:
    """Attention: what each word takes from the words before it. It is not added yet."""
    y = norm(x, N[f"{floor}g1"], N[f"{floor}s1"])
    q, k, v = (np.split(y @ N[f"{floor}{name}"], HEADS, axis=1) for name in "qkv")
    cover = np.triu(np.full((len(x), len(x)), -1e9, np.float32), 1)        # nobody looks ahead
    heads = [softmax(q[h] @ k[h].T / np.sqrt(q[h].shape[1]) + cover) @ v[h] for h in range(HEADS)]
    return np.concatenate(heads, axis=1) @ N[f"{floor}o"]


def think_alone(x, floor: int) -> np.ndarray:
    """Each word on its own goes through a small network. It is not added yet."""
    y = norm(x, N[f"{floor}g2"], N[f"{floor}s2"])
    return np.maximum(y @ N[f"{floor}a"] + N[f"{floor}ab"], 0) @ N[f"{floor}b"] + N[f"{floor}bb"]


def roof(x) -> np.ndarray:
    """From the last row to a chance for each of the words that can come next."""
    return softmax(norm(x[-1], N["gn"], N["bn"]) @ N["tok"].T)
