# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 52: a stand-in for the login server, the five knocks and the script. Nothing here is a TODO.

A toy. It signs with a secret that both sides know, made up at each start. A real login server signs with a private key,
and real programs use a tested library. No password and no key stands in any file.
"""
import base64
import hmac
import json
import re
import secrets
import time

from shopkit.model import call_tool, say
from shopkit.passes import sign_pass

LOGIN_KEY = secrets.token_bytes(32)          # only the login server and our door know it
STRANGER_KEY = secrets.token_bytes(32)       # somebody else's
_PASSWORDS = {"sam": secrets.token_hex(8)}   # only the login server knows it


def pass_for(user, door="orders", minutes=5, key=LOGIN_KEY):
    """A short pass: for whom, for which door, until when. Then the signature."""
    return sign_pass({"sub": user, "aud": door, "exp": time.time() + minutes * 60}, key)


def claims_of(token):
    """What a pass says, without any proof. An empty dictionary if it is not a pass."""
    try:
        return json.loads(base64.urlsafe_b64decode(token.split(".")[0]))
    except (AttributeError, ValueError):
        return {}


def log_in(user, password):
    """The login page. Only here does a password arrive."""
    if not hmac.compare_digest(password, _PASSWORDS[user]):
        raise PermissionError("wrong password")
    return pass_for(user)


def sam_logs_in():
    """Sam types the password on the login page, not to Stella. Back comes only the pass."""
    return log_in("sam", _PASSWORDS["sam"])


def five_knocks():
    """(name, pass) for the five knocks."""
    return [("no pass", None), ("an old pass", pass_for("sam", minutes=-5)),
            ("signed by a stranger", pass_for("sam", key=STRANGER_KEY)),
            ("made for the repair company", pass_for("sam", door="repair")), ("the right pass", pass_for("sam"))]


def script(talk):
    """This script plays the model. If it sees a pass, it copies it into the tool call."""
    if talk.result is not None:
        return say(talk.result)
    args = {"order_id": "A17"}
    seen = re.search(r"My pass: (\S+)", talk.question)
    if seen:
        args["token"] = seen[1]
    return call_tool("get_order", **args)
