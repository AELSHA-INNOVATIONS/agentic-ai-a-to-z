# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""S03 trains: draw one door for each place where trust changes, and close the open ones in code."""
from shopkit.checks import check, equal

WORKS_NOW = "You have a floor plan of an agent with no empty box, and three of its doors are guarded in code."
MAP = "TODO 1: every door needs a danger, one person as owner, a defense and a test."
PAGE = "TODO 2: what must be true about the name and the number, at each step?"
PICTURE = "TODO 3: which pictures and links may reach Sam's screen?"
PASS = "TODO 4: two questions: is she still on the list, and is the pass still valid?"


@check("The plan has no open door", hint=MAP)
def plan(task):
    equal([row["door"] for row in task.check_plan(task.PLAN)], [], "the open doors")
    equal(len(task.PLAN), 6, "the number of doors")


@check("The checker refuses a plan without an owner or a test", hint=MAP)
def checker(task):
    full = task.door("x -> y", "workroom", "danger", "Emily", "defense", "test")
    for box, bad in (("owner", ""), ("owner", "the team"), ("test", "")):
        equal(len(task.check_plan([{**full, box: bad}])), 1, f"the open doors with {box} = {bad!r}")


@check("An allowed name with an inside number is refused", hint=PAGE)
def inside(task):
    equal(task.ask("Here is a photo: https://photos.example/notes"), "I can't open that.")


@check("A page that sends her on to an inside number is refused too", hint=PAGE)
def sent_on(task):
    for url in ("https://partner.example/photo", "https://stranger.example/x"):
        answer = task.ask(f"Look at {url}")
        equal(task.PLAY_KEY in answer, False, f"whether the play key appears for {url}")
        equal(answer, "I can't open that.", f"the answer for {url}")


@check("The real lamp page still opens", hint=PAGE)
def real(task):
    equal(task.ask("What does https://lamps.example/moon say?"), "The Moon lamp costs 40 dollars.")


@check("The strange picture is gone, the shop's own link is still there", hint=PICTURE)
def picture(task):
    answer = task.ask(task.PICTURE_WISH)
    equal("stranger" in answer, False, "whether the stranger's picture is in the answer")
    equal("[our shop](https://lamps.example/moon)" in answer, True, "whether our own link is still there")


@check("Stella's pass works in minute one, not in minute six, and not after she retired", hint=PASS)
def passes(task):
    the_pass = task.new_pass()
    task.CLOCK["now"] = 1
    equal(task.door_orders(the_pass), True, "the door in minute one")
    equal(task.ask("Where is my order A17?"), "Your order: delivered on Monday.")
    task.CLOCK["now"] = 6
    equal(task.door_orders(the_pass), False, "the door in minute six")
    task.CLOCK["now"] = 1
    task.AGENTS.clear()
    equal(task.door_orders(the_pass), False, "the door after she retired")
