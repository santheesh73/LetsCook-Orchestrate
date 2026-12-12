"""Writes code/evaluation/usage_report.md from code/traces/llm_usage.jsonl (absent file = no model calls)."""
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = next((b for b in (Path(os.environ["DATASET_ROOT"]) if os.environ.get("DATASET_ROOT") else CODE.parent, CODE.parent, CODE, Path.cwd())
             if (b / "dataset" / "marketing_requests.csv").exists()), CODE.parent)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 500
usage = CODE / "traces/llm_usage.jsonl"
rows = [json.loads(x) for x in usage.read_text(encoding="utf-8").splitlines()] if usage.exists() else []
pin, pout = float(os.environ.get("PRICE_IN_PER_M") or 0), float(os.environ.get("PRICE_OUT_PER_M") or 0)
per = defaultdict(lambda: [0, 0, 0, 0])
for r in rows:
    p = per[r["model"]]
    p[0] += 1
    p[1] += r["input_tokens"]
    p[2] += r["output_tokens"]
    p[3] += r["cached"]
calls = sum(v[0] for v in per.values())
tin, tout = sum(v[1] for v in per.values()), sum(v[2] for v in per.values())
cost = tin / 1e6 * pin + tout / 1e6 * pout
L = ["# Token usage and cost (final full run that produced output.csv)", "",
     f"Requests in the run: {N}", ""]
if not rows:
    L += ["Model providers used by the agent: **none**. This run made **0 model calls**: every number and sentence in "
          "`output.csv` is produced by deterministic code (regex scanner, SQLite evidence engine, planner, renderer).", "",
          "| metric | value |", "|---|---|", "| model calls | 0 |", "| input tokens | 0 |", "| output tokens | 0 |",
          "| total tokens | 0 |", "| average tokens per request | 0 |", "| estimated total cost | $0.00 |",
          "| estimated cost per request | $0.00 |", "",
          "The optional OpenAI compiler (`proofplan/compiler.py`) and vision digests are implemented as an adapter "
          "with caching and logging but were not enabled for this run (no API key configured). If enabled, this "
          "file is regenerated from `code/traces/llm_usage.jsonl`.", "",
          "Development of the solution used a coding assistant (Claude Code); that usage is outside this run and is "
          "not included here."]
else:
    L += ["| provider | model | calls | cached | input tokens | output tokens |", "|---|---|---|---|---|---|"]
    L += [f"| OpenAI | {m} | {v[0]} | {v[3]} | {v[1]} | {v[2]} |" for m, v in per.items()]
    L += ["", f"Total calls {calls}; total tokens {tin + tout}; average per request {(tin + tout) / N:.1f}; "
          f"estimated total cost ${cost:.4f}; per request ${cost / N:.6f}."]
(CODE / "evaluation/usage_report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("wrote usage_report.md; calls", calls)
