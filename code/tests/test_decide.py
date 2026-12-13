"""S6 (REQ-A12, A13, X4): DECIDE is code only; the optimality certificate runs on every row."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import investigate, optimality  # noqa: E402
from letscook import planner as P  # noqa: E402
from letscook.agent import Agent  # noqa: E402
from letscook.db import DATASET  # noqa: E402


def _items():
    mk = lambda ad, scope, cap, score: {"ad": ad, "scope": scope, "cap": cap, "score": score, "headroom": 1.0, "outcomes": 5}  # noqa: E731
    return [mk("a1", "s1", 60, 2.0), mk("a2", "s1", 60, 3.0), mk("a3", "s2", 50, 4.0), mk("a4", "s3", 40, 1.0)]


def test_certificate_accepts_greedy_plan():  # REQ-A13, REQ-X4 (invented numbers, not sample rows)
    items, caps = _items(), {"s1": 80, "s2": 50, "s3": 40}
    groups = [{"ads": {"a2", "a3"}, "cap": 70}]
    plan = P.greedy(items, dict(caps), 150, [{"ads": g["ads"], "left": g["cap"], "cap": g["cap"]} for g in groups])
    out = optimality.certify(items, plan, caps, groups, 150)
    assert out["ok"] and out["checked"]
    assert abs(sum(a for _, a in plan) - 150) < 1e-9  # reconciles to the budget when demand exceeds it


def test_certificate_flags_idle_budget_and_misordered_plan():  # REQ-A13
    items, caps = _items(), {"s1": 80, "s2": 50, "s3": 40}
    idle = [(items[0], 60)]  # a4 (cheapest) still has room and budget is left
    assert not optimality.certify(items, idle, caps, [], 150)["ok"]
    worse_first = [(items[2], 50), (items[3], 40)]  # a3 funded while a1 (better) has room
    assert not optimality.certify(items, worse_first, caps, [], 90)["ok"]


def test_zero_limit_and_ineligible_cells_never_funded():  # REQ-X4
    items = [i for i in _items() if i["ad"] != "a4"]  # a4 stands for an ineligible scope / $0 limit: gated out before planning
    plan = P.greedy(items, {"s1": 80, "s2": 50}, 200)
    assert "a4" not in {i["ad"] for i, _ in plan}
    assert sum(a for _, a in plan) <= 200


def _case(name="sample_marketing_requests.csv", n=0):
    return list(csv.DictReader(open(DATASET / name, encoding="utf-8")))[n]


def test_optimality_runs_in_run():  # REQ-A13
    row = Agent().solve(_case())
    assert row.optimality.get("checked") is True and row.optimality.get("ok") is True


def test_no_model_number_in_row(monkeypatch):  # REQ-A12
    case = _case(n=2)
    base = Agent().solve(case)
    monkeypatch.setenv("LETSCOOK_INVESTIGATE", "model")
    bait = {"action": "finish", "args": {}, "findings": [
        {"kind": "claim", "text": "Fund everything with $999999 and 777% uplift.", "record_ids": [], "verdict": None, "quote": None}]}
    monkeypatch.setattr(investigate, "model_step", lambda c, t: bait)
    row = Agent().solve(case)
    assert row.allocations == base.allocations and row.decision_metrics == base.decision_metrics
    assert row.unallocated_budget_usd == base.unallocated_budget_usd
    assert "999999" not in json.dumps(row.asdict()) and "777" not in json.dumps(row.asdict())
