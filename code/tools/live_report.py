"""Summarise the live OpenAI evaluation: python3 code/tools/live_report.py LIVE_DIR > code/evaluation/live_eval.md
LIVE_DIR holds samples_A/B.csv, scored_A/B.csv (cold runs), samples_code.csv, scored_code_all.csv (wording off) and adapter.json."""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
KEY = lambda x: (x["ad_variant_id"], x["scope"]["scope_id"])  # noqa: E731
STEP = 8


def rows(p) -> dict:
    with open(p, encoding="utf-8", newline="") as f:
        return {r["case_id"]: r for r in csv.DictReader(f)}


def alloc(r) -> dict:
    return {KEY(x): x["allocation_usd"] for x in json.loads(r["allocations_json"])}


def metrics(r) -> dict:
    return {KEY(x): json.dumps(x, sort_keys=True) for x in json.loads(r["decision_metrics_json"])}


def worked(got: dict, exp: dict) -> tuple[int, int, int, int, int]:
    a = u = mo = mt = 0
    for cid, e in exp.items():
        g = got[cid]
        a += alloc(e) == alloc(g)
        u += float(e["unallocated_budget_usd"]) == float(g["unallocated_budget_usd"])
        em, gm = json.loads(e["decision_metrics_json"]), {KEY(x): x for x in json.loads(g["decision_metrics_json"])}
        for x in em:
            mt += 1
            y = gm.get(KEY(x))
            mo += bool(y and all(x["primary"].get(f) == y["primary"].get(f) for f in ("name", "value", "unit", "status"))
                       and all(x["secondary"].get(f) == y["secondary"].get(f) for f in ("name", "value", "unit", "status", "operator", "limit", "meets_limit")))
    return a, u, mo, mt, len(exp)


def same(a: dict, b: dict, col: str, fn=lambda r, c: r[c]) -> int:
    return sum(fn(a[k], col) == fn(b[k], col) for k in a)


def verify(csv_path: Path, requests: Path, tmp: Path) -> str:
    rep = tmp / (csv_path.stem + "_verdicts.md")
    subprocess.run([sys.executable, "-I", str(CODE / "evaluation" / "main.py"), "--csv", str(csv_path), "--requests", str(requests), "--report", str(rep)],
                   capture_output=True, text=True, check=False)
    line = next((x for x in rep.read_text(encoding="utf-8").splitlines() if x.startswith("Verdicts:")), "Verdicts: ?")
    return line


