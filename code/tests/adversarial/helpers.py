"""Shared helpers: mutate a COPY of the dataset in a temp dir (dataset/ is read-only) and run the agent on it."""
from __future__ import annotations

import csv
import shutil
import sqlite3
from pathlib import Path

from letscook.agent import Agent
from letscook.db import DATASET, DB, FILES


def sample_cases(n: int = 12) -> list[dict]:
    return list(csv.DictReader(open(DATASET / "sample_marketing_requests.csv", encoding="utf-8")))[:n]


def mutated_db(tmp: Path, *statements: str) -> DB:
    """Copy the sqlite files to tmp, apply the SQL statements, and load them into an in-memory DB."""
    for name in FILES:
        shutil.copy(DATASET / f"{name}.sqlite", tmp / f"{name}.sqlite")
    for sql in statements:
        for name in FILES:
            con = sqlite3.connect(tmp / f"{name}.sqlite")
            try:
                con.execute(sql)
                con.commit()
            except sqlite3.OperationalError:
                pass  # statement targets another table
            finally:
                con.close()
    return DB(tmp)


def solve(db: DB, case: dict):
    return Agent(db).solve(case)
