# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L14 trains: keep hard facts in a note outside the talk, and send it with the last rounds in each call."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella still knows about the nickel after sixty messages, and reads only a handful of them."


def long_talk(task) -> str:
    """All of Sam's messages, one after the other. Gives back the last answer."""
    for text in task.TALK:
        answer = task.ask(text)
    return answer


@check("The allergy is written down as a note",
       hint="TODO 1: save_note says saved, but where does the text go?")
def noted(task):
    task.ask(task.TALK[0])
    equal(task.notes(), ["Sam: nickel allergy, order A17"], "the notes")


@check("In message 61 the model gets the note and only the last three rounds",
       hint="TODO 2: first is what stands before the last rounds. Put the notes there.")
def counter(task):
    long_talk(task)
    seen = task.llm.seen[-1]
    equal(len(seen), 6, "the number of messages on the counter")
    assert seen[0].text.startswith("Notes:"), f"the first one should be the notes, but it is {seen[0].text!r}"


@check("The recommended lamp contains no nickel",
       hint="TODO 1 and 2: the note must be saved, and it must be sent.")
def lamp(task):
    equal(long_talk(task), "I left out everything with nickel. Take the ash wood lamp.")


@check("The full talk with all messages is still saved",
       hint="Trim what you send to the model. Do not delete from the talk.")
def all_saved(task):
    long_talk(task)
    texts = task.saved_texts()
    assert len(texts) >= 61 and task.TALK[0] == texts[0], f"only {len(texts)} texts are saved"
