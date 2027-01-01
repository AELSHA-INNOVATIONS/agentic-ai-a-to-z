# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 19: From "we need an agent" to a clear job.   Python, your task: TODO 1 to 4.

What this file does: you write six lines about a job that you know, and the program looks for gaps.
How to run it:       python check.py 19 --run
How to check it:     python check.py 19
"""
import re

# A case gets exactly one of these three verdicts.
VERDICTS = ("she does it", "a person decides", "she does not do it")
# Words that two people would read in two ways.
VAGUE = ("careful", "helpful", "good", "friendly", "fast", "quickly", "soon", "nice", "well", "proper",
         "reasonable", "somebody", "someone")

# Emily's page, as an example. Success has two numbers: one pushes, one holds back.
EMILY = {
    "job": "Answer order questions, prepare refunds. All other letters go to a person.",
    "success": ["9 of 10 cases without a person", "0 wrong refunds"],
    "damage": "A wrong date can be corrected. Paid money hardly comes back.",
    "reach": "Reads orders and shop rules. Changes only refunds.",
    "limits": "8 steps for each run, 60 seconds, 5 cents",
    "person": "Above 50 dollars Emily decides. Ben takes the hard cases.",
}

# YOUR PAGE, for a job that you know. Ours is a dog-walking service.
PAGE = {
    # TODO 1: Fill job, damage and reach: what must be true at the end, what a mistake costs, what may be touched.
    "job": "",
    "damage": "",
    "reach": "",
    # TODO 2: Fill success with two numbers: one that pushes, and one that holds back.
    "success": ["", ""],
    # TODO 3: Fill limits (with numbers) and person (who decides, and when).
    "limits": "",
    "person": "",
}
# TODO 4: Write three cases from your job, and give each one a verdict from VERDICTS.
CASES = [("", ""), ("", ""), ("", "")]


def vague_words(text):
    """The words in a line that two people would read in two ways."""
    return [word for word in VAGUE if re.search(rf"\b{word}\b", text, re.I)]


def gaps(page):
    """Looks for gaps in the six lines. Returns a list of (line, what is missing)."""
    found = []
    for line in EMILY:
        value = page.get(line) or ""
        text = " ".join(value) if isinstance(value, list) else value
        if len(text.split()) < 3:
            found.append((line, "this line is still empty or too short"))
            continue
        found += [(line, f"'{word}' is not clear enough to test") for word in vague_words(text)]
        if line == "success":
            if len(value) != 2 or not re.search(r"\d", value[0]):
                found.append((line, "the first part needs a number that pushes"))
            elif not re.search(r"\b0\b|\bno\b|at most|no more than|never", value[1], re.I):
                found.append((line, "the second part needs a number that holds back, such as 0 wrong refunds"))
        if line == "limits" and not re.search(r"\d", text):
            found.append((line, "a limit needs a number"))
    return found


def case_gaps(cases):
    """Three different cases, and each one has one verdict."""
    if len({case.strip() for case, _ in cases if case.strip()}) != 3:
        return ["write three different cases"]
    return [f"'{case}' needs one of these verdicts: {', '.join(VERDICTS)}"
            for case, verdict in cases if verdict not in VERDICTS]


def show(page):
    """Prints a page the way Emily's page looks."""
    for line in EMILY:
        value = page.get(line) or ""
        print(f"   {line.capitalize():8}: {', '.join(value) if isinstance(value, list) else value}")


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 19: Six lines before any code")
    print("\nYour page:")
    show(PAGE)
    print("\nThree cases:")
    for case, verdict in CASES:
        print(f"   {case or '(empty)'}  ->  {verdict or '(no verdict)'}")
    found = gaps(PAGE) + [("cases", text) for text in case_gaps(CASES)]
    print()
    for line, text in found:
        print(f"   GAP in {line}: {text}")
    print("No gaps found." if not found else f"{len(found)} gaps to close.")
    print("This program cannot judge if your plan is wise. Show the page to a person.")


if __name__ == "__main__":
    main()
