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
              "Phases: vision digests (88 assets, one call each), request parsing and resolve calls, the investigate tool loop (R3 full run), creative-reason wording, whole-rationale wording (about 500 drafts, three prompt versions), "
              "judge calibration (one holistic and two decomposed versions) and 60-case scored runs. Logged calls also include cached replays from tests and reruns.",
              "A rerun with the cache present makes zero paid calls and reproduces `output.csv` byte for byte."]
    (EV / "usage_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def ai_eval() -> None:
    cal_p, sc_p = EV / "calibration.json", EV / "judge_scored.json"
    if not cal_p.exists():
        return
    cal = json.loads(cal_p.read_text(encoding="utf-8"))
    lines = ["# AI judge evaluation (decomposed checks)", "",
             "The holistic judge failed calibration (8% missing-ask and 27% number/status detection; false alarms 0.57 to 0.95). It was replaced by one "
             "focused yes/no question per call with the facts supplied: ask coverage (numbered asks from the scanner), number binding (ledger incl. place "
             "names), status honesty (ledger statuses), causal overreach (allowed conclusion level), plus a pairwise usefulness check in both orders.",
             "The judge model (gpt-6.2-sol) differs from the text model (gpt-6.1-sol). The judge scores only; it never edits output.", "",
             "Gold = the 37 worked plans. Mutants are made by code: numbers swapped between ads, pending turned into confirmed, a causal overclaim "
             "appended, and the answer to a scanner-detected ask removed. Detection = a mutant gets strictly more findings than its unmutated worked plan. "
             "False alarm = a worked plan gets any finding.",
             "A check is **trusted** only at detection >= 0.9, false alarms <= 0.1 and at least 10 mutants; otherwise it is **advisory**.", "",
             "| check | detection | mutants | false alarms | status |", "|---|---|---|---|---|"]
    for d, v in cal["calibration"].items():
        det, fa = v["detection"], v["false_alarm_rate"]
        ok = det is not None and det >= 0.9 and fa <= 0.1 and v["n"] >= 10
        why = "" if ok else (" (n < 10)" if v["n"] < 10 and det is not None and det >= 0.9 and fa <= 0.1 else "")
        lines.append(f"| {d} | {'n/a' if det is None else f'{det:.2f}'} | {v['n']} | {fa:.2f} ({v['false_alarm']}/{v['gold_n']}) | "
                     f"{'trusted' if ok else 'advisory' + why} |")
    lines += ["", "Caveat: the check prompts were adjusted once after reading false alarms on these same worked plans, so the rates are optimistic "
              "for any new data. Mutant counts for ask coverage and status honesty are small."]
    def fmt(p):
        return f"ours {p['ours']}, worked {p['worked']}, tie {p['tie']}"
    pb, pa = cal.get("pairwise_before_r22"), cal["pairwise"]
    lines += ["", "## Pairwise usefulness vs the worked plans (37 samples, both orders, order-inconsistent = tie)", "",
              f"- Before R2-2 (direct-answer rationales): {fmt(pb)}" if pb else "", f"- After R2-2: {fmt(pa)}"]
    if "split" in pa:
        s = pa["split"]
        lines.append(f"- After, questions asking a calculator that never appears in scored questions (per-$100, share of, cushion, largest tolerable count): "
                     f"{fmt(s['calculator_asks'])}; all other samples: {fmt(s['other'])}.")
    lines += ["", "The worked plans still win almost every pairing. The judge's stated reasons cluster on question-specific answers the worked plans give "
              "(a next-dollar check, pooled counts, a per-dollar ratio, who leads on a named ask) and on counts behind each figure."]
    if sc_p.exists():
        sc = json.loads(sc_p.read_text(encoding="utf-8"))
        lines += ["", f"## Scored set notes ({len(sc)} cases, even stride over case order)", "",
                  "| check | cases flagged | mean findings per case |", "|---|---|---|"]
        for d in cal["calibration"]:
            v = [r[d] for r in sc.values()]
            lines.append(f"| {d} | {sum(1 for x in v if x > 0)} | {sum(v) / len(v):.2f} |")
        lines.append("\nThese are notes only; advisory checks can be wrong. Deterministic verifier verdicts stay primary.")
    (EV / "ai_eval.md").write_text("\n".join(x for x in lines if x is not None) + "\n", encoding="utf-8")


if __name__ == "__main__":
    usage()
    ai_eval()
