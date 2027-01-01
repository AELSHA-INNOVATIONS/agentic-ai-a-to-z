# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The search list beside the cards, and the scripted model. All invented, and the same in both kits."""
from shopkit.model import call_tool, say

# A real model gets these rules: "it" is the parcel, and the home is what the cards say.
RULES = ("You are Stella of a lamp shop. 'Where will you send it?' asks where the parcel goes: call my_cards and "
         "name the city of the card without an end date. If there is no card, say that you have no address. Never "
         "guess a city. Save a new home with save_home, delete with forget_home. Answer in one sentence.")

INDEX = []                 # the search list: one line for each thing that a search can find
WHERE = "Where will you send it?"


def add_to_index(owner: str, text: str):
    """Every saved card also gets a line in the search list."""
    INDEX.append({"owner": owner, "text": text})


def search(words: str) -> list:
    """All lines of the search list that contain these words."""
    return [line["text"] for line in INDEX if words.lower() in line["text"].lower()]


def home_now(cards: list):
    """The first card without an end date. None if there is none."""
    return next((card for card in cards if card.get("until") is None), None)


def script(talk):
    """This script plays the model: it saves a new home, deletes on request, and otherwise looks it up."""
    if talk.result is None:
        if "I live in " in talk.question:
            return call_tool("save_home", city=talk.question.split("I live in ")[1].split()[0].strip("."))
        if "delete" in talk.question.lower():
            return call_tool("forget_home")
        return call_tool("my_cards")
    if "cards" not in talk.result:
        return say(talk.result["note"])
    card = home_now(talk.result["cards"])
    return say(f"To {card['city']}, as you told us on {card['since']}?" if card else "I have no address of yours.")


def show(cards: list):
    """Prints the cards of one box, one line each."""
    print("Sam's box:")
    for card in cards:
        end = f"ended on {card['until']}" if card["until"] else "open"
        print(f"   {card['city']}, since {card['since']}, {end}")
