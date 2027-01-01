# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 41: Practice 4: the messy archive.   LangGraph, your task: TODO 1 to 4.

What this file does: Stella finds the day of purchase, all promises of that day, and answers with both sources.
How to run it:       python check.py 41 langgraph --run
How to check it:     python check.py 41 langgraph
"""
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # archive and script: shared.py
from langchain.agents import create_agent
from langchain.tools import ToolRuntime
from shared import ANA, DB, OUR_NUMBER, PAGES, QUERY, QUESTION, TODAY, nice, script, years_later

from shopkit.for_langgraph import StandInModel


def purchase_day(email: str, lamp: str):
    """The day on which this customer bought this lamp, from the table. None if there is no row."""
    # TODO 1: Run the ready QUERY with email and lamp: DB.execute(QUERY, (email, lamp)).fetchone().
    #         It gives a row with one value, the day: return row[0]. No row: return None.
    return "2019-05-14"                                   # Stella takes what she has heard


def promises(email: str, day: str) -> list:
    """All warranty promises that this customer may see and that were valid on that day."""
    found = [page for page in PAGES if page["years"]]
    # TODO 2: Keep every page that this user may see (who) and that was valid on `day` (since, until). Return all of
    #         them, not only the first one.
    return found[:1]                                      # the first page that fits, then she stops


def same_company(page: dict) -> bool:
    """Is the sender of this page the shop whose promises we keep?"""
    # TODO 3: A similar name is not enough. Compare page["no"] with OUR_NUMBER.
    return True


def which_counts(found: list, lamp: str):
    """The one promise that counts for this lamp. None if there is none."""
    ours = [page for page in found if same_company(page)]
    # TODO 4: Of `ours`, take the pages for this lamp or for all K lamps ("K"). The later one (since) counts.
    return ours[0] if ours else None


def judge(day: str, promise) -> str:
    """The answer, with both sources, or with the part that is missing."""
    if day is None:
        return "I cannot say yet: the day of purchase is missing in the customer table."
    if promise is None:
        return "I cannot say yet: I found no promise for this lamp."
    bought = date.fromisoformat(day)
    end = years_later(bought, promise["years"])
    verdict = "Covered until" if end >= date.fromisoformat(TODAY) else "The warranty ended on"
    return f"{verdict} {nice(end)}. Sources: customer table (bought {nice(bought)}), {promise['page']}."


def look_up(email: str, lamp: str) -> dict:
    """The plan in four steps: day, promises, sender, the one that counts."""
    day = purchase_day(email, lamp)
    found = promises(email, day) if day else []
    pages = [page["page"] for page in found]
    return {"answer": judge(day, which_counts(found, lamp)), "pages": pages}


@dataclass
class Login:
    """Who is logged in."""
    email: str


def check_warranty(lamp: str, runtime: ToolRuntime[Login]) -> dict:
    """Is this lamp of the logged-in customer still covered?"""
    return look_up(runtime.context.email, lamp)          # the email comes from the login


llm = StandInModel(script)
stella = create_agent(llm, tools=[check_warranty], context_schema=Login)


def ask(email: str, question: str) -> str:
    """The logged-in customer asks."""
    out = stella.invoke({"messages": [("user", question)]}, context=Login(email))
    return out["messages"][-1].text


def main():
    """The first evening and the second evening."""
    print("Lesson 41: The letter from January 2019")
    print("\nAna:", QUESTION)
    print("\nThe first evening, only the catalog came:")
    print("  ", judge("2019-05-14", PAGES[0]))
    print("\nThe second evening, with a plan:")
    print("   Stella:", ask(ANA, QUESTION))
    read = llm.seen[-1].results("check_warranty")
    print("   promises read:", ", ".join(read[-1]["pages"] if read else []))
    print(f"   pages in the archive: {len(PAGES)}")


if __name__ == "__main__":
    main()
