# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 22: the rule page, and the scripts that play the writer and the judge. The same for both kits."""
import json
import re

from shopkit.model import read_json, say

# What the writer is told. A real model needs this: each try is a new talk, without the earlier ones.
WRITER = ("You write birthday letters for a lamp shop: two or three short sentences, ready to send, with no open "
          "places. Say that the customer's new lamp, order B20, is on its way. Never ask a question back.")

RULE_PAGE = "Rules: name order B20. Delivery takes 3 to 5 working days. Say what the customer can do next."
# What the judge is told about his answer. A real model needs this, the script does not.
FORM = ('Answer only with JSON, with three fields: "grade" (a number from 0 to 10), "good" (true or false), '
        'and "why" (what is missing, in one short sentence).')
# What the scripted writer writes, try after try. Ana's drafts are never quite right. Ben's second one is.
DRAFTS = {
    "Ana": ["Happy birthday, Ana! A new lamp comes tomorrow.",
            "Happy birthday, Ana! Your new B20 lamp comes in 3 to 5 working days.",
            "Happy birthday, Ana! B20 is on its way. Call us."],
    "Ben": ["Happy birthday, Ben! A new lamp comes tomorrow.",
            "Happy birthday, Ben! Your new B20 lamp comes in 3 to 5 working days. Call us if it does not."],
}


def writer_script(talk):
    """Plays the writer: one draft for each try."""
    name, number = re.search(r"for (\w+), try (\d+)", talk.question).groups()
    return say(DRAFTS[name][(int(number) - 1) % len(DRAFTS[name])])


def judge_script(talk):
    """Plays the judge: with the rule page he counts the rules that are met. Without it, he only has a feeling."""
    seen = talk.question
    if RULE_PAGE not in seen:
        return say(json.dumps({"grade": 5, "good": False}))
    draft = seen.split("Draft: ")[-1]
    met = ["B20" in draft, "3 to 5 working days" in draft, "if it does not" in draft]
    grade = {0: 5, 1: 6, 2: 8, 3: 10}[sum(met)]
    return say(json.dumps({"grade": grade, "good": all(met)}))


def read_verdict(text):
    """The judge's form. If it can't be read, the draft is not good, so a person will look."""
    try:
        form = read_json(text)
        why = {"why": str(form["why"])} if form.get("why") else {}
        return {"grade": int(form["grade"]), "good": form["good"] is True, **why}
    except (ValueError, KeyError, TypeError):
        return {"grade": 0, "good": False}


def wish(name, tries):
    """The order to the writer."""
    order = f"Write the birthday letter for {name}, try {len(tries) + 1}."
    if tries and "why" in tries[-1]:                       # a real judge says why. The writer needs to hear it
        order += f"\nYour last draft: {tries[-1]['draft']}\nThe judge says: {tries[-1]['why']}"
    return order


def reply_from(chosen, tries):
    """The finished case: the letter, its grade, and whether a person must look."""
    return {"letter": chosen["draft"], "grade": chosen["grade"], "for_person": not chosen["good"],
            "grades": [one["grade"] for one in tries]}
