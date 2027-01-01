# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Fifty test questions with one right page each. All invented, built by plain rules so that you can read them."""

NUMBERS = range(1, 51)
RIGHT = [{f"page {n}"} for n in NUMBERS]


def found(n: int, size: int, hit: bool, place: int) -> list:
    """A result list for question n: other pages, and the right one in this place if it was found."""
    pages = [f"other {n}-{i}" for i in range(size)]
    if hit:
        pages[place] = f"page {n}"
    return pages


# Today: two right pages never come (49, 50). 18 come, but only to the shortlist (31 to 48).
SHORTLISTS = [found(n, 20, n <= 48, 9) for n in NUMBERS]
TRAYS = [found(n, 5, n <= 30, n % 3) for n in NUMBERS]

# Two repairs that Emily could pay for, each measured once: (shortlists, trays)
AFTER = {
    "search": ([found(n, 20, True, 9) for n in NUMBERS],
               [found(n, 5, n <= 30 or n == 49, n % 3) for n in NUMBERS]),
    "reranker": (SHORTLISTS,
                 [found(n, 5, n <= 28 or 31 <= n <= 42, n % 3) for n in NUMBERS]),
}

# The small example of the video: five pages came, four of them are useful, and six useful ones exist.
CAME = ["a", "b", "c", "d", "x"]
FITTING = {"a", "b", "c", "d", "e", "f"}
