"""R5: evaluation.md carries Evidence / Reasoning / Decision per case, built from the run's own trace and row."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluation"))
import report  # noqa: E402

ROW = {"case_id": "c1", "allocations_json": '[{"ad_variant_id":"ad_1","scope":{"scope_id":"scope_1"},"allocation_usd":50}]',
       "unallocated_budget_usd": "10", "evidence_refs_json": '[{"source_id":"c1","detail":"x"},{"source_id":"delivery_9","detail":"y"}]',
       "rationale": "Fund ad_1 for $50."}
TRACE = {"case_id": "c1", "parse": {"status": "agreed"}, "optimality": {"checked": True, "ok": True, "method": "greedy certificate"},
         "investigation": {"steps": 5, "findings": [{"kind": "claim"}], "dropped": 1, "cap_hit": False},
         "opened_records": [{"tool": "deliveries", "opened_by": "model", "record_ids": ["delivery_9"]},
                            {"tool": "scopes", "opened_by": "code", "record_ids": ["scope_1"]}]}


def test_case_section_has_the_three_headings_and_trace_steps():
    md = report.case_section(ROW, TRACE, "PASS", ["checks 2-5, 9 passed"])
    for h in ("**Evidence**", "**Reasoning**", "**Decision**"):
        assert h in md
    assert "agreed" in md and "5 steps" in md and "1 finding dropped" in md and "greedy certificate" in md
    assert "ad_1" in md and "$10 unallocated" in md and "PASS" in md
    assert "model-opened 1" in md and "code-opened 1" in md


def test_section_without_a_trace_says_so():
    assert "no trace" in report.case_section(ROW, None, "PASS", [])


def test_holdout_score_counts_matches():
    labels = [{"case_id": "c1", "holdout": 1, "expected": {"allocations": [{"ad": "ad_1", "scope": "scope_1", "usd": 50}], "unallocated_usd": 10}},
              {"case_id": "c2", "holdout": 0, "expected": {"allocations": [], "unallocated_usd": 5}}]
    assert report.holdout_score(labels, {"c1": ROW}) == (1, 1)


def test_holdout_score_skips_a_label_whose_row_is_not_in_a_partial_output():
    # a `--limit 5` run writes 5 rows; the evaluator must report the holdout labels it can score instead of raising KeyError
    labels = [{"case_id": "c1", "holdout": 1, "expected": {"allocations": [{"ad": "ad_1", "scope": "scope_1", "usd": 50}], "unallocated_usd": 10}},
              {"case_id": "c9", "holdout": 1, "expected": {"allocations": [], "unallocated_usd": 5}}]
    assert report.holdout_score(labels, {"c1": ROW}) == (1, 1)
    assert report.holdout_score(labels, {}) == (0, 0)
