# Lesson 33: Finding the right page

- **You will build:** one search result out of two, one by meaning and one by exact words.
- **Time:** 15 minutes
- **You need:** lesson 32 (search by meaning).

Sam asks about the bulb X200. Its page stands on the shelf, but Stella, the agent of the lamp shop, does not put it first.
She adds two numbers that do not belong together, and old pages take places on her list.

## Steps

1. Run `start.py`. A box label stands at the top, and two lists are shorter than five.
2. **TODO 1:** Join the two lists by place, not by value.
3. **TODO 2:** Take out old pages inside the search, not after it.
4. Run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 33 --run      run your start.py
python check.py 33            check your work
```

## What you should see

When both TODOs are done:

```
Lesson 33: Two lists become one

Sam: Can I dim the bulb X200?

by meaning:
   1. Warm light at home
   2. Warm or cold light?
   3. Choosing warm light
   4. Bulb X200, data page
   5. Evenings with soft light

by words:
   1. Bulb X200, box label
   2. Bulb X200, data page
   3. Returning a bulb
   4. Choosing warm light
   5. Warm or cold light?

joined:
   1. Bulb X200, data page
   2. Warm or cold light?
   3. Choosing warm light
   4. Warm light at home
   5. Bulb X200, box label

Stella reads first: Bulb X200, data page
```

## Hints

<details><summary>Hint for TODO 1</summary>

Keep a dict `points`. Go through both lists, and add `1 / (60 + place)` for each page. A page in both lists gets two parts.
</details>

<details><summary>Hint for TODO 2</summary>

`top(values, names)` searches only the names that you give it. Give it the names for which `valid(name)` is True.
</details>

## Go further

Add a page with a rare product name to `shared.py`. Which of the two searches finds it better with your values?

## What this shows, and what it doesn't

The joining rule and the filter are real. The values of both searches are invented numbers in a table, so no search engine
and no model runs here.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Points for places

```python
def join(by_meaning: list, by_words: list) -> list:
    """One list out of two. Each list holds page names, the best first."""
    points = {}
    for found in (by_meaning, by_words):
        for place, name in enumerate(found, 1):
            # Only the place counts. The two searches measure with different rulers.
            points[name] = points.get(name, 0) + 1 / (60 + place)
    return sorted(points, key=lambda name: -points[name])
```

**What it does:** each list gives a page `1 / (60 + place)` points. **Why places:** 0.83 and 12.4 come from different
scales, so their sum means nothing. **Without it:** the search with the bigger numbers decides alone.
The 60 is a usual choice. It keeps the places close in points, so a page in both lists beats a page that only one list
put first. With 1 instead of 60, one first place (1/2) would beat two fifth places (1/6 each).

### 2. The filter comes before the search

```python
def shortlist(values: dict) -> list:
    """The five best pages of one search that may be used today."""
    # First the filter, then the search: an old page never takes one of the five places.
    return top(values, [name for name in PAGES if valid(name)])
```

**What it does:** only valid pages are searched. **Why inside:** a list has five places. **What would go wrong:** you take
out old pages afterwards, the list gets short, and a good page never gets a place.

### 3. Both together

```python
def stella_finds() -> list:
    """Both searches, then one joined list."""
    return join(shortlist(MEANING), shortlist(WORDS))[:5]
```

**What it does:** two searches, one list. **Why both:** meaning finds other words, and exact words find names such as X200.
**Without it:** one of the two kinds of question fails.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
