"""Run flags: rows where a model call failed or a check could not be met. Written to code/evaluation/flags.csv."""
from __future__ import annotations

import csv
import threading
from pathlib import Path

_LOCK = threading.Lock()
_ROWS: list[dict] = []


def reset() -> None:
    with _LOCK:
        _ROWS.clear()


def add(case_id: str, stage: str, reason: str) -> None:
    with _LOCK:
        _ROWS.append({"case_id": case_id or "", "stage": stage or "", "reason": reason[:200]})


def rows() -> list[dict]:
    with _LOCK:
        return sorted(_ROWS, key=lambda r: (r["case_id"], r["stage"], r["reason"]))


def write(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["case_id", "stage", "reason"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows())
