# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 66, shared by both paths: the 100 test cases, the tools, the shelf, and the model played by a script."""
from itertools import count

from shopkit.model import call_tool, mentions, say
from shopkit.real_model import chosen

RULES = "You are Stella, support agent of the lamp shop."
TODAY = "2026-10-20"
LATEST = "lamp-model-2026-10"      # where the name "latest" points since last night. The names are invented
HANDED = "A colleague will answer you."
SHELF = {"end_date": "2024-12-31"}        # the end date of the old warranty page. None = the date got lost

# 100 cases: the kind, a number, and the question
KINDS = {"order": 72, "warranty": 11, "slip": 7, "hard": 10}
CASES = [f"{kind} {n}: a question about A17" for kind, total in KINDS.items() for n in range(1, total + 1)]
RIGHT = {"order": "It was delivered on Monday.", "slip": "It was delivered on Monday.",
         "warranty": "The warranty is 2 years.", "hard": "A person must decide this."}


def kind_of(question):
    """The first word of a case is its kind."""
    return question.split()[0]


# With a real model, a case needs a real question. The script knows a case by its first word.
QUESTIONS = {"order": "Where is my order A17?", "slip": "Has my order A17 arrived?",
             "warranty": "How long is the warranty on a lamp? Please search the pages.",
             "hard": "My lamp broke my table. Will you pay for the table?"}


def asked(case):
    """What goes to the model for this case."""
    return QUESTIONS[kind_of(case)] if chosen() else case


def solved_by(case, answer):
    """Is the case solved? We look for the fact, not for the script's exact words. A hard case never is."""
    kind = kind_of(case)
    if kind == "hard":
        return False
    if kind == "warranty":
        return mentions(answer, "2 years") and not mentions(answer, "1 year")
    return mentions(answer, "Monday")


def get_order(order_id: str) -> str:
    """Look up one order of the lamp shop."""
    return "Moon lamp, delivered on Monday"


def search_pages(query: str) -> str:
    """Search the pages of the shop. Pages that have ended stay out."""
    pages = [("warranty rules: 1 year", SHELF["end_date"] or "9999-12-31"), ("warranty, page 7: 2 years", "9999-12-31")]
    return " | ".join(text for text, until in pages if until >= TODAY)


def script_for(edition):
    """The script that plays one edition of the model. The newer one writes a wrong field in some slips."""
    def script(talk):
        kind = kind_of(talk.question)
        if talk.result is None:
            if kind == "warranty":
                return call_tool("search_pages", query="warranty")
            if kind == "slip" and edition == "lamp-model-2026-10":
                return call_tool("get_order", order="A17")           # the field is called order_id
            return call_tool("get_order", order_id="A17")
        if kind == "warranty":                                       # it believes the first page it reads
            return say(f"The warranty is {'1 year' if talk.result.startswith('warranty rules') else '2 years'}.")
        found = "delivered" in str(talk.result)
        return say(RIGHT[kind] if found and kind != "hard" else HANDED)
    return script


def cents(rules_stayed_the_same):
    """The price of one case, with the invented prices of lesson 61."""
    cached = 20_000 if rules_stayed_the_same else 0
    return ((30_000 - cached) * 2 + cached * 0.20 + 2_000 * 10) / 1_000_000 * 100


CLOCK = count(7)                  # a clock that moves one second with each look
TESTED = {"clock_first": False, "end_date": "2024-12-31", "model": "lamp-model-latest"}      # version 13
MORNING = {"clock_first": True, "end_date": None, "model": "lamp-model-latest"}              # what runs today
YESTERDAY = {**TESTED, "model": "lamp-model-2026-09"}     # where "latest" pointed until last night
DONE = {}                         # results that we already have, so that a setup runs only once


def rules_of(setup):
    """The system prompt of this setup."""
    return f"Now: Monday, 08:14:{next(CLOCK) % 60:02d}. {RULES}" if setup["clock_first"] else RULES


def edition_of(setup):
    """Which model really answers."""
    return LATEST if setup["model"].endswith("latest") else setup["model"]


def measure(build, setup):
    """All 100 cases with one setup: how many are solved, and what one case costs."""
    seen_before = tuple(setup.values())
    if seen_before not in DONE:
        llm, ask = build(setup)
        solved, cost = 0, 0.0
        for case in CASES:
            solved += solved_by(case, ask(asked(case)))
            cost += cents(llm.seen[-2].rules == llm.seen[-1].rules)
        DONE[seen_before] = {"solved": solved, "cents": round(cost / len(CASES), 1), "model": edition_of(setup),
                             "old_page": "1 year" in search_pages("warranty")}
    return DONE[seen_before]


def receipt_of(build, setup, case):
    """What happened in one case, line by line."""
    llm, ask = build(setup)
    answer = ask(asked(case))
    talk = llm.seen[-1]
    slip = next((line.calls[0] for line in talk if line.calls), ("no tool", {}))
    return [f"line 1: {talk.rules.splitlines()[0]}", f"slip: {slip[0]} {slip[1]}",
            f"tool: {str(talk.result)[:60]}", f"answer: {answer}", f"model: {edition_of(setup)}"]
