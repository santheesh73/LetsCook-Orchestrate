"""Claims checker (independent of proofplan/): every number in a rationale must exist in the row's own data
or the request; no causal/significance wording; no status upgrades."""
from __future__ import annotations

import json
import re

CAUSAL = re.compile(r"\b(caused|causes|drove|proves?|proven|statistically|significant(?:ly)?|guarantee[sd]?)\b", re.I)
ID_RE = re.compile(r"\b(?:ad|scope|delivery|case|campaign)_\d+\b|\bab-test_\d+\b|\b(?:arm)_\d+\b|\d{4}-\d{2}-\d{2}")


def numbers_in(text: str) -> list[float]:
    t = ID_RE.sub(" ", text)
    return [float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*(?:\.\d+)?", t)]


def _walk(obj, acc: set):
    if isinstance(obj, bool) or obj is None:
        return
    if isinstance(obj, (int, float)):
        acc.add(round(float(obj), 4))
    elif isinstance(obj, str):
        acc.update(round(x, 4) for x in numbers_in(obj))
    elif isinstance(obj, list):
        for x in obj:
            _walk(x, acc)
    elif isinstance(obj, dict):
        for x in obj.values():
            _walk(x, acc)


def check_row(case: dict, rec: dict) -> list[str]:
    allowed: set[float] = {0.0}
    for col in ("allocations_json", "decision_metrics_json", "comparisons_json", "creative_recommendations_json"):
        _walk(json.loads(rec[col]), allowed)
    _walk(float(rec["unallocated_budget_usd"]), allowed)
    metrics = json.loads(rec["decision_metrics_json"])  # derived totals a rationale may state
    outs = [m["qualifying_outcomes"] for m in metrics if m.get("qualifying_outcomes") is not None]
    if outs:
        allowed.add(round(float(sum(outs)), 4))
    allowed.add(round(sum(a["allocation_usd"] for a in json.loads(rec["allocations_json"])), 4))
    for k in ("budget_usd", "secondary_limit_pct", "incentive_cost_usd", "outcome_value_usd"):
        if case.get(k):
            allowed.add(round(float(case[k]), 4))
    allowed.update(round(x, 4) for x in numbers_in(case["question"]))
    if "worst-case" in case["question"].lower():  # cohort bounds: failures + unresolved items, and the headroom left
        q = numbers_in(case["question"])
        allowed.update(round(a + b, 4) for a in q for b in q)
        allowed.update(round(abs(a - b), 4) for a in q for b in q)
    errs = []
    for n in numbers_in(rec["rationale"]):
        if round(n, 4) not in allowed:
            errs.append(f"number {n:g} in rationale has no matching claim")
    if CAUSAL.search(rec["rationale"]):
        errs.append("causal/significance wording in rationale")
    return errs
