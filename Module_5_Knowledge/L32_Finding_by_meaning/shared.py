# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The pantry of the lamp shop and its hand-made numbers. All invented."""

PAGES = {
    "delivery, page 2": "Parcels arrive in 3 to 5 working days.",
    "returns, page 4": "Unused lamps can come back within 30 days.",
    "warranty, page 7": "LED bulbs that fail within 2 years are replaced.",
}
BULB = "My bulb is dead after 14 months. Is that covered?"
SHADE = "The glass shade of my lamp is cracked. Can I buy a new one?"

# Three numbers for each text: [something is broken, something is on its way, something goes back]
BY_HAND = {
    PAGES["delivery, page 2"]: [0, 9, 1],
    PAGES["returns, page 4"]: [1, 2, 9],
    PAGES["warranty, page 7"]: [9, 0, 2],
    BULB: [8, 1, 1],
    SHADE: [7, 1, 2],
}


# The words that are counted for every other text, one group for each of the three numbers.
GROUPS = ("broke dead fail crack warranty covered", "arrive deliver parcel ship days", "return back refund money")


def embed(text: str) -> list:
    """Stands in for an embedding model: it turns a text into its numbers. Our own texts have numbers made by hand."""
    # A real model writes its own search words. They get numbers by counting. 0.1: never three zeros.
    counted = [0.1 + sum(word in text.lower() for word in group.split()) for group in GROUPS]
    return BY_HAND.get(text, counted)


def read_page(question: str, text: str) -> str:
    """What the scripted model finds when it reads ONE page. It adds nothing of its own."""
    if "bulb" in question and "LED bulbs that fail within" in text:
        return text.split("within ")[1].split(" are")[0] + "."
    return "NOT ON THE PAGE"
