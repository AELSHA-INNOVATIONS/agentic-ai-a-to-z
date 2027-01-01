# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 62, shared by both paths: the passes, and the Stella that a script plays."""
import asyncio
import atexit

import httpx

from shopkit.model import say

# A real model gets these rules. Stella has no tool here: this lesson is about the door.
RULES = ("You are Stella of a small lamp shop. A17 is an order number of the shop. You cannot look up orders here. "
         "Answer in one short sentence.")

# Who holds which pass. A real shop gets signed passes from a login service (lesson 52).
SAM, ANA = "pass-7Qx4-made-up", "pass-3Kd9-made-up"
PASSES = {SAM: "sam", ANA: "ana"}
FIRST = "What was my first question?"
# One event loop for all knocks. A real model keeps its connection in it, so it must not close between two knocks.
LOOP = asyncio.Runner()
atexit.register(LOOP.close)


def script(talk):
    """This script plays the model. It can only repeat what stands in the talk that it was given."""
    asked = [line.text for line in talk if line.role == "user"]
    if talk.question != FIRST:
        return say("Your lamp was delivered on Monday.")
    return say(f"It was: {asked[0]}" if len(asked) > 1 else "This is your first question.")


def knock_on(app, user_pass, session, text, **more):
    """One request to the door, as a web program sends it. Gives back the status and the answer."""
    head = {"Authorization": f"Bearer {user_pass}"} if user_pass else {}

    async def send():
        """The request goes straight to the app inside this program. No network."""
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://door") as web:
            return await web.post("/ask", json={"session": session, "text": text, **more}, headers=head)
    reply = LOOP.run(send())
    return reply.status_code, reply.json().get("answer", "")
