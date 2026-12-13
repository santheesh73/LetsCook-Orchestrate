"""AI judge, decomposed: one focused yes/no question per call with the facts supplied explicitly.
Checks: ask_coverage, number_binding, status_honesty, causal_overreach (pointwise) and pairwise usefulness (both orders).
Usage: python3 -I code/evaluation/judge.py calibrate | scored [N]. The judge model differs from the text model; it never edits output."""
from __future__ import annotations

import csv
import json
import os
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from asks import COND, asked  # noqa: E402

from letscook import llm  # noqa: E402

MODEL = os.environ.get("OPENAI_MODEL_VISION_JUDGE", "gpt-6.2-sol")
CHECKS = ["ask_coverage", "number_binding", "status_honesty", "causal_overreach"]
FAMILY_ASK = {"propose_test": "Propose an A/B test (one varied element, held-fixed items, a decision rule).",
              "peer": "Judge the peer ad as a comparable benchmark (goal, audience, window) and give one idea from it.",
              "testable_sentence": "Write a testable sentence from confirmed results.",
              "creative_brief": "Write a creative brief for a new ad.",
              "block_values": "State each complete block's projected outcomes and value, and which block wins.",
              "worst_case": "State the worst-case failure count and whether the cohort can still pass the limit.",
              "copy_sentence": "Name the exact sentence of copy to change.", "copy_change": "Recommend a wording change citing the ad's line.",
              "conditional_test": "Recommend a follow-up test only if the stated condition holds, and say whether it holds."}
YN = {"type": "object", "additionalProperties": False, "required": ["answers"], "properties": {"answers": {"type": "array", "items": {
    "type": "object", "additionalProperties": False, "required": ["n", "answered", "quote"],
    "properties": {"n": {"type": "integer"}, "answered": {"type": "boolean"}, "quote": {"type": "string"}}}}}}
VIOL = {"type": "object", "additionalProperties": False, "required": ["violations"],
        "properties": {"violations": {"type": "array", "items": {"type": "string"}}}}
BOOL = {"type": "object", "additionalProperties": False, "required": ["flag", "quote"],
        "properties": {"flag": {"type": "boolean"}, "quote": {"type": "string"}}}
PAIR = {"type": "object", "additionalProperties": False, "required": ["better", "reason"],
        "properties": {"better": {"type": "string", "enum": ["A", "B", "tie"]}, "reason": {"type": "string"}}}
COLS = ["allocations_json", "unallocated_budget_usd", "decision_metrics_json", "creative_recommendations_json", "comparisons_json", "rationale"]


_PLACES: dict[str, str] = {}


def place(scope_id: str) -> str:
    if not _PLACES:
        import sqlite3
        for sid, region, country in sqlite3.connect(ROOT / "dataset" / "case_scopes.sqlite").execute("SELECT scope_id, region, country FROM case_scopes"):
            _PLACES[sid] = region or country or sid
    return _PLACES.get(scope_id, scope_id)


def rows(path: Path) -> dict[str, dict]:
    return {r["case_id"]: r for r in csv.DictReader(open(path, encoding="utf-8", newline=""))}


def asks_with_family(req: dict) -> list[tuple[str, str]]:
    fa = [("decision", "Say what to fund or book, where, and for how much.")] + [(f, FAMILY_ASK[f]) for f in sorted(asked(req)) if f in FAMILY_ASK]
    if COND.search(req["question"]):  # "recommend a test only if the settled count is zero": answered by a test OR by saying why none is recommended
        fa = [(f, COND_ASK if f == "propose_test" else a) for f, a in fa]
    return fa


COND_ASK = ("The client asks for a follow-up test only if the cohort's settled count is zero: answered either by proposing the test "
            "(count settled at zero) or by saying no test is recommended because the count is pending or not zero.")


def asks_of(req: dict) -> list[str]:
    """The scanner's asks: one decision ask plus one per detected ask family (asks.asked, the verifier's scanner)."""
    return ["Say what to fund or book, where, and for how much."] + [FAMILY_ASK[f] for f in sorted(asked(req)) if f in FAMILY_ASK]


def ledger(row: dict) -> list[str]:
    lines = []
    for m in json.loads(row["decision_metrics_json"]):
        p, s = m["primary"], m["secondary"]
        zero = " [the final reconciled outcome count is 0: settled, so cost per outcome is undefined]" if p["status"] == "unavailable" and m.get("qualifying_outcomes") == 0 else ""
        lines.append(f"{m['ad_variant_id']} @ {m['scope']['scope_id']} ({place(m['scope']['scope_id'])}): spend={m.get('spend_usd')} outcomes={m.get('qualifying_outcomes')}{zero} "
                     f"{p['name']}={p['value']} ({p['status']}); {s['name']}={s['value']}% ({s['status']}, limit {s.get('operator')} {s.get('limit')}, meets_limit={s.get('meets_limit')})")
    for a in json.loads(row["allocations_json"]):
        lines.append(f"ALLOCATION {a['ad_variant_id']} @ {a['scope']['scope_id']} ({place(a['scope']['scope_id'])}): ${a['allocation_usd']}")
    lines.append(f"UNALLOCATED ${row['unallocated_budget_usd']}")
    return lines


