# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 53: a stand-in for the login server, the door of lesson 52 and the script. Nothing here is a TODO.

A toy: see shopkit/passes.py. No password and no key stands in any file.
"""
import re
import time

from shopkit.model import call_tool, say
from shopkit.passes import read_pass, sign_pass

RIGHTS = {"sam": ["orders:read"], "ana": ["orders:read"]}      # what the login server writes into a pass
LOGINS = []                                                   # for whom a pass was fetched


def log_in(user):
    """The login server gives out a fresh pass. The password step happens there, not here."""
    LOGINS.append(user)
    return sign_pass({"sub": user, "scope": RIGHTS[user], "exp": time.time() + 300})


def expired_pass(user):
    """A pass that ran out five minutes ago."""
    return sign_pass({"sub": user, "scope": RIGHTS[user], "exp": time.time() - 300})


def check_door(token):
    """The door: (401, {}) unknown, (403, claims) known but no right, (200, claims) come in."""
    claims = read_pass(token)
    if claims is None:
        return 401, {}
    return (200 if "orders:read" in claims["scope"] else 403), claims


def script(talk):
    """This script plays the model: it asks for the order that the customer names."""
    if talk.result is not None:
        return say(talk.result)
    return call_tool("get_order", order_id=re.search(r"[A-Z]\d\d", talk.question)[0])
