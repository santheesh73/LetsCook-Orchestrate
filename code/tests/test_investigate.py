"""S5 (REQ-A9, A10, A11, X3, D24): the model investigates through tools; code binds, guards and flags."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import flags, investigate  # noqa: E402
from letscook.db import DATASET, DB  # noqa: E402
from letscook.evidence import Evidence  # noqa: E402
from letscook.tools import Tools  # noqa: E402


@pytest.fixture(scope="module")
def db() -> DB:
    return DB()


@pytest.fixture(scope="module")
def case() -> dict:
    return next(csv.DictReader(open(DATASET / "sample_marketing_requests.csv", encoding="utf-8")))


def _scripted(actions):
    it = iter(actions)
    return lambda transcript: next(it)


def _setup(db, case):
    tools = Tools(db)
    tools.begin(case)
    ev = Evidence(tools)
    return tools, ev, ev.cells(case)


def test_unbound_finding_dropped(db, case):  # REQ-A10
    tools, ev, cells = _setup(db, case)
    finish = {"action": "finish", "args": {}, "findings": [
        {"kind": "claim", "text": "invented", "record_ids": ["delivery_does_not_exist"]}]}
    out = investigate.run(case, tools, ev, cells, step=_scripted([finish]))
    assert out["findings"] == [] and out["dropped"] == 1


def test_bound_finding_kept(db, case):  # REQ-A10
    tools, ev, cells = _setup(db, case)
    first = cells[0].deliveries[0].delivery_id
    acts = [{"action": "query_performance", "args": {"scope_id": cells[0].scope_id}, "findings": []},
            {"action": "finish", "args": {}, "findings": [{"kind": "claim", "text": "ok", "record_ids": [first]}]}]
    out = investigate.run(case, tools, ev, cells, step=_scripted(acts))
    assert len(out["findings"]) == 1 and out["steps"] == 2


def test_loop_cap(db, case):  # REQ-A9, A11
    tools, ev, cells = _setup(db, case)
    flags.reset()
    never = {"action": "get_case", "args": {}, "findings": []}
    out = investigate.run(case, tools, ev, cells, step=lambda t: never)
    assert out["cap_hit"] and out["steps"] == investigate.MAX_STEPS == 8
    assert any(r["stage"] == "investigate" and "cap" in r["reason"] for r in flags.rows())


def test_completeness_guard(db, case):  # REQ-A11
    tools, ev, cells = _setup(db, case)
    out = investigate.run(case, tools, ev, cells, step=_scripted([{"action": "finish", "args": {}, "findings": []}]))
    needed = investigate.needed_ids(cells)
    model_ids = {i for e in tools.ledger if e["opened_by"] == "model" for i in e["record_ids"]}
    code_ids = {i for e in tools.ledger if e["opened_by"] == "code" for i in e["record_ids"]}
    assert needed and needed - model_ids <= code_ids
    assert out["code_opened_share"] == 1.0


def test_tool_results_respect_cutoff(db, case):  # REQ-A5 through the model's own door
    tools, ev, cells = _setup(db, case)
    res, ids = investigate.dispatch("query_performance", {"scope_id": cells[0].scope_id}, case, tools, ev, cells)
    assert ids and all(i in tools.opened_ids() for i in ids)
    assert "after_cutoff" not in str(res)


class _FakeDB:
    """Invented campaign for REQ-X3: a non-randomized A/B test and a peer measured over a different window."""
    def q(self, sql, *a):
        if "FROM ab_tests" in sql:
            return [{"comparison_id": "ab-test_x", "arm_id": "A", "delivery_id": "delivery_x1", "reported_on": "2026-01-02",
                     "assignment_method": "Audiences were chosen by the account manager, not randomized.",
                     "changed_element": "Arm B changed the headline and the image."},
                    {"comparison_id": "ab-test_x", "arm_id": "B", "delivery_id": "delivery_x2", "reported_on": "2026-01-02",
                     "assignment_method": "Audiences were chosen by the account manager, not randomized.",
                     "changed_element": "Arm B changed the headline and the image."}]
        return []


def test_madeup_case_pooling_and_peer_window(db, case):  # REQ-X3
    t = Tools(_FakeDB())
    t.begin({"case_id": "case_x", "as_of": "2026-02-01"})
    res, ids = investigate.dispatch("get_comparison", {}, {"case_id": "case_x", "as_of": "2026-02-01"}, t, None, [])
    assert "ab-test_x" in ids
    ok, why = investigate.check_pooling({"poolable": True, "quote": "randomly assigned"}, res)
    assert not ok and "quote" in why
    ok, _ = investigate.check_pooling({"poolable": True, "quote": "not randomized"}, res)
    assert not ok  # the note contradicts pooling even though the quote is real
    assert investigate.check_peer({"comparable": True}, {"days": 7}, {"days": 30})[0] is False
    assert investigate.check_peer({"comparable": True}, {"days": 7}, {"days": 7})[0] is True


def test_placement_note_visible_to_model_case_570(db):  # REQ-D24 (known gap: ranking still follows the tie-break)
    rows = {r["case_id"]: r for r in csv.DictReader(open(DATASET / "marketing_requests.csv", encoding="utf-8"))}
    case = rows["case_570"]
    tools, ev, cells = _setup(db, case)
    res, _ = investigate.dispatch("get_limits", {"scope_id": cells[0].scope_id, "ad_id": cells[0].ad_id}, case, tools, ev, cells)
    assert any("reason" in r for r in res["limits"])


def test_empty_step_retried_with_larger_budget(monkeypatch):  # REQ-A9, REQ-A18
    seen = []

    def fake(system, user, schema, model, **k):
        seen.append(k["max_out"])
        if len(seen) == 1:
            raise investigate.llm.CallFailed("unparseable model output")
        return {"action": "finish", "args": {}, "findings": []}
    monkeypatch.setattr(investigate.llm, "call_json", fake)
    out = investigate.model_step({"case_id": "c", "question": "q", "as_of": "2026-01-01"}, [])
    assert out["action"] == "finish" and seen == [900, 2700]