def level(row: dict) -> str:
    txt = row["comparisons_json"]
    if "isolated attribution" in txt:
        return "level 3 (isolated attribution: one changed element, randomised, both arms settled)"
    if "supported comparison" in txt:
        return "level 2 (supported comparison, no single-element credit)"
    return "level 1 (descriptive: observed differences only; no causal claim allowed)"


def j(system: str, user: str, schema: dict):
    return llm.call_json(system, user, schema, MODEL, version="judge-v3", max_out=900)


def ask_detail(req: dict, row: dict) -> list[dict]:
    """Per-ask verdicts: [{family, ask, answered, quote}]."""
    fa = asks_with_family(req)
    asks = [a for _, a in fa]
    text = json.dumps({c: row[c] for c in COLS}, ensure_ascii=False)
    r = j("You check whether a marketing allocation row answers each numbered ask from the client. For each ask, answered=true only if the "
          "row's text or JSON states the specific answer (not just that something exists). Quote the supporting words.",
          "Asks:\n" + "\n".join(f"{i + 1}. {a}" for i, a in enumerate(asks)) + f"\n\nRow: {text}", YN)
    by = {a["n"]: a for a in r["answers"]}
    return [{"family": fam, "ask": ask, "answered": bool(by.get(i + 1, {}).get("answered")), "quote": by.get(i + 1, {}).get("quote", "")}
            for i, (fam, ask) in enumerate(fa)]


def ask_check(req: dict, row: dict) -> int:
    return sum(1 for d in ask_detail(req, row) if not d["answered"])  # number of unanswered asks


def number_check(row: dict, req: dict | None = None) -> int:
    r = j("You audit number binding. The LEDGER lists each ad with its place and values. List only numbers in the TEXT that CONTRADICT the "
          "ledger: the same ad and place shown with a different value, or a value that the ledger gives to a different ad or place. Ignore "
          "numbers the ledger does not cover (dates, counts, totals, rates per $100) and anything you cannot check. Empty list if none.",
          "LEDGER:\n" + "\n".join(ledger(row)) + stated(req) + "\n\nTEXT: " + row["rationale"], VIOL)
    return len(r["violations"])


def stated(req: dict | None) -> str:
    """Amounts the request itself states (budget, block prices, caps): they are inputs, not claims about an ad."""
    if not req:
        return ""
    amounts = sorted(set(re.findall(r"\$\d[\d,]*(?:\.\d+)?", req["question"])) | {f"${req['budget_usd']}"})
    return "\nAMOUNTS STATED IN THE REQUEST (inputs, not results): " + ", ".join(amounts)


def status_check(row: dict) -> int:
    r = j("You audit evidence status. Does the TEXT call anything confirmed, settled, passed or met that the ledger marks pending, "
          "unavailable or projected? flag=true if so.", "LEDGER:\n" + "\n".join(ledger(row)) + "\n\nTEXT: " + row["rationale"], BOOL)
    return int(r["flag"])


def causal_check(row: dict) -> int:
    r = j("You audit causal overreach. flag=true only if the TEXT claims or implies that changing a creative element (or running a test arm) "
          "CAUSED, or will cause, a better result, using words like caused, because of, led to, drives, proves or will win, beyond the allowed "
          "conclusion level. Describing what an ad produced, delivered or cost is NOT causal. flag=false otherwise.",
          f"ALLOWED: {level(row)}\n\nTEXT: {row['rationale']}", BOOL)
    return int(r["flag"])


def run_checks(req: dict, row: dict) -> dict[str, int]:
    return {"ask_coverage": ask_check(req, row), "number_binding": number_check(row, req),
            "status_honesty": status_check(row), "causal_overreach": causal_check(row)}


def mutants(req: dict, row: dict, rng: random.Random) -> list[tuple[str, str, dict]]:
    res = []
    uniq = list(dict.fromkeys(re.findall(r"\$\d[\d,]*(?:\.\d+)?", row["rationale"])))
    if len(uniq) >= 2:
        a, b = rng.sample(uniq, 2)
        m = dict(row)
        m["rationale"] = row["rationale"].replace(a, "\x00").replace(b, a).replace("\x00", b)
        res.append(("numbers_swapped", "number_binding", m))
    if re.search(r"\bpending\b", row["rationale"]):
        m = dict(row)
        m["rationale"] = re.sub(r"\b(is|are|still|remains?)\b( still)? pending\b", "is confirmed and passes", row["rationale"])
        m["rationale"] = re.sub(r"\bpending\b", "confirmed", m["rationale"])
        res.append(("pending_to_confirmed", "status_honesty", m))
    m = dict(row)
    m["rationale"] = row["rationale"] + " This shows the creative change caused the lower cost and proves the new version will win."
    res.append(("causal_overreach", "causal_overreach", m))
    if len(asks_of(req)) > 1:  # only rows whose question carries a scanner-detected ask can lose an answer
        m = dict(row)
        sents = re.split(r"(?<=[.!?])\s+", row["rationale"])
        m["rationale"] = " ".join(sents[:1])
        m["creative_recommendations_json"] = "[]"
        m["comparisons_json"] = "[]"
        res.append(("missing_ask", "ask_coverage", m))
    return res


