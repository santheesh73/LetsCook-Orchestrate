"""S4 (REQ-A1..A4, X2): model-first Contract; ADAPT and the scanner are independent checkers; disagreement goes to one resolve
call that must quote the source span, else the field is unresolved and the row fails closed."""
from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import flags, llm, parse  # noqa: E402
from letscook.agent import Agent  # noqa: E402
from letscook.db import DB  # noqa: E402
from letscook.tools import Tools  # noqa: E402

CAP_Q = ("Which ad should we fund with the budget? The shared cap covers ad_9001 and ad_9002 together. "
         "The shared cap published and effective on 2026-01-04 is $60. "
         "Require at least 3 confirmed outcomes before funding an unproven option.")


def reading(**kw) -> dict:
    """A model reading that agrees with the scanner on CAP_Q unless overridden."""
    base = {"booking_style": "divisible", "max_bookings": None,
            "min_confirmed": {"value": 3, "applies_when": "unproven", "span": "Require at least 3 confirmed outcomes before funding"},
            "shared_cap": {"amount": 60.0, "ads": ["ad_9001", "ad_9002"], "effective_on": "2026-01-04",
                           "span": "The shared cap published and effective on 2026-01-04 is $60"},
            "conditional_test": {"ad": None, "span": None}, "per_ad_value": [],
            "test": {"price_per_arm": None, "fee": 0.0, "result_date": None, "span": None},
            "markets": [], "asks": [], "limit_terms": []}
    base.update(kw)
    return base


class FakeModel:
    def __init__(self, parse_out, resolve_out=None, boom=False):
        self.parse_out, self.resolve_out, self.boom, self.calls = parse_out, resolve_out, boom, []

    def __call__(self, system, user, schema, model, **kw):
        self.calls.append("resolve" if "choices" in schema["properties"] else "parse")
        if self.boom:
            raise RuntimeError("model down")
        return copy.deepcopy(self.resolve_out if "choices" in schema["properties"] else self.parse_out)


def case_of(q: str = CAP_Q) -> dict:
    return {"case_id": "case_p", "campaign_id": "camp_p", "question": q, "as_of": "2026-01-10", "decision_deadline": "2026-01-12",
            "budget_usd": "100.0", "objective": "cost_per_outcome", "success_event": "evt_p", "outcome_value_usd": "",
            "incentive_cost_usd": "", "secondary_metric": "metric_p", "secondary_operator": "<=", "secondary_limit_pct": "10.0"}


@pytest.fixture()
def tools():
    t = Tools(DB())
    t.begin(case_of())
    return t


def run(monkeypatch, tools, fake, policy="model_resolve", q=CAP_Q):
    monkeypatch.setattr(llm, "call_json", fake)
    monkeypatch.setenv("LETSCOOK_PARSE", "model")
    monkeypatch.setenv("PARSE_CONFLICT_POLICY", policy)
    flags.reset()
    with llm.context("parse", "case_p"):
        return parse.parse_case(case_of(q), tools)


def test_agreed_when_model_scanner_adapt_match(monkeypatch, tools):
    c = run(monkeypatch, tools, FakeModel(reading()))
    assert c["parse_status"] == "agreed" and c["unresolved_clauses"] == []
    cap = next(x for x in c["constraints"] if x["type"] == "shared_cap")
    assert cap["value"] == 60.0 and cap["ads"] == ["ad_9001", "ad_9002"]
    assert c["readings"]["shared_cap"]["status"] == "agreed"  # both readings are kept in the trace


def test_conflict_resolved_by_quoted_span(monkeypatch, tools):
    bad = reading(shared_cap={"amount": 160.0, "ads": ["ad_9001", "ad_9002"], "effective_on": "2026-01-04",
                              "span": "The shared cap published and effective on 2026-01-04 is $60"})
    resolve = {"choices": [{"field": "shared_cap", "choice": "scanner", "quote": "effective on 2026-01-04 is $60"}]}
    fake = FakeModel(bad, resolve)
    c = run(monkeypatch, tools, fake)
    assert fake.calls == ["parse", "resolve"]
    assert c["parse_status"] == "resolved" and c["unresolved_clauses"] == []
    assert next(x for x in c["constraints"] if x["type"] == "shared_cap")["value"] == 60.0
    r = c["readings"]["shared_cap"]
    assert r["status"] == "resolved" and r["model"]["amount"] == 160.0 and r["scanner"]["amount"] == 60.0  # ADAPT never overrides silently


