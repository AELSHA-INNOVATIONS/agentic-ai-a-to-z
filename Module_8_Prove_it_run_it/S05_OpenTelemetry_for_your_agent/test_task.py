# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""S05 trains: pass the trace number on, record the outcome, and repair what the longest branch shows."""
import sys

from opentelemetry.trace import StatusCode

from shopkit.checks import check, equal

WORKS_NOW = "Two programs now tell one story, and you can point at the step that made Sam wait."


def case(task):
    """Runs one case. Gives back the shared file, the spans and the outer span."""
    task.answer(task.QUESTION)
    shared = sys.modules["shared"]
    spans = shared.STORE.get_finished_spans()
    return shared, spans, next(s for s in spans if s.name.startswith("invoke_agent"))


@check("The message carries the trace number, and no customer number", hint="TODO 1: inject(message).")
def message(task):
    shared, _, outer = case(task)
    sent = shared.MESSAGES[-1]
    equal(f"{outer.context.trace_id:032x}" in sent.get("traceparent", ""), True, "the trace number in the message")
    equal(shared.CUSTOMER in str(sent), False, "the customer number is in the message")


@check("One case makes one tree", hint="TODO 2 (after TODO 1): context = extract(message).")
def tree(task):
    spans = case(task)[1]
    equal(len({s.context.trace_id for s in spans}), 1, "the number of traces for one case")
    equal(sum(s.resource.attributes["service.name"] == "parcel-desk" for s in spans) > 1, True,
          "spans of the parcel desk in the tree")


@check("The outer span says how the case ended", hint="TODO 3: span.set_attribute(...).")
def ending(task):
    equal(case(task)[2].attributes.get("shop.outcome"), "solved", "shop.outcome")


@check("No span has an error, and Sam waits less than 6 seconds", hint="TODO 4: which address never answers?")
def fast(task):
    shared, spans, outer = case(task)
    equal([s.name for s in spans if s.status.status_code == StatusCode.ERROR], [], "spans with an error")
    equal(shared.seconds(outer) < 6, True, "a wait of less than 6 seconds")
