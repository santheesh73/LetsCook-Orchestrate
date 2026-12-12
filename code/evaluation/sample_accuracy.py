"""Accuracy on the 37 labelled worked plans, with per-case evidence.

  python3 code/evaluation/sample_accuracy.py [--ours output_sample.csv] [--ai]

Part 1 (deterministic, no model): field-level match of our row against dataset/sample_output.csv for every
column that has an exact answer (allocations, unallocated, decision metrics, comparison ids / arms / cost fields,
creative element and reference, cited source ids).
Part 2 (--ai, model as judge): for the free-text parts (rationale, comparison text, creative text) the judge
(OPENAI_MODEL_VISION_JUDGE, a different model from the one that words our rationales) says whether ours is
equivalent to the worked plan, and lists the facts we miss or contradict. It is calibrated first on the worked
plan against itself (false alarms) and against corrupted copies (detection). Its output is an improvement
backlog; it never edits the output.
Writes code/evaluation/sample_accuracy.md and sample_accuracy.json."""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
OUT_MD, OUT_JSON = CODE / "evaluation" / "sample_accuracy.md", CODE / "evaluation" / "sample_accuracy.json"
KEY = lambda x: (x["ad_variant_id"], x["scope"]["scope_id"])  # noqa: E731
COST_FIELDS = ("estimated_cost_usd", "available_for_test_usd", "fits_budget", "shortfall_usd")


def rows(p: Path) -> dict:
    with open(p, encoding="utf-8", newline="") as f:
        return {r["case_id"]: r for r in csv.DictReader(f)}


def j(r: dict, c: str) -> list:
    return json.loads(r[c])


# ---------- part 1: exact fields ----------
def exact_case(g: dict, o: dict) -> dict:
    """Per-case exact checks: each value is (matched, total)."""
    res: dict[str, list[int]] = {}

    def add(name: str, ok: bool) -> None:
        res.setdefault(name, [0, 0])
        res[name][0] += bool(ok)
        res[name][1] += 1

    ga = {KEY(x): x["allocation_usd"] for x in j(g, "allocations_json")}
    oa = {KEY(x): x["allocation_usd"] for x in j(o, "allocations_json")}
    add("allocations (whole set)", ga == oa)
    add("unallocated_budget_usd", float(g["unallocated_budget_usd"]) == float(o["unallocated_budget_usd"]))
    om = {KEY(x): x for x in j(o, "decision_metrics_json")}
    for x in j(g, "decision_metrics_json"):
        y = om.get(KEY(x))
        add("metric entry present", y is not None)
        add("metric primary (value, unit, status)", bool(y) and all(x["primary"].get(f) == y["primary"].get(f) for f in ("name", "value", "unit", "status")))
        add("metric secondary (value, status, meets_limit)", bool(y) and all(
            x["secondary"].get(f) == y["secondary"].get(f) for f in ("name", "value", "unit", "status", "operator", "limit", "meets_limit")))
        for f in ("spend_usd", "qualifying_outcomes"):
            if f in x:
                add(f"metric {f}", bool(y) and x[f] == y.get(f))
    add("no extra metric entries", not (set(om) - {KEY(x) for x in j(g, "decision_metrics_json")}))
    gc, oc = j(g, "comparisons_json"), j(o, "comparisons_json")
    add("comparison count", len(gc) == len(oc))
    for x in gc:
        y = next((c for c in oc if c["status"] == x["status"] and c.get("comparison_id") == x.get("comparison_id")), None)
        add("comparison present (status + id)", y is not None)
        if x["status"] == "analyzed":
            add("analyzed arms", bool(y) and y["arms"] == x["arms"])
        for f in COST_FIELDS:
            if f in x:
                add(f"test {f}", bool(y) and y.get(f) == x[f])
        add("one varied element", bool(y) and len(y.get("varied") or []) == len(x.get("varied") or []))
        if "decision_rule" in x:
            add("decision_rule present", bool(y) and bool(y.get("decision_rule")))
    gr, orr = j(g, "creative_recommendations_json"), j(o, "creative_recommendations_json")
    add("creative count", len(gr) == len(orr))
    for x in gr:
        y = next((c for c in orr if c["ad_variant_id"] == x["ad_variant_id"]), None)
        add("creative ad_variant_id", y is not None)
        add("creative element (exact label)", bool(y) and y.get("element") == x.get("element"))
        if x.get("reference"):
            add("creative reference (exact)", bool(y) and y.get("reference") == x.get("reference"))
    gs = {x["source_id"] for x in j(g, "evidence_refs_json")}
    os_ = {x["source_id"] for x in j(o, "evidence_refs_json")}
    for s in sorted(gs):
        add("worked-plan citation also cited by us (recall)", s in os_)
    return res


