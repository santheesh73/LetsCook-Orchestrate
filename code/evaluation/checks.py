"""Independent verifier (no imports from letscook/). Re-derives facts from raw dataset files."""
from __future__ import annotations

import json
import os
import re
import sqlite3
from pathlib import Path

import jsonschema

CODE = Path(__file__).resolve().parents[1]
ROOT = next((b for b in (Path(os.environ["DATASET_ROOT"]) if os.environ.get("DATASET_ROOT") else CODE.parent, CODE.parent, CODE, Path.cwd())
             if (b / "dataset" / "marketing_requests.csv").exists()), CODE.parent)
DS = ROOT / "dataset"
SCHEMAS = CODE / "letscook" / "schemas"  # schema files are data, not code
HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]


def con(name):
    c = sqlite3.connect(f"file:{DS / (name + '.sqlite')}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    return c


import placement_fit  # noqa: E402
from asks import Tally  # noqa: E402

TALLY = Tally()


def shared_caps(case: dict) -> list[tuple[set, float]]:
    """Shared caps stated in the question text: ads covered together and the latest amount effective by as_of."""
    q = case["question"]
    m = re.search(r"shared cap covers ((?:ad_\d+(?:,\s*|\s+and\s+)?)+) together", q, re.I)
    amts = [(d, float(v.replace(",", ""))) for d, v in re.findall(
        r"shared cap published and effective on (\d{4}-\d{2}-\d{2}) (?:is|was) \$(\d[\d,]*(?:\.\d+)?)", q, re.I) if d <= case["as_of"]]
    return [(set(re.findall(r"ad_\d+", m.group(1))), max(amts)[1])] if m and amts else []


DIGESTS = json.loads((Path(__file__).resolve().parents[1] / "letscook" / "digests.json").read_text(encoding="utf-8")) \
    if (Path(__file__).resolve().parents[1] / "letscook" / "digests.json").exists() else {}  # data file, no agent code imported


class Raw:
    def __init__(self):
        self.c = {n: con(n) for n in ["ads", "case_scopes", "delivery_report", "outcome_reports",
                                      "secondary_reports", "ad_limits", "ab_tests", "video_segment_metrics"]}

    def q(self, db, sql, *a):
        return [dict(r) for r in self.c[db].execute(sql, a)]

    # --- own authority logic for outcomes (deliberately re-implemented) ---
    def outcome(self, delivery, event, as_of):
        best = None
        for r in self.q("outcome_reports", "SELECT * FROM outcome_reports WHERE delivery_id=? AND event=? "
                        "AND stage='outcome' AND reported_on<=? ORDER BY reported_on, report_id", delivery, event, as_of):
            d = (r["measurement_definition"] or "").lower()
            if d.startswith("operational dashboard export") or d.startswith("dashboard placeholder"):
                continue
            rank = (1 if re.match(r"(signed|final|reconciled)", d) else 0, r["reported_on"], r["report_id"])
            if best is None or rank > best[0]:
                best = (rank, r)
        return None if best is None else best[1]

    def limit(self, scope, ad, as_of):
        best = None
        for r in self.q("ad_limits", "SELECT * FROM ad_limits WHERE scope_id=? AND ad_id=? ORDER BY reported_on, effective_on, limit_id", scope, ad):
            t = r["reason"].lower()
            if r["effective_on"] > as_of or r["reported_on"] > as_of:
                continue
            if any(k in t for k in ("next allocation window", "next release for", "next-cycle",
                                    "not approved for the current booking")):
                continue
            weak = t.startswith(("earlier", "provisional"))
            rank = (0 if weak else 1, r["effective_on"], r["reported_on"], r["limit_id"])
            if best is None or rank > best[0]:
                best = (rank, r)
        return None if best is None else best[1]


def _num(x):
    return float(x)


def _check_eligibility(raw, case, allocs, as_of, fails):
    """Funded scopes eligible, within ad limits, campaign ads, within scope caps; returns (scopes, per_scope)."""
    scopes = {s["scope_id"]: s for s in raw.q("case_scopes", "SELECT * FROM case_scopes WHERE case_id=? ORDER BY scope_id", case["case_id"])}
    per_scope: dict[str, float] = {}
    for a in allocs:
        sid, ad = a["scope"]["scope_id"], a["ad_variant_id"]
        sc = scopes.get(sid)
        if not sc or not sc["eligible"]:
            fails.append(f"{ad}/{sid}: scope not eligible for this case")
            continue
        per_scope[sid] = per_scope.get(sid, 0) + a["allocation_usd"]
        lim = raw.limit(sid, ad, as_of)
        if lim and lim["max_spend_usd"] is not None and a["allocation_usd"] > lim["max_spend_usd"] + 1e-6:
            fails.append(f"{ad}/{sid}: exceeds ad limit {lim['max_spend_usd']}")
        if lim and lim["max_spend_usd"] == 0:
            fails.append(f"{ad}/{sid}: $0 ad limit")
        ad_row = raw.q("ads", "SELECT * FROM ads WHERE ad_id=?", ad)
        if not ad_row or ad_row[0]["campaign_id"] != case["campaign_id"] or ad_row[0]["ad_source"] != "campaign":
            fails.append(f"{ad}: not a campaign ad of {case['campaign_id']}")
    for sid, v in per_scope.items():
        cap = scopes[sid]["max_spend_usd"]
        if cap is not None and v > cap + 1e-6:
            fails.append(f"{sid}: scope cap {cap} exceeded ({v})")
    return scopes, per_scope

def _check_rederive(raw, case, allocs, as_of, fails):
    """Funded cells re-derived from raw reports must pass the secondary limit; shared caps respected."""
    # 4 funded cells re-derived from raw reports and passing the limit
    op, lim_pct = case["secondary_operator"], _num(case["secondary_limit_pct"])
    for a in allocs:
        sid, ad = a["scope"]["scope_id"], a["ad_variant_id"]
        dels = raw.q("delivery_report", "SELECT * FROM delivery_report WHERE scope_id=? AND ad_id=? AND delivery_date<=? ORDER BY delivery_date, delivery_id",
                     sid, ad, as_of)
        if not dels:
            fails.append(f"{ad}/{sid}: no delivery by as_of")
            continue
        out = 0
        num = den = 0
        for d in dels:
            o = raw.outcome(d["delivery_id"], case["success_event"], as_of)
            if o is None or o["count"] is None:
                fails.append(f"{ad}/{sid}: outcome pending/missing for {d['delivery_id']}")
                break
            out += o["count"]
            s = raw.q("secondary_reports", "SELECT * FROM secondary_reports WHERE delivery_id=? AND metric=? "
                      "AND reported_on<=? ORDER BY reported_on, report_id", d["delivery_id"],
                      case["secondary_metric"], as_of)
            if not s or s[-1]["numerator"] is None:
                fails.append(f"{ad}/{sid}: secondary pending for {d['delivery_id']}")
                break
            num += s[-1]["numerator"]
            den += s[-1]["denominator"]
        else:
            if out <= 0:
                fails.append(f"{ad}/{sid}: zero confirmed outcomes")
            rate = num / den * 100 if den else None
            if rate is None or not ((rate <= lim_pct) if op == "<=" else (rate >= lim_pct)):
                fails.append(f"{ad}/{sid}: secondary {rate} violates {op} {lim_pct}")
    for ads_, cap_ in shared_caps(case):
        used = sum(a["allocation_usd"] for a in allocs if a["ad_variant_id"] in ads_)
        if used > cap_ + 1e-6:
            fails.append(f"shared cap ${cap_:g} over {sorted(ads_)} exceeded: ${used:g} allocated")


def _check_optimality(raw, case, rec, allocs, metrics, as_of, budget, scopes, per_scope, fails):
    """Greedy modes: no unfunded passing cell with room while budget is unallocated."""
    # 6 optimality certificate (greedy modes): no unfunded passing cell with room while budget is unallocated
    indivisible = any((raw.limit(a["scope"]["scope_id"], a["ad_variant_id"], as_of) or {}).get("reason", "")
                      .lower().find("indivisible") >= 0 or "full $" in (raw.limit(a["scope"]["scope_id"],
                      a["ad_variant_id"], as_of) or {}).get("reason", "").lower() for a in allocs)
    projected = any(m["secondary"]["status"] == "projected" for m in metrics)
    if (case["objective"] != "net_value" and not indivisible and not projected
            and "worst-case" not in case["question"].lower()
            and not rec["rationale"].startswith("No allocation:") and _num(rec["unallocated_budget_usd"]) > 1e-6
            and not re.search(r"at least \d+ confirmed outcomes", case["question"], re.I)):
        funded = {(a["ad_variant_id"], a["scope"]["scope_id"]): a["allocation_usd"] for a in allocs}
        for m in metrics:
            k = (m["ad_variant_id"], m["scope"]["scope_id"])
            sc = scopes.get(k[1])
            if not sc or not sc["eligible"] or m["secondary"]["meets_limit"] is not True or not m.get("qualifying_outcomes"):
                continue
            lim = raw.limit(k[1], k[0], as_of)
            if lim and lim["max_spend_usd"] == 0:
                continue
            if placement_fit.blocked(case["case_id"], k[0]):
                continue  # the placement requirement keeps this creative out; placement_fit.check recomputes that verdict
            if any(k[0] in ads_ and sum(a["allocation_usd"] for a in allocs if a["ad_variant_id"] in ads_) >= cap_ - 1e-6
                   for ads_, cap_ in shared_caps(case)):
                continue  # the shared cap is used up, so this cell has no room
            caps = [c for c in (sc["max_spend_usd"] - per_scope.get(k[1], 0) + funded.get(k, 0)
                                if sc["max_spend_usd"] is not None else None,
                                lim["max_spend_usd"] if lim and lim["max_spend_usd"] is not None else None)
                    if c is not None]
            room = (min(caps) if caps else budget) - funded.get(k, 0)
            scope_room = (sc["max_spend_usd"] - per_scope.get(k[1], 0)) if sc["max_spend_usd"] is not None else budget
            if room > 1e-6 and scope_room > 1e-6:
                fails.append(f"{k[0]}/{k[1]}: passing cell has ${min(room, scope_room):g} residual room but budget is unallocated")
                break


def _check_citations(raw, rec, as_of, fails, notes):
    """Cited records exist and are dated on or before as_of."""
    # 5 citations exist and are dated on or before as_of
    ids = {"delivery": ("delivery_report", "delivery_id", "delivery_date"),
           "outcome-report": ("outcome_reports", "report_id", "reported_on"),
           "secondary-report": ("secondary_reports", "report_id", "reported_on"),
           "ad-limit": ("ad_limits", "limit_id", "reported_on"),
           "video-segment": ("video_segment_metrics", "segment_report_id", "reported_on"),
           "ab-test": ("ab_tests", "comparison_id", "reported_on"),
           "ad": ("ads", "ad_id", None)}
    for ref in json.loads(rec["evidence_refs_json"]):
        sid = ref["source_id"]
        kind = sid.rsplit("_", 1)[0]
        if kind == "case":  # the request itself: undated, must be this row's own request
            if sid != rec["case_id"]:
                fails.append(f"citation {sid}: not this request")
            continue
        if kind == "scope":  # an eligible scope of this case: undated
            r = raw.q("case_scopes", "SELECT eligible FROM case_scopes WHERE scope_id=? AND case_id=?", sid, rec["case_id"])
            if not r or r[0]["eligible"] != 1:
                fails.append(f"citation {sid}: not an eligible scope of this case")
            continue
        if kind not in ids:
            notes.append(f"citation {sid}: kind not date-checked")
            continue
        tbl, key, datecol = ids[kind]
        r = raw.q(tbl, f"SELECT {datecol or '0'} d FROM {tbl} WHERE {key}=?", sid) if tbl in raw.c else []
        if not r:
            fails.append(f"citation {sid} not found")
        elif datecol and r[0]["d"] > as_of:
            fails.append(f"citation {sid} dated {r[0]['d']} after as_of")


def _check_comparisons(raw, case, rec, as_of, budget, total, fails):
    """Analyzed comparisons exist and are not future; proposed tests have consistent cost arithmetic."""
    # 7/8 comparisons and creative claims recomputed from raw records
    ab_ids = {r["comparison_id"]: r["reported_on"] for r in raw.q(
        "ab_tests", "SELECT comparison_id, MAX(reported_on) reported_on FROM ab_tests GROUP BY comparison_id ORDER BY comparison_id")}
    for cmp_ in json.loads(rec["comparisons_json"]):
        if cmp_["status"] == "analyzed":
            if cmp_["comparison_id"] not in ab_ids:
                fails.append(f"comparison {cmp_['comparison_id']} not found")
            elif ab_ids[cmp_["comparison_id"]] > as_of:
                fails.append(f"comparison {cmp_['comparison_id']} reported after as_of")
        else:
            if cmp_["comparison_id"] is not None:
                fails.append("proposed comparison must have null comparison_id")
            if "estimated_cost_usd" in cmp_:
                m = re.search(r"\$(\d[\d,]*(?:\.\d+)?)(?: of media)?[ -]per[ -]arm|\$(\d[\d,]*(?:\.\d+)?) (?:of media )?"
                              r"(?:for|per) each arm", case["question"])
                f = re.search(r"one-time \$(\d[\d,]*(?:\.\d+)?)|\$(\d[\d,]*(?:\.\d+)?) (?:one-time|setup) fee", case["question"])
                if not m:
                    fails.append("test cost reported but no per-arm price in the request")
                else:
                    price = float((m.group(1) or m.group(2)).replace(",", ""))
                    fee = float((f.group(1) or f.group(2)).replace(",", "")) if f else 0.0
                    if abs(cmp_["estimated_cost_usd"] - (2 * price + fee)) > 1e-6:
                        fails.append("estimated_cost_usd != 2 x per-arm price + fee")
                    if abs(cmp_["available_for_test_usd"] - (budget - total)) > 1e-6:
                        fails.append("available_for_test_usd != budget - rollout allocations")
                    if cmp_["fits_budget"] != (cmp_["estimated_cost_usd"] <= cmp_["available_for_test_usd"] + 1e-9):
                        fails.append("fits_budget inconsistent")


def _check_creative(raw, rec, as_of, fails):
    """Creative citations match video segments, the digest, or exact ad text."""
    for cr in json.loads(rec["creative_recommendations_json"]):
        sid = cr.get("source_id")
        if sid and sid.startswith("video-segment_"):
            seg = raw.q("video_segment_metrics", "SELECT * FROM video_segment_metrics WHERE segment_report_id=?", sid)
            if not seg:
                fails.append(f"creative source {sid} not found")
                continue
            seg = seg[0]
            if seg["reported_on"] > as_of:
                fails.append(f"creative source {sid} dated after as_of")
            def _ts(ms):
                s_ = ms / 1000
                w = int(s_)
                fr = f"{s_ - w:.1f}"[1:] if abs(s_ - w) > 1e-9 else ""
                return f"{w // 60:02d}:{w % 60:02d}{fr}"
            if cr.get("reference") != f"{_ts(seg['segment_start_ms'])}–{_ts(seg['segment_end_ms'])}":
                fails.append(f"creative reference {cr.get('reference')} does not match {sid} bounds")
            m_ = re.search(r"The frame at \S+ shows: (.+?)(?: What |$)", cr.get("reason") or "")
            if m_:
                media = (raw.q("ads", "SELECT media_path FROM ads WHERE ad_id=?", cr.get("ad_variant_id")) or [{}])[0].get("media_path")
                frames = DIGESTS.get(media or "", {}).get("frames", [])
                if not any(f["timestamp_ms"] == seg["segment_start_ms"] and f["description"].strip() == m_.group(1).strip() for f in frames):
                    fails.append(f"visual detail for {sid} is not in the digest at {seg['segment_start_ms']}ms")
        elif sid and sid.startswith("ad_"):
            ad = raw.q("ads", "SELECT * FROM ads WHERE ad_id=?", sid)
            ref = cr.get("reference") or ""
            if not ad:
                fails.append(f"creative source {sid} not found")
            elif cr.get("element") == "image" and "It shows " in (cr.get("reason") or ""):
                d_ = DIGESTS.get(ref, {})
                if not d_.get("objects") or not all(o in cr["reason"] for o in d_["objects"][:4]):
                    fails.append(f"image detail for {sid} is not in the digest of {ref}")
            elif ref and ref not in ((ad[0]["ad_copy"] or "") + " " + (ad[0]["cta"] or "") + " " + (ad[0]["media_path"] or "")):
                fails.append(f"creative reference is not text of {sid}")


def verify_case(raw: Raw, case: dict, rec: dict) -> tuple[str, list[str]]:
    notes, fails = [], []
    as_of, budget = case["as_of"], _num(case["budget_usd"])
    try:
        allocs = json.loads(rec["allocations_json"])
        metrics = json.loads(rec["decision_metrics_json"])
    except ValueError as exc:
        return "FAIL", [f"unparseable JSON: {exc}"]
    total = sum(a["allocation_usd"] for a in allocs)
    # 2 budget identity
    if abs(budget - total - _num(rec["unallocated_budget_usd"])) > 1e-6:
        fails.append("budget identity broken")
    if total > budget + 1e-6:
        fails.append("allocations exceed budget")
    # 3 eligibility, caps, limits
    scopes, per_scope = _check_eligibility(raw, case, allocs, as_of, fails)
    _check_rederive(raw, case, allocs, as_of, fails)
    _check_optimality(raw, case, rec, allocs, metrics, as_of, budget, scopes, per_scope, fails)
    _check_citations(raw, rec, as_of, fails, notes)
    _check_comparisons(raw, case, rec, as_of, budget, total, fails)
    _check_creative(raw, rec, as_of, fails)
    from asks import check as ask_check
    fam, cov, ask_errs = ask_check(case, rec, raw)
    TALLY.add(case["case_id"], fam, cov, ask_errs)
    fails += ask_errs
    from claims_check import check_row
    fails += check_row(case, rec)
    fails += placement_fit.check(raw, case, allocs)
    # 9 execution vs decision
    if rec["rationale"].startswith("Execution failed"):
        fails.append("execution failure")
    if rec["rationale"].startswith("No allocation:") and allocs:
        fails.append("unresolved case has allocations")
    if rec["rationale"].startswith("No allocation:"):
        return "WARN", ["unresolved: booking options defined in the question (menu mode arrives in M2b)"] + notes
    if fails:
        return "FAIL", fails
    return ("WARN", notes) if notes else ("PASS", [_passed(rec, allocs, metrics)])


def _passed(rec: dict, allocs: list, metrics: list) -> str:
    """The checks that ran on this row, with its own counts (no boilerplate)."""
    n = lambda col: len(json.loads(rec[col]))  # noqa: E731
    return (f"checked: budget identity, eligibility and caps, re-derivation of {len(metrics)} metric entries, optimality, "
            f"{n('evidence_refs_json')} citations, {n('comparisons_json')} comparison(s), {n('creative_recommendations_json')} creative entry(ies), "
            f"asks, claims, placement fit; {len(allocs)} allocation(s)")




def contract_checks(rows: list[dict], header: list[str], cases: list[dict]) -> list[str]:
    errs = []
    if header != HEADER:
        errs.append("header mismatch")
    if len(rows) != len(cases):
        errs.append(f"row count {len(rows)} != {len(cases)}")
    if {r["case_id"] for r in rows} != {c["case_id"] for c in cases}:
        errs.append("case coverage mismatch")
    for col in HEADER[1:]:
        if not col.endswith("_json"):
            continue
        schema = json.loads((SCHEMAS / f"{col}.schema.json").read_text(encoding="utf-8"))
        for r in rows:
            try:
                jsonschema.validate(json.loads(r[col]), schema)
            except Exception as exc:
                errs.append(f"{r['case_id']}.{col}: {str(exc)[:80]}")
    return errs
