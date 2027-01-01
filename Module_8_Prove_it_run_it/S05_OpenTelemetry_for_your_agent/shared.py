# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Special 5, shared by both paths: two programs that write spans, a clock of our own, and the script for Stella."""
import contextvars
from contextlib import contextmanager

from opentelemetry import trace
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from opentelemetry.trace import StatusCode

from shopkit.model import call_tool, say

QUESTION = "Where is my parcel? Order A17. I live at Rose Street 5."
ANSWER = "Your parcel is at your post office."
CUSTOMER = "c-17"                        # a number, never a name
STORE = InMemorySpanExporter()           # our trace store: a list in memory, so no collector is needed
MESSAGES = []                            # every message that went to the parcel desk
CLOCK = [1]                              # our own clock, in billionths of a second. Nothing really waits


def program(name):
    """The tracer of one program. Its name stands on each of its spans."""
    provider = TracerProvider(resource=Resource.create({"service.name": name}))
    provider.add_span_processor(SimpleSpanProcessor(STORE))
    return provider.get_tracer("s05")


SHOP, DESK = program("lamp-shop"), program("parcel-desk")


def wait(seconds):
    """Time goes by, on our own clock."""
    CLOCK[0] += round(seconds * 1e9)


@contextmanager
def timed(tracer, name, context=None):
    """One span, timed with our clock. Without a context it hangs under the span that is open now."""
    span = tracer.start_span(name, context=context, start_time=CLOCK[0])
    with trace.use_span(span):
        try:
            yield span
        finally:
            span.end(end_time=CLOCK[0])


def get_order(order_id: str) -> str:
    """Look up one lamp order."""
    return "Moon lamp, sent on Monday"


def script(talk):
    """This script plays the model. Each of its calls takes 1.3 seconds."""
    with timed(SHOP, "chat example-model"):
        wait(1.3)
    done = len(talk.results())
    if done < 2:
        return call_tool(("get_order", "track_parcel")[done], order_id="A17")
    return say(ANSWER)


def ask_register(name):
    """One register for parcels. The old one was switched off on Monday: it never answers."""
    with timed(DESK, "ask " + name) as span:
        if name == "old-register":
            wait(5.0)                    # we wait this long, then we give up
            span.set_attribute("error.type", "timeout")
            span.set_status(StatusCode.ERROR)
            return None
        wait(1.4)
        return ANSWER


def send(desk, message):
    """Send the message to the other program. It gets the message, and nothing else of ours."""
    MESSAGES.append(dict(message))
    wait(0.2)
    reply = contextvars.Context().run(desk, message)        # an empty room: no open span travels along
    wait(0.2)
    return reply


def outcome(said):
    """Was the case solved, or did it go to a person?"""
    return "to a person" if "colleague" in said else "solved"


def start_again():
    """Empties the trace store and the list of messages, and sets the clock back."""
    STORE.clear()
    MESSAGES.clear()
    CLOCK[0] = 1


def seconds(span):
    """How long one span was open."""
    return (span.end_time - span.start_time) / 1e9


def show():
    """Prints the spans as trees: a child stands under the span that called it."""
    spans = sorted(STORE.get_finished_spans(), key=lambda s: s.start_time)
    ids = {s.context.span_id for s in spans}

    def branch(span, depth):
        """One span, then everything under it."""
        error = "  ERROR" if span.status.status_code == StatusCode.ERROR else ""
        print(f"{'  ' * depth + span.name:<36}{seconds(span):>5.1f} s{error}")
        for child in spans:
            if child.parent and child.parent.span_id == span.context.span_id:
                branch(child, depth + 1)

    print("Special 5: OpenTelemetry for your agent\n")
    for root in (s for s in spans if not s.parent or s.parent.span_id not in ids):
        print(f"A tree, from the program {root.resource.attributes['service.name']}:")
        branch(root, 1)
    print("\nTraces for one case:", len({s.context.trace_id for s in spans}))
    outer = next(s for s in spans if s.name.startswith("invoke_agent"))
    print("Outcome on the outer span:", outer.attributes.get("shop.outcome", "nothing"))
