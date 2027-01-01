# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
"""Lesson 64, shared by both paths: our book and a toy bank, both in files, so that they survive a dead program."""
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from shopkit.shop import ORDERS

STEPS = [f"step{n}" for n in range(1, 21)]      # a case of 20 fixed steps. Step 14 pays


def folder():
    """The folder of this case. The first program chooses it, and both workers use it."""
    return Path(os.environ["CASE_FOLDER"])


def sql(command, *values):
    """One command for the small database of the shop and the bank."""
    with closing(sqlite3.connect(folder() / "shop.db", timeout=30)) as db, db:
        return db.execute(command, values).fetchall()


def fresh():
    """Empty tables for a new evening."""
    sql("CREATE TABLE wishes (order_id TEXT PRIMARY KEY, key TEXT)")     # our own book
    sql("CREATE TABLE payments (key TEXT UNIQUE, dollars INT)")            # the bank: a known key moves no money
    sql("CREATE TABLE log (step TEXT, pid INT)")                         # which program ran which step


def note(step):
    """Write down that this program runs this step. Only for our count."""
    sql("INSERT INTO log VALUES (?, ?)", step, os.getpid())


def write_down_key(order_id):
    """One key for one wish, saved before the bank is called. A second worker reads the same key."""
    sql("INSERT OR IGNORE INTO wishes VALUES (?, ?)", order_id, f"refund:{order_id}:request1")
    return sql("SELECT key FROM wishes WHERE order_id = ?", order_id)[0][0]


def bank_pay(key, order_id):
    """Pay the money. With NO_KEY set, each program sends its own key: the mistake, on purpose."""
    if os.environ.get("NO_KEY"):
        key = f"{key}:{os.getpid()}"
    sql("INSERT OR IGNORE INTO payments VALUES (?, ?)", key, ORDERS[order_id]["paid"])


def power_cut():
    """The power goes out: the program stops at once, without any clean-up. Only the first worker."""
    if os.environ.get("CRASH"):
        os._exit(1)


def report():
    """What happened: the steps of each worker, and the money in the bank's book."""
    log = sql("SELECT step, pid FROM log")
    workers = dict.fromkeys(pid for _, pid in log)
    return {"ran": [[step for step, pid in log if pid == worker] for worker in workers],
            "paid": [dollars for (dollars,) in sql("SELECT dollars FROM payments")]}
