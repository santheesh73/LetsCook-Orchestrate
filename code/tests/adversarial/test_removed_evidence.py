"""Removed or corrupted evidence: the agent never invents it, never crashes, and keeps the budget identity."""
from __future__ import annotations

import json

from tests.adversarial.helpers import mutated_db, sample_cases, solve


def _funded(row) -> set[str]:
    return {a["ad_variant_id"] for a in row.allocations}


def test_removing_a_funded_ads_outcome_reports_unfunds_it(tmp_path):
    case = next(c for c in sample_cases(12) if solve(mutated_db(tmp_path), c).allocations)
    base = solve(mutated_db(tmp_path), case)
    ad = base.allocations[0]["ad_variant_id"]
    ids = ",".join(f"'{r['delivery_id']}'" for r in mutated_db(tmp_path).q("SELECT delivery_id FROM delivery_report WHERE ad_id=?", ad))  # one sqlite file per table
    db = mutated_db(tmp_path, f"DELETE FROM outcome_reports WHERE delivery_id IN ({ids})")
    row = solve(db, case)
    assert row.execution_status == "ok" and ad not in _funded(row)  # no confirmed outcome, no money
    spent = sum(a["allocation_usd"] for a in row.allocations)
    assert abs(spent + float(row.unallocated_budget_usd) - float(case["budget_usd"])) < 0.01


def test_removing_every_delivery_leaves_the_whole_budget_unallocated(tmp_path):
    case = sample_cases(1)[0]
    row = solve(mutated_db(tmp_path, "DELETE FROM delivery_report"), case)
    assert row.execution_status == "ok" and row.allocations == []
    assert float(row.unallocated_budget_usd) == float(case["budget_usd"]) and row.rationale
    json.dumps(row.asdict())


def test_removing_the_scopes_never_crashes(tmp_path):
    case = sample_cases(1)[0]
    row = solve(mutated_db(tmp_path, "DELETE FROM case_scopes"), case)
    assert row.execution_status == "ok" and row.allocations == []


def test_missing_media_files_never_crash(tmp_path):
    db = mutated_db(tmp_path, "UPDATE ads SET media_path='media/does-not-exist.jpg' WHERE media_path IS NOT NULL")
    assert all(solve(db, c).execution_status == "ok" for c in sample_cases(12))
