"""REQ-PF4: the evaluator re-verifies the placement fit from the records, with no code from letscook/."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluation"))
import placement_fit as pf  # noqa: E402

CASE = {"case_id": "c1", "question": "Placement approval requires the shipped creative to use Order Now."}
ADS = {"ad_a": {"ad_id": "ad_a", "ad_copy": "Pizza tonight", "cta": "Order Now", "media_path": None},
       "ad_b": {"ad_id": "ad_b", "ad_copy": "Pizza tonight", "cta": "Learn More", "media_path": None}}


class RawStub:
    def q(self, db, sql, *a):
        return [ADS[a[0]]] if db == "ads" else []


def chk(ok, value="Order Now", facet="cta"):
    return {"facet": facet, "text": "Order Now", "value": value, "absent": False, "source_id": "question", "quote": "", "holds": ok, "ok": ok, "why": "x"}


def trace(fits, status="ok"):
    return {"c1": {"case_id": "c1", "fit": {"status": status, "fits": fits}}}


def run(monkeypatch, tr, allocs):
    monkeypatch.setattr(pf, "_traces", lambda: tr)
    return pf.check(RawStub(), CASE, [{"ad_variant_id": a} for a in allocs])


def test_clean_row_passes(monkeypatch):
    fits = {"ad_a": {"fits": True, "checks": [chk(True)]}, "ad_b": {"fits": False, "checks": [chk(False)]}}
    assert run(monkeypatch, trace(fits), ["ad_a"]) == []


def test_a_funded_ad_that_does_not_fit_fails(monkeypatch):
    fits = {"ad_a": {"fits": True, "checks": [chk(True)]}, "ad_b": {"fits": False, "checks": [chk(False)]}}
    assert any("ad_b funded" in f for f in run(monkeypatch, trace(fits), ["ad_b"]))


def test_a_recorded_check_the_records_contradict_fails(monkeypatch):
    fits = {"ad_a": {"fits": True, "checks": [chk(True)]}, "ad_b": {"fits": True, "checks": [chk(True)]}}  # ad_b's CTA is Learn More
    assert any("recomputed cta check disagrees" in f for f in run(monkeypatch, trace(fits), ["ad_a"]))


def test_a_requirement_nobody_could_verify_books_nothing(monkeypatch):
    monkeypatch.setitem(CASE, "question", "Which unit fits the signed placement note?")  # no clause: only the status matters
    assert run(monkeypatch, trace({}, "unverified"), []) == []
    assert any("unverified" in f for f in run(monkeypatch, trace({}, "unverified"), ["ad_a"]))


def test_the_clause_with_no_verdict_fails(monkeypatch):
    assert any("no verified fit verdict" in f for f in run(monkeypatch, trace({}, "none"), []))


def test_a_copy_quote_that_is_not_in_the_copy_fails(monkeypatch):
    bad = dict(chk(True, "pizza", "copy"), quote="Pizza at midnight")
    fits = {"ad_a": {"fits": True, "checks": [bad]}, "ad_b": {"fits": False, "checks": [chk(False)]}}
    assert any("recomputed copy check disagrees" in f for f in run(monkeypatch, trace(fits), ["ad_a"]))


@pytest.mark.parametrize("src", ["not in question"])
def test_a_facet_text_that_is_not_in_the_sources_fails(monkeypatch, src):
    bad = dict(chk(True), text=src)
    fits = {"ad_a": {"fits": True, "checks": [bad]}, "ad_b": {"fits": False, "checks": [chk(False)]}}
    assert any("not in the question" in f for f in run(monkeypatch, trace(fits), ["ad_a"]))


def test_an_unstable_vote_books_nothing_and_is_not_a_missing_verdict(monkeypatch):
    # REQ-PF5: the clause is present, the three runs disagreed, so nothing may be booked; booking money fails, booking none passes
    assert run(monkeypatch, trace({}, "unstable"), []) == []
    assert any("not stable" in f for f in run(monkeypatch, trace({}, "unstable"), ["ad_a"]))
    monkeypatch.setattr(pf, "_traces", lambda: trace({}, "unstable"))
    assert pf.blocked("c1", "ad_a") is True
