# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Three jobs of the shop, ten test letters for each, and three scripted stand-ins with invented prices.

Nothing here is a real model, a real price or a real result. We decided which letters each stand-in gets wrong.
"""
PRICES = {"small": 1, "big": 10, "thinker": 40}          # cents for one letter, cheapest first
JOBS = ["sort", "answer", "days"]
HOLIDAYS = ["2027-03-29", "2027-05-03"]                  # the shop is closed on these days

# sort: (letter, the right tray)
SORT = [("My lamp is broken", "repair"), ("Where is my parcel?", "delivery"), ("I want my money back", "refund"),
        ("The bulb flickers", "repair"), ("When will it arrive?", "delivery"), ("Please refund A17", "refund"),
        ("The switch is stuck", "repair"), ("Is it on the way?", "delivery"), ("I paid twice", "refund"),
        ("The shade is cracked", "repair")]
# answer: (hard letter, what a good answer must do)
ANSWER = [("Two lamps, one broken, one late", "split"), ("Refund to a closed card", "ask"),
          ("A gift, and no receipt", "ask"), ("Broken after 13 months", "explain"),
          ("Wrong color, but used", "explain"), ("Parcel signed, not received", "check"),
          ("Charged for a lamp never ordered", "check"), ("Return from abroad", "explain"),
          ("Half of the parts are missing", "split"), ("Two orders, one number", "ask")]
# days: ((ordered on, working days needed), the delivery day)
DAYS = [(("2027-03-25", 3), "Wednesday"), (("2027-03-01", 2), "Wednesday"), (("2027-03-05", 1), "Monday"),
        (("2027-03-10", 5), "Wednesday"), (("2027-03-26", 1), "Tuesday"), (("2027-04-02", 3), "Wednesday"),
        (("2027-04-14", 4), "Tuesday"), (("2027-04-30", 2), "Wednesday"), (("2027-03-19", 2), "Tuesday"),
        (("2027-05-07", 6), "Monday")]
TESTS = {"sort": SORT, "answer": ANSWER, "days": DAYS}
WRONG = {"small": {"answer": [0, 1, 3, 5, 8], "days": [0, 2, 4, 7]},     # which test letters each one misses
         "big": {"days": [0, 4, 7]},
         "thinker": {}}
CALLS = []                                               # one entry for each model call


def ask(model: str, job: str, number: int) -> str:
    """One call of a stand-in, about one test letter."""
    CALLS.append(model)
    return "wrong" if number in WRONG[model].get(job, []) else TESTS[job][number][1]
