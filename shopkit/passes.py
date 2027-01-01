# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""A signed pass: what it says, a dot, and the signature. Lesson 52 explains it, lessons 53 and 54 use it.

A toy. It signs with a secret that both sides know, made up at each start. A real login server signs with a private key,
and real programs use a tested library.
"""
import base64
import hashlib
import hmac
import json
import secrets
import time

KEY = secrets.token_bytes(32)


def sign(body: str, key: bytes = KEY) -> str:
    """The signature of a text."""
    return hmac.new(key, body.encode(), hashlib.sha256).hexdigest()


def sign_pass(claims: dict, key: bytes = KEY) -> str:
    """A pass that says these things."""
    body = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode()
    return f"{body}.{sign(body, key)}"


def read_pass(token: str, key: bytes = KEY) -> dict | None:
    """What a signed and valid pass says. Otherwise None."""
    body, _, signature = token.partition(".")
    if not hmac.compare_digest(signature.encode(), sign(body, key).encode()):
        return None
    claims = json.loads(base64.urlsafe_b64decode(body))
    return claims if claims["exp"] > time.time() else None
