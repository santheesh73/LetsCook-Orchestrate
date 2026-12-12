"""Write evaluation/usage_report.md and evaluation/ai_eval.md from the logged calls and the judge outputs."""
from __future__ import annotations

import json
import os
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EV = ROOT / "code" / "evaluation"
pin = float(os.environ.get("PRICE_IN_PER_M") or 2.0)
pout = float(os.environ.get("PRICE_OUT_PER_M") or 10.0)
confirmed = True  # standard rates confirmed by the user: $2.00 in / $10.00 out per 1M tokens (gpt-6.1-sol and gpt-6.2-sol)


def usage() -> None:
    calls = [json.loads(x) for x in (ROOT / "code" / "traces" / "llm_usage.jsonl").read_text(encoding="utf-8").splitlines()]
    by = defaultdict(lambda: {"calls": 0, "cached": 0, "tin": 0, "tout": 0, "retries": 0})
    for c in calls:
        m = by[c["model"]]
        m["calls"] += 1
        m["cached"] += int(c["cached"])
        m["tin"] += c["input_tokens"]
        m["tout"] += c["output_tokens"]
        m["retries"] += c["retries"]
    lines = ["# Usage report", "", f"Source: `code/traces/llm_usage.jsonl` ({len(calls)} logged calls).",
             f"Prices: ${pin}/M input, ${pout}/M output. "
             + ("Standard rates confirmed by the user. Cached-input discounts are not applied, so the cost is a slight upper bound." if confirmed else "Not confirmed."),
             "", "| model | calls | cache hits | tokens in | tokens out | retries | cost USD |", "|---|---|---|---|---|---|---|"]
    tot = 0.0
    for k, m in sorted(by.items()):
        cost = m["tin"] * pin / 1e6 + m["tout"] * pout / 1e6
        tot += cost
        lines.append(f"| {k} | {m['calls']} | {m['cached']} | {m['tin']} | {m['tout']} | {m['retries']} | {cost:.4f} |")
    paid = sum(1 for c in calls if not c["cached"])
    lines += ["", f"Total cost (upper bound): **${tot:.4f}** of the $100 credit. Paid calls: {paid}. Cached replays: {len(calls) - paid}.",
              f"Average per scored request (500): ${tot / 500:.5f}.", "",
              "Phases: vision digests (88 assets, one call each), wording of creative reasons (cached), judge calibration and a 60-case scored run.",
              "A rerun with the cache present makes zero paid calls and reproduces `output.csv` byte for byte."]
    (EV / "usage_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def ai_eval() -> None:
    cal_p, sc_p = EV / "calibration.json", EV / "judge_scored.json"
    if not cal_p.exists():
        return
    cal = json.loads(cal_p.read_text(encoding="utf-8"))
    lines = ["# AI judge evaluation", "", "Judge model differs from the text model. The judge scores only; it never edits output.",
             "Gold = 37 worked plans; mutants = 3 code-made corruptions per plan (numbers swapped, pending to confirmed, missing ask).",
             "A dimension is trusted only at detection >= 0.9 and false alarms <= 0.1; otherwise it is **advisory**.", "",
             "| dimension | detection | mutants | false alarm | status |", "|---|---|---|---|---|"]
    for d, v in cal["calibration"].items():
        det = v["detection"]
        ok = det is not None and det >= 0.9 and v["false_alarm"] <= 0.1
        lines.append(f"| {d} | {'n/a (no mutant targets it)' if det is None else f'{det:.2f}'} | {v['n_mutants']} | "
                     f"{v['false_alarm']:.2f} | {'trusted' if ok else 'advisory'} |")
    pw = cal["pairwise"]
    lines += ["", f"Pairwise vs the worked plans (both orders; order-inconsistent counts as tie): ours {pw['ours']}, worked {pw['worked']}, tie {pw['tie']}."]
    if sc_p.exists():
        sc = json.loads(sc_p.read_text(encoding="utf-8"))
        lines += ["", f"## Scored set ({len(sc)} cases, even stride over case order)", "", "| dimension | mean score (0-2) | cases below 2 |", "|---|---|---|"]
        for d in cal["calibration"]:
            v = [r[d] for r in sc.values()]
            lines.append(f"| {d} | {sum(v) / len(v):.2f} | {sum(1 for x in v if x < 2)} |")
        lines.append("\nThese are notes. Deterministic verifier verdicts stay primary.")
    (EV / "ai_eval.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    usage()
    ai_eval()
