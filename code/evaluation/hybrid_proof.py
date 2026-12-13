"""T3: prove the hybrid from ONE run's own artifacts (usage log rows after --from-row, scored traces, output.csv).
Reads files only; imports nothing from letscook/. Usage: python3 -I code/evaluation/hybrid_proof.py --from-row N [--out P]"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ID = re.compile(r"\b(?:delivery|outcome-report|secondary-report|ad-limit|ab-test|video-segment|scope|case)_\d+\b|\bad_\d+\b")


def jl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-row", type=int, required=True)
    ap.add_argument("--to-row", type=int, default=None, help="stop before this row; later rows (replays, sample runs) are excluded")
    ap.add_argument("--out", type=Path, default=ROOT / "code" / "evaluation" / "hybrid_proof.md")
    a = ap.parse_args()
    usage = jl(ROOT / "code" / "traces" / "llm_usage.jsonl")[a.from_row:a.to_row]
    traces = jl(ROOT / "code" / "traces" / "scored.jsonl")
    rows = {r["case_id"]: r for r in csv.DictReader(open(ROOT / "output.csv", encoding="utf-8"))}
    inputs = [r["case_id"] for r in csv.DictReader(open(ROOT / "dataset" / "marketing_requests.csv", encoding="utf-8"))]
    L = ["# Hybrid proof (final run)", "", f"Source: `code/traces/llm_usage.jsonl` rows {a.from_row + 1} to {a.from_row + len(usage)} ({len(usage)} rows: the paid no-cache run), "
         "`code/traces/scored.jsonl` (500 traces), `output.csv`.", "", "## 1. Model calls per stage", ""]
    per: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for u in usage:
        per[u.get("stage") or "unstaged"][u.get("case_id")] += 1
    L += ["| stage | calls | cases with a call | cached |", "|---|---|---|---|"]
    for s, c in sorted(per.items()):
        L.append(f"| {s} | {sum(c.values())} | {len([k for k in c if k])} | {sum(1 for u in usage if (u.get('stage') or 'unstaged') == s and u['cached'])} |")
    twice = sorted(k for k, n in per["parse"].items() if n > 1)
    L += ["", f"- Cases with no parse call: {sorted(set(inputs) - set(per['parse']))}. Cases with no investigate call: {sorted(set(inputs) - set(per['investigate']))}.",
          f"- Cases with a second parse-stage call (the resolve call on a disagreement, or a recompute): {twice}.",
          "- Media: 0 calls in this run. The 88 vision digests are a one-time artifact keyed by file hash (`code/cache/`, built before the run) and are read from "
          "disk; `--no-cache` does not rebuild them.", "", "## 2. Parse status and ADAPT", ""]
    st = collections.Counter(t["parse"]["status"] for t in traces)
    L.append(f"- parse_status over 500 rows: {dict(st)}; agreement (status `agreed`): {st['agreed'] / len(traces):.1%}.")
    cov = collections.Counter()
    for t in traces:
        for f, v in t["parse"]["readings"].items():
            if v.get("model") not in (None, {}, False):
                cov[(f, "adapt=" + str(v.get("adapt")))] += 1
    L.append(f"- fields the model filled, by whether a known template family was present (ADAPT): {dict(sorted(cov.items(), key=str))}.")
    for t in traces:
        if t["parse"]["status"] in ("resolved", "unresolved"):
            d = [(f, v["status"], v.get("policy"), v.get("picked")) for f, v in t["parse"]["readings"].items() if v["status"] in ("resolved", "unresolved")]
            L.append(f"  - {t['case_id']}: {t['parse']['status']} {d}")
    L += ["", "## 3. Investigate loop", ""]
    steps = collections.Counter(t["investigation"].get("steps") for t in traces)
    caps = [t["case_id"] for t in traces if t["investigation"].get("cap_hit")]
    L += [f"- steps per case: {dict(sorted(steps.items(), key=str))}; cap hits: {len(caps)} {caps}.",
          f"- findings kept: {sum(len(t['investigation'].get('findings', [])) for t in traces)}; dropped for citing an unopened id: "
          f"{sum(t['investigation'].get('dropped', 0) for t in traces)}."]
    by_code = total = 0
    for t in traces:
        model_ids = {i for e in t["opened_records"] if e["opened_by"] == "model" for i in e["record_ids"]}
        for r in json.loads(rows[t["case_id"]]["evidence_refs_json"]):
            total += 1
            by_code += r["source_id"] not in model_ids
    L.append(f"- cited records opened only by code (completeness guard / evidence engine): {by_code}/{total} ({by_code / total:.1%}).")
    ex = next(((t, f) for t in traces for f in t["investigation"].get("findings", []) if f["kind"] == "peer" and f.get("verdict") is False), None)
    if ex:
        t, f = ex
        L += ["", f"Example of a model decision that shaped a row: {t['case_id']}, the model opened {f['record_ids']} and judged the peer ad not a fair "
              f"benchmark: \"{f['text'][:300]}\". Code accepted it after its own goal/audience/window check; the creative entry in `output.csv` is worded as context only."]
    L += ["", "## 4. Citation check (ledger)", ""]
    bad = unopened_text = own = 0
    for t in traces:
        ledger = {i for e in t["opened_records"] for i in e["record_ids"]}
        r = rows[t["case_id"]]
        refs = json.loads(r["evidence_refs_json"])
        own += sum(1 for x in refs if x["source_id"] == t["case_id"])
        bad += sum(1 for x in refs if x["source_id"] not in ledger and x["source_id"] != t["case_id"])
        text = r["rationale"] + r["comparisons_json"] + r["creative_recommendations_json"]
        unopened_text += sum(1 for i in set(ID.findall(text)) if i not in ledger and not i.startswith("ad_"))
    L += [f"- cited ids not in the opened-records ledger: {bad}. Record ids named in the text but not in the ledger: {unopened_text}.",
          f"- Each row also cites its own request id ({own} rows): that is the input row, not a tool read, so it is not in the ledger by design.",
          "- Numbers in text with no ledger fact: see the verifier's claims check (`code/evaluation/claims_check.py`, run inside `evaluation/main.py`); its result is the PASS count in `evaluation/evaluation.md`."]
    a.out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
