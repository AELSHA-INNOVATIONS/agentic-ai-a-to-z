# Lesson 6: The transformer

- **You will build:** a two-floor transformer from finished parts, with the learned numbers of our own tiny model.
- **Time:** 20 minutes
- **You need:** lessons 4 and 5 (rows, and attention with a cover). `numpy` must be installed.

"The lamp does not fit into the box because it is too big. So Sam takes a..." Stella, the AI agent of a small lamp shop,
should know the next word. All parts and all numbers are there. You only put them in the right order.

## Steps

1. Run `start.py`. The same learned numbers, and the answer does not fit.
2. **TODO 1:** Build one floor: add what looking around brings, then add what thinking alone brings.
3. **TODO 2:** Go through all floors.
4. Run the checks, and read the two answers.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python and `numpy`, so it is the same for both paths.
The finished parts are in `shared.py`, and the learned numbers in `model.npz`, both in the folder above your file.
Type this in the main folder of the repository:

```
python check.py 6 --run      run your start.py
python check.py 6            check your work
```

## What you should see

When both TODOs are done:

```
Lesson 6: The transformer

...because it is too big . so sam takes a
   smaller     99.6%
   bigger       0.3%
   and after that: lamp

...because it is too small . so sam takes a
   bigger      99.7%
   smaller      0.2%
   and after that: box
```

## Hints

<details><summary>Hint for TODO 1</summary>

`look_around` and `think_alone` only return what is new. You write `x = x + ...` twice, one after the other.
</details>

<details><summary>Hint for TODO 2</summary>

A `for` loop over `range(FLOORS)`, with one line inside: give `x` to `one_floor` and keep the result in `x`.
</details>

## Go further

Ask it about a bag and a spoon instead of a box and a lamp. Then ask about an onion. Does it still pick the right word?

## What this shows, and what it doesn't

It shows that a transformer is one kind of floor, repeated. This one has 241 whole words and has read only our practice
text, so it knows the riddle from there. It shows the parts, not how good a real model is.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. One floor

```python
def one_floor(x, floor: int):
    """One floor of the transformer: look around, add, think alone, add."""
    # "Add" keeps what the row already knew, and puts something new on top of it.
    x = x + look_around(x, floor)
    x = x + think_alone(x, floor)          # it thinks about what it has just heard
    return x
```

**What it does:** `look_around` is the attention of lesson 5: each word takes something from the words before it.
`think_alone` then works on each word by itself. **Why add:** the row
keeps what it had. **Without the additions:** every step throws away the word it started with.

### 2. All floors

```python
def climb(x):
    """All floors, one after the other."""
    # What leaves one floor is what enters the next one: the same kind of rows.
    for floor in range(FLOORS):
        x = one_floor(x, floor)
    return x
```

**What it does:** it sends the rows through floor 1 and then floor 2. **Why the same function:** both floors work alike,
only their numbers differ. **With one floor only:** half of the learned numbers are never used.

### 3. From rows to a word

```python
def guesses(sentence: str, how_many: int = 2) -> list:
    """The most likely next words, with their chances."""
    chances = roof(climb(rows(sentence)))
    best = chances.argsort()[::-1][:how_many]
    return [(WORDS[i], float(chances[i])) for i in best]
```

**What it does:** it makes rows, climbs, and reads a chance for each word from the last row: `roof` turns 128 numbers into one
chance for each word, as `softmax` did in lesson 3. **Why the last row:** the next
word follows the last one. **Without the roof:** you would have 128 numbers, not a word.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