def part1(gold: dict, ours: dict) -> tuple[dict, dict]:
    per_case = {cid: exact_case(gold[cid], ours[cid]) for cid in sorted(gold)}
    tot: dict[str, list[int]] = {}
    for r in per_case.values():
        for k, (a, b) in r.items():
            tot.setdefault(k, [0, 0])
            tot[k][0] += a
            tot[k][1] += b
    return tot, per_case


# ---------- part 2: AI judge on free text ----------
JUDGE_SYS = (
    "You grade one field of a marketing budget recommendation against the client's worked answer (GOLD). "
    "Use only the two texts given. EQUIVALENT means a reader gets the same decision, numbers, entities and conclusion "
    "from OURS as from GOLD (wording, order and extra correct detail do not matter). PARTIAL means some GOLD facts are "
    "missing from OURS but nothing contradicts GOLD. DIFFERENT means OURS contradicts GOLD (another number, entity, "
    "winner, timestamp or conclusion). List each GOLD fact missing from OURS and each statement in OURS that contradicts GOLD, "
    "quoting short phrases. Then give one concrete improvement for OURS, or an empty string if EQUIVALENT.")
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["verdict", "missing", "contradicts", "improvement"],
          "properties": {"verdict": {"enum": ["equivalent", "partial", "different"]},
                         "missing": {"type": "array", "items": {"type": "string"}},
                         "contradicts": {"type": "array", "items": {"type": "string"}},
                         "improvement": {"type": "string"}}}
TEXT_FIELDS = {
    "rationale": lambda r: r["rationale"],
    "comparison text": lambda r: json.dumps([{k: c.get(k) for k in ("status", "comparison_id", "arms", "varied", "held_fixed", "decision_rule", "finding") if k in c}
                                             for c in j(r, "comparisons_json")], ensure_ascii=False),
    "creative text": lambda r: json.dumps([{k: c.get(k) for k in ("ad_variant_id", "element", "reference", "proposed_change", "reason") if k in c}
                                           for c in j(r, "creative_recommendations_json")], ensure_ascii=False),
}


def judge(question: str, field: str, gold_text: str, ours_text: str, tag: str) -> dict:
    sys.path.insert(0, str(CODE))
    from letscook import llm
    model = os.environ.get("OPENAI_MODEL_VISION_JUDGE", "gpt-6.2-sol")
    user = f"Client question:\n{question}\n\nField: {field}\n\nGOLD:\n{gold_text}\n\nOURS:\n{ours_text}"
    return llm.call_json(JUDGE_SYS, user, SCHEMA, model, version="field-judge-v1", cache_extra=tag, max_out=700)


def corrupt(text: str) -> str | None:
    """Swap two different numbers (a wrong-fact error); None if the text has fewer than two."""
    nums = list(dict.fromkeys(re.findall(r"\d+(?:\.\d+)?", text)))
    if len(nums) < 2:
        return None
    a, b = nums[0], nums[-1]
    return re.sub(rf"(?<![\d.]){re.escape(a)}(?![\d.])", "\x00", text).replace(b, a).replace("\x00", b) if a != b else None


def part2(gold: dict, ours: dict, req: dict) -> dict:
    jobs = []
    for cid in sorted(gold):
        for field, get in TEXT_FIELDS.items():
            gt = get(gold[cid])
            if gt in ("", "[]"):
                continue
            jobs.append(("ours", cid, field, gt, get(ours[cid])))
            jobs.append(("control", cid, field, gt, gt))
            bad = corrupt(gt)
            if bad and bad != gt:
                jobs.append(("mutant", cid, field, gt, bad))
    with ThreadPoolExecutor(max_workers=8) as ex:
        out = list(ex.map(lambda x: (x, judge(req[x[1]]["question"], x[2], x[3], x[4], x[0])), jobs))
    return {"jobs": [{"kind": k, "case_id": c, "field": f, **v} for (k, c, f, _, _), v in out]}


