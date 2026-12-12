"""Detection calibration for the deterministic verifier: corrupt good rows with code and count detections.
(The LLM judge itself is not run: no API key. See ai_eval.md.)"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from checks import ROOT, Raw, verify_case  # noqa: E402


def mutate(rec: dict, kind: str) -> dict | None:
    r = dict(rec)
    al, mt = json.loads(r["allocations_json"]), json.loads(r["decision_metrics_json"])
    if kind == "overspend":
        if not al:
            return None
        al[0]["allocation_usd"] += 1000
        r["allocations_json"] = json.dumps(al)
    elif kind == "budget_identity":
        r["unallocated_budget_usd"] = str(float(r["unallocated_budget_usd"]) + 7)
    elif kind == "fund_failing_cell":
        bad = [m for m in mt if m["secondary"]["meets_limit"] is False]
        if not bad or not al:
            return None
        al[0]["ad_variant_id"], al[0]["scope"] = bad[0]["ad_variant_id"], bad[0]["scope"]
        r["allocations_json"] = json.dumps(al)
    elif kind == "invented_number":
        r["rationale"] = r["rationale"] + " Expected lift is 37.5%."
    elif kind == "causal_overclaim":
        r["rationale"] = r["rationale"] + " The video caused the improvement."
    elif kind == "future_citation":
        refs = json.loads(r["evidence_refs_json"])
        refs.append({"source_id": "outcome-report_9999", "detail": "does not exist"})
        r["evidence_refs_json"] = json.dumps(refs)
    elif kind == "wrong_timestamp":
        cr = json.loads(r["creative_recommendations_json"])
        v = [c for c in cr if str(c.get("source_id", "")).startswith("video-segment")]
        if not v:
            return None
        v[0]["reference"] = "09:59–10:00"
        r["creative_recommendations_json"] = json.dumps(cr)
    elif kind == "bogus_comparison":
        cm = json.loads(r["comparisons_json"])
        a = [c for c in cm if c["status"] == "analyzed"]
        if not a:
            return None
        a[0]["comparison_id"] = "ab-test_9999"
        r["comparisons_json"] = json.dumps(cm)
    elif kind == "wrong_test_cost":
        cm = json.loads(r["comparisons_json"])
        p = [c for c in cm if c.get("estimated_cost_usd") is not None]
        if not p:
            return None
        p[0]["estimated_cost_usd"] += 13
        r["comparisons_json"] = json.dumps(cm)
    else:
        return None
    return r


KINDS = ["overspend", "budget_identity", "fund_failing_cell", "invented_number", "causal_overclaim",
         "future_citation", "wrong_timestamp", "bogus_comparison", "wrong_test_cost"]


def main() -> int:
    cases = {r["case_id"]: r for r in csv.DictReader(open(ROOT / "dataset/marketing_requests.csv", encoding="utf-8", newline=""))}
    rows = list(csv.DictReader(open(ROOT / "output.csv", encoding="utf-8", newline="")))
    raw = Raw()
    caught, total, clean_false_alarm = Counter(), Counter(), 0
    for rec in rows:
        if verify_case(raw, cases[rec["case_id"]], rec)[0] != "PASS":
            clean_false_alarm += 1
            continue
        for k in KINDS:
            m = mutate(rec, k)
            if m is None:
                continue
            total[k] += 1
            caught[k] += verify_case(raw, cases[rec["case_id"]], m)[0] == "FAIL"
    lines = ["# Verifier mutation calibration", "",
             f"Clean rows flagged (false alarms): {clean_false_alarm} of {len(rows)}", "",
             "| mutation | rows mutated | detected | rate |", "|---|---|---|---|"]
    lines += [f"| {k} | {total[k]} | {caught[k]} | {caught[k] / total[k]:.0%} |" for k in KINDS if total[k]]
    (Path(__file__).resolve().parent / "mutants.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
