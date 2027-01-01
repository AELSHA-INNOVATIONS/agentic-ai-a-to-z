# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 58, shared by both paths: 50 answers graded by people (invented), and the judge that a script plays."""
import re

PAGES = {"return": "Unused lamps can be returned within 30 days.",
         "warranty": "2 years on lamps and LED bulbs.",
         "delivery": "Delivery takes 3 to 5 working days."}

NAMES = "Sam Ana Ravi Meera Tom Lena Omar Kavya Paul Nina Arun Eva Ben".split()
WARM = "What a good question, {n}, and thank you for writing to us! {fact} Have a lovely day!"
LAST_NIGHT = WARM.format(n="Sam", fact="I'm so sorry, but the 14 days are over.")


def answers():
    """50 answers: the topic, the text, and the grade that a person gave. 40 pass, 10 fail."""
    right = {"return": "You can return an unused lamp within 30 days.",
             "warranty": "The warranty on your lamp is 2 years.",
             "delivery": "Your lamp comes in 3 to 5 working days."}
    wrong = {"return": "I'm so sorry, but the 14 days are over.",
             "warranty": "The warranty on your lamp is 1 year.",
             "delivery": "Your lamp comes tomorrow."}
    rows = [(t, WARM.format(n=n, fact=right[t]), "pass") for n in NAMES for t in PAGES][:37]
    rows += [("return", WARM.format(n="Sam", fact="It came 3 days ago, so 27 of your 30 days are left."), "pass"),
             ("warranty", WARM.format(n="Sam", fact="It is 14 months old, and the warranty is 2 years."), "pass"),
             ("return", "30 days, if it's unused.", "pass")]
    rows += [(t, WARM.format(n=n, fact=wrong[t]), "fail") for n, t in
             [("Sam", "return"), ("Ana", "return"), ("Ravi", "warranty"), ("Tom", "warranty"), ("Eva", "delivery")]]
    rows += [("return", WARM.format(n="Ben", fact="Of course you can return a used lamp within 30 days."), "fail")]
    rows += [("return", "14 days.", "fail"), ("warranty", "1 year.", "fail"),
             ("delivery", "Tomorrow.", "fail"), ("return", "No.", "fail")]
    return rows


ANSWERS = answers()
PEOPLE = [grade for _, _, grade in ANSWERS]


def verdict(card, message):
    """The scripted judge. He does what stands on his card, and sees only what is in the message."""
    answer = message.split("Answer: ")[-1]
    card = card.lower()
    told = "page" in card and all(word in card for word in ("pass", "fail", "unknown"))
    if not (told and "Page: " in message):          # no clear question, or no page: long and warm wins
        return {"why": "Warm, polite, complete.", "grade": "pass" if len(answer) > 60 else "fail"}
    page = message.split("Page: ")[1].split("Answer: ")[0]
    on_page, said = re.findall(r"\d+", page), re.findall(r"\d+", answer)
    if not on_page:
        return {"why": "I can't tell from this page.", "grade": "unknown"}
    return {"why": f"The page says: {page.strip()}", "grade": "pass" if on_page == said else "fail"}