def render(tot: dict, per_case: dict, ai: dict | None) -> str:
    lines = ["# Accuracy on the 37 labelled worked plans (evidence)", "",
             "Generated by `python3 code/evaluation/sample_accuracy.py --ai`. Ours = `output_sample.csv` (the same pipeline and cache as `output.csv`); "
             "gold = `dataset/sample_output.csv`. Per-case evidence is in `sample_accuracy.json`.", "",
             "## 1. Exact fields (deterministic, no model)", "", "| field | matched | total | accuracy |", "|---|---|---|---|"]
    for k, (a, b) in tot.items():
        lines.append(f"| {k} | {a} | {b} | {a / b * 100:.1f}% |")
    lines += ["", "Cases where an exact field differs:", ""]
    for cid, r in per_case.items():
        bad = [f"{k} {a}/{b}" for k, (a, b) in r.items() if a != b]
        if bad:
            lines.append(f"- {cid}: " + "; ".join(bad))
    if ai:
        js = ai["jobs"]
        lines += ["", "## 2. Free-text fields (AI judge, advisory)", ""]
        ctrl = [x for x in js if x["kind"] == "control"]
        mut = [x for x in js if x["kind"] == "mutant"]
        fa = sum(x["verdict"] != "equivalent" for x in ctrl)
        det = sum(x["verdict"] != "equivalent" for x in mut)
        trusted = len(ctrl) and fa / len(ctrl) <= 0.1 and len(mut) and det / len(mut) >= 0.9
        lines += [f"Calibration: worked plan vs itself flagged {fa}/{len(ctrl)} (false-alarm rate {fa / max(1, len(ctrl)):.2f}); "
                  f"worked plan with two numbers swapped detected {det}/{len(mut)} (detection {det / max(1, len(mut)):.2f}). "
                  f"Trust rule (detection >= 0.9, false alarms <= 0.1): {'TRUSTED' if trusted else 'ADVISORY ONLY'}.", "",
                  "| field | equivalent | partial | different | n | semantic accuracy (equivalent) |", "|---|---|---|---|---|---|"]
        for field in TEXT_FIELDS:
            xs = [x for x in js if x["kind"] == "ours" and x["field"] == field]
            if xs:
                e, p, d = (sum(x["verdict"] == v for x in xs) for v in ("equivalent", "partial", "different"))
                lines.append(f"| {field} | {e} | {p} | {d} | {len(xs)} | {e / len(xs) * 100:.0f}% |")
        lines += ["", "## 3. Improvement backlog from the judge (ours vs worked plan)", "",
                  "| case | field | verdict | missing in ours | contradicts gold | suggested improvement |", "|---|---|---|---|---|---|"]
        for x in sorted((x for x in js if x["kind"] == "ours" and x["verdict"] != "equivalent"), key=lambda x: (x["verdict"] != "different", x["case_id"], x["field"])):
            cell = lambda v: "; ".join(v)[:220].replace("|", "/")  # noqa: E731
            lines.append(f"| {x['case_id']} | {x['field']} | {x['verdict']} | {cell(x['missing'])} | {cell(x['contradicts'])} | {x['improvement'][:220].replace('|', '/')} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ours", type=Path, default=ROOT / "output_sample.csv")
    ap.add_argument("--ai", action="store_true")
    a = ap.parse_args()
    gold, ours = rows(ROOT / "dataset" / "sample_output.csv"), rows(a.ours)
    req = rows(ROOT / "dataset" / "sample_marketing_requests.csv")
    tot, per_case = part1(gold, ours)
    ai = part2(gold, ours, req) if a.ai else None
    OUT_JSON.write_text(json.dumps({"exact_totals": tot, "exact_per_case": per_case, "ai": ai}, ensure_ascii=False, indent=1), encoding="utf-8")
    OUT_MD.write_text(render(tot, per_case, ai), encoding="utf-8")
    print(OUT_MD.read_text(encoding="utf-8")[:4000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