def test_resolve_quote_must_come_from_the_question_and_support_the_value(monkeypatch, tools):
    bad = reading(shared_cap={"amount": 160.0, "ads": ["ad_9001", "ad_9002"], "effective_on": "2026-01-04", "span": "is $60"})
    for quote in ("a sentence that is not in the question", "effective on 2026-01-04"):  # invented, or does not contain the value 60
        c = run(monkeypatch, tools, FakeModel(bad, {"choices": [{"field": "shared_cap", "choice": "scanner", "quote": quote}]}))
        assert c["parse_status"] == "unresolved"
        assert [u["severity"] for u in c["unresolved_clauses"]] == ["hard"]
    c = run(monkeypatch, tools, FakeModel(bad, {"choices": [{"field": "shared_cap", "choice": "neither", "quote": ""}]}))
    assert c["parse_status"] == "unresolved"


def test_template_wins_policy_skips_the_resolve_call(monkeypatch, tools):
    bad = reading(shared_cap={"amount": 160.0, "ads": ["ad_9001", "ad_9002"], "effective_on": "2026-01-04", "span": "is $60"})
    fake = FakeModel(bad)
    c = run(monkeypatch, tools, fake, policy="template_wins")
    assert fake.calls == ["parse"] and c["parse_status"] == "resolved"
    assert next(x for x in c["constraints"] if x["type"] == "shared_cap")["value"] == 60.0
    assert c["readings"]["shared_cap"]["policy"] == "template_wins"


def test_model_only_when_no_template_covers_the_clause(monkeypatch, tools):
    q = "Which ad should we fund with the budget? Keep every funded pair at or above 7 confirmed outcomes."  # no scanner/ADAPT reading
    ok = reading(shared_cap=None, min_confirmed={"value": 7, "applies_when": "all", "span": "at or above 7 confirmed outcomes"})
    c = run(monkeypatch, tools, FakeModel(ok), q=q)
    assert c["parse_status"] == "model_only"
    assert next(x for x in c["constraints"] if x["type"] == "min_confirmed_outcomes")["value"] == 7
    invented = reading(shared_cap=None, min_confirmed={"value": 7, "applies_when": "all", "span": "seven outcomes are needed"})
    c = run(monkeypatch, tools, FakeModel(invented), q=q)  # the span is not in the question: the value is dropped
    assert not any(x["type"] == "min_confirmed_outcomes" for x in c["constraints"])


def test_failed_model_call_fails_closed_and_flags(monkeypatch, tools):
    c = run(monkeypatch, tools, FakeModel(None, boom=True))
    assert c["parse_status"] == "unresolved" and c["unresolved_clauses"][0]["severity"] == "hard"
    assert flags.rows()[0]["stage"] == "parse"


def test_scanner_mode_makes_no_model_call(monkeypatch, tools):
    fake = FakeModel(reading())
    monkeypatch.setattr(llm, "call_json", fake)
    monkeypatch.setenv("LETSCOOK_PARSE", "scanner")
    c = parse.parse_case(case_of(), tools)
    assert fake.calls == [] and c["parse_status"] == "fallback"


def _invent_db() -> DB:
    db = DB()
    c = db.con
    c.executemany("INSERT INTO ads VALUES (?,?,?,?,?,?,?)", [("ad_9001", "camp_p", "A", "Shop", "", "campaign", "B"),
                                                              ("ad_9002", "camp_p", "B", "Shop", "", "campaign", "B")])
    c.execute("INSERT INTO case_scopes VALUES ('scope_p1','case_p','US','Austin','adults','ios','feed','phone','ios','en','25-34',1,200)")
    c.executemany("INSERT INTO delivery_report VALUES (?,?,?,?,?,?,?,?,?)", [
        ("delivery_p1", "scope_p1", "2026-01-02", 1000, 50, 10, 0, 40.0, "ad_9001"),
        ("delivery_p2", "scope_p1", "2026-01-03", 1000, 50, 10, 0, 40.0, "ad_9002")])
    c.executemany("INSERT INTO outcome_reports VALUES (?,?,?,?,?,?,?,?)", [
        ("outcome-report_p1", "delivery_p1", "evt_p", "outcome", 10, "2026-01-05", None, "Signed review"),
        ("outcome-report_p2", "delivery_p2", "evt_p", "outcome", 8, "2026-01-05", None, "Signed review")])
    c.executemany("INSERT INTO secondary_reports VALUES (?,?,?,?,?,?,?,?)", [
        ("secondary-report_p1", "delivery_p1", "metric_p", 1, 20, 7, "2026-01-05", None),
        ("secondary-report_p2", "delivery_p2", "metric_p", 1, 20, 7, "2026-01-05", None)])
    return db


