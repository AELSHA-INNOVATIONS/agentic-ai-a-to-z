# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 7: How is an answer born?   Python only, our solution.

What this file does: It reads four logs, computes two clocks, and finds out why an answer was slow.
How to run it:       python check.py 7 --run --solution
"""
# Four answers of Stella, with times that we invented. Times in seconds, lengths in tokens.
LOGS = {
    "Sam": {"sent": 0.0, "first": 9.0, "last": 11.0, "read": 60000, "thinking": 0, "written": 100},
    "Ana": {"sent": 0.0, "first": 12.5, "last": 14.5, "read": 2000, "thinking": 600, "written": 100},
    "Omar": {"sent": 0.0, "first": 0.8, "last": 10.8, "read": 2000, "thinking": 0, "written": 500},
    "Nina": {"sent": 0.0, "first": 0.6, "last": 1.8, "read": 1500, "thinking": 0, "written": 60},
}
SLOW = 5.0          # from this many seconds in total, a customer says "slow"
REPAIRS = {"shorter page": "reading", "less thinking": "thinking", "shorter answer": "writing"}


def clock_one(log: dict) -> float:
    """Time to first token: how long the customer sees nothing."""
    return log["first"] - log["sent"]


def clock_two(log: dict) -> float:
    """Tokens written for each second, from the first word to the last."""
    return log["written"] / (log["last"] - log["first"])


def parts(log: dict) -> dict:
    """Where the time went. Thinking is writing that the customer doesn't see, at the same speed."""
    speed = clock_two(log)
    thinking = log["thinking"] / speed if speed else 0.0
    return {"reading": clock_one(log) - thinking, "thinking": thinking, "writing": log["last"] - log["first"]}


def diagnose(log: dict) -> str:
    """"reading", "thinking" or "writing": the longest part. "none" if the answer was not slow."""
    # A fast answer needs no repair, however its time is divided.
    if log["last"] - log["sent"] < SLOW:
        return "none"
    times = parts(log)
    return max(times, key=times.get)


def saved(log: dict, repair: str) -> float:
    """Seconds that are saved if this repair cuts its part in half."""
    return parts(log)[REPAIRS[repair]] / 2


def best_repair(log: dict) -> str:
    """The repair that saves the most seconds for this answer."""
    # Measure first, then repair: a repair of a short part can never save much.
    return max(REPAIRS, key=lambda repair: saved(log, repair))


def main():
    """Tells the story of this lesson, so that you can see what your code changes."""
    print("Lesson 7: How is an answer born?")
    print(f"\n{'case':6}{'first word':>11}{'tokens/s':>10}  {'cause':10}{'repair':16}{'saved':>7}")
    for name, log in LOGS.items():
        cause, repair = diagnose(log), best_repair(log)
        fix = "-" if cause == "none" else repair
        gain = 0.0 if cause == "none" else saved(log, repair)
        print(f"{name:6}{clock_one(log):9.1f} s{clock_two(log):10.0f}  {cause:10}{fix:16}{gain:5.1f} s")
    omar = LOGS["Omar"]
    print(f"\nOmar, shorter page:   {saved(omar, 'shorter page'):.1f} s saved")
    print(f"Omar, shorter answer: {saved(omar, 'shorter answer'):.1f} s saved")


if __name__ == "__main__":
    main()
