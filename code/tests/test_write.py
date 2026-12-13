"""S7 (REQ-A14, A15): model text must use only ledger numbers and ids; one retry, then flag and fall back to code text."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import flags, llm, wording  # noqa: E402
from letscook.agent import Agent  # noqa: E402
from letscook.db import DATASET  # noqa: E402

DRAFT = "Fund ad_13 in Boston with $110 at $6.00 per outcome; $15 stays unallocated."


def test_id_outside_ledger_rejected():  # REQ-A14
    out = "Fund ad_13 in Boston with $110 at $6.00 per outcome; ad_99 would add reach; $15 stays unallocated."
    assert not wording.valid_rationale(DRAFT, out, [110, 6.0], ["ad_13"], opened={"ad_13"})
    assert wording.valid_rationale(DRAFT, "Fund ad_13 in Boston with $110 at $6.00 per outcome; $15 is unallocated.", [110, 6.0], ["ad_13"], opened={"ad_13"})


def test_retry_then_flag(monkeypatch):  # REQ-A14, REQ-A18
    calls = []
    monkeypatch.setattr(llm, "call_json", lambda *a, **k: calls.append(a[1]) or {"reason": "Fund ad_13 with $999."})
    flags.reset()
    with llm.context("write", "case_x"):
        out = wording.refine_rationale(DRAFT, [110, 6.0], ["ad_13"], opened={"ad_13"})
    assert out == DRAFT and len(calls) == 2  # first try plus exactly one retry
    assert any(r["case_id"] == "case_x" and r["stage"] == "write" for r in flags.rows())


def test_retry_succeeds_without_flag(monkeypatch):  # REQ-A14
    answers = iter([{"reason": "Fund ad_13 with $999."}, {"reason": "Fund ad_13 in Boston with $110 at $6.00 per outcome; $15 is unallocated."}])
    monkeypatch.setattr(llm, "call_json", lambda *a, **k: next(answers))
    flags.reset()
    with llm.context("write", "case_y"):
        out = wording.refine_rationale(DRAFT, [110, 6.0], ["ad_13"], opened={"ad_13"})
    assert out.endswith("is unallocated.") and not flags.rows()


def test_comparison_finding_keeps_numbers(monkeypatch):  # REQ-A14
    draft = "Arm A: $50 spend, $5.00 per outcome, 8.0% uninstall rate (met the 10% limit; 4/50)."
    monkeypatch.setattr(llm, "call_json", lambda *a, **k: {"reason": draft.replace("Arm A:", "Arm A had")})
    assert wording.refine_text(draft, opened=set()).startswith("Arm A had")
    monkeypatch.setattr(llm, "call_json", lambda *a, **k: {"reason": draft + " That is 40% better."})
    flags.reset()
    with llm.context("write", "case_z"):
        assert wording.refine_text(draft, opened=set()) == draft


def test_rationale_names_case_records():  # REQ-A15
    case = next(csv.DictReader(open(DATASET / "sample_marketing_requests.csv", encoding="utf-8")))
    row = Agent().solve(case)
    ads = {m["ad_variant_id"] for m in row.decision_metrics}
    assert any(a in row.rationale for a in ads), row.rationale
    assert set(re.findall(r"\bad_\d+\b", row.rationale)) <= ads | {a["ad_variant_id"] for a in row.allocations}


def test_empty_answer_retried_with_larger_budget(monkeypatch):  # REQ-A14, REQ-A18
    seen = []

    def fake(*a, **k):
        seen.append(k["max_out"])
        if len(seen) == 1:
            raise llm.CallFailed("unparseable model output")
        return {"reason": "Fund ad_13 in Boston with $110 at $6.00 per outcome; $15 is unallocated."}
    monkeypatch.setattr(llm, "call_json", fake)
    flags.reset()
    with llm.context("write", "case_w"):
        out = wording.refine_rationale(DRAFT, [110, 6.0], ["ad_13"], opened={"ad_13"})
    assert out.endswith("is unallocated.") and seen == [300, 900] and not flags.rows()
