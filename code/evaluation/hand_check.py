"""T4: hand check of five final rows against the raw sqlite records and this run's opened-records ledger.

Reads files only; imports nothing from letscook/. Usage: python3 -I code/evaluation/hand_check.py [--out PATH]
For each row it prints a table `field | value | evidence id | opened by (tool, model/code)` and pass/fail marks
for the CONTRACT.md checks: cutoff, authority tier, eligible scope and campaign ad, cited ids opened in this run,
every number traced."""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from claims_check import check_row  # noqa: E402

DS = ROOT / "dataset"
EXCLUDED = ("operational dashboard export", "dashboard placeholder")  # chosen: the audit's authority rule (CONTRACT.md s7)
NOT_IN_FORCE = ("next allocation window", "next release for", "next-cycle", "not approved for the current booking")
CASES = [  # chosen: one row per family T4 names; picked from the final output, not from the sample rows
    ("case_71", "completed comparison with pooling verdict"),
    ("case_121", "proposed test with cost and fits_budget"),
    ("case_126", "creative edit citing a timestamp"),
    ("case_83", "spend left unallocated because a result is pending"),
    ("case_59", "net_value case with limit-reason term and limit_id"),
]
TABLE = {"outcome-report": ("outcome_reports", "report_id", "reported_on"), "secondary-report": ("secondary_reports", "report_id", "reported_on"),
         "ad-limit": ("ad_limits", "limit_id", "reported_on"), "delivery": ("delivery_report", "delivery_id", "delivery_date"),
         "ab-test": ("ab_tests", "comparison_id", "reported_on"), "video-segment": ("video_segment_metrics", "segment_report_id", "reported_on")}


