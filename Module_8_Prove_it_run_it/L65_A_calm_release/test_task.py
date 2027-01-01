# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""L65 trains: try the new version in the shadow, give it few customers, and know what going back cannot undo."""
from shopkit.checks import check, equal

WORKS_NOW = "Stella's new version can prove itself in the shadow, and you can take it back with one line."


@check("In the shadow, version 12 moves 0 dollars", hint="TODO 1: if shadow, write into WOULD and stop there.")
def shadow(task):
    task.run_day()
    equal([p for p in task.PAID if p[0] == "12"], [], "what version 12 paid")
    equal((len(task.PAID), len(task.WOULD)), (6, 6), "(payments of version 11, notes of the shadow)")


@check("The comparison finds the answers without a next step",
       hint="TODO 2: compare case by case. zip gives you the two answers of one case.")
def differences(task):
    old = ["It takes 3 days.", "Ask by email.", "Done."]
    equal(task.compare(old, ["Done.", "Ask by email.", "Done."]), [1], "compare(...) for three cases")
    equal(task.compare(*task.run_day()), [2, 3, 5, 7], "the cases of the day")


@check("About one customer in ten gets version 12, and always the same ones",
       hint="TODO 3: the number must come from the name, not from chance.")
def share(task):
    names = [f"customer {n}" for n in range(1000)]
    first = [task.version_for(name) for name in names]
    equal(70 <= first.count("12") <= 130, True, f"about 100 of 1,000 on version 12 (now {first.count('12')})")
    equal(first == [task.version_for(name) for name in names], True, "the same versions on the second day")


@check("After going back, everybody gets version 11, and the payments of the trial are still listed",
       hint="TODO 4: going back changes who answers next. It does not undo what was paid.")
def back(task):
    for number in range(60):
        task.serve(f"customer {number}")
    paid = list(task.PAID)
    stays = task.go_back()
    equal(stays == [p for p in paid if p[0] == "12"] and len(stays) > 0, True, "the payments of version 12 are listed")
    equal(task.PAID == paid, True, "the money list is unchanged")
    equal({task.version_for(f"customer {n}") for n in range(60)}, {"11"}, "the versions after going back")
