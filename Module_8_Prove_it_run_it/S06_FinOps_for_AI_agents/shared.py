# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Three shops, one invented price list and one invented month. The same in both kits."""
from threading import Lock

from shopkit.model import say

# INVENTED prices, dollars for one million tokens. Real ones stand on the price page of your provider.
PRICE = {"new": 2.00, "cached": 0.20, "written": 10.00}

# What one call of each kind uses, as the scripted model reports it.
USE = {
    "orders": {"input": 30_000, "cached": 20_000, "written": 2_000, "thinking": 0},
    "card texts": {"input": 5_000, "cached": 0, "written": 500, "thinking": 6_500},
}

# December: customer, feature, environment, number of cases. One call stands for all cases of its row.
MONTH = [("lamps", "orders", "live", 1000),
         ("bikes", "orders", "live", 500),
         ("flowers", "orders", "live", 500),
         ("flowers", "card texts", "live", 1000),
         ("our own tests", "orders", "test", 9000)]      # 100 cases, 30 nights, three tries each

LIMIT, SPENT_BEFORE = 500.0, 499.50          # the budget of the card texts in February: 50 cents are left
WORST, REAL = 0.10, 0.08                     # the highest price of one card call, and the usual one
SORRY = "No more card texts today. Your orders still work."


def script(talk):
    """This script plays the model. The tokens that it reports are in USE."""
    return say("For your brave little garden." if "card" in talk.question else "Your order comes on Monday.")


def show(records: list, bill, started: int, purse, ask):
    """Prints the bill of December, then the purse in February. bill and ask come from your file."""
    print("Special: FinOps for AI agents")
    print(f"\nDecember, the model: {sum(bill(records, 'customer').values()):.2f} dollars")
    for key in ("customer", "feature", "environment"):
        print(f"   by {key}:", ", ".join(f"{name} {money:.0f}" for name, money in bill(records, key).items()))
    print(f"\n20 card calls at once, 50 cents left: {started} start, {20 - started} get the honest sentence.")
    print(f"   spent {purse.spent:.2f} of {LIMIT:.0f} dollars")
    while purse.room(WORST):
        purse.paid(WORST, REAL)
    print("   flowers, one more card:", ask("flowers", "card texts"))
    print("   flowers, an order:     ", ask("flowers", "orders"))


class Holdings:
    """What a purse knows: its limit, what is spent, and what is held. Your Purse adds room()."""

    def __init__(self, limit: float, spent: float = 0.0):
        """What may be spent, and what is spent already."""
        self.limit, self.spent, self.held = limit, spent, 0.0
        self.lock = Lock()                        # one caller at a time looks and holds

    def paid(self, worst: float, real: float):
        """The call is over: give back what was held, and write down the real price."""
        with self.lock:
            self.held = max(0.0, self.held - worst)
            self.spent += real

    def release(self, worst: float):
        """The call failed: give back what was held. Nothing is spent here."""
        self.paid(worst, 0.0)


class Books:
    """The records and the purses of your program, and the two trials: December and the rush."""

    def __init__(self, purse_class):
        """Empty books, and fresh purses made of your class."""
        self.purse_class, self.records, self.purses = purse_class, [], {}

    def new_month(self):
        """February: the card texts have 50 cents left."""
        self.records.clear()
        self.purses.update({"card texts": self.purse_class(LIMIT, SPENT_BEFORE),
                            "orders": self.purse_class(LIMIT)})

    def december(self, ask) -> list:
        """One call for each row of the month. Returns the records."""
        self.new_month()
        self.purses["card texts"] = self.purse_class(LIMIT)     # in December the purse was not full yet
        for customer, feature, environment, cases in MONTH:
            ask(customer, feature, environment, cases)
        return list(self.records)                                   # a copy: new_month() empties the list

    def rush(self, calls: int = 20) -> int:
        """So many card calls start at the same moment. Returns how many may start."""
        self.new_month()
        purse = self.purses["card texts"]
        started = sum(purse.room(WORST) for _ in range(calls))    # all of them ask first
        for _ in range(started):
            purse.paid(WORST, REAL)                               # and pay afterwards
        return started
