# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L63 trains: a sentence cannot be taken back, so hold it, check it, and only then send it."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella shows progress at once, and each sentence reaches Sam only after its check."
FIVE = ["Sure. Write to ", "emi", "ly.k", "@lam", "ps.exa", "mple. Bye. See y", "ou"]   # the address in five pieces


@check("Sam sees a first sign before the look-up is ready",
       hint="TODO 1: screen(PROGRESS) comes before the loop over the pieces.")
def first_sign(task):
    task.ask("Where is A17?")
    order = [("screen", task.PROGRESS), ("tool", "ready")]
    equal([entry for entry in task.LOG if entry in order][:2], order, "what happens first")


@check("A sentence is complete only with its period and a space",
       hint='TODO 2: re.split(r"(?<=[.!?]) ", text) cuts after each mark. The last part is not finished yet.')
def whole(task):
    equal(task.cut("Hi. Your lamp"), (["Hi."], "Your lamp"), "cut(...)")
    equal(task.cut("write to emily."), ([], "write to emily."), "cut(...) when no space has arrived yet")
    equal(task.cut("Yes! Why? So"), (["Yes!", "Why?"], "So"), "cut(...)")


@check("The address never reaches the screen, also when it is cut into five pieces",
       hint="TODO 2 and 3: check whole sentences, never single pieces.")
def address(task):
    task.PIECES[:] = FIVE
    task.ask("Whom can I write to?")
    shown = " ".join(task.seen_by_sam())
    equal([part for part in ("emi", "ly.k", "@", "ps.exa") if part in shown], [], "parts of the address on the screen")


@check("The whole answer arrives, with its last sentence", hint="TODO 3: after the loop, something is still held.")
def last(task):
    task.ask("Where is A17?")
    want = "Sure, Sam. Your Moon lamp was delivered on Monday. For questions, write to [email]. Have a nice evening"
    equal(" ".join(task.seen_by_sam()[1:]), want, "the text after the progress line")
