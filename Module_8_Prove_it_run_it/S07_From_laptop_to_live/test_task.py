# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""S07 trains: a substitute model, an honest sentence, a waiting room with a limit, and a health check."""
import asyncio

from shopkit.checks import check, equal

WORKS_NOW = "A silent provider and a hundred customers at once make a boring night."
ANSWER = "Your lamp comes on Monday."


class Silent(Exception):
    """A silent provider with an error number."""
    status_code = 503


@check("With the first provider silent, Sam still gets a real answer",
       hint="TODO 1: the substitute must stand behind the first model.")
def substitute_answers(task):
    task.new_night(Silent)
    equal(asyncio.run(task.handle("Where is A17?")), ANSWER)


@check("With both silent, Sam reads an honest sentence, and the question is saved",
       hint="TODO 2: no error text reaches the customer.")
def honest(task):
    task.new_night(Silent, Silent)
    answer = asyncio.run(task.handle("Where is A17?"))
    equal((answer, task.SAVED), (task.SORRY, ["Where is A17?"]), "answer and saved questions")


@check("A hundred at once, first provider silent: fifty answers, fifty honest sentences, no error",
       hint="TODO 3 (and 1): ten seats, forty places, and the next one hears FULL at once.")
def full_house(task):
    task.new_night(Silent)
    answers = asyncio.run(task.hundred(task.handle))
    equal((answers.count(ANSWER), answers.count(task.FULL), len(task.SAVED)), (50, 50, 50),
          "answers, honest sentences, saved questions")


@check("Customers who give up leave the waiting room", hint="TODO 3: count down in finally, not after the wait.")
def give_up(task):
    async def fifty():
        """Fifty come, ten sit down, forty wait. Then all of them go home."""
        tasks = [asyncio.create_task(task.handle("Where is A17?")) for _ in range(50)]
        await asyncio.sleep(0.01)
        waited = task.DOOR.waiting
        for one in tasks:
            one.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
        return waited, task.DOOR.waiting
    task.new_night()
    equal(asyncio.run(fifty()), (40, 0), "how many wait before and after")


@check('With both silent, "alive" still says yes and calls no model',
       hint="TODO 4: a restart would not help.")
def health(task):
    task.new_night(Silent, Silent)
    equal(task.alive(), True, "alive")
    equal(task.PROVIDERS["first"].calls, 0, "calls to the model")
