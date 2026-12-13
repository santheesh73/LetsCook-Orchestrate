"""R3 gate: prints one line per gate item from the run's own artifacts (output.csv, traces, usage log, flags, unread).
Reads files only; imports nothing from letscook/. Usage: python3 -I code/evaluation/gate.py [--scored P] [--out P]"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT / "code"


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()] if p.exists() else []


def parse_counts(traces: list[dict]) -> tuple[dict, float]:
    c = collections.Counter(t.get("parse", {}).get("status", "none") for t in traces)
    n = sum(c.values())
    return dict(c), (c.get("agreed", 0) / n if n else 0.0)


def code_share(traces: list[dict], refs: dict[str, list[str]]) -> tuple[int, int]:
    """(cited ids opened only by code, all cited ids)."""
    by_code = total = 0
    for t in traces:
        model_ids = {i for e in t.get("opened_records", []) if e["opened_by"] == "model" for i in e["record_ids"]}
        for sid in refs.get(t["case_id"], []):
            total += 1
            by_code += sid not in model_ids
    return by_code, total


def optimality_counts(traces: list[dict]) -> tuple[int, int]:
    checked = sum(1 for t in traces if t.get("optimality", {}).get("checked"))
    bad = sum(1 for t in traces if t.get("optimality", {}).get("checked") and not t["optimality"].get("ok"))
    return checked, bad


def calls_by_stage(usage: list[dict], case_ids: list[str]) -> dict[str, dict]:
    ids, out = set(case_ids), {}
    seen: dict[str, set] = collections.defaultdict(set)
    for u in usage:
        if u.get("stage") is None or u.get("case_id") not in ids:
            continue
        d = out.setdefault(u["stage"], {"cases": 0, "calls": 0, "cached": 0, "cost_usd": 0.0})
        d["calls"] += 1
        d["cached"] += bool(u["cached"])
        d["cost_usd"] = round(d["cost_usd"] + u["cost_usd"], 6)
        seen[u["stage"]].add(u["case_id"])
    for k, v in out.items():
        v["cases"] = len(seen[k])
    return out


def output_refs(path: Path) -> dict[str, list[str]]:
    return {r["case_id"]: [x["source_id"] for x in json.loads(r["evidence_refs_json"])]
            for r in csv.DictReader(open(path, encoding="utf-8"))}


def line(ok: bool | None, text: str) -> None:
    print(f"[{'x' if ok else ('?' if ok is None else ' ')}] {text}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scored", type=Path, default=CODE / "traces" / "scored.jsonl")
    ap.add_argument("--out", type=Path, default=ROOT / "output.csv")
    a = ap.parse_args()
    traces = read_jsonl(a.scored)
    ids = [t["case_id"] for t in traces]
    rows = list(csv.DictReader(open(a.out, encoding="utf-8")))
    inputs = [r["case_id"] for r in csv.DictReader(open(ROOT / "dataset" / "marketing_requests.csv", encoding="utf-8"))]
    line([r["case_id"] for r in rows] == inputs, f"every input row has a row in output.csv ({len(rows)}/{len(inputs)})")
    by = calls_by_stage(read_jsonl(CODE / "traces" / "llm_usage.jsonl"), ids)
    line(all(s in by for s in ("parse", "investigate", "write")), "model calls by stage (cases / calls / cached / cost): "
         + "; ".join(f"{k} {v['cases']}/{v['calls']}/{v['cached']}/${v['cost_usd']:.2f}" for k, v in sorted(by.items())))
    counts, rate = parse_counts(traces)
    line(True, f"parse_status {counts}; ADAPT/scanner agreement with the model {rate:.1%}")
    cd, tot = code_share(traces, output_refs(a.out))
    line(None, f"cited records opened only by code: {cd}/{tot} ({cd / tot:.1%})" if tot else "no cited records")
    chk, bad = optimality_counts(traces)
    line(chk == len(traces) and bad == 0, f"optimality checked on {chk}/{len(traces)} rows, {bad} violations")
    for name in ("flags", "unread"):
        p = CODE / "evaluation" / f"{name}.csv"
        recs = list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []
        why = collections.Counter(r.get("stage") or r.get("reason", "")[:40] for r in recs)
        line(not recs, f"{name}.csv: {len(recs)} rows {dict(why)}")
    t = subprocess.run([sys.executable, "-I", "-m", "pytest", "-q", str(CODE / "tests")], capture_output=True, text=True)
    line(t.returncode == 0, "pytest: " + (t.stdout.strip().splitlines() or ["no output"])[-1])
    s = subprocess.run([sys.executable, "-I", str(CODE / "evaluation" / "score.py"), "--vs", str(CODE / "evaluation" / "baselines" / "bank-v0.json")],
                       capture_output=True, text=True)
    line("worse than baseline: 0" in s.stdout, "samples vs bank-v0: " + (s.stdout.strip().splitlines() or ["n/a"])[-1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
