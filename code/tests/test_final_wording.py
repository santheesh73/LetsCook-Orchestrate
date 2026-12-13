"""REQ-W10 and REQ-W11: when nothing is booked the rationale states the actual reason; rows that ask for a comparison, creative
edit or test lead with a direct answer rendered from facts already in the row (invented cases plus sample case_34)."""
from __future__ import annotations

import csv
from types import SimpleNamespace

from letscook import renderer
from letscook.agent import Agent
from letscook.db import DATASET

CASE = {"objective": "cost_per_outcome", "secondary_metric": "refund_rate", "secondary_operator": "<=", "secondary_limit_pct": "5"}


def test_nothing_booked_names_the_real_reason_not_the_generic_one():
    cells = [{"ad": "ad_9", "scope": "scope_9", "reason": "no_cap", "pv": 3.0, "pu": "USD", "rate": 1.0}]
    row = SimpleNamespace(allocations=[], unallocated_budget_usd=50, comparisons=[], creative_recommendations=[])
    text = renderer.render(CASE, row, [], cells, {}, with_tests=False)
    assert "no ad passed" not in text
    assert "ad_9" in text and "no approved spend cap" in text


def test_sample_case_34_states_its_reason_numbers_and_timestamp():
    with open(DATASET / "sample_marketing_requests.csv", encoding="utf-8", newline="") as fh:
        c = next(r for r in csv.DictReader(fh) if r["case_id"] == "case_34")
    r = Agent().solve(c)
    assert "no ad passed" not in r.rationale.lower()
    assert "no approved spend cap" in r.rationale
    assert "5.28" in r.rationale and "0.71" in r.rationale and "00:04" in r.rationale


def test_specific_no_booking_sentence_is_not_repeated_by_the_runner_up_sentence():
    cells = [{"ad": "ad_9", "scope": "scope_9", "reason": "secondary_fail", "pv": 3.0, "pu": "USD", "rate": 7.0, "outcomes": 4}]
    row = SimpleNamespace(allocations=[], unallocated_budget_usd=50, comparisons=[], creative_recommendations=[])
    text = renderer.render(CASE, row, [], cells, {}, with_tests=False)
    assert text.count("7%") == 1


def test_comparison_lead_quotes_the_finding_once():
    from letscook.lead import comparison_lead
    comps = [{"status": "analyzed", "comparison_id": "ab-test_9", "finding": "arm_01 shows $10 spend; arm_02 shows $10 spend. Evidence level: descriptive."}]
    s = comparison_lead("What did the completed test show?", comps)
    assert "shows arm_01" not in s and s.count("arm_01") == 1 and "descriptive" in s
