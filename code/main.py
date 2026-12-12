"""python3 code/main.py [--sample] -> output.csv at the repo root (traces in code/traces/)."""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from proofplan.agent import Agent  # noqa: E402
from proofplan.writer import write_csv  # noqa: E402

CODE = Path(__file__).resolve().parent
ROOT = next((b for b in (Path(os.environ["DATASET_ROOT"]) if os.environ.get("DATASET_ROOT") else CODE.parent, CODE.parent, CODE, Path.cwd())
             if (b / "dataset" / "marketing_requests.csv").exists()), CODE.parent)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="store_true", help="run the 37 worked requests")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()
    src = ROOT / "dataset" / ("sample_marketing_requests.csv" if args.sample else "marketing_requests.csv")
    out = args.out or (ROOT / ("output_sample.csv" if args.sample else "output.csv"))
    with open(src, encoding="utf-8", newline="") as f:
        cases = list(csv.DictReader(f))
    agent = Agent()
    rows = [agent.solve(c) for c in cases]
    write_csv(rows, out)
    traces = CODE / "traces"
    traces.mkdir(exist_ok=True)
    with open(traces / ("sample.jsonl" if args.sample else "scored.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps({"case_id": r.case_id, "decision_status": r.decision_status,
                                "execution_status": r.execution_status,
                                "decision_reason": r.decision_reason,
                                "cap_notes": r.cap_notes,
                                "allocations": r.allocations,
                                "unallocated": r.unallocated_budget_usd}, ensure_ascii=False) + "\n")
    failed = sum(r.execution_status == "failed" for r in rows)
    print(f"wrote {out} rows={len(rows)} failed={failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
