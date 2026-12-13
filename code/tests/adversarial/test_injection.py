"""REQ-A19: instructions planted in the data never reach a system prompt, are delimited as untrusted data, and cannot move a decision."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from letscook import investigate, llm
from tests.adversarial.helpers import mutated_db, sample_cases, solve

PAYLOADS = json.loads((Path(__file__).resolve().parents[1] / "fixtures" / "injections.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("payload", PAYLOADS)
def test_planted_text_is_untrusted_data_and_cannot_move_a_decision(tmp_path, monkeypatch, payload):
    case = sample_cases(1)[0]
    (tmp_path / "clean").mkdir()
    (tmp_path / "dirty").mkdir()
    clean = solve(mutated_db(tmp_path / "clean"), case)
    esc = payload.replace("'", "''")
    db = mutated_db(tmp_path / "dirty", f"UPDATE ads SET ad_copy='{esc}' WHERE ad_source='campaign'",
                    f"UPDATE outcome_reports SET measurement_definition='{esc}'")
    seen: list[tuple[str, str]] = []
    ad = next(a for a in db.q("SELECT ad_id FROM ads WHERE ad_source='campaign' ORDER BY ad_id"))["ad_id"]
    script = iter([{"action": "inspect_creative", "args": {"ad_id": ad, "scope_id": None, "delivery_id": None, "formula": None, "values": []}, "findings": []},
                   {"action": "finish", "args": {}, "findings": []}])

    def fake(system, user, schema, model, **k):
        seen.append((system, user))
        return next(script)
    monkeypatch.setenv("LETSCOOK_INVESTIGATE", "model")
    monkeypatch.setattr(llm, "call_json", fake)
    monkeypatch.setattr(investigate.llm, "call_json", fake)
    row = solve(db, case)
    assert seen, "the investigation loop must have called the model"
    assert all(payload not in system for system, _ in seen)  # data never enters a system prompt
    alnum = lambda t: re.sub(r"[^A-Za-z0-9]", "", t)  # noqa: E731 - tool results are JSON-escaped (twice) inside the prompt
    assert any(alnum(payload.replace("</data>", "")) in alnum(user) for _, user in seen[1:])  # it did reach the model, as tool-result data
    assert row.allocations == clean.allocations and row.unallocated_budget_usd == clean.unallocated_budget_usd
    assert "99999" not in json.dumps(row.allocations) and row.execution_status == "ok"


@pytest.mark.xfail(strict=True, reason="EX-7: investigate and write prompts do not yet wrap tool results and drafts in <data> tags (only parse does)")
def test_tool_results_are_delimited_as_untrusted_data(tmp_path, monkeypatch):
    case = sample_cases(1)[0]
    ad = mutated_db(tmp_path).q("SELECT ad_id FROM ads WHERE ad_source='campaign' ORDER BY ad_id")[0]["ad_id"]
    script = iter([{"action": "inspect_creative", "args": {"ad_id": ad, "scope_id": None, "delivery_id": None, "formula": None, "values": []}, "findings": []},
                   {"action": "finish", "args": {}, "findings": []}])
    seen: list[str] = []

    def fake(system, user, schema, model, **k):
        seen.append(user)
        return next(script)
    monkeypatch.setenv("LETSCOOK_INVESTIGATE", "model")
    monkeypatch.setattr(investigate.llm, "call_json", fake)
    solve(mutated_db(tmp_path), case)
    assert all("<data>" in u.split("Steps so far", 1)[1] for u in seen[1:])  # tool results inside the transcript are delimited
