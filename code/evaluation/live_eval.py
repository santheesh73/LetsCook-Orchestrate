"""Live OpenAI evaluation (cold cache, so the model is really called).

  python3 code/evaluation/live_eval.py cold --set samples|scored --tag A --out /tmp/x.csv   # one cold pipeline run
  python3 code/evaluation/live_eval.py adapter --out /tmp/adapter.json                      # adapter routes + live compiler on residual clauses
Reporting is done by tools/live_report.py. Spend is capped by LLM_BUDGET_USD (llm.check_budget)."""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import tempfile
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))

from letscook import adapter, llm  # noqa: E402
from letscook.agent import Agent  # noqa: E402
from letscook.compiler import compile_contract  # noqa: E402
from letscook.scanner import scan  # noqa: E402
from letscook.writer import write_csv  # noqa: E402

ROOT = CODE.parent
STEP = 8  # every 8th scored request: a fixed, case-id-free stratified subset of 63


def load(which: str) -> list[dict]:
    name = "sample_marketing_requests.csv" if which == "samples" else "marketing_requests.csv"
    with open(ROOT / "dataset" / name, encoding="utf-8", newline="") as f:
        cases = list(csv.DictReader(f))
    return cases if which == "samples" else cases[::STEP]


def cold(which: str, tag: str, out: Path) -> int:
    """Pipeline with wording on and an empty response cache: every model call goes to OpenAI."""
    tmp = Path(tempfile.mkdtemp(prefix=f"cold_{which}_{tag}_"))
    llm.CACHE = tmp
    os.environ["LETSCOOK_WORDING"] = "1"
    agent = Agent()
    rows = [agent.solve(c) for c in load(which)]
    write_csv(rows, out)
    calls = len(list(tmp.glob("*.json")))
    print(f"{which} run {tag}: rows={len(rows)} failed={sum(r.execution_status == 'failed' for r in rows)} model_calls={calls}")
    return 0


def adapter_report(out: Path) -> int:
    """Route every scored rule/ask clause (exact / near / residual); run the live compiler on residual rule clauses."""
    with open(ROOT / "dataset" / "marketing_requests.csv", encoding="utf-8", newline="") as f:
        cases = list(csv.DictReader(f))
    agent = Agent()
    brands = sorted({r["brand"] for r in agent.db.q("SELECT DISTINCT brand FROM ads ORDER BY brand")})
    routes: dict[str, int] = {}
    residual: list[tuple[str, str]] = []
    for c in cases:
        places = sorted({x for s in agent.db.q("SELECT country, region FROM case_scopes WHERE case_id=? ORDER BY scope_id", c["case_id"])
                         for x in (s["country"], s["region"]) if x and len(x) > 2})
        for a in adapter.adapt(c, places, brands):
            routes[f"{a['kind']}:{a['route']}"] = routes.get(f"{a['kind']}:{a['route']}", 0) + 1
            if a["kind"] == "rule" and a["route"] == "residual":
                residual.append((c["case_id"], a["clause"].text))
    by_case: dict[str, list[str]] = {}
    for cid, text in residual:
        by_case.setdefault(cid, []).append(text)
    case_by_id = {c["case_id"]: c for c in cases}
    os.environ["LETSCOOK_WORDING"] = "0"
    results = []
    for cid, texts in sorted(by_case.items()):
        c = case_by_id[cid]
        base = scan(c)
        got = compile_contract(c, texts)
        added = [x for x in got["constraints"] if x.get("source_type") == "compiler"]
        results.append({"case_id": cid, "residual_clauses": len(texts), "compiler_constraints": added,
                        "scanner_hard_unresolved": [u["span"] for u in base["unresolved_clauses"] if u["severity"] == "hard"],
                        "compiled_hard_unresolved": [u["span"] for u in got["unresolved_clauses"] if u["severity"] == "hard"],
                        "spans_are_substrings": all(x["span"] in c["question"] for x in added)})
    out.write_text(json.dumps({"routes": routes, "residual_rule_clauses": len(residual), "cases_with_residual": len(by_case),
                               "results": results}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"routes={routes} residual_rule_clauses={len(residual)} cases={len(by_case)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["cold", "adapter"])
    ap.add_argument("--set", dest="which", default="samples", choices=["samples", "scored"])
    ap.add_argument("--tag", default="A")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    return cold(a.which, a.tag, a.out) if a.mode == "cold" else adapter_report(a.out)


if __name__ == "__main__":
    raise SystemExit(main())
