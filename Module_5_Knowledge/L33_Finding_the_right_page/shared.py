# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Twelve invented pages about bulbs, and what two finished searches think of them."""

TODAY = "2026-10-20"
QUESTION = "Can I dim the bulb X200?"

# name: (valid until, value by meaning, value by exact words)
PAGES = {
    "Bulb X200, data page": ("9999-12-31", 0.83, 12.4),
    "Bulb X200, box label": ("9999-12-31", 0.30, 13.0),
    "Warm light at home": ("9999-12-31", 0.91, 0.0),
    "Warm or cold light?": ("9999-12-31", 0.88, 2.2),
    "Choosing warm light": ("9999-12-31", 0.85, 3.1),
    "Evenings with soft light": ("9999-12-31", 0.79, 0.0),
    "Returning a bulb": ("9999-12-31", 0.20, 4.0),
    "Bulb recycling": ("9999-12-31", 0.15, 1.5),
    "Changing a bulb": ("9999-12-31", 0.25, 1.8),
    "Offer: warm light 2024": ("2024-12-31", 0.95, 1.0),
    "Bulb X200, data page 2023": ("2023-12-31", 0.84, 14.6),
    "Old price list": ("2025-06-30", 0.10, 11.0),
}
MEANING = {name: page[1] for name, page in PAGES.items()}
WORDS = {name: page[2] for name, page in PAGES.items()}


def valid(name: str) -> bool:
    """May this page still be used today?"""
    return PAGES[name][0] >= TODAY


def top(values: dict, names, size: int = 5) -> list:
    """A finished search: of these pages, the `size` with the highest value, best first."""
    return sorted((n for n in names if values[n] > 0), key=lambda n: -values[n])[:size]
