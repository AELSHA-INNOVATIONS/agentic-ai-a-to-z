# Lesson 3: How did the model learn?

- **You will build:** the learning step of a tiny next-word model, and a test of what a correction in a chat changes.
- **Time:** 15 minutes
- **You need:** lesson 2 (a model gives each next word a chance).

Sam tells Stella, the AI agent of a small lamp shop, that returns take thirty days, not fourteen. She says sorry. Tomorrow,
in a new chat, what will she say? You build a model that is small enough to look inside.

## Steps

1. Run `start.py`. The chance stays at 2%, however long the model trains: the learning line is still missing.
2. **TODO 1:** Write the learning line.
3. **TODO 2:** Count how many numbers the correction changed.
4. **TODO 3:** Put today's fact where a new chat can read it.
5. Run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 3 --run      run your start.py
python check.py 3            check your work
```

## What you should see

When all three TODOs are done:

```
Lesson 3: How did the model learn?

After "within", the chance of the word "fourteen":
   after  0 rounds:   2%   error 3.74
   after  1 rounds:  14%   error 1.93
   after  3 rounds:  67%   error 0.40
   after 10 rounds:  94%   error 0.07
   after 20 rounds:  97%   error 0.03

Sam's chat. Stella says: fourteen days.
Sam: No, thirty days!   Stella: Sorry, thirty days.
Numbers changed by the correction: 0

A new chat without the page says: fourteen
A new chat, as you built it, says:  thirty
```

## Hints

<details><summary>Hint for TODO 1</summary>

The line begins with `model[before][i] +=`. In Python, `True - 0.2` is `0.8`, so you can write `(word == right)` for "right".
</details>

<details><summary>Hint for TODO 2</summary>

`zip(old[word], new[word])` gives pairs of numbers. Add 1 for each pair that differs, for all words.
</details>

## Go further

Add the sentence "you can return it within thirty days" to the list, four times, and train again. Which word wins now?

## What this shows, and what it doesn't

It shows learning by small steps, and that using a model does not change its numbers. It is a toy: it looks at one word
only, and the rule that reads the counter was written by us. Some products save notes from your chats; that is a second
thing beside the model. A maker can also use chats later to train a new model.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. The model is only numbers

```python
def new_model() -> dict:
    """For each word, one number for every word that could come next. All start at zero."""
    return {word: [0.0] * len(WORDS) for word in WORDS}
```

**What it does:** for each word, it keeps one number for every word that could follow. **Why:** learning means that these
numbers move. **Without training:** all numbers are zero, and each next word is equally likely.

### 2. Numbers become chances

```python
def softmax(numbers: list) -> list:
    """Turns any numbers into chances that add up to 1."""
    powers = [math.exp(number) for number in numbers]
    return [power / sum(powers) for power in powers]


def chance(model: dict, before: str, word: str) -> float:
    """How likely is this word after that one?"""
    return softmax(model[before])[WORDS.index(word)]
```

**What it does:** it makes every number positive and divides by the sum. **Why:** chances must add up to 1.
**Without it:** a number like -3 or 7 would not tell you how likely a word is.

### 3. The learning line

```python
    chances = softmax(model[before])                  # the guess, made before we look
    for i, word in enumerate(WORDS):
        # (word == right) is 1 for the right word and 0 for all others. So the right word goes up,
        # and each wrong word goes down, the more the higher its chance was.
        model[before][i] += step * ((word == right) - chances[i])
```

**What it does:** it first guesses, then moves each number: the right word up, the others down. **Why:** a big mistake
gives a big step, a small mistake a small one. The number `step` (0.5) makes all steps bigger or smaller. It is called the
learning rate. **Without it:** the model reads all sentences and stays as it was.

### 4. A chat only reads

```python
    counter = (page + " " + " ".join(messages)).replace(",", " ").replace("!", " ").split()
    if "days" in counter:
        return counter[len(counter) - 1 - counter[::-1].index("days") - 1]    # the word before "days"
    chances = softmax(model["within"])
    return WORDS[chances.index(max(chances))]
```

**What it does:** if the counter says how many days, it takes that; otherwise it asks its numbers. **Why it matters:**
no line here changes the model. **Without the page:** the new chat has only the old numbers, and says fourteen.

### 5. Proof by counting

```python
def changed(old: dict, new: dict) -> int:
    """How many of the model's numbers are different now?"""
    return sum(a != b for word in WORDS for a, b in zip(old[word], new[word]))
```

**What it does:** it compares the numbers before and after. **Why:** "I will remember that" is only text. A count is proof.
**Without a copy made before:** you would compare the model with itself and always get 0.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
