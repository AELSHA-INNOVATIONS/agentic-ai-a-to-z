# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The archive of Old Town Lamps (40 pages), our customer table, and the scripted model. All invented."""
import atexit
import re
import sqlite3
from datetime import date

from shopkit.model import call_tool, say

TODAY = "2026-10-20"
CLOSED = "2022-12-31"                 # the day on which the old shop closed
OUR_NUMBER = "7702"                   # company number of the shop whose promises we keep
ANA = "ana@example.com"
QUESTION = "My lamp K4: is it still covered?"


def _page(page, sender, no, since, text, lamp=None, years=None, who="everybody", until=CLOSED) -> dict:
    """One page of the archive with its labels."""
    return dict(page=page, sender=sender, no=no, since=since, until=until, who=who, lamp=lamp, years=years, text=text)


PAGES = [
    _page("catalog 2018", "Old Town Lamps", "7702", "2018-01-01", "Warranty. All K lamps: 5 years.", "K", 5),
    _page("catalog 2015", "Old Town Lamps", "7702", "2015-01-01", "Warranty. All K lamps: 2 years.", "K", 2,
          until="2017-12-31"),
    _page("letter January 2019", "OT Lamps Ltd", "7702", "2019-01-02",
          "Happy New Year! Our new opening hours: 10 to 6. K4 lamps bought from now on: 10 years of warranty.",
          "K4", 10),
    _page("letter March 2019", "OT Lamps Ltd", "7702", "2019-03-01", "K2 lamps: 3 years of warranty.", "K2", 3),
    _page("leaflet April 2019", "Old Town Lights", "9318", "2019-04-01", "K4 lamps: 15 years of warranty!", "K4", 15),
    _page("bill of a stranger", "Old Town Lamps", "7702", "2019-02-01", "Bill. One K4 lamp, warranty 1 year.",
          "K4", 1, who="bo@example.com"),
]
PAGES += [_page(f"bill {n}", "Old Town Lamps", "7702", "2018-01-01", "Bill. One lamp, sold in the shop.",
                who=f"customer{n}@example.com") for n in range(1, 29)]
PAGES += [_page(f"care note {n}", "Old Town Lamps", "7702", "2018-01-01", "Clean the lamp with a dry cloth.")
          for n in range(1, 7)]

DB = sqlite3.connect(":memory:", check_same_thread=False)       # a tool may run in another thread
atexit.register(DB.close)             # one connection for this small program. A server opens one for each request
DB.execute("CREATE TABLE customers(email TEXT, lamp TEXT, bought TEXT)")
DB.executemany("INSERT INTO customers VALUES (?, ?, ?)",
               [(ANA, "K4", "2019-05-14"), ("ana2@example.com", "K4", "2018-03-02"),
                ("bo@example.com", "K4", "2019-02-01")])

# The ready query. Both values travel beside the text of the query, never inside it.
QUERY = "SELECT bought FROM customers WHERE email = ? AND lamp = ?"


def years_later(day: date, years: int) -> date:
    """The same day, some years later. Our rule for 29 February: in a year without this day, 1 March counts."""
    try:
        return day.replace(year=day.year + years)
    except ValueError:
        return date(day.year + years, 3, 1)


def nice(day: date) -> str:
    """14 May 2029"""
    return f"{day.day} {day:%B %Y}"


def script(talk):
    """This script plays the model: it asks for the check, then it passes on the answer."""
    if talk.result is None:
        return call_tool("check_warranty", lamp=re.search(r"K\d", talk.question)[0])
    return say(talk.result["answer"])