def db(name: str) -> sqlite3.Connection:
    c = sqlite3.connect(f"file:{DS / (name + '.sqlite')}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    return c


def rec_date(conns: dict, rid: str) -> str | None:
    """Latest date on record `rid` (several ab-test rows share an id), or None when the id has no date."""
    kind = rid.rsplit("_", 1)[0]
    if kind not in TABLE:
        return None
    t, key, col = TABLE[kind]
    row = conns[t].execute(f"select max({col}) d from {t} where {key}=?", (rid,)).fetchone()
    return row["d"] if row and row["d"] else "MISSING"


def ledger(trace: dict) -> dict[str, set[str]]:
    """record id -> {'model:tool', 'code:tool'} from the case's opened-records ledger."""
    out: dict[str, set[str]] = {}
    for o in trace["opened_records"]:
        for rid in o["record_ids"]:
            out.setdefault(rid, set()).add(f"{o['opened_by']}:{o['tool']}")
    return out


def opened_by(led: dict, ids: list[str]) -> str:
    seen = sorted({x for i in ids for x in led.get(i, ())})
    if not seen:
        return "(input row)" if any(i.startswith("case_") for i in ids) else "NOT OPENED"
    who: dict[str, list[str]] = {}
    for x in seen:
        who.setdefault(x.split(":")[0], []).append(x.split(":")[1])
    return "; ".join(f"{k}[{','.join(v[:4])}{',..' if len(v) > 4 else ''}]" for k, v in sorted(who.items()))


def best_outcome(conns: dict, did: str, event: str, asof: str):
    rows = [r for r in conns["outcome_reports"].execute("select * from outcome_reports where delivery_id=? and event=? and reported_on<=?", (did, event, asof))
            if not (r["measurement_definition"] or "").lower().startswith(EXCLUDED)]
    tier = lambda r: 2 if re.search(r"signed|final|reconcil", (r["measurement_definition"] or "").lower()) else 1  # noqa: E731
    return max(rows, key=lambda r: (tier(r), r["reported_on"], r["report_id"])) if rows else None


def cell(conns: dict, case: dict, ad: str, scope: str) -> dict:
    """Independent recompute of one (ad, scope) cell at as_of: spend, outcomes, rate and the records behind them."""
    out = {"spend": 0.0, "outcomes": 0, "pending": False, "num": 0, "den": 0, "sec_pending": False, "reports": [], "secs": [], "deliveries": []}
    for d in conns["delivery_report"].execute("select * from delivery_report where scope_id=? and ad_id=? and delivery_date<=? order by delivery_id", (scope, ad, case["as_of"])):
        out["deliveries"].append(d["delivery_id"])
        out["spend"] += d["spend_usd"]
        o = best_outcome(conns, d["delivery_id"], case["success_event"], case["as_of"])
        if o is None or o["count"] is None:
            out["pending"] = True
        else:
            out["outcomes"] += o["count"]
        if o is not None:
            out["reports"].append((o["report_id"], (o["measurement_definition"] or "plain snapshot")[:70], o["count"]))
        s = conns["secondary_reports"].execute("select * from secondary_reports where delivery_id=? and metric=? and reported_on<=? order by reported_on desc, report_id desc",
                                               (d["delivery_id"], case["secondary_metric"], case["as_of"])).fetchone()
        if s is None or s["numerator"] is None:
            out["sec_pending"] = True
        else:
            out["num"] += s["numerator"]
            out["den"] += s["denominator"]
            out["secs"].append((s["report_id"], s["numerator"], s["denominator"]))
    return out


def limit_in_force(conns: dict, scope: str, ad: str, asof: str):
    rows = [r for r in conns["ad_limits"].execute("select * from ad_limits where scope_id=? and ad_id=? and effective_on<=? and reported_on<=?", (scope, ad, asof, asof))
            if not any(b in r["reason"].lower() for b in NOT_IN_FORCE)]
    tier = lambda r: 2 if re.search(r"signed|current|approved|updated|revised", r["reason"].lower()) and not re.match(r"\s*(earlier|provisional)", r["reason"].lower()) else 1  # noqa: E731
    return max(rows, key=lambda r: (tier(r), r["reported_on"], r["effective_on"], r["limit_id"])) if rows else None


def table(rows: list[tuple[str, str, list[str]]], led: dict) -> list[str]:
    out = ["| field | value | evidence id | opened by (tool, model/code) |", "|---|---|---|---|"]
    for f, v, ids in rows:
        out.append(f"| {f} | {str(v).replace('|', '/')} | {', '.join(ids) if ids else '-'} | {opened_by(led, ids) if ids else '-'} |")
    return out


def extras(cid: str, case: dict, rec: dict, conns: dict, c: dict) -> tuple[list[tuple[str, str, list[str]]], list[str]]:
    """Case-family rows and the independent recomputation that backs them. Returns (table rows, failures)."""
    rows: list[tuple[str, str, list[str]]] = []
    bad: list[str] = []
    cmp_ = json.loads(rec["comparisons_json"])
    if cid == "case_71":
        a = next(x for x in cmp_ if x["status"] == "analyzed")
        ab = list(conns["ab_tests"].execute("select * from ab_tests where comparison_id=? order by arm_id", (a["comparison_id"],)))
        for r in ab:
            cl = cell(conns, case, conns["delivery_report"].execute("select ad_id from delivery_report where delivery_id=?", (r["delivery_id"],)).fetchone()["ad_id"],
                      conns["delivery_report"].execute("select scope_id from delivery_report where delivery_id=?", (r["delivery_id"],)).fetchone()["scope_id"])
            rows.append((f"{r['arm_id']} assignment note (quoted)", r["assignment_method"][:140], [a["comparison_id"]]))
            rows.append((f"{r['arm_id']} changed_element note (quoted)", r["changed_element"][:140], [a["comparison_id"]]))
            rows.append((f"{r['arm_id']} recomputed", f"spend {cl['spend']:.2f}, outcomes {cl['outcomes']}, secondary {cl['num']}/{cl['den']}", cl["deliveries"] + [s[0] for s in cl["secs"]]))
        rows.append(("pooling verdict", a["finding"].split("Evidence level:")[-1].strip(), [a["comparison_id"]]))
    if cid == "case_121":
        t = next(x for x in cmp_ if x["status"] == "proposed")
        alloc = sum(x["allocation_usd"] for x in json.loads(rec["allocations_json"]))
        avail = float(case["budget_usd"]) - alloc
        rows += [("estimated_cost_usd", t["estimated_cost_usd"], []), ("independent: 2 x $27 + $6 setup", 2 * 27 + 6, []),
                 ("available_for_test_usd", t["available_for_test_usd"], []), ("independent: budget - rollout", f"{case['budget_usd']} - {alloc:g} = {avail:g}", []),
                 ("fits_budget", t["fits_budget"], [])]
        if t["estimated_cost_usd"] != 60 or abs(t["available_for_test_usd"] - avail) > 0.005 or t["fits_budget"] != (60 <= avail):
            bad.append("test cost / availability / fits_budget disagree with the independent arithmetic")
    if cid == "case_126":
        r = next(x for x in json.loads(rec["creative_recommendations_json"]) if x.get("source_id"))
        seg = conns["video_segment_metrics"].execute("select * from video_segment_metrics where segment_report_id=?", (r["source_id"],)).fetchone()
        rate = 100 * seg["cta_clicks"] / seg["playbacks_at_start"]
        rows += [("segment window (ms)", f"{seg['segment_start_ms']}-{seg['segment_end_ms']}", [r["source_id"]]),
                 ("cited reference", r["reference"], [r["source_id"]]),
                 ("independent CTA per 100 playbacks", f"{seg['cta_clicks']}/{seg['playbacks_at_start']} = {rate:.2f}", [r["source_id"]])]
        start_ms = int(round((int(r["reference"][:2]) * 60 + float(r["reference"][3:7])) * 1000))
        if abs(start_ms - seg["segment_start_ms"]) > 50 or abs(rate - 0.64) > 0.005:
            bad.append("cited timestamp or CTA rate does not match the video segment record")
        media = conns["ads"].execute("select media_path from ads where ad_id=?", (r["ad_variant_id"],)).fetchone()["media_path"]
        frames = json.loads((ROOT / "code" / "letscook" / "digests.json").read_text(encoding="utf-8"))[media]["frames"]
        fr = min(frames, key=lambda f: abs(f["timestamp_ms"] - seg["segment_start_ms"]))
        quoted = r["reason"].split("shows:")[-1].strip().rstrip(".")
        rows.append((f"cached vision digest, frame at {fr['timestamp_ms']} ms ({media})", fr["description"][:130], []))
        if abs(fr["timestamp_ms"] - seg["segment_start_ms"]) > 150 or quoted[:40] not in fr["description"]:
            bad.append("the frame description in the reason is not the digest's description at that timestamp")
    if cid == "case_83":
        pend = [m for m in json.loads(rec["decision_metrics_json"]) if m["primary"]["status"] == "pending"]
        for m in pend:
            cp = cell(conns, case, m["ad_variant_id"], m["scope"]["scope_id"])
            rows.append((f"{m['ad_variant_id']} primary status", f"pending (output) / independent pending={cp['pending']}", cp["deliveries"] + [x[0] for x in cp["reports"]]))
            if not cp["pending"]:
                bad.append(f"{m['ad_variant_id']} is pending in the output but settled in the records")
        alloc = sum(x["allocation_usd"] for x in json.loads(rec["allocations_json"]))
        rows.append(("unallocated identity", f"{case['budget_usd']} - {alloc:g} = {float(case['budget_usd']) - alloc:g}", []))
    if cid == "case_59":
        for ad, lid in (("ad_101", "ad-limit_737"), ("ad_102", "ad-limit_739")):
            lim = conns["ad_limits"].execute("select * from ad_limits where limit_id=?", (lid,)).fetchone()
            m = re.search(r"\$(\d+(?:\.\d+)?) per qualifying", lim["reason"])
            cp = cell(conns, case, ad, lim["scope_id"])
            price = float(case["budget_usd"])
            proj = math.floor(price * cp["outcomes"] / cp["spend"])
            net = proj * (float(m.group(1)) - float(case["incentive_cost_usd"])) - price
            rows.append((f"{ad} signed term (quoted)", lim["reason"][:110], [lid]))
            rows.append((f"{ad} independent net", f"floor({price:g} x {cp['outcomes']} / {cp['spend']:g}) = {proj}; {proj} x (${m.group(1)} - ${case['incentive_cost_usd']}) - {price:g} = {net:.2f}", [lid] + cp["deliveries"]))
            got = next(x["primary"]["value"] for x in json.loads(rec["decision_metrics_json"]) if x["ad_variant_id"] == ad)
            if abs(got - net) > 0.005:
                bad.append(f"{ad} net value {got} != independent {net:.2f}")
    return rows, bad


def one(cid: str, why: str, conns: dict, req: dict, out: dict, traces: dict) -> tuple[list[str], dict[str, bool]]:
    case, rec = req[cid], out[cid]
    led = ledger(traces[cid])
    asof = case["as_of"]
    allocs = json.loads(rec["allocations_json"])
    rows: list[tuple[str, str, list[str]]] = [("as_of / budget / objective", f"{asof} / {case['budget_usd']} / {case['objective']}", [cid])]
    fails: dict[str, list[str]] = {k: [] for k in ("cutoff", "authority tier", "eligible scope and campaign ad", "every cited id opened", "every number traced", "comparison cited in evidence refs")}
    for a in allocs:
        ad, sc = a["ad_variant_id"], a["scope"]["scope_id"]
        cl, lim = cell(conns, case, ad, sc), limit_in_force(conns, sc, ad, asof)
        ids = cl["deliveries"] + [x[0] for x in cl["reports"]] + [x[0] for x in cl["secs"]] + ([lim["limit_id"]] if lim else [])
        rows.append((f"allocation {ad} / {sc}", f"${a['allocation_usd']}", ids))
        rows.append(("recomputed spend / outcomes / secondary", f"{cl['spend']:.2f} / {cl['outcomes']} / {cl['num']}/{cl['den']}", cl["deliveries"]))
        rows.append(("authority tier: chosen report(s)", "; ".join(f"{r[0]} [{r[1]}] count={r[2]}" for r in cl["reports"]), [r[0] for r in cl["reports"]]))
        if lim:
            rows.append(("limit in force", f"{lim['limit_id']} max ${lim['max_spend_usd']} effective {lim['effective_on']}: {lim['reason'][:90]}", [lim["limit_id"]]))
            if a["allocation_usd"] > (lim["max_spend_usd"] if lim["max_spend_usd"] is not None else 1e9) + 1e-9:
                fails["authority tier"].append(f"{ad}/{sc} funded above limit {lim['limit_id']}")
        sc_row = conns["case_scopes"].execute("select * from case_scopes where scope_id=? and case_id=?", (sc, cid)).fetchone()
        ad_row = conns["ads"].execute("select * from ads where ad_id=?", (ad,)).fetchone()
        ok = bool(sc_row and sc_row["eligible"] == 1 and ad_row and ad_row["campaign_id"] == case["campaign_id"] and ad_row["ad_source"] == "campaign")
        rows.append(("eligibility", f"scope eligible={sc_row['eligible'] if sc_row else None}; ad campaign={ad_row['campaign_id'] if ad_row else None} source={ad_row['ad_source'] if ad_row else None}", [sc, ad]))
        if not ok:
            fails["eligible scope and campaign ad"].append(f"{ad}/{sc}")
        m = next((x for x in json.loads(rec["decision_metrics_json"]) if x["ad_variant_id"] == ad and x["scope"]["scope_id"] == sc), None)
        if m and not case["objective"] == "net_value" and (abs(m["spend_usd"] - cl["spend"]) > 0.005 or m["qualifying_outcomes"] != cl["outcomes"]):
            fails["authority tier"].append(f"{ad}/{sc} metric spend/outcomes differ from the independent recompute")
    extra, bad = extras(cid, case, rec, conns, {})
    rows += extra
    fails["authority tier"] += bad
    rows.append(("unallocated_budget_usd", rec["unallocated_budget_usd"], [cid]))
    refs = [x["source_id"] for x in json.loads(rec["evidence_refs_json"])]
    for rid in dict.fromkeys(refs):
        d = rec_date(conns, rid)
        if d == "MISSING":
            fails["cutoff"].append(f"{rid} does not exist")
        elif d and d > asof:
            fails["cutoff"].append(f"{rid} dated {d} is after as_of {asof}")
        if not rid.startswith(("case_", "scope_", "ad_")) and rid not in led:
            fails["every cited id opened"].append(rid)
    for cmp_ in json.loads(rec["comparisons_json"]):
        if cmp_.get("comparison_id") and cmp_["comparison_id"] not in refs:
            fails["comparison cited in evidence refs"].append(f"{cmp_['comparison_id']} is opened in the ledger ({opened_by(led, [cmp_['comparison_id']])}) but is not in evidence_refs_json")
    errs = check_row(case, rec)
    fails["every number traced"] += errs
    res = {k: not v for k, v in fails.items()}
    md = [f"### {cid} - {why}", "", f"Question (start): {case['question'][:240].strip()}", "", *table(rows, led), "", "Checks against `code/docs/CONTRACT.md`:", ""]
    for k, v in fails.items():
        md.append(f"- {k}: {'PASS' if not v else 'FAIL - ' + '; '.join(v)}")
    return md + [""], res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=HERE / "hand_check.md")
    a = ap.parse_args()
    names = ("outcome_reports", "secondary_reports", "ad_limits", "delivery_report", "ab_tests", "video_segment_metrics", "ads", "case_scopes")
    conns = {n: db(n) for n in names}
    req = {r["case_id"]: r for r in csv.DictReader(open(DS / "marketing_requests.csv", encoding="utf-8"))}
    out = {r["case_id"]: r for r in csv.DictReader(open(ROOT / "output.csv", encoding="utf-8"))}
    traces = {t["case_id"]: t for t in map(json.loads, (ROOT / "code" / "traces" / "scored.jsonl").read_text(encoding="utf-8").splitlines()) if t}
    md = ["# Hand check: five final rows", "", "Generated by `code/evaluation/hand_check.py` from `output.csv`, `code/traces/scored.jsonl` (opened-records ledger) and the raw sqlite files in `dataset/`; "
          "it imports nothing from `letscook/`. Dates are compared with `as_of`; amounts are recomputed from the records, not read from the output.", ""]
    summary: dict[str, dict[str, bool]] = {}
    for cid, why in CASES:
        block, res = one(cid, why, conns, req, out, traces)
        md += block
        summary[cid] = res
    keys = list(next(iter(summary.values())))
    md += ["## Summary", "", "| case | " + " | ".join(keys) + " |", "|---|" + "---|" * len(keys)]
    for cid, res in summary.items():
        md.append(f"| {cid} | " + " | ".join("PASS" if res[k] else "FAIL" for k in keys) + " |")
    a.out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0 if all(all(r.values()) for r in summary.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