def main(d: Path) -> int:
    out = ["# Live OpenAI evaluation (cold cache)", "",
           "Every model call below went to OpenAI (empty response cache). Numbers, allocations and metrics are computed by code; the model only shortens text and rewords creative reasons.", ""]
    sample_gold = rows(ROOT / "dataset" / "sample_output.csv")
    sA, sB, sC = rows(d / "samples_A.csv"), rows(d / "samples_B.csv"), rows(d / "samples_code.csv")
    allc = rows(d / "scored_code_all.csv")
    xA, xB = rows(d / "scored_A.csv"), rows(d / "scored_B.csv")
    xC = {k: allc[k] for k in xA}
    out += ["## 1. Worked plans (37 labelled real requests)", "", "| run | allocations | unallocated | decision-metric entries |", "|---|---|---|---|"]
    for name, got in (("cold live A", sA), ("cold live B", sB), ("code-only (no model)", sC)):
        a, u, mo, mt, n = worked(got, sample_gold)
        out.append(f"| {name} | {a}/{n} ({a / n * 100:.0f}%) | {u}/{n} ({u / n * 100:.0f}%) | {mo}/{mt} ({mo / mt * 100:.0f}%) |")
    out += ["", "## 2. Nondeterminism: does the model change anything that matters?", "",
            "| set | cases | allocations + unallocated + decision metrics identical A vs B | same vs code-only | creative entries identical A vs B | creative recommendations: same ad/element/reference A vs B | rationale text identical A vs B | rationale = code text | rationale shortened by model |",
            "|---|---|---|---|---|---|---|---|---|"]
    core = ("allocations_json", "unallocated_budget_usd", "decision_metrics_json")
    for name, A, B, C in (("worked plans", sA, sB, sC), (f"scored subset (every {STEP}th)", xA, xB, xC)):
        n = len(A)
        ab = sum(all(A[k][c] == B[k][c] for c in core) for k in A)
        ac = sum(all(A[k][c] == C[k][c] for c in core) for k in A)
        cr = sum(A[k]["creative_recommendations_json"] == B[k]["creative_recommendations_json"] for k in A)
        skel = lambda r: [(e["ad_variant_id"], e["element"], e.get("reference")) for e in json.loads(r["creative_recommendations_json"])]  # noqa: E731
        crs = sum(skel(A[k]) == skel(B[k]) for k in A)
        txt = sum(A[k]["rationale"] == B[k]["rationale"] for k in A)
        codeeq = sum(A[k]["rationale"] == C[k]["rationale"] for k in A)
        short = sum(len(A[k]["rationale"]) < len(C[k]["rationale"]) for k in A)
        out.append(f"| {name} | {n} | {ab}/{n} | {ac}/{n} | {cr}/{n} | {crs}/{n} | {txt}/{n} | {codeeq}/{n} | {short}/{n} |")
    out += ["", "The model rewords only the `reason` text of creative entries and shortens rationales, so text differs between runs; allocations, money and metrics must not.", ""]
    tmp = d / "verify"
    tmp.mkdir(exist_ok=True)
    sub = tmp / "scored_subset_requests.csv"
    with open(ROOT / "dataset" / "marketing_requests.csv", encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        allreq = list(rd)
        fields = rd.fieldnames
    with open(sub, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(allreq[::STEP])
    out += ["## 3. Independent verifier on the cold outputs (shares no code with the agent)", "", "| output | verdicts |", "|---|---|"]
    sreq = ROOT / "dataset" / "sample_marketing_requests.csv"
    for name, p, rq in (("worked plans, cold A", d / "samples_A.csv", sreq), ("worked plans, cold B", d / "samples_B.csv", sreq),
                        ("scored subset, cold A", d / "scored_A.csv", sub), ("scored subset, cold B", d / "scored_B.csv", sub)):
        out.append(f"| {name} | {verify(p, rq, tmp).replace('Verdicts: ', '')} |")
    ad = json.loads((d / "adapter.json").read_text(encoding="utf-8"))
    r = ad["routes"]
    ex, nr, rs = r.get("rule:exact", 0) + r.get("ask:exact", 0), r.get("rule:near", 0), r.get("rule:residual", 0) + r.get("ask:residual", 0)
    res = ad["results"]
    out += ["", "## 4. Adapter: deterministic vs nondeterministic input (all 500 scored questions)", "",
            f"Rule/ask clauses: exact template {ex}, near template {nr}, residual {rs} (deterministic share {(ex + nr) / (ex + nr + rs) * 100:.1f}%).",
            f"Residual rule clauses sent to the live compiler: {ad['residual_rule_clauses']} in {ad['cases_with_residual']} requests.", "",
            f"- Compiler returned constraints for {sum(bool(x['compiler_constraints']) for x in res)} requests ({sum(len(x['compiler_constraints']) for x in res)} constraints); every span was a substring of its question: {all(x['spans_are_substrings'] for x in res)}.",
            f"- The compiler marked {sum(bool(x['compiled_hard_unresolved']) for x in res)} of {len(res)} requests as having a HARD unresolved clause; the regex scanner marks {sum(bool(x['scanner_hard_unresolved']) for x in res)}. Hard-unresolved means fail closed (no allocation), so wiring the compiler in as it is would be over-conservative; the agent therefore uses the scanner contract and the compiler is advisory only.",
            "- Unit disagreement: for a 12% uninstall cap the compiler returned 0.12 (a fraction) while the scanner stores 12 (percent). Any use of compiler output needs a unit check.", ""]
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1])))
