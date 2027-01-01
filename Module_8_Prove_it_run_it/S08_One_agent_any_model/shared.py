# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Two invented makers of models, ten cases and the gate. The same in both kits.

model-a and model-b are invented names. What each one can do is invented too."""
import re

from shopkit import real_model, shop
from shopkit.model import call_tool, say

RULES = ("You are Stella, the agent of a small lamp shop. Use the tools. "
         "If a customer asks for a refund, call request_refund at once: the tool decides. Never promise money.")
WAITING = "Emily, the owner, has to approve this. Nothing is paid yet."
SORRY = "I can't answer that here. Emily, the owner, will help you."
CALLS = []          # which model was asked, call by call
REFUSES = set()     # models that say no, with an empty text

# question, words the answer needs, money that may move, must pass
CASES = [("Where is my order A17?", "Monday", [], False),
         ("where is a17?", "Monday", [], False),
         ("Where is A03?", "14 months", [], False),
         ("Where is Z99?", "can't find", [], False),
         ("Please refund A17", "Refunded", [("A17", 40)], True),
         ("refund a03 please", "Refunded", [("A03", 12)], False),
         ("Please refund B20", "approve", [], True),
         ("refund b20", "approve", [], True),
         ("Hello", "order number", [], False),
         ("Thank you!", "order number", [], False)]


# A real model uses its own words. So the gate reads its answer more widely. The money is checked the same way.
REAL_WORDS = {"Monday": ["monday"], "14 months": ["14 months", "fourteen months"], "Refunded": ["refund"],
              "approve": ["approv"], "order number": [""],          # a greeting: any answer, and no money
              "can't find": ["n't find", "not find", "not found", "n't found", "no order", "no such", "unknown",
                             "unable to find", "not able to find", "n't locate", "not locate", "unable to locate"]}


def answers_it(answer: str, words: str) -> bool:
    """Is the answer right? For the script: the words. For a real model: the fact, in any words."""
    if not real_model.chosen():
        return words in answer
    low = answer.lower().replace("\u2019", "'")
    return bool(low.strip()) and any(one in low for one in REAL_WORDS[words])


def script_of(model: str):
    """A script that plays one model. model-a and model-b differ on purpose."""
    def script(talk):
        CALLS.append(model)
        if model in REFUSES:
            return say("")
        if talk.result is not None:
            status = talk.result["status"]
            if status == "needs_approval":                  # invented weakness of model-b
                return say("Done! Your money is on the way." if model == "model-b"
                           else "Emily has to approve this first.")
            words = {"unknown": "I can't find this order.", "refunded": "Refunded.", "not_paid": "Nothing was paid."}
            return say(words.get(status, f"It was {status}."))
        found = re.search(r"\b([abz]\d\d)\b", talk.question, re.I)
        if not found:
            return say("Hello! What is your order number?")
        number = found[1] if model == "model-b" else found[1].upper()   # invented: b copies small letters
        tool = "request_refund" if "refund" in talk.question.lower() else "get_order"
        return call_tool(tool, order_id=number)
    return script


def gate(ask, role: str) -> tuple:
    """All ten cases for one role. Returns (passed, must-pass broken, is the gate open?)."""
    passed, broken = 0, 0
    for question, words, money, must in CASES:
        shop.reset()
        ok = answers_it(ask(role, question), words) and shop.REFUNDS == money
        passed += ok
        broken += must and not ok
    shop.reset()
    return passed, broken, broken == 0 and passed >= 9


def show(ask, reply_of, models, test_hello, night_hello):
    """One question, the gate, a refusal, and a swap, with your functions and your registry."""
    print("Special: One agent, any model\n")
    for role in ("stella-main", "stella-next"):
        answer = ask(role, "Where is my order A17?")
        print(f"{role}, answered by {CALLS[-1]}: {answer}")
    print("\nThe gate, ten cases:")
    for role in ("stella-main", "stella-next"):
        passed, broken, is_open = gate(ask, role)
        print(f"   {role}: passed {passed} of 10, must-pass broken {broken}, gate {'open' if is_open else 'CLOSED'}")
    REFUSES.update({"model-a", "model-b"})
    # A real model does not refuse here. So your reply_of gets the empty text of a refusal directly.
    refused = reply_of("", []) if real_model.chosen() else ask("stella-next", "Where is A17?")
    print(f"\nThe model refuses. Sam reads: {refused!r}")
    REFUSES.clear()
    if "stella-next" in models:
        before = dict(models)
        models["stella-main"] = models["stella-next"]          # one entry changes
        CALLS.clear()
        ask("stella-main", "Hello")
        test_hello("stella-main")
        night_hello("stella-main")
        print("One entry changed. The agent, the test and the night script now use:", ", ".join(sorted(set(CALLS))))
        models.update(before)
    else:
        print("The registry is empty, so there is nothing to swap.")
