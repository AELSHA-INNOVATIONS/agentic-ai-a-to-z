# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""The stand-in models, 20 cases and the sums. The same in both kits.

Everything about the three models is INVENTED: what each can do, its price and its time."""
import re

from shopkit import shop
from shopkit.model import call_tool, call_tools, mentions, say
from shopkit.real_model import no_mistake

PRICE = {"small": 0.001, "middle": 0.004, "big": 0.015}   # dollars for one call, invented
SECONDS = {"small": 0.5, "middle": 1.0, "big": 2.5}       # for one call, invented
PERSON = 3.00                                             # a failed case that a person repairs, invented
ALL_BIG = {"lead": "big", "orders": "big", "writer": "big", "strong": "big"}
CALLS = []          # (job, model), call by call
RULES = {           # the scripts don't need them, a real model does: without the last sentence, it can ask for ever
    "lead": "You lead a small team for a lamp shop. Ask the orders helper once for each order number in the message. "
            "Then ask the writer once, with the message and the facts. Then repeat the writer's text. Ask nobody again.",
    "orders": "Look up the order once with get_order. Then answer with exactly what it says.",
    "writer": "Write one or two friendly sentences to the customer. Use only the facts that you are given."}


def numbers(text: str) -> list:
    """The order numbers in a text."""
    return re.findall(r"\b[AB]\d\d\b", text)


def lead_plan(model: str, message: str) -> list:
    """Which orders does this model look up, as the leader?"""
    found = numbers(message)
    if model == "small":
        return found[:1]                                   # sees only the first order
    if "missing" in message:
        return found[1:] if model == "big" else found[:1]
    return found


def script_of(model: str):
    """A script that plays one model. Which job it has, it sees from its tools."""
    def script(talk):
        said = next(line.text for line in talk if line.role == "user")
        leader = [name for name in talk.tools if name.endswith("orders")]
        if leader:
            CALLS.append(("lead", model))
            if talk.result is None:                        # first the plan
                return call_tools(*[call_tool(leader[0], request=n) for n in lead_plan(model, said)])
            writer = leader[0].replace("orders", "writer")
            if talk[-1].tool != writer:                    # then the writer
                return call_tool(writer, request=said + " | " + "; ".join(str(r) for r in talk.results()))
            return say(str(talk.result))
        if "get_order" in talk.tools:
            CALLS.append(("orders", model))
            return call_tool("get_order", order_id=said) if talk.result is None else say(str(talk.result))
        CALLS.append(("writer", model))
        message, _, facts = said.partition(" | ")
        sorry = "Sorry about that. " if "broken" in message and model != "small" else ""
        return say(sorry + (facts or message))
    return script


def status(order_id: str) -> str:
    """One fact about one order of the shop."""
    return f"{order_id}: {shop.get_order(order_id).get('status', 'no such order')}"


def case(message: str, *needed: str) -> tuple:
    """A message, the facts that the answer needs, and is it a complaint?"""
    return message, [status(n) for n in needed], "broken" in message


CASES = ([case(f"Where is {n}?", n) for n in ("A17", "A03", "B20")] * 4          # 12 simple
         + [case("Where are A17 and A03?", "A17", "A03"), case("Status of A03 and B20, please.", "A03", "B20"),
            case("B20 and A17: where are they?", "B20", "A17"), case("Where are A03 and A17?", "A03", "A17")]
         + [case("I got A17, but A03 is missing.", "A03"), case("B20 is here, but A17 is missing.", "A17")]
         + [case("A17 arrived broken!", "A17"), case("My lamp B20 is broken.", "B20")])


def gives(answer: str, fact: str, several: bool) -> bool:
    """Does the answer hold this fact? It may use its own words, but the day or the time must be there."""
    order, status_words = fact.split(": ")
    when = status_words.removeprefix("delivered ").removeprefix("on ").removesuffix(" ago")
    return mentions(answer, when) and (not several or order in answer)


def score(ask) -> dict:
    """All 20 cases: how many solved, the model bill, the price per solved case, the time."""
    solved, money, seconds, went_up = 0, 0.0, 0.0, 0
    for message, facts, complaint in CASES:
        CALLS.clear()
        answer = ask(message)
        solved += all(gives(answer, f, len(facts) > 1) for f in facts) and (not complaint or "sorry" in answer.lower())
        money += sum(PRICE[m] for _, m in CALLS)
        seconds += sum(SECONDS[m] for _, m in CALLS)
        went_up += [job for job, _ in CALLS].count("lead") > 3     # a normal case has 3 calls of the lead
    per_solved = (money + PERSON * (len(CASES) - solved)) / max(solved, 1)
    return {"solved": solved, "bill": money, "per_solved": per_solved, "seconds": seconds / len(CASES),
            "went_up": went_up}


def wrong_seats(ask, seats: dict) -> list:
    """Which job ran on another model than its seat says?"""
    CALLS.clear()
    ask("Where is A17?", seats)
    return sorted({f"{job} ran on {model}" for job, model in CALLS if model != seats[job]})


def line(name: str, row: dict):
    """One line of the table."""
    print(f"{name:26} solved {row['solved']:2}/20   bill ${row['bill']:.2f}   "
          f"per solved ${row['per_solved']:.3f}   {row['seconds']:4.1f} s")


def show(ask, seats, one_seat, registry):
    """The table: whole teams, one seat at a time, and the small leader with a strong one behind it."""
    print("Special: The right model for each agent")
    print("(what the models can do, their prices and times are invented)\n")
    big = score(lambda q: ask(q, ALL_BIG))
    small = score(lambda q: ask(q, dict.fromkeys(ALL_BIG, "small")))
    line("all big", big)
    line("all small", small)
    print("\nFrom all big, one seat changed:")
    for role, model in (("lead", "small"), ("orders", "small"), ("writer", "small"), ("writer", "middle")):
        line(f"   {role}: {model}", score(lambda q: ask(q, one_seat(role, model))))
    print("\nYour registry:")
    for role, (model, why) in registry.items():
        print(f"   {role:7} {model:7} {why or '(no reason written)'}")
    line("your team", score(lambda q: ask(q, seats())))
    row = score(lambda q: ask(q, seats() | {"lead": "small"}, cascade=True))
    line("small leader first", row)
    print(f"   cases that went up to the strong model: {row['went_up']}")
    print("Seats that ran on another model:", ", ".join(wrong_seats(ask, seats())) or "none")
    no_mistake(small["solved"] < big["solved"])      # with one real model, every seat is the same
