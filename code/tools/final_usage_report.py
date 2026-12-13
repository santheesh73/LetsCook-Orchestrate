"""Write code/evaluation/usage_report.md from ONE run: the rows of code/traces/llm_usage.jsonl after --from-row.
Every number names its source; anything the logs do not hold is written "not measured", never estimated.
Usage: python3 -I code/tools/final_usage_report.py --from-row N [--wall-seconds S --run-start ISO --run-end ISO --requests 500]"""
from __future__ import annotations

import argparse
import json
import os
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG = "code/traces/llm_usage.jsonl"
PIN = float(os.environ.get("PRICE_IN_PER_M") or 2.0)   # borrowed (user-confirmed standard rate, config.example.env)
POUT = float(os.environ.get("PRICE_OUT_PER_M") or 10.0)  # borrowed (user-confirmed standard rate, config.example.env)


def cost(tin: int, tout: int) -> float:
    return tin * PIN / 1e6 + tout * POUT / 1e6


def tally(rows: list[dict], key) -> dict:
    out: dict = defaultdict(lambda: {"calls": 0, "cached": 0, "tin": 0, "tout": 0, "retries": 0, "lat": [], "logged": 0.0})
    for r in rows:
        d = out[key(r)]
        d["calls"] += 1
        d["cached"] += int(bool(r["cached"]))
        d["tin"] += r["input_tokens"]
        d["tout"] += r["output_tokens"]
        d["retries"] += r["retries"]
        d["logged"] += r.get("cost_usd") or 0.0
        if not r["cached"]:
            d["lat"].append(r["latency"])
    return out


def table(head: list[str], t: dict, fmt_key) -> list[str]:
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    tot = {"calls": 0, "cached": 0, "tin": 0, "tout": 0, "retries": 0, "c": 0.0}
    for k in sorted(t, key=str):
        d = t[k]
        c = cost(d["tin"], d["tout"])
        lines.append(f"| {fmt_key(k)} | {d['calls']} | {d['cached']} | {d['tin']} | {d['tout']} | {d['tin'] + d['tout']} | {d['retries']} | ${c:.4f} |")
        for f, v in (("calls", d["calls"]), ("cached", d["cached"]), ("tin", d["tin"]), ("tout", d["tout"]), ("retries", d["retries"]), ("c", c)):
            tot[f] += v
    lines.append(f"| **total** | {tot['calls']} | {tot['cached']} | {tot['tin']} | {tot['tout']} | {tot['tin'] + tot['tout']} | {tot['retries']} | ${tot['c']:.4f} |")
    return lines


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-row", type=int, required=True, help="rows of the usage log before this run (0-based count to skip)")
    ap.add_argument("--to-row", type=int, default=None, help="stop before this row (0-based); later rows (replays, sample runs) are excluded")
    ap.add_argument("--wall-seconds", type=float)
    ap.add_argument("--run-start")
    ap.add_argument("--run-end")
    ap.add_argument("--requests", type=int, default=500)
    ap.add_argument("--note", action="append", default=[], help="a sentence about how the run was assembled (repeatable)")
    ap.add_argument("--out", type=Path, default=ROOT / "code" / "evaluation" / "usage_report.md")
    a = ap.parse_args()
    to_txt = " to row " + str(a.to_row) if a.to_row else ""
    rows = [json.loads(x) for x in (ROOT / LOG).read_text(encoding="utf-8").splitlines() if x.strip()][a.from_row:a.to_row]
    by_model = tally(rows, lambda r: r["model"])
    by_stage = tally(rows, lambda r: (r.get("stage") or "unstaged", r["model"]))
    tin, tout = sum(d["tin"] for d in by_model.values()), sum(d["tout"] for d in by_model.values())
    total = cost(tin, tout)
    logged = sum(d["logged"] for d in by_model.values())
    lat = [x for d in by_model.values() for x in d["lat"]]
    paid = sum(d["calls"] - d["cached"] for d in by_model.values())
    cases = {r["case_id"] for r in rows if r.get("case_id")}
    n = a.requests
    L = ["# Usage report (final run only)", "",
         f"Source of every number below: `{LOG}`, the {len(rows)} rows from row {a.from_row + 1}{to_txt} (the rows logged by this run). "
         "Tokens and retries are as logged by `code/letscook/llm.py`; cost = tokens x the rates below (cached-input discounts are not applied, "
         "so the cost is a slight upper bound).", "",
         "## Run", "",
         "- Provider: OpenAI (strict JSON-schema calls; keys come from the environment, never logged).",
         f"- Models (config `code/config.example.env`): {', '.join(sorted(by_model))}.",
         f"- Rates (borrowed: confirmed by the user): ${PIN:.2f} per 1M input tokens, ${POUT:.2f} per 1M output tokens.",
         f"- Scored requests: {n}; distinct case ids in this run's log rows: {len(cases)}.",
         "- Command: `python3 code/main.py --no-cache --workers 6` (the launch command recorded in `log.txt`).",
         f"- Start / end (UTC): {a.run_start or 'not measured'} / {a.run_end or 'not measured'}; "
         f"wall time: {f'{a.wall_seconds:.0f} s ({a.wall_seconds / 60:.1f} min)' if a.wall_seconds else 'not measured'} (source: the run's own exit line).", "",
         "## Totals", "",
         f"- Calls: {len(rows)} ({paid} paid, {len(rows) - paid} cache hits). Retries: {sum(d['retries'] for d in by_model.values())}.",
         f"- Input tokens: {tin}. Output tokens: {tout}. Total tokens: {tin + tout}.",
         f"- Average tokens per request: {(tin + tout) / n:.0f} ({tin / n:.0f} in, {tout / n:.0f} out), over {n} requests.",
         f"- Estimated total cost: **${total:.4f}**; cost per request: ${total / n:.5f}. Sum of the per-call `cost_usd` logged by the run: ${logged:.4f}.",
         "- Call latency (paid calls, seconds, source `latency` field): "
         + (f"median {statistics.median(lat):.1f}, p95 {sorted(lat)[int(0.95 * (len(lat) - 1))]:.1f}, max {max(lat):.1f}." if lat else "not measured."),
         "- Cached-input tokens, time spent in ffmpeg and time spent in the database: not measured (not logged).", "",
         "## Per model", ""] + table(["model", "calls", "cache hits", "tokens in", "tokens out", "total tokens", "retries", "cost USD"], by_model, str) + [
         "", "## Per stage and model", ""] + table(["stage / model", "calls", "cache hits", "tokens in", "tokens out", "total tokens", "retries", "cost USD"],
                                                  by_stage, lambda k: f"{k[0]} / {k[1]}") + [
         "", "Stages: `parse` (model-first contract), `resolve` (disagreement call), `investigate` (tool loop), `write` (wording of the text), "
         "`unstaged` (calls made outside a case, e.g. vision digests). A stage that does not appear made no call in this run."]
    if a.note:
        L += ["", "## How this run was assembled", ""] + [f"- {x}" for x in a.note]
    a.out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {a.out} rows={len(rows)} total=${total:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
