# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 64, only for ADK: count the finished steps in the session database."""
import asyncio

from google.adk.sessions.sqlite_session_service import SqliteSessionService

from shared import folder


def saved_steps():
    """How many finished steps stand in the file on disk."""
    if not (folder() / "steps.db").exists():
        return 0

    async def count():
        """Each finished node left one event with its result."""
        sessions = SqliteSessionService(str(folder() / "steps.db"))
        found = (await sessions.list_sessions(app_name="shop", user_id="sam")).sessions
        total = 0
        for one in found:
            full = await sessions.get_session(app_name="shop", user_id="sam", session_id=one.id)
            total = max(total, sum(event.output is not None for event in full.events))
        return total
    return asyncio.run(count())
