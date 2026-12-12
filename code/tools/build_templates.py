"""Build proofplan/templates.json + a coverage report from the scored and sample requests.

Usage: python3 code/tools/build_templates.py   (needs no API key; the offline LLM drafting pass is optional
and pending: fragments here are mapped to rule families by regex, then reviewed by a human)."""
import csv
import json
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = next((b for b in (Path(os.environ["DATASET_ROOT"]) if os.environ.get("DATASET_ROOT") else CODE.parent, CODE.parent, CODE, Path.cwd())
             if (b / "dataset" / "marketing_requests.csv").exists()), CODE.parent)
sys.path.insert(0, str(CODE))
from proofplan.adapter import adapt, family_of  # noqa: E402
from proofplan.db import DB  # noqa: E402


def main() -> int:
    db = DB()
    brands = sorted({r["brand"] for r in db.q("SELECT DISTINCT brand FROM ads")})
    scope_places = defaultdict(set)
    for r in db.q("SELECT case_id, country, region FROM case_scopes WHERE case_id IS NOT NULL"):
        scope_places[r["case_id"]] |= {x for x in (r["country"], r["region"]) if x and len(x) > 2}
    cases = []
    for f in ("marketing_requests.csv", "sample_marketing_requests.csv"):
        with open(ROOT / "dataset" / f, encoding="utf-8", newline="") as fh:
            cases += [(f, r) for r in csv.DictReader(fh)]
    parsed = []
    for f, c in cases:
        for p in adapt(c, sorted(scope_places[c["case_id"]]), brands, registry={}):
            parsed.append((f, c["case_id"], p))
    freq = Counter(p["template"] for _, _, p in parsed if p["kind"] in ("rule", "ask"))
    ex = {}
    for _, cid, p in parsed:
        ex.setdefault(p["template"], (cid, p["clause"].text, p["kind"]))
    registry = {}
    for t, n in freq.items():
        if n < 2:
            continue
        fam = family_of(t) or ("open_ask" if ex[t][2] == "ask" else None)
        registry[t] = {"count": n, "kind": ex[t][2], "family": fam, "status": "needs_review" if fam is None else "mapped",
                       "example": ex[t][1][:200]}
    (CODE / "proofplan/templates.json").write_text(
        json.dumps(registry, indent=1, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    # coverage on scored requests only, rule/ask clauses
    tot = det = rtot = rdet = recur = 0
    per_case = {}
    for f, cid, p in parsed:
        if f != "marketing_requests.csv" or p["kind"] not in ("rule", "ask"):
            continue
        tot += 1
        ok = p["template"] in registry and registry[p["template"]]["family"] is not None
        det += ok
        recur += p["template"] in registry
        if p["kind"] == "rule":
            rtot += 1
            rdet += ok
        a = per_case.setdefault(cid, [0, 0])
        a[0] += ok
        a[1] += 1
    full = sum(1 for a, b in per_case.values() if a == b)
    kinds = Counter(p["kind"] for f, _, p in parsed if f == "marketing_requests.csv")
    fams = Counter(v["family"] for v in registry.values())
    top = sorted(registry.items(), key=lambda kv: -kv[1]["count"])[:100]
    lines = ["# Adapter coverage and top-100 templates (needs human review)", "",
             f"Scored clauses by kind: {dict(kinds)}",
             f"Rule/ask clauses matched deterministically (recurring template with a family): {det}/{tot} = {det / tot:.1%}",
             f"  of which rule clauses only: {rdet}/{rtot} = {rdet / rtot:.1%}; recurring-template rate (any family): {recur}/{tot} = {recur / tot:.1%}",
             f"Requests with every rule/ask clause matched: {full}/{len(per_case)}",
             f"Registry size {len(registry)}; families: {dict(fams)}", "",
             "Review status: NOT YET REVIEWED by a human. LLM drafting pass: pending (no OPENAI_API_KEY).", "",
             "| # | count | kind | family | template |", "|---|---|---|---|---|"]
    lines += [f"| {i} | {v['count']} | {v['kind']} | {v['family']} | {t[:160]} |" for i, (t, v) in enumerate(top, 1)]
    (CODE / "evaluation/adapter_coverage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"coverage {det}/{tot} = {det / tot:.1%}; registry {len(registry)}; wrote adapter_coverage.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
