import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluation"))
from checks import ROOT, Raw, verify_case  # noqa: E402


def test_verifier_catches_overspend():
    with open(ROOT / "dataset" / "sample_marketing_requests.csv", encoding="utf-8", newline="") as f:
        case = next(csv.DictReader(f))
    with open(ROOT / "dataset" / "sample_output.csv", encoding="utf-8", newline="") as f:
        rec = next(r for r in csv.DictReader(f) if r["case_id"] == case["case_id"])
    raw = Raw()
    # worked-plan prose may cite numbers (dates like "Jun 8") that the claims rule does not know; only the
    # arithmetic failure must appear after the mutation
    assert "budget identity broken" not in verify_case(raw, case, rec)[1]
    bad = dict(rec, unallocated_budget_usd="-5")
    verdict, reasons = verify_case(raw, case, bad)
    assert verdict == "FAIL" and "budget identity broken" in reasons


def _ref_case():
    with open(ROOT / "dataset" / "sample_marketing_requests.csv", encoding="utf-8", newline="") as f:
        case = next(csv.DictReader(f))
    with open(ROOT / "dataset" / "sample_output.csv", encoding="utf-8", newline="") as f:
        rec = next(r for r in csv.DictReader(f) if r["case_id"] == case["case_id"])
    return Raw(), case, rec


def test_verifier_accepts_request_and_own_scope_citations_and_rejects_foreign_ones():
    import json

    from checks import _check_citations
    raw, case, rec = _ref_case()
    own = raw.q("case_scopes", "SELECT scope_id FROM case_scopes WHERE case_id=? AND eligible=1 ORDER BY scope_id", case["case_id"])[0]["scope_id"]
    other = raw.q("case_scopes", "SELECT scope_id FROM case_scopes WHERE case_id<>? ORDER BY scope_id", case["case_id"])[0]["scope_id"]
    ok = dict(rec, evidence_refs_json=json.dumps([{"source_id": case["case_id"], "detail": "x"}, {"source_id": own, "detail": "x"}]))
    fails, notes = [], []
    _check_citations(raw, ok, case["as_of"], fails, notes)
    assert not fails and not notes
    for sid in (other, "case_99999"):
        bad = dict(rec, evidence_refs_json=json.dumps([{"source_id": sid, "detail": "x"}]))
        fails = []
        _check_citations(raw, bad, case["as_of"], fails, [])
        assert fails, sid


DRIVERS = {"metamorphic.py", "live_eval.py", "sample_accuracy.py", "judge.py"}  # these RUN the agent or its model adapter; they never produce a verdict


def test_verifier_is_independent():  # REQ-A26: every verdict-producing evaluation module is free of agent imports
    import re
    ev = Path(__file__).resolve().parents[1] / "evaluation"
    pat = re.compile(r"^\s*(from|import)\s+letscook\b", re.M)
    offenders = {p.name for p in ev.glob("*.py") if pat.search(p.read_text(encoding="utf-8"))}
    assert offenders == DRIVERS, f"verdict modules must not import the agent; the driver list changed: {offenders ^ DRIVERS}"
    assert not (offenders & {"checks.py", "main.py", "asks.py", "report.py", "optimality.py", "gate.py"})
