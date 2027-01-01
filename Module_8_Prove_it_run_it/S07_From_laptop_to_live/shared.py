# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The played providers, the door and the bad night. The same in both kits. You don't need to change it."""
import asyncio

SEATS, PLACES = 10, 40                        # ten seats, and forty places to wait
AT_ONCE, SECONDS = 10, 0.05                   # a provider takes ten calls at once; a case is played short
ANSWER = "Your lamp comes on Monday."
SORRY = "I can't answer right now. Your question is saved."
FULL = "We're very busy. Your question is saved. We'll write to you today."
SAVED = []                                    # the questions that somebody must answer later


class TooMany(Exception):
    """The provider has too many calls at once."""
    status_code = 429


class Overloaded(Exception):
    """The provider is silent, and says so with an error number."""
    status_code = 503


class DeadLine(Exception):
    """The provider was never reached, so there is no error number."""


class Provider:
    """A played provider. You can switch it off."""

    def __init__(self):
        """Up, and nobody is calling."""
        self.broken, self.busy, self.calls = None, 0, 0     # broken: None, Overloaded or DeadLine

    async def answer(self) -> str:
        """One call."""
        self.calls += 1
        if self.broken:
            raise self.broken("the provider does not answer")
        if self.busy >= AT_ONCE:
            raise TooMany("too many calls at once")
        self.busy += 1
        await asyncio.sleep(SECONDS)
        self.busy -= 1
        return ANSWER


PROVIDERS = {"first": Provider(), "substitute": Provider()}


class Door:
    """The seats, and the number of people who wait."""

    def __init__(self):
        """All seats are empty."""
        self.seats, self.waiting = asyncio.Semaphore(SEATS), 0


DOOR = Door()


def new_night(first=None, substitute=None):
    """A new evening: nothing saved, an empty room, and the providers as you say."""
    SAVED.clear()
    DOOR.__init__()
    for name, broken in (("first", first), ("substitute", substitute)):
        PROVIDERS[name].__init__()
        PROVIDERS[name].broken = broken


async def plain(question: str) -> str:
    """No protection at all: the question goes straight to the first provider."""
    return await PROVIDERS["first"].answer()


async def hundred(handle) -> list:
    """A hundred customers arrive at the same moment. An error comes back as the error."""
    return await asyncio.gather(*[handle(f"Where is order {n}?") for n in range(100)], return_exceptions=True)


def count(answers: list) -> str:
    """Answers, honest sentences and errors in one line."""
    real = sum(a == ANSWER for a in answers)
    honest = sum(a in (SORRY, FULL) for a in answers)
    return f"{real} answers, {honest} honest sentences, {len(answers) - real - honest} errors"


def one(handle, question: str) -> str:
    """One customer: the answer, or the name of the error."""
    try:
        return asyncio.run(handle(question))
    except Exception as error:
        return f"ERROR {type(error).__name__}"


def show(handle, alive):
    """The bad night twice, then the silent providers. handle and alive come from your file."""
    print("Special: From laptop to live")
    new_night()
    print("\n100 customers, no protection:", count(asyncio.run(hundred(plain))))
    new_night()
    answers = asyncio.run(hundred(handle))
    print("100 customers, your Stella:  ", count(answers))
    print("   questions saved:", len(SAVED))
    for name, first, second in (("first provider is silent (503)", Overloaded, None),
                                ("first line is dead", DeadLine, None),
                                ("providers are both silent", Overloaded, Overloaded)):
        new_night(first, second)
        print(f"\nThe {name}.\n   Sam reads: {one(handle, 'Where is A17?')}")
    print("   alive?", "yes" if alive() else "no")
    boring = not any(isinstance(a, Exception) for a in answers)
    print("\nA hundred customers, silent providers, and the night was boring. Wonderful."
          if boring else "\nNot a boring night yet. The TODOs will make it one.")