def test_madeup_case_conflicting_readings(monkeypatch):
    """REQ-X2 (invented campaign): the model reads a $160 cap, the text says $60. Resolved by the quoted span the allocation
    obeys $60; when the quote is invented the row fails closed with the whole budget unallocated."""
    bad = reading(shared_cap={"amount": 160.0, "ads": ["ad_9001", "ad_9002"], "effective_on": "2026-01-04", "span": "is $60"})
    good = {"choices": [{"field": "shared_cap", "choice": "scanner", "quote": "effective on 2026-01-04 is $60"}]}
    monkeypatch.setenv("LETSCOOK_PARSE", "model")
    monkeypatch.setattr(llm, "call_json", FakeModel(bad, good))
    row = Agent(_invent_db()).solve(case_of())
    assert sum(a["allocation_usd"] for a in row.allocations) == 60 and row.unallocated_budget_usd == 40
    monkeypatch.setattr(llm, "call_json", FakeModel(bad, {"choices": [{"field": "shared_cap", "choice": "scanner", "quote": "made up quote"}]}))
    row = Agent(_invent_db()).solve(case_of())
    assert row.allocations == [] and row.unallocated_budget_usd == 100 and row.decision_status == "unresolved"


def test_unknown_scope_rejected(monkeypatch, tools):  # REQ-A2: an ad or market the request never names is not a binding term
    ghost = reading(shared_cap={"amount": 60.0, "ads": ["ad_9001", "ad_7777"], "effective_on": "2026-01-04",
                                "span": "The shared cap published and effective on 2026-01-04 is $60"},
                    markets=["Atlantis"])
    c = run(monkeypatch, tools, FakeModel(ghost, {"choices": []}))
    shared = [x for x in c["constraints"] if x["type"] == "shared_cap"]
    assert all("ad_7777" not in x.get("ads", []) for x in shared)  # the ghost ad never reaches a constraint
    assert c["readings"]["shared_cap"]["status"] != "agreed" or not shared or shared[0]["ads"] == ["ad_9001", "ad_9002"]
    assert "Atlantis" not in str(c)


def test_model_contract_for_every_case(monkeypatch, tools):  # REQ-A1: the model is asked to parse every request, and every result is typed
    import csv as _csv

    from letscook.db import DATASET
    from letscook.types import check_handoff
    fake = FakeModel(reading(), {"choices": []})
    monkeypatch.setattr(llm, "call_json", fake)
    monkeypatch.setenv("LETSCOOK_PARSE", "model")
    monkeypatch.setenv("PARSE_CONFLICT_POLICY", "model_resolve")
    cases = list(_csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8")))[:60]
    for case in cases:
        before = fake.calls.count("parse")
        tools.begin(case)
        flags.reset()
        with llm.context("parse", case["case_id"]):
            c = parse.parse_case(case, tools)
        assert fake.calls.count("parse") == before + 1, case["case_id"]
        assert c["parse_status"] in {"agreed", "resolved", "unresolved", "model_only"}
        check_handoff("contract", c)


def test_model_only_term_naming_an_ad_absent_from_the_request_is_rejected(monkeypatch, tools):  # REQ-A2 (invented case)
    q = "Which ad should we fund with the budget? ad_9001 is the only candidate."
    out = reading(shared_cap={"amount": 50.0, "ads": ["ad_9001", "ad_7777"], "effective_on": "2026-01-04",
                              "span": "Which ad should we fund with the budget?"}, min_confirmed=None)
    c = run(monkeypatch, tools, FakeModel(out, {"choices": []}), q=q)
    assert not [x for x in c["constraints"] if x["type"] == "shared_cap"], c["constraints"]
    assert c["readings"]["shared_cap"]["status"] == "model_span_rejected"


def test_market_not_in_the_case_scopes_is_dropped(monkeypatch, tools):  # REQ-A2
    out = reading(markets=["Atlantis", "Texas"])
    run(monkeypatch, tools, FakeModel(out, {"choices": []}))
    from letscook import parse as _p
    r, _spans, rej = _p.model_facets(out, CAP_Q, {}, "cost_per_outcome", known_places={"texas"})
    assert r.get("markets") == ["Texas"] and "markets" in rej
