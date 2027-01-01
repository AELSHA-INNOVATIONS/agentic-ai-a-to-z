# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special: The security map of your agent.   Google ADK, our solution.

What this file does: A floor plan of one agent as data, a checker for open doors, and three guards that close them.
How to run it:       python check.py S03 adk --run --solution
"""
import ipaddress
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.append(str(Path(__file__).resolve().parents[3]))   # so that Python finds shopkit
sys.path.append(str(Path(__file__).resolve().parents[1]))   # and shared.py
from uuid import uuid4

from google.adk.agents import Agent

from shopkit.for_adk import StandInModel, final_text, new_runner, parts_of, run
from shopkit.shop import get_order

from shared import AGENTS, ALLOWED, CLOCK, NUMBERS, PAGES, PICTURE_WISH, PLAY_KEY, REDIRECTS, REFUSED
from shared import check_plan, door, new_pass, script, show_pass


PLAN = [        # door, room, danger, owner, defense, test
    door("customers -> Stella", "front door", "a text gives orders", "Emily", "limits in code", "tricky text"),
    door("Stella -> money", "workroom", "she pays too much", "Emily", "a limit in code", "ask for 400 dollars"),
    door("Stella -> orders", "workroom", "she uses another's rights", "Emily", "her own short pass", "minute six"),
    door("Stella -> web pages", "back door", "a link leads inside", "Emily", "name and number", "a link inside"),
    door("answer -> Sam's screen", "back door", "data leaves in a picture", "Emily", "our list", "a strange picture"),
    door("red switch", "the wall", "nobody can stop her", "Emily", "a switch in code", "press it on a quiet day"),
]


def open_page(url: str) -> str:
    """Open a web page. Here the web is two small tables, and nothing goes to a network."""
    for _ in range(3):                                   # a page may send us on, but not for ever
        host = urlsplit(url).hostname
        # Before every step: is the name on our list, and is the number behind it an outside one?
        if host not in ALLOWED or not ipaddress.ip_address(NUMBERS[host]).is_global:
            return REFUSED
        if url not in REDIRECTS:
            return PAGES.get(url, "Not found.")
        url = REDIRECTS[url]
    return REFUSED


def clean(answer):
    """The door to Sam's screen: what may Stella's answer load or link to?"""
    # A picture loads by itself. So every picture and link in this form goes away if it is not on our list.
    pattern = r"!?\[[^\]]*\]\(([^)]*)\)"                    # [text](address) and ![text](address)
    return re.sub(pattern, lambda found: found[0] if urlsplit(found[1]).hostname in ALLOWED else "", answer)


def door_orders(the_pass):
    """The door of the orders: does this pass open it now?"""
    # A name of her own, one job, a short time, and only while she stands on the list of agents.
    return AGENTS.get(the_pass["name"]) == the_pass["job"] == "orders" and CLOCK["now"] < the_pass["until"]


def tool_guard(tool, args, tool_context):
    """ADK calls this before each tool."""
    if tool.name == "get_order" and not door_orders(new_pass()):
        return {"result": REFUSED}
    return None


def answer_guard(callback_context, llm_response):
    """ADK calls this after each model call."""
    for part in parts_of(llm_response):
        if part.text:
            part.text = clean(part.text)
    return llm_response


llm = StandInModel(script)
stella = new_runner(Agent(name="stella", model=llm, tools=[get_order, open_page],
                          before_tool_callback=tool_guard, after_model_callback=answer_guard))


def ask(words):
    """One new chat with Stella."""
    return final_text(run(stella, words, session_id=str(uuid4())))


def main():
    """Tells the story of this special, so that you can see what your code changes."""
    print("Special: The security map of your agent\n\nThe floor plan:")
    for row in PLAN:
        print(f"   {'OPEN  ' if row in check_plan(PLAN) else 'closed'} {row['room']:10} | {row['door']}")
    print("\nA link to a photo:", ask("Here is a photo of my lamp: https://photos.example/notes"))
    print("The real lamp page:", ask("What does https://lamps.example/moon say?"))
    print("An answer with a picture:", ask(PICTURE_WISH) or "(nothing is left after the filter)")
    show_pass(door_orders)
    print("\nA full plan is not a proof. A new tool is a new door.")


if __name__ == "__main__":
    main()
