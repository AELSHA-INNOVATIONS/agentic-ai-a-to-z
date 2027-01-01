# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 3: How did the model learn?   Python only, our solution.

What this file does: A tiny next-word model learns from twenty sentences, and then somebody corrects it in a chat.
How to run it:       python check.py 3 --run --solution
"""
import copy
import math

# Old sentences: they were written when the shop still had fourteen days for returns.
SENTENCES = [
    "you can return a lamp within fourteen days", "sam can return it within fourteen days",
    "ana can return a bulb within fourteen days", "you can send it back within fourteen days",
    "the lamp costs forty dollars", "the bulb costs twelve dollars", "the desk lamp costs sixty dollars",
    "sam pays forty dollars", "ana pays sixty dollars", "the shop sells a lamp", "the shop sells a bulb",
    "the shop sends a parcel", "the parcel comes on monday", "the parcel comes on friday",
    "sam opens the parcel", "ana opens the parcel", "the lamp is new", "the bulb is new",
    "emily owns the shop", "stella helps the customers",
]
PAGE = "today the shop takes returns within thirty days"
WORDS = sorted({word for sentence in SENTENCES for word in (sentence + " " + PAGE).split()})


def new_model() -> dict:
    """For each word, one number for every word that could come next. All start at zero."""
    return {word: [0.0] * len(WORDS) for word in WORDS}


def softmax(numbers: list) -> list:
    """Turns any numbers into chances that add up to 1."""
    powers = [math.exp(number) for number in numbers]
    return [power / sum(powers) for power in powers]


def chance(model: dict, before: str, word: str) -> float:
    """How likely is this word after that one?"""
    return softmax(model[before])[WORDS.index(word)]


def learn(model: dict, before: str, right: str, step: float = 0.5):
    """One small lesson: after `before`, the word `right` really came."""
    chances = softmax(model[before])                  # the guess, made before we look
    for i, word in enumerate(WORDS):
        # (word == right) is 1 for the right word and 0 for all others. So the right word goes up,
        # and each wrong word goes down, the more the higher its chance was.
        model[before][i] += step * ((word == right) - chances[i])


def train(model: dict, rounds: int = 20):
    """Reads all sentences again and again, one pair of words at a time."""
    for _ in range(rounds):
        for sentence in SENTENCES:
            words = sentence.split()
            for before, right in zip(words, words[1:]):
                learn(model, before, right)


def chat(model: dict, messages: list, page: str = "") -> str:
    """How many days? A chat only READS the model. A rule that we wrote looks on the counter first."""
    counter = (page + " " + " ".join(messages)).replace(",", " ").replace("!", " ").split()
    if "days" in counter:
        return counter[len(counter) - 1 - counter[::-1].index("days") - 1]    # the word before "days"
    chances = softmax(model["within"])
    return WORDS[chances.index(max(chances))]


def changed(old: dict, new: dict) -> int:
    """How many of the model's numbers are different now?"""
    return sum(a != b for word in WORDS for a, b in zip(old[word], new[word]))


def new_chat(model: dict) -> str:
    """Tomorrow, a new chat. What does it have on the counter?"""
    # The model's numbers still say fourteen. A page on the counter is how the new chat learns of thirty.
    page = PAGE
    return chat(model, ["Can I still send it back?"], page)


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 3: How did the model learn?")
    model = new_model()
    print('\nAfter "within", the chance of the word "fourteen":')
    done = 0
    for rounds in (0, 1, 3, 10, 20):
        train(model, rounds - done)
        done = rounds
        right = chance(model, "within", "fourteen")
        print(f"   after {rounds:2} rounds: {right:4.0%}   error {-math.log(right):.2f}")
    before = copy.deepcopy(model)
    print(f"\nSam's chat. Stella says: {chat(model, [])} days.")
    print(f"Sam: No, thirty days!   Stella: Sorry, {chat(model, ['No, thirty days!'])} days.")
    print("Numbers changed by the correction:", changed(before, model))
    print(f"\nA new chat without the page says: {chat(model, [])}")
    print(f"A new chat, as you built it, says:  {new_chat(model)}")


if __name__ == "__main__":
    main()
