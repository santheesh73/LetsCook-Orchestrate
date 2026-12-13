"""A failed model call fails closed: the row is flagged, the decision is unchanged, and the run continues."""
from __future__ import annotations

from letscook import flags, investigate, llm
from tests.adversarial.helpers import mutated_db, sample_cases, solve


def test_investigate_model_failure_flags_the_row_and_keeps_the_decision(tmp_path, monkeypatch):
    case = sample_cases(1)[0]
    clean = solve(mutated_db(tmp_path), case)
    monkeypatch.setenv("LETSCOOK_INVESTIGATE", "model")

    def boom(*a, **k):
        raise RuntimeError("model unavailable")
    monkeypatch.setattr(investigate.llm, "call_json", boom)
    monkeypatch.setattr(llm, "call_json", boom)
    flags.reset()
    row = solve(mutated_db(tmp_path), case)
    assert row.execution_status == "ok" and row.allocations == clean.allocations
    assert row.unallocated_budget_usd == clean.unallocated_budget_usd
    assert any(r["case_id"] == case["case_id"] and r["stage"] == "investigate" for r in flags.rows())
    assert row.investigation.get("failed") == "RuntimeError"


def test_every_stage_failing_still_writes_every_row(tmp_path, monkeypatch):
    monkeypatch.setenv("LETSCOOK_INVESTIGATE", "model")
    monkeypatch.setenv("LETSCOOK_WORDING", "1")
    monkeypatch.setattr(llm, "call_json", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("down")))
    monkeypatch.setattr(investigate.llm, "call_json", llm.call_json)
    db = mutated_db(tmp_path)
    rows = [solve(db, c) for c in sample_cases(6)]
    assert all(r.execution_status == "ok" and r.rationale for r in rows)
