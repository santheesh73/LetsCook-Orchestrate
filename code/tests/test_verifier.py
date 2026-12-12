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
