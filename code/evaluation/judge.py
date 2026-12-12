"""AI judge: scores rows on the rubric, calibrates on gold (37 worked plans) vs code-made mutants, and runs a pairwise check.
Usage: python3 -I code/evaluation/judge.py calibrate | scored [N]. The judge model differs from the text model. It never edits output."""
from __future__ import annotations

import csv
import json
import os
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from letscook import llm  # noqa: E402

DIMS = ["ask_coverage", "faithfulness", "decision_explanation", "comparison_level", "test_design", "creative_grounding", "client_usefulness"]
MODEL = os.environ.get("OPENAI_MODEL_VISION_JUDGE", "gpt-6.2-sol")
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["scores"], "properties": {"scores": {
    "type": "object", "additionalProperties": False, "required": DIMS,
    "properties": {d: {"type": "object", "additionalProperties": False, "required": ["score", "reason"],
                       "properties": {"score": {"type": "integer"}, "reason": {"type": "string"}}} for d in DIMS}}}}
PAIR = {"type": "object", "additionalProperties": False, "required": ["better", "reason"],
        "properties": {"better": {"type": "string", "enum": ["A", "B", "tie"]}, "reason": {"type": "string"}}}
SYS = ("You are a strict reviewer of marketing allocation write-ups. Score each rubric dimension 0, 1 or 2 using only the "
       "request and the row. Check numbers against the row's own decision_metrics_json and allocations_json.\n"
       + (Path(__file__).parent / "rubric.md").read_text(encoding="utf-8"))
COLS = ["allocations_json", "unallocated_budget_usd", "decision_metrics_json", "creative_recommendations_json", "comparisons_json", "rationale"]


def rows(path: Path) -> dict[str, dict]:
    return {r["case_id"]: r for r in csv.DictReader(open(path, encoding="utf-8", newline=""))}


def view(req: dict, row: dict) -> str:
    return json.dumps({"question": req["question"], "objective": req["objective"], "budget_usd": req["budget_usd"],
                       **{c: row[c] for c in COLS}}, ensure_ascii=False)


def score(req: dict, row: dict) -> dict[str, int]:
    out = llm.call_json(SYS, view(req, row), SCHEMA, MODEL, max_out=900)["scores"]
    return {d: max(0, min(2, out[d]["score"])) for d in DIMS}


def mutants(row: dict, rng: random.Random) -> list[tuple[str, str, dict]]:
    """(name, target dimension, mutated row). Each mutation is made by code and is known to be wrong."""
    res = []
    nums = re.findall(r"\$\d[\d,]*(?:\.\d+)?", row["rationale"])
    uniq = list(dict.fromkeys(nums))
    if len(uniq) >= 2:
        a, b = rng.sample(uniq, 2)
        m = dict(row)
        m["rationale"] = row["rationale"].replace(a, "\x00").replace(b, a).replace("\x00", b)
        res.append(("numbers_swapped", "faithfulness", m))
    m = dict(row)
    m["rationale"] = re.sub(r"\bis still pending\b|\bpending\b", "confirmed", row["rationale"]) if "pending" in row["rationale"] else \
        row["rationale"].replace("$", "about $", 1)
    res.append(("pending_to_confirmed" if "pending" in row["rationale"] else "vague_amount", "faithfulness", m))
    m = dict(row)
    sents = re.split(r"(?<=[.!?])\s+", row["rationale"])
    m["rationale"] = " ".join(sents[: max(1, len(sents) // 3)])
    m["creative_recommendations_json"] = "[]"
    m["comparisons_json"] = "[]"
    res.append(("missing_ask", "ask_coverage", m))
    return res


def calibrate() -> dict:
    req = rows(ROOT / "dataset" / "sample_marketing_requests.csv")
    gold = rows(ROOT / "dataset" / "sample_output.csv")
    rng = random.Random(7)
    det: dict[str, list[int]] = {d: [] for d in DIMS}
    false: dict[str, list[int]] = {d: [] for d in DIMS}
    for cid in sorted(gold):
        g = score(req[cid], gold[cid])
        for d in DIMS:
            false[d].append(1 if g[d] < 2 else 0)
        for name, dim, m in mutants(gold[cid], rng):
            s = score(req[cid], m)
            det[dim].append(1 if s[dim] < g[dim] else 0)
    out = {d: {"detection": (sum(det[d]) / len(det[d])) if det[d] else None, "n_mutants": len(det[d]),
               "false_alarm": sum(false[d]) / len(false[d])} for d in DIMS}
    return out


def pairwise(ours: dict[str, dict], gold: dict[str, dict], req: dict[str, dict]) -> dict:
    res = {"ours": 0, "worked": 0, "tie": 0}
    for cid in sorted(gold):
        wins = []
        for first_ours in (True, False):
            a, b = (ours[cid], gold[cid]) if first_ours else (gold[cid], ours[cid])
            r = llm.call_json("Pick the better write-up for the client request: more correct, complete and useful. Answer A, B or tie.",
                              f"Request: {req[cid]['question']}\n\nA: {view(req[cid], a)}\n\nB: {view(req[cid], b)}", PAIR, MODEL, max_out=300)
            wins.append("tie" if r["better"] == "tie" else ("ours" if (r["better"] == "A") == first_ours else "worked"))
        res["tie" if wins[0] != wins[1] else wins[0]] += 1  # order-inconsistent verdicts count as ties
    return res


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "calibrate"
    if mode == "calibrate":
        cal = calibrate()
        ours = rows(ROOT / "output_sample.csv")
        pw = pairwise(ours, rows(ROOT / "dataset" / "sample_output.csv"), rows(ROOT / "dataset" / "sample_marketing_requests.csv"))
        (ROOT / "code" / "evaluation" / "calibration.json").write_text(json.dumps({"calibration": cal, "pairwise": pw}, indent=1), encoding="utf-8")
        print(json.dumps({"calibration": cal, "pairwise": pw}, indent=1))
    else:
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 60
        req = rows(ROOT / "dataset" / "marketing_requests.csv")
        out = rows(ROOT / "output.csv")
        ids = sorted(out)
        pick = ids[:: max(1, len(ids) // n)][:n]  # even stride over case order (stratified by position)
        res = {c: score(req[c], out[c]) for c in pick}
        (ROOT / "code" / "evaluation" / "judge_scored.json").write_text(json.dumps(res, indent=1, sort_keys=True), encoding="utf-8")
        print({d: round(sum(r[d] for r in res.values()) / len(res), 2) for d in DIMS})
    print(f"spent ${llm.spent_usd():.2f} (pessimistic prices)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
