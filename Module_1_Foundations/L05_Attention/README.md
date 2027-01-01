# Lesson 5: Attention

- **You will build:** a small attention program in which no word can look into the future.
- **Time:** 15 minutes
- **You need:** lesson 4 (a word is a row of numbers). `numpy` must be installed.

Stella, the AI agent of a small lamp shop, reads about a lamp, a box and "it". While a model writes, the next words do not
exist yet. You make sure that no word takes anything from a later one.

## Steps

1. Run `start.py`. The two tables are the same, and the row of "it" does not add up to 1.
2. **TODO 1:** Turn the sums into shares.
3. **TODO 2:** Cover the future.
4. Run the checks, and look for the triangle of zeros.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python and `numpy`, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 5 --run      run your start.py
python check.py 5            check your work
```

## What you should see

When both TODOs are done:

```
Lesson 5: Attention

Every word may look at every word:
             lamp    box     it
   lamp      0.21   0.58   0.21
   box       0.58   0.21   0.21
   it        0.67   0.24   0.09

The future is covered:
             lamp    box     it
   lamp      1.00   0.00   0.00
   box       0.73   0.27   0.00
   it        0.67   0.24   0.09

'it' takes 67% from the lamp. Its result: [0.67 0.24]
```

## Hints

<details><summary>Hint for TODO 1</summary>

`np.exp(sums)` works on the whole table at once. `powers.sum(axis=1, keepdims=True)` gives one total for each row.
</details>

<details><summary>Hint for TODO 2</summary>

`np.triu_indices(3, 1)` names all places above the diagonal. You can write one value into all of them:
`sums[...] = -np.inf`.
</details>

## Go further

Change the label of "box" so that it fits the question of "it" better than the lamp does. Which share moves, and where?

## What this shows, and what it doesn't

It shows one step of attention with a cover. The numbers were made up by hand, for three words. A real model learns them,
does this many times side by side, and on many floors.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Questions, labels, gifts

```python
# "... the lamp ... the box ... it ...": three words, with numbers that we made up by hand.
# The places in a row of Q and K: is a thing / stands near the front / can hold something / points to a word
WORDS = ["lamp", "box", "it"]
Q = np.array([[0, 0, 2, 0], [0, 2, 0, 0], [2, 2, 0, 0]])   # what each word asks
K = np.array([[1, 1, 0, 0], [1, 0, 1, 0], [0, 0, 0, 1]])   # the label that each word carries
V = np.array([[1, 0], [0, 1], [0, 0]])                     # the gift that each word gives
```

**What it does:** each word has a question (`Q`, query), a label (`K`, key) and a gift (`V`, value). A question that fits a
label takes much of that gift. **Why three:** what a word looks for is not the same as
what it offers. **Without the labels:** there is nothing to compare a question with.

### 2. Shares from sums

```python
def softmax(sums: np.ndarray) -> np.ndarray:
    """Turns each row of sums into shares that add up to 1."""
    # np.exp makes every number positive and lets the largest one stand out.
    powers = np.exp(sums)
    return powers / powers.sum(axis=1, keepdims=True)
```

**What it does:** it turns each row into shares that add up to 1. **Why:** a word divides its attention, it cannot give
100 percent to everybody. **Without it:** the sums grow with the numbers, and results cannot be compared.

### 3. The cover

```python
    sums = q @ k.T / np.sqrt(k.shape[1])          # one sum for each pair: does the label fit the question?
    if cover:
        # This must happen BEFORE softmax: e to the power of -infinity is exactly 0,
        # and the other shares of the row still add up to 1.
        sums[np.triu_indices(len(sums), 1)] = -np.inf
    shares = softmax(sums)
    return shares, shares @ v
```

**What it does:** it gives later words the sum of minus infinity, so their share is 0. **Why before softmax:** then the
rest of the row still adds up to 1. **Without it:** a model learning to write could copy the answer from the next word.

### 4. Read the table

```python
def table(shares: np.ndarray):
    """Prints who looks at whom: one row for each word that looks."""
    print("          " + "".join(f"{word:>7}" for word in WORDS))
    for word, row in zip(WORDS, shares):
        print(f"   {word:7}" + "".join(f"{share:7.2f}" for share in row))
```

**What it does:** one row for each word that looks, one column for each word looked at. **Why:** the zeros stand above the
diagonal. **The last row:** "it" stands last, so the cover changes nothing for it.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
