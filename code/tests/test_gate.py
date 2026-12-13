"""S8: evaluation/gate.py prints the R3 gate lines from the run's traces (pure helpers tested on invented traces)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluation"))
import gate  # noqa: E402

TRACES = [
    {"case_id": "c1", "parse": {"status": "agreed"}, "optimality": {"checked": True, "ok": True},
     "opened_records": [{"opened_by": "model", "record_ids": ["delivery_1"]}, {"opened_by": "code", "record_ids": ["delivery_2"]}]},
    {"case_id": "c2", "parse": {"status": "resolved"}, "optimality": {"checked": True, "ok": False},
     "opened_records": [{"opened_by": "code", "record_ids": ["delivery_3"]}]},
]


def test_parse_counts_and_agreement():
    counts, rate = gate.parse_counts(TRACES)
    assert counts == {"agreed": 1, "resolved": 1} and rate == 0.5


def test_code_share_of_cited_records():
    refs = {"c1": ["delivery_1", "delivery_2"], "c2": ["delivery_3"]}
    assert gate.code_share(TRACES, refs) == (2, 3)  # delivery_1 was opened by the model


def test_optimality_line_counts_failures():
    assert gate.optimality_counts(TRACES) == (2, 1)


def test_usage_by_stage():
    usage = [{"stage": "parse", "case_id": "c1", "cost_usd": 0.01, "cached": False},
             {"stage": "parse", "case_id": "c2", "cost_usd": 0.01, "cached": True},
             {"stage": "write", "case_id": "c1", "cost_usd": 0.02, "cached": False}, {"input_tokens": 5}]
    by = gate.calls_by_stage(usage, ["c1", "c2"])
    assert by["parse"] == {"cases": 2, "calls": 2, "cached": 1, "cost_usd": 0.02} and by["write"]["cases"] == 1
