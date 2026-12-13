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


def test_volume_mode_ranks_outcomes_per_dollar():  # REQ-D10 (invented numbers): more outcomes per dollar is funded first
    mk = lambda ad, scope, o, s: {"ad": ad, "scope": scope, "cap": 50, "score": -(o / s), "headroom": 1.0, "outcomes": o}  # noqa: E731
    items = [mk("a1", "s1", 10, 100), mk("a2", "s2", 30, 100), mk("a3", "s3", 20, 100)]  # 0.1, 0.3, 0.2 outcomes per dollar
    plan = P.greedy(items, {"s1": 50, "s2": 50, "s3": 50}, 80)
    assert [(i["ad"], a) for i, a in plan] == [("a2", 50), ("a3", 30)]


def test_volume_mode_sample_case_03():  # REQ-D10: the one volume worked plan (a tuning-set row, not a holdout row)
    case = _case(n=0)
    case = next(r for r in csv.DictReader(open(DATASET / "sample_marketing_requests.csv", encoding="utf-8")) if r["case_id"] == "case_03")
    assert case["objective"] == "max_confirmed_outcomes"
    row = Agent().solve(case)
    want = next(r for r in csv.DictReader(open(DATASET / "sample_output.csv", encoding="utf-8")) if r["case_id"] == "case_03")
    got = sorted((a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in row.allocations)
    exp = sorted((a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]) for a in json.loads(want["allocations_json"]))
    assert got == exp and row.unallocated_budget_usd == float(want["unallocated_budget_usd"])


def test_min_outcomes_gate_binds_on_any_cell_below_it_and_is_inert_otherwise():  # REQ-D15 (invented cells)
    from letscook.agent import _gate_reason
    cell = type("C", (), {"limit": None})()
    st = {"outcomes": 4}
    assert _gate_reason(cell, st, True, 60, 5) == "below minimum confirmed outcomes"
    assert _gate_reason(cell, st, True, 60, 4) is None  # at the minimum: passes (inclusive)
    assert _gate_reason(cell, st, True, 60, None) is None  # no clause: inert


def test_min_outcomes_both_readings_agree_case_43(monkeypatch):  # REQ-D15: removing the clause changes nothing when it does not bind
    from letscook import parse
    row = Agent().solve(next(r for r in csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8")) if r["case_id"] == "case_43"))
    mins = [m["qualifying_outcomes"] for m in row.decision_metrics]
    base = parse.scanner_reading
    def no_min(case, lr):
        r, s = base(case, lr)
        r["min_confirmed"] = None
        return r, s
    monkeypatch.setattr(parse, "scanner_reading", no_min)
    other = Agent().solve(next(r for r in csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8")) if r["case_id"] == "case_43"))
    assert other.allocations == row.allocations and other.unallocated_budget_usd == row.unallocated_budget_usd
    assert mins  # the row had candidate cells to compare
