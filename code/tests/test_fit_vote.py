"""REQ-PF5: the placement-fit verdict is the majority of FIT_VOTE (3) judge runs; an unstable verdict books nothing.
Invented ads and stub judges only (no model)."""
from __future__ import annotations

from letscook import fit

ADS = {"ad_a": {"ad_copy": "Fresh pizza in Lisbon. Order now.", "cta": "Order Now", "media_path": None, "digest": ""},
       "ad_b": {"ad_copy": "Fresh pizza delivered fast.", "cta": "Learn More", "media_path": None, "digest": ""}}
SRC = {"question": "Placement approval requires the shipped creative to use Order Now."}
J_A = {"requirement_found": True, "candidates": [],
       "facets": [{"id": "f0", "kind": "cta", "text": "Order Now", "source_id": "question", "value": "Order Now", "absent": False}]}
J_B = {**J_A, "facets": [{**J_A["facets"][0], "value": "Learn More"}]}  # a run that maps the requirement to the other button
J_NONE = {"requirement_found": False, "facets": [], "candidates": []}


def fitting(res):
    return sorted(a for a, v in res["fits"].items() if v["fits"])


def run(judges, monkeypatch, n=3):
    monkeypatch.setenv("FIT_VOTE", str(n))
    it = iter(judges)
    case = {"case_id": "c1", "question": SRC["question"]}
    monkeypatch.setattr(fit, "_candidates", lambda tools, cells: ADS)
    monkeypatch.setattr(fit, "_sources", lambda c, cells: SRC)
    return fit.assess(case, None, [], judge=lambda s, a: next(it))


def test_three_equal_runs_keep_the_verdict(monkeypatch):
    res = run([J_A, J_A, J_A], monkeypatch)
    assert res["status"] == "ok" and fitting(res) == ["ad_a"] and res["votes"] == [["ad_a"]] * 3


def test_a_two_to_one_split_keeps_the_majority_when_the_minority_funds_another_ad(monkeypatch):
    res = run([J_A, J_B, J_A], monkeypatch)
    assert res["status"] == "ok" and fitting(res) == ["ad_a"]


def test_a_two_to_one_split_where_the_minority_says_no_fit_fails_closed(monkeypatch):
    # J_NONE means no requirement found: every ad passes; the cta mapped to a button no ad has means nothing fits
    nofit = {**J_A, "facets": [{**J_A["facets"][0], "value": "Buy Tickets"}]}
    res = run([J_A, J_A, nofit], monkeypatch)
    assert res["status"] == "unstable" and fitting(res) == []
    assert fit.blocks(res, "ad_a") and "not stable across runs" in fit.sentence(res)


def test_a_majority_of_no_fit_is_kept_even_if_one_run_funds_an_ad(monkeypatch):
    nofit = {**J_A, "facets": [{**J_A["facets"][0], "value": "Buy Tickets"}]}
    res = run([nofit, J_A, nofit], monkeypatch)
    assert res["status"] == "ok" and fitting(res) == []  # the stable verdict is no spend; it is not marked unstable


def test_three_different_verdicts_fail_closed(monkeypatch):
    res = run([J_A, J_B, J_NONE], monkeypatch)
    assert res["status"] == "unstable" and [v for v in res["fits"].values() if v["fits"]] == []


def test_one_vote_is_the_old_behaviour(monkeypatch):
    res = run([J_A], monkeypatch, n=1)
    assert res["status"] == "ok" and fitting(res) == ["ad_a"] and "votes" not in res
