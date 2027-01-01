# Lesson 34: How good is the search?

- **You will build:** recall, precision and MRR in a few lines, and a choice of what to repair.
- **Time:** 20 minutes
- **You need:** lesson 33 (two searches and a shortlist).

Emily, the owner of the lamp shop, asks: is our search good? She has fifty questions with one right page each. The search
brings a shortlist of 20 pages, and a reranker puts 5 of them on the tray that Stella reads.

## Steps

1. Run `start.py`. Every number says 1.00 and every page arrives. That cannot be true.
2. **TODO 1:** Write recall.
3. **TODO 2:** Write precision.
4. **TODO 3:** Write MRR (mean reciprocal rank: how early the first right page comes, on average).
5. **TODO 4:** Choose the part to repair. Then run the checks.

## How to run it

Your file is `python/start.py` in this folder. It needs only Python, so it is the same for both paths.
Type this in the main folder of the repository:

```
python check.py 34 --run      run your start.py
python check.py 34            check your work
```

## What you should see

When all four TODOs are done:

```
Lesson 34: A number for the search

The small example: precision 0.80, recall 0.67

Today: shortlist 48 of 50, tray 30 of 50. MRR 0.37
Never came: 2. Came, but did not reach the tray: 18.

Repair the reranker. After the change: shortlist 48 of 50, tray 40 of 50.
```

## Hints

<details><summary>Hint for TODO 1 and 2</summary>

`set(came) & right` holds the pages that are in both. Recall divides by the right pages, precision by the pages that came. Both are a share: 1 of 2 is 0.5.
</details>

<details><summary>Hint for TODO 4</summary>

Two numbers: pages that never came (50 minus the shortlist), and pages lost on the way (shortlist minus tray).
</details>

## Go further

Make a third repair in `shared.py` that lifts both lists. Which numbers move?

## What this shows, and what it doesn't

The measures are the real ones. The fifty questions and the results of both repairs are invented, so the numbers say
nothing about any real search or reranker.

## The code, explained

<details><summary>Spoiler: try it yourself first.</summary>

### 1. Recall and precision

```python
def recall(came: list, right: set) -> float:
    """Of the right pages, which share came?"""
    return len(set(came) & right) / len(right)
```

**What it does:** the share of the right pages that came. **Why:** a search never shows you what it missed. You need a list
of right pages for that. **Without it:** a short, clean result list looks perfect.
**Precision** asks the other way round: of the pages that came, which share is right? Here you divide by `len(came)`.
The code calls a right page "useful" in some places. It means the same.

### 2. How early

```python
def mrr(lists: list, rights: list) -> float:
    """How early does the first useful page come? 1.0 means: always in place 1."""
    total = 0.0
    for came, right in zip(lists, rights):
        # Only the first useful page counts, so we stop at it.
        total += next((1 / place for place, page in enumerate(came, 1) if page in right), 0)
    return total / len(lists)
```

**What it does:** place 1 gives 1, place 2 gives a half. **Why:** a model reads a few pages, so early places matter.
**Without it:** two searches look equal although one puts the right page last.

### 3. Where the pages get lost

```python
def part_to_repair(shortlist_hits: int, tray_hits: int, total: int = 50) -> str:
    """Where do more right pages get lost: in the search, or between shortlist and tray?"""
    never_came = total - shortlist_hits
    came_too_low = shortlist_hits - tray_hits
    return "search" if never_came > came_too_low else "reranker"
```

**What it does:** it compares two losses. **Why:** a reranker can only sort what the search brought. **What would go
wrong:** you pay for a better search, and the 18 pages still never reach the tray.
</details>

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../README.md)</sub>
