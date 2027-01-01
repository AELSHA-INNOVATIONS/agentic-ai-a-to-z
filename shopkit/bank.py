# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""A toy bank. It knows idempotency keys, and it can lose an answer on purpose."""


class Bank:
    def __init__(self):
        self.ledger = []        # what really left our account: (key, amount)
        self.keys = {}          # the keys this bank still remembers: key -> receipt
        self.lose_answers = 0   # so many payments work, but their answer gets lost
        self.slow = 0           # so many payments arrive only when late_arrivals() is called
        self._on_the_way = []

    def pay(self, key: str, amount: float) -> dict:
        """Pay money out. A key that the bank remembers is not paid a second time."""
        if self.slow:
            self.slow -= 1
            self._on_the_way.append((key, amount))
            raise TimeoutError("no answer from the bank")
        receipt = self._book(key, amount)
        if self.lose_answers:
            self.lose_answers -= 1
            raise TimeoutError("no answer from the bank")
        return receipt

    def find(self, key: str) -> dict | None:
        """Look for a payment with this key. Looking moves no money."""
        for number, (paid_key, amount) in enumerate(self.ledger, 1):
            if paid_key == key:
                return {"status": "refunded", "amount": amount, "receipt": f"R{number}"}
        return None

    def late_arrivals(self):
        """The slow payments arrive now."""
        for key, amount in self._on_the_way:
            self._book(key, amount)
        self._on_the_way.clear()

    def forget_keys(self):
        """Real banks may delete old keys after a while. The ledger stays."""
        self.keys.clear()

    def _book(self, key, amount):
        if key not in self.keys:
            self.ledger.append((key, amount))
            self.keys[key] = {"status": "refunded", "amount": amount, "receipt": f"R{len(self.ledger)}"}
        elif self.keys[key]["amount"] != amount:
            raise ValueError("this key was used for another amount")      # a real bank refuses this, too
        return self.keys[key]
