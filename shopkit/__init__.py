# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""shopkit: the small toolbox behind every task of this course.

shop.py           the lamp shop: orders, payments, emails
bank.py           a toy bank that can lose an answer
model.py          the talk that a stand-in model reads, and the replies it can give
for_langgraph.py  the stand-in model for LangChain and LangGraph
for_adk.py        the stand-in model for Google ADK, and a short way to run an agent
real_model.py     a real model instead of the script, if you choose one in .env
progress.py       your path and your progress, in two small local files
checks.py         the checks behind `python check.py`

You need only one of the two kits: nothing here loads the other one.

Nothing here needs a key, a network or money: a small script plays the model. That is the default.
"""
import logging
import os
import warnings

# Both kits can send traces to a service. The tasks never need that, so it stays off.
os.environ.setdefault("LANGSMITH_TRACING", "false")

# The kits warn about experimental parts. That is useful at work, but noise in a lesson.
# Errors still reach you: they stop the program, or check.py shows them.
warnings.filterwarnings("ignore", message=r".*\[EXPERIMENTAL\].*")
logging.getLogger("google_adk").setLevel(logging.CRITICAL)
