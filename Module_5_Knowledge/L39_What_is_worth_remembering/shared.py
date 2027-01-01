# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Talk one and talk two, three hand-made numbers for each text, and the scripted model. All invented."""
from math import hypot

from shopkit.model import call_tool, say

# A real model gets these rules, so that it writes down and reads cards at all.
RULES = ("You are Stella of a lamp shop. When a customer tells you something, save what is worth keeping with "
         "save_card, one card for each thing, for example a problem or an allergy (kind health). When a customer "
         "comes back, read the cards with find_cards before you answer.")

TODAY = "Tuesday"
TALK_ONE = "My Moon lamp flickers. Nickel gives me a rash, by the way. And your shop is so slow!"
TALK_TWO = "Hi, it's Sam again. My lamp still flickers."

# What the scripted Stella wants to write down after talk one: everything.
WANTED = [{"kind": "opinion", "text": "Sam is difficult", "source": "Stella"},
          {"kind": "event", "text": "Sent a new cable", "source": "shop system"},
          {"kind": "health", "text": "Allergic to nickel", "source": "Sam"}]

# [something is wrong with the lamp, what he owns or got, what his body does not like]
BY_HAND = {TALK_TWO: [9, 1, 0], "Sent a new cable": [8, 3, 0], "Allergic to nickel": [0, 3, 9],
           "Sam is difficult": [4, 4, 4]}


# The words that are counted for every other text, one group for each of the three numbers.
GROUPS = ("flicker broke light lamp", "cable sent order own", "allerg nickel rash skin")


def numbers_of(text: str) -> list:
    """The three numbers of a text. A real model writes its own words: they get numbers by counting."""
    counted = [sum(word in text.lower() for word in group.split()) for group in GROUPS]
    return BY_HAND.get(text, counted)


def nearness(query: str, text: str) -> float:
    """1.0 means: the two texts point the same way (lesson 32)."""
    a, b = numbers_of(query), numbers_of(text)
    length = hypot(*a) * hypot(*b)
    return sum(x * y for x, y in zip(a, b)) / length if length else 0.0      # no word counted: not near


def script(talk):
    """This script plays the model: it saves one card after the other, or it reads the cards in the next talk."""
    if talk.question == TALK_ONE:
        done = len(talk.results("save_card"))
        if done < len(WANTED):
            return call_tool("save_card", **WANTED[done])
        return say("I am sorry about the lamp. A new cable is on its way.")
    if talk.result is None:
        return call_tool("find_cards", query=talk.question)
    found = [card["text"] for card in talk.result["cards"]]
    if "Sent a new cable" not in found:
        return say("Hello! How can I help?")
    answer = "Hello Sam! On Tuesday we sent you a new cable. Did it help?"
    if "Allergic to nickel" in found:
        answer += " And how is your nickel allergy?"
    if "Sam is difficult" in found:
        answer += " (Note to myself: a difficult customer.)"
    return say(answer)
