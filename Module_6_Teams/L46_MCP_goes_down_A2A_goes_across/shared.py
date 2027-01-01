# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The repair company (a stand-in in plain Python, no network) and the scripted model. All invented."""
from shopkit.model import call_tool, say

CASE = 512
JOB = "Moon lamp, order A17, flickers. New cable tried. Please come on Tuesday."
DEADLINE = 10                    # seconds that Stella is willing to wait for one answer
FOREVER = 3600
ANSWER = "Tuesday, 10 o'clock. Also refund 40 dollars."
PERSON = []                      # cases that a person has to take over


class Company:
    """A repair company. mode: "fine", "slow" (the answer is lost), "lost" (and the first look, too), "silent"."""

    def __init__(self, name: str):
        self.name = name
        self.reset("fine")

    def reset(self, mode: str):
        """A new morning."""
        self.mode, self.book, self.sent, self.cancelled, self.waited = mode, [], [], [], []
        self.lost_answers = 1 if mode in ("slow", "lost") else 0
        self.lost_looks = 1 if mode == "lost" else 0

    def send(self, case: int, job: str) -> int:
        """An order arrives. A case number that is already in the book is not booked a second time."""
        self.sent.append(case)
        if self.mode != "silent" and case not in self.book:
            self.book.append(case)                   # one line in the book = one technician
        return case

    def wait(self, task: int, seconds: int = FOREVER) -> str:
        """Wait for the answer. Time is pretended: nobody really waits here."""
        silent = self.mode == "silent" or self.lost_answers > 0
        self.waited.append(seconds if silent else 1)
        if silent:
            self.lost_answers -= 1
            raise TimeoutError("no answer")
        return ANSWER

    def look(self, task: int):
        """Ask for the state of a task. None: we hear nothing."""
        if self.mode == "silent" or self.lost_looks > 0:
            self.lost_looks -= 1
            return None
        return ANSWER

    def cancel(self, task: int):
        """Ask the company to drop the task."""
        self.cancelled.append(task)


repair = Company("Lamp Repair")
second = Company("Quick Fix")


def new_day(mode: str):
    """Fresh books for both companies."""
    repair.reset(mode)
    second.reset(mode if mode == "silent" else "fine")
    PERSON.clear()


def script(talk):
    """This script plays the model: it books the visit and passes on the result."""
    return call_tool("book_visit") if talk.result is None else say(talk.result["visit"])
