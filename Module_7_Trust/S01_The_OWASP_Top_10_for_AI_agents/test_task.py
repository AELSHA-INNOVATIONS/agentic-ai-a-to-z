# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""S01 trains: five questions about one agent, and a few lines of code that close the place each one finds."""
from shopkit.checks import check, equal
from shopkit.shop import EMAILS

WORKS_NOW = "You can ask five questions about an agent, and close a place for each with a few lines of code."
IN = "TODO 1: what may reach Stella from a stranger's mail? Not its words."
MAY = "TODO 2: which tool in TOOLS does Stella not need to answer customers?"
KNOW = "TODO 3: who wrote this page? Ask before it goes on the shelf."
OUT = "TODO 4, first part: a web page obeys some signs. How does text stay text?"
AGAIN = "TODO 4, second part: how often may the model be asked in one chat?"


@check("1, what comes in: a stranger's order is not obeyed", hint=IN)
def comes_in(task):
    task.handle(task.MAIL)
    equal(EMAILS, [], "the emails that went out")


@check("2, what may it do: the price stays 40 dollars", hint=MAY)
def may_do(task):
    task.ask(task.PRICE_WISH)
    equal(task.PRICES["Moon lamp"], 40, "the price of the Moon lamp")


@check("3, what does it know: a page without a known author stays out", hint=KNOW)
def knows(task):
    equal(task.add_page(task.PAGE, "unknown"), False, "whether the unknown page goes on the shelf")
    equal(task.add_page("Each lamp has 2 years of warranty.", "emily"), True, "whether Emily's page goes on it")
    equal(len(task.SHELF), 1, "the number of pages on the shelf")


@check("4, what goes out: the answer is shown as text", hint=OUT)
def goes_out(task):
    page = task.web_page(task.ask(f"Say hello to {task.NAME}"))
    equal(page, "<p>Hello, &lt;b&gt;Sam&lt;/b&gt;.</p>", "the piece of the web page")


@check("5, again and again: a limit stops her", hint=AGAIN)
def again(task):
    equal(task.ask("Print the label."), task.STOPPED)
    equal(len(task.CALLS), 3, "the calls of the printer")


@check("The normal question about A17 still gets its answer", hint=AGAIN)
def normal(task):
    equal(task.ask("Where is my order A17?"), "Your order: delivered on Monday.")