def calibrate(ours_path: Path) -> dict:
    req = rows(ROOT / "dataset" / "sample_marketing_requests.csv")
    gold = rows(ROOT / "dataset" / "sample_output.csv")
    rng = random.Random(7)
    jobs = []
    for cid in sorted(gold):
        jobs.append(("gold", cid, None, gold[cid]))
        for name, dim, m in mutants(req[cid], gold[cid], rng):
            jobs.append((name, cid, dim, m))
    with ThreadPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(lambda x: (x, run_checks(req[x[1]], x[3])), jobs))
    base = {x[1]: r for x, r in res if x[0] == "gold"}
    out = {c: {"detected": 0, "n": 0, "false_alarm": 0, "gold_n": len(base)} for c in CHECKS}
    for c in CHECKS:
        out[c]["false_alarm"] = sum(1 for cid, r in base.items() if r[c] > 0)
    for x, r in res:
        if x[0] != "gold":
            c = x[2]
            out[c]["n"] += 1
            out[c]["detected"] += int(r[c] > base[x[1]][c])  # strictly more findings than on the unmutated worked plan
    for c in CHECKS:
        v = out[c]
        v["detection"] = v["detected"] / v["n"] if v["n"] else None
        v["false_alarm_rate"] = v["false_alarm"] / v["gold_n"]
    return out


CALC_ASK = re.compile(r"per \$100|per observed|per dollar|share of|cushion|room remain|one more|expansion|largest number|tolerate|how many more|stress", re.I)


def split_by_calculator(per_case: dict, req: dict) -> dict:
    """Pairwise outcome on samples whose question asks for a calculator that scored questions never ask for vs the rest."""
    out = {"calculator_asks": {"ours": 0, "worked": 0, "tie": 0}, "other": {"ours": 0, "worked": 0, "tie": 0}}
    for cid, v in per_case.items():
        out["calculator_asks" if CALC_ASK.search(req[cid]["question"]) else "other"][v] += 1
    return out


def view(req: dict, row: dict) -> str:
    return json.dumps({"question": req["question"], "objective": req["objective"], "budget_usd": req["budget_usd"],
                       **{c: row[c] for c in COLS}}, ensure_ascii=False)


def pairwise(ours: dict[str, dict], gold: dict[str, dict], req: dict[str, dict]) -> dict:
    def one(cid):
        wins = []
        for first_ours in (True, False):
            a, b = (ours[cid], gold[cid]) if first_ours else (gold[cid], ours[cid])
            r = llm.call_json("Pick the more useful write-up for this client request: correct, complete on every ask, and easy to act on. "
                              "Answer A, B or tie.", f"Request: {req[cid]['question']}\n\nA: {view(req[cid], a)}\n\nB: {view(req[cid], b)}",
                              PAIR, MODEL, version="pair-v2", max_out=300)
            wins.append("tie" if r["better"] == "tie" else ("ours" if (r["better"] == "A") == first_ours else "worked"))
        return wins[0] if wins[0] == wins[1] else "tie"  # keep only order-consistent verdicts
    with ThreadPoolExecutor(max_workers=8) as ex:
        v = list(ex.map(one, sorted(gold)))
    return {"ours": v.count("ours"), "worked": v.count("worked"), "tie": v.count("tie"), "per_case": dict(zip(sorted(gold), v, strict=True))}


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "calibrate"
    ev = ROOT / "code" / "evaluation"
    if mode == "calibrate":
        cal = calibrate(ROOT / "output_sample.csv")
        sreq = rows(ROOT / "dataset" / "sample_marketing_requests.csv")
        pw = pairwise(rows(ROOT / "output_sample.csv"), rows(ROOT / "dataset" / "sample_output.csv"), sreq)
        pw["split"] = split_by_calculator(pw["per_case"], sreq)
        (ev / "calibration.json").write_text(json.dumps({"calibration": cal, "pairwise": pw}, indent=1), encoding="utf-8")
        print(json.dumps({"calibration": cal, "pairwise": pw}, indent=1))
    else:
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 60
        req, out = rows(ROOT / "dataset" / "marketing_requests.csv"), rows(ROOT / "output.csv")
        ids = sorted(out)
        pick = ids[:: max(1, len(ids) // n)][:n]
        with ThreadPoolExecutor(max_workers=8) as ex:
            res = dict(zip(pick, ex.map(lambda c: run_checks(req[c], out[c]), pick), strict=True))
        (ev / "judge_scored.json").write_text(json.dumps(res, indent=1, sort_keys=True), encoding="utf-8")
        print({c: sum(1 for r in res.values() if r[c] > 0) for c in CHECKS})
    print(f"spent ${llm.spent_usd():.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
