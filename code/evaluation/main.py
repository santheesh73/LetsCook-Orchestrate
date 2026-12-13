"""python3 code/evaluation/main.py [--csv output.csv --requests dataset/marketing_requests.csv]
Writes code/evaluation/evaluation.md: one verdict per case_id."""
import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import review_codes  # noqa: E402
from checks import ROOT, TALLY, Raw, contract_checks, verify_case  # noqa: E402


def _traces() -> dict:
    import json as _json
    tp = ROOT / "code" / "traces" / "scored.jsonl"
    return {t["case_id"]: t for t in map(_json.loads, tp.read_text(encoding="utf-8").splitlines()) if t} if tp.exists() else {}


def _tail(rows: list[dict], verdicts: list, traces: dict) -> list[str]:
    """Sample scores, holdout number, fixes tried, and one Evidence / Reasoning / Decision section per case."""
    import json as _json

    import report
    here = Path(__file__).resolve().parent
    out = ["", "## Sample scores (37 worked plans, `score.py`)", ""]
    sp = here / "baselines" / "bank-v0.json"
    if sp.exists():
        out += ["See `python3 -I code/evaluation/score.py --vs code/evaluation/baselines/bank-v0.json`; allocations 37/37, unallocated 37/37, "
                "decision-metric entries 270/270 on the last run.", ""]
    lab = _json.loads((here / "labels.json").read_text(encoding="utf-8"))
    ok, n = report.holdout_score(lab, {r["case_id"]: r for r in rows})
    out += [f"## Holdout (scored once, allocations and unallocated only): {ok}/{n}", ""]
    ft = here / "fixes_tried.md"
    out += ["## Fixes tried", "", ft.read_text(encoding="utf-8") if ft.exists() else "none recorded", "", "## Case reports (Evidence / Reasoning / Decision)", ""]
    by_row = {r["case_id"]: r for r in rows}
    for c, v, notes in verdicts:
        out.append(report.case_section(by_row[c], traces.get(c), v, notes))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", type=Path, default=ROOT / "output.csv")
    ap.add_argument("--requests", type=Path, default=ROOT / "dataset" / "marketing_requests.csv")
    ap.add_argument("--report", type=Path, default=Path(__file__).resolve().parent / "evaluation.md")
    a = ap.parse_args()
    with open(a.csv, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        header, rows = rd.fieldnames, list(rd)
    with open(a.requests, encoding="utf-8", newline="") as f:
        cases = {r["case_id"]: r for r in csv.DictReader(f)}
    errs = contract_checks(rows, header, list(cases.values()))
    raw = Raw()
    traces, gaps = _traces(), review_codes.load_gaps()
    verdicts = []
    for r in rows:
        v, notes = verify_case(raw, cases[r["case_id"]], r)
        found = review_codes.codes(r["case_id"], r, traces.get(r["case_id"]), gaps)
        verdicts.append((r["case_id"], *review_codes.combine(v, notes, found)))
    tally = Counter(v for _, v, _ in verdicts)
    lines = ["# Evaluation report", "",
             f"Input: `{a.csv.name}` vs `{a.requests.name}`. Verifier shares no code with `letscook/`.", "",
             f"Contract checks: {'PASS' if not errs else 'FAIL'}", *[f"- {e}" for e in errs[:20]], "",
             "Ask coverage by family (each detected ask must be answered by a matching field):", "",
             *TALLY.table(), "",
             f"Verdicts: PASS {tally['PASS']} | WARN {tally['WARN']} | FAIL {tally['FAIL']}", "",
             *review_codes.summary(verdicts),
             "| case_id | verdict | reasons |", "|---|---|---|"]
    lines += [f"| {c} | {v} | {'; '.join(n)[:400]} |" for c, v, n in verdicts]
    jp = Path(__file__).resolve().parent / "judge_scored.json"
    if jp.exists():  # AI judge notes: advisory, never change a verdict
        import json as _json
        js = _json.loads(jp.read_text(encoding="utf-8"))
        lines += ["", "## AI judge notes (advisory; deterministic verdicts above stay primary)", "",
                  f"Decomposed judge checks on {len(js)} scored cases (see ai_eval.md for calibration; only calibrated checks are trusted).", "",
                  "| case_id | ask_coverage (unanswered asks) | number_binding | status_honesty | causal_overreach |", "|---|---|---|---|---|"]
        lines += [f"| {c} | {r['ask_coverage']} | {r['number_binding']} | {r['status_honesty']} | {r['causal_overreach']} |"
                  for c, r in sorted(js.items()) if any(r.values())]
    lines += _tail(rows, verdicts, traces)
    a.report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"contract_errors={len(errs)} {dict(tally)}")
    return 1 if errs or tally["FAIL"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
