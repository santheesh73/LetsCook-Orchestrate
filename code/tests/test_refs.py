"""R4: evidence_refs cite the request and every eligible scope (AGENTS.md: cite the records behind each claim and check the eligible markets)."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook.agent import Agent  # noqa: E402
from letscook.db import DATASET, DB  # noqa: E402


def _cases(n: int) -> list[dict]:
    return list(csv.DictReader(open(DATASET / "sample_marketing_requests.csv", encoding="utf-8")))[:n]


def test_request_and_eligible_scopes_are_cited():
    db = DB()
    for case in _cases(5):
        row = Agent(db).solve(case)
        cited = {r["source_id"]: r["detail"] for r in row.evidence_refs}
        assert case["case_id"] in cited
        eligible = {s["scope_id"]: s for s in db.q("SELECT * FROM case_scopes WHERE case_id=? AND eligible=1", case["case_id"])}
        ineligible = {s["scope_id"] for s in db.q("SELECT * FROM case_scopes WHERE case_id=? AND eligible=0", case["case_id"])}
        assert set(eligible) <= set(cited) and not (ineligible & set(cited))
        for sid, s in eligible.items():
            assert f"${s['max_spend_usd']:g}" in cited[sid] or s["max_spend_usd"] is None


def test_refs_stay_valid_json_and_unique():
    row = Agent().solve(_cases(1)[0])
    keys = [(r["source_id"], r["detail"]) for r in row.evidence_refs]
    assert len(keys) == len(set(keys))
    json.dumps(row.evidence_refs)
