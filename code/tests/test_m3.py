import csv

import pytest

from proofplan.agent import Agent
from proofplan.creative import ts
from proofplan.db import DATASET as DS


@pytest.fixture(scope="module")
def agent():
    return Agent()


def case(cid, f="marketing_requests.csv"):
    with open(DS / f, encoding="utf-8", newline="") as fh:
        return next(r for r in csv.DictReader(fh) if r["case_id"] == cid)


def test_ts_format():
    assert ts(3000) == "00:03" and ts(7800) == "00:07.8" and ts(65000) == "01:05"


# Hand-calculated before running: 2 arms x $25 = $50; budget $150 - $90 rollout = $60 left -> fits.
def test_test_price_fits(agent):
    r = agent.solve(case("case_636", "sample_marketing_requests.csv"))
    p = next(c for c in r.comparisons if c["status"] == "proposed")
    assert (p["estimated_cost_usd"], p["available_for_test_usd"], p["fits_budget"]) == (50, 60, True)


# $150 - $120 rollout = $30 left; test costs $50 -> shortfall $20.
def test_test_price_shortfall(agent):
    r = agent.solve(case("case_637", "sample_marketing_requests.csv"))
    p = next(c for c in r.comparisons if c["status"] == "proposed")
    assert (p["estimated_cost_usd"], p["available_for_test_usd"], p["fits_budget"], p["shortfall_usd"]) == \
        (50, 30, False, 20)


def test_completed_ab_numbers(agent):
    r = agent.solve(case("case_01", "sample_marketing_requests.csv"))
    a = next(c for c in r.comparisons if c["status"] == "analyzed")
    assert a["comparison_id"] == "ab-test_01" and a["arms"] == ["arm_01", "arm_02"]
    f = a["finding"]
    assert "$6 per outcome" in f and "12% seven day uninstall rate (missed the 10% limit" in f
    assert "$9 per outcome" in f and "4% seven day uninstall rate (met the 10% limit" in f


def test_two_variable_test_is_not_isolated(agent):
    r = agent.solve(case("case_32", "sample_marketing_requests.csv"))
    a = next(c for c in r.comparisons if c["status"] == "analyzed")
    assert "isolated attribution" not in a["finding"]


def test_video_segment_reference(agent):  # 29/549 = 5.28 per 100 beats 7/980 = 0.71 in the opening
    r = agent.solve(case("case_34", "sample_marketing_requests.csv"))
    rec = r.creative_recommendations[0]
    assert rec["reference"] == "00:04–00:07.8" and rec["source_id"] == "video-segment_473"
    assert "5.28 per 100" in rec["reason"] and "0.71 per 100" in rec["reason"]


def test_test_mode_is_not_a_test_request(agent):
    r = agent.solve(case("case_24", "sample_marketing_requests.csv"))
    assert r.comparisons == []
