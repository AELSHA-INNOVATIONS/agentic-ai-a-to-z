# Lesson 4: How does a word become a number?

- **You will build:** a formula for nearness, and a list of neighbors from the rows of our own tiny model.
- **Time:** 15 minutes
- **You need:** lesson 3 (a model is numbers that were learned).

Sam asks Stella, the AI agent of a small lamp shop, for something like a lamp. In the model, each word is a row of 128
numbers. You measure which rows point the same way, and you meet a surprise at "hot".

## Steps

1. Run `start.py`. Each nearness is still 0.00, so the neighbors are only the first words in the file.
2. **TODO 1:** Write the formula for nearness.
3. **TODO 2:** Sort the words, the nearest first.
4. Run the checks, then read the neighbors of "hot" again.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 4 --run      run your start.py
python check.py 4            check your work
```

## What you should see

When both TODOs are done:

```
Lesson 4: How does a word become a number?

20 words, 128 numbers for each. The first four numbers of lamp:
   0.08 -0.11 0.05 -0.13

The three nearest words:
   lamp    -> candle 0.74, torch 0.73, lantern 0.51
   hot     -> cold 0.98, warm 0.45, cake 0.28
   monday  -> friday 0.97, sunday 0.97, tuesday 0.97
   soup    -> stew 0.80, cake 0.73, pie 0.70
   red     -> blue 0.98, warm 0.29, stew 0.17

lamp and monday: -0.03
```

## Hints

<details><summary>Hint for TODO 1</summary>

Top: `sum(x * y for x, y in zip(a, b))`. Bottom: the length of `a` times the length of `b`. A length is
`math.sqrt(sum(x * x for x in a))`.
</details>

<details><summary>Hint for TODO 2</summary>

`sorted(others, key=..., reverse=True)`. The key is a small function: for one word, it returns its nearness.
</details>

## Go further

Print the nearness of "warm" to "hot" and to "cold". Can this one number tell you that two words mean the opposite?

## What this shows, and what it doesn't

It shows that words used in the same places get similar rows, so opposites can stand side by side. The rows come from a toy
model with whole words and a small practice text. A real model has far more tokens, and its rows are only the first step.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The rows come from a file

```python
# The learned rows of 20 words from our own tiny model: 128 numbers for each word.
ROWS = json.loads((Path(__file__).parent / "rows.json").read_text(encoding="utf-8"))
```

**What it does:** it reads 128 learned numbers for each of 20 words. **Why a file:** nobody typed these numbers, they came
out of training. **Without training:** the rows would be random, and near words would mean nothing.

### 2. Nearness

```python
def nearness(a: list, b: list) -> float:
    """1.00 means the same direction, about 0 means nothing in common."""
    # The length of a row is the square root of its numbers multiplied with themselves.
    # We divide by both lengths, so that only the direction counts, not the size of the numbers.
    together = sum(x * y for x, y in zip(a, b))
    lengths = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return together / lengths
```

**What it does:** it compares the directions of two rows. **Why the division:** a long row would win only by its size.
**Without it:** twice the numbers would give twice the nearness, and 1.00 would mean nothing.

### 3. The neighbors

```python
def neighbors(word: str) -> list:
    """All other words, the nearest one first."""
    others = [other for other in ROWS if other != word]
    return sorted(others, key=lambda other: nearness(ROWS[word], ROWS[other]), reverse=True)
```

**What it does:** it puts all other words in order, the nearest first. **Why:** one number says little; the order shows
what belongs together. **Without reverse:** you get the strangers first.

### 4. Why hot stands next to cold

```python
    print("\nThe three nearest words:")
    for word in ("lamp", "hot", "monday", "soup", "red"):
        near = [f"{other} {nearness(ROWS[word], ROWS[other]):.2f}" for other in neighbors(word)[:3]]
        print(f"   {word:7} -> {', '.join(near)}")
```

**What it does:** it prints the three best words with their nearness. **Why read it:** "the soup is hot" and "the soup is
cold" use the same gap. **What nearness is not:** it does not say that two words mean the same.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
