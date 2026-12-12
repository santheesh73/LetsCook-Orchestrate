"""Agent: request -> evidence -> metrics -> gates -> plan -> Row (numbers computed by code only)."""
from __future__ import annotations

import os
import re

from . import blocks as B
from . import metrics as M
from . import planner as P
from . import wording
from .claims import build_claims
from .comparisons import ANALYZED_ASK, ELEMENTS, PROPOSE_ASK, analyzed, proposed
from .creative import (
    COPY_CHANGE_ASK,
    brief_recommendation,
    copy_recommendation,
    peer_recommendation,
    testable_sentence,
    video_recommendation,
)
from .db import DB
from .evidence import Evidence
from .menu import solve_menu
from .ordering import canonicalize
from .renderer import render, test_sentences
from .scanner import scan
from .tolerance import parse as parse_tolerance
from .tolerance import sentence as tolerance_sentence
from .types import Row
from .wording import refine


def _contribution(cell) -> float | None:
    if cell.limit:
        m = P.CONTRIB_RE.search(cell.limit["reason"])
        if m:
            return float(m.group(1))
    return None


class Agent:
    def __init__(self, db: DB | None = None):
        self.db = db or DB()
        self.ev = Evidence(self.db)

    def solve(self, case: dict) -> Row:
        try:
            row = self._solve(case)
            canonicalize(row)
            return row
        except Exception as exc:  # technical failure, never a business decision
            row = Row(case["case_id"], unallocated_budget_usd=P.num(float(case["budget_usd"])),
                      rationale=f"Execution failed: {type(exc).__name__}.")
            row.execution_status, row.decision_status = "failed", "unresolved"
            return row

    def _solve(self, case: dict) -> Row:
        contract = scan(case)
        budget = float(case["budget_usd"])
        objective = case["objective"]
        op, limit = case["secondary_operator"], float(case["secondary_limit_pct"])
        incentive = float(case["incentive_cost_usd"] or 0)
        row = Row(case["case_id"], unallocated_budget_usd=P.num(budget))
        hard = [c for c in contract["unresolved_clauses"] if c["severity"] == "hard"]

        if contract["allocation"]["mode"] == "menu":
            res = solve_menu(case, self.ev)
            if res is not None:
                return self._menu_row(case, row, res, budget)
        cells = [c for c in self.ev.cells(case) if c.eligible]
        mode = contract["allocation"]["mode"]
        min_out = next((c["value"] for c in contract["constraints"]
                        if c["type"] == "min_confirmed_outcomes"), None)
        per_ad = contract["financial_terms"]["per_ad_value"]
        fixed_value = float(case["outcome_value_usd"]) if case["outcome_value_usd"] else None

        items, refs, cell_info, block_rows = [], [], [], []
        for c in cells:
            st = M.cell_stats(c)
            unit = per_ad.get(c.ad_id, fixed_value if fixed_value is not None else _contribution(c))
            pv, pu, ps = M.primary(objective, st, unit, incentive)
            ok = M.meets(st["rate"], op, limit)
            row.decision_metrics.append({
                "ad_variant_id": c.ad_id, "scope": {"scope_id": c.scope_id},
                "spend_usd": P.num(st["spend"]), "qualifying_outcomes": st["outcomes"],
                "primary": {"name": objective, "value": pv, "unit": pu, "status": ps},
                "secondary": {"name": case["secondary_metric"],
                              "value": None if st["rate"] is None else M.r2(st["rate"]),
                              "unit": "percent", "status": st["sec_status"], "operator": op,
                              "limit": limit, "meets_limit": ok}})
            for d in c.deliveries:
                refs.append({"source_id": d.delivery_id, "detail":
                             f"{c.ad_id} in {c.scope_id} spent ${P.num(d.spend)} by {case['as_of']}."})
                if d.outcome_source:
                    refs.append({"source_id": d.outcome_source, "detail":
                                 f"{d.delivery_id} reported {d.outcome} {case['success_event']}."})
                if d.sec_source:
                    refs.append({"source_id": d.sec_source, "detail":
                                 f"{d.delivery_id} {case['secondary_metric']} {d.sec_num}/{d.sec_den} ({d.sec_status})."})
            if c.limit:
                refs.append({"source_id": c.limit["limit_id"], "detail":
                             f"Limit for {c.ad_id} in {c.scope_id}: ${P.num(c.limit['max_spend_usd'] or 0)}."})
            # gates (first failure is the reason)
            reason = None
            cap = P.cap_of(c, budget, mode == "quoted_block")
            if c.limit and c.limit["max_spend_usd"] == 0:
                reason = "ad limit is $0"
            elif st["outcomes"] is None or not st["outcomes"]:
                reason = "primary not confirmed or zero"
            elif ok is not True:
                reason = "secondary limit not met or pending"
            elif min_out is not None and st["outcomes"] < min_out:
                reason = "below minimum confirmed outcomes"
            elif cap <= 0:
                reason = "no spend cap"
            net = None
            if objective == "net_value" and unit is not None and st["outcomes"]:
                net = st["outcomes"] * (unit - incentive) - st["spend"]
                if mode != "quoted_block" and net <= 0 and reason is None:
                    reason = "net value not positive"
            if mode == "quoted_block":
                bf = B.facts(cap, st["spend"], st["outcomes"], unit, incentive, objective)
                if bf:
                    pv_b, pu_b = B.primary_of(objective, bf)
                    mrow = row.decision_metrics[-1]
                    mrow["primary"] = {"name": objective, "value": pv_b, "unit": pu_b, "status": "projected"}
                    mrow.update(bf)
                    block_rows.append({"ad": c.ad_id, "scope": c.scope_id, "hist_spend": st["spend"],
                                       "hist_outcomes": st["outcomes"], "facts": bf, "reason": None,
                                       "limit_id": c.limit["limit_id"] if c.limit else None,
                                       "rate": None if st["rate"] is None else M.r2(st["rate"])})
            cell_info.append({"ad": c.ad_id, "scope": c.scope_id, "reason": None, "pv": pv, "pu": pu, "pstatus": ps,
                              "rate": None if st["rate"] is None else M.r2(st["rate"]), "outcomes": st["outcomes"],
                              "spend": st["spend"], "sources": [d.delivery_id for d in c.deliveries]})
            if reason:
                cell_info[-1]["reason"] = self._reason_code(reason, st)
                if block_rows and block_rows[-1]["ad"] == c.ad_id and block_rows[-1]["scope"] == c.scope_id:
                    block_rows[-1]["reason"] = cell_info[-1]["reason"]
                continue
            if mode != "quoted_block" and c.scope_cap is None and c.limit is None:
                row.cap_notes.append({"ad": c.ad_id, "scope": c.scope_id, "note": "no cap recorded; bounded by budget"})
            headroom = (limit - st["rate"]) if op == "<=" else (st["rate"] - limit)
            score = {"cost_per_outcome": st["spend"] / st["outcomes"],
                     "net_value": -(net / st["spend"]) if net is not None and st["spend"] else 0,
                     "max_confirmed_outcomes": -(st["outcomes"] / st["spend"])}[objective]
            it = {"ad": c.ad_id, "scope": c.scope_id, "cap": cap, "score": score,
                  "headroom": headroom, "outcomes": st["outcomes"], "spend": st["spend"],
                  "price": cap, "contribution": unit, "cell": c}
            it["proj"] = P.block_projection(cap, st["spend"], st["outcomes"])
            items.append(it)

        caps = {}
        for c in cells:
            if c.scope_cap is not None:
                caps[c.scope_id] = c.scope_cap
        plan: list[tuple[dict, float]] = []
        shared_groups: list[dict] = []
        cond_note = None
        if hard:
            row.decision_status = "unresolved"
            row.rationale = ("No allocation: " + hard[0]["span"] + " cannot be evaluated reliably; "
                             "the full budget is left unallocated.")
        elif mode == "quoted_block":
            best = P.quoted_block(items, budget, contract["allocation"]["max_bookings"], objective,
                                  incentive, caps)
            plan = [(i, i["price"]) for i in best]
        else:
            groups = [{"ads": set(c["ads"]), "left": float(c["value"]), "cap": float(c["value"])}
                      for c in contract["constraints"] if c["type"] == "shared_cap"]
            plan = P.greedy(items, dict(caps), budget, groups)
            shared_groups = groups

        row.allocations = [{"ad_variant_id": i["ad"], "scope": {"scope_id": i["scope"]},
                            "allocation_usd": P.num(a)} for i, a in plan]
        row.unallocated_budget_usd = P.num(budget - sum(a for _, a in plan))
        if not hard:
            funded_ads = [a["ad_variant_id"] for a in row.allocations]
            cand_ads = funded_ads + [c.ad_id for c in cells if c.ad_id not in funded_ads]
            if ANALYZED_ASK.search(case["question"]):
                comps, crefs = analyzed(self.ev, case)
                row.comparisons += comps
                refs += crefs
            cond = next((c for c in contract["constraints"] if c["type"] == "conditional_test"), None)
            cond_note = None
            cond_ok = True
            lead = max(row.allocations, key=lambda a: a["allocation_usd"])["ad_variant_id"] if row.allocations else None  # test the creative carrying the most spend
            test_ad = lead or (cand_ads[0] if cand_ads else None)
            if cond:
                # "recommend a follow-up test for ad_X only if its current cohort has a settled count of zero":
                # settled means every delivery has a confirmed count; pending is not zero.
                tcells = [c for c in cells if c.ad_id == cond["ad"]]
                counts = [M.cell_stats(c)["outcomes"] for c in tcells]
                if counts and all(n is not None for n in counts) and sum(counts) == 0:
                    cond_note = (f"{cond['ad']} has a settled count of zero, so a follow-up creative test is recommended "
                                 f"for it.")
                    test_ad = cond["ad"]
                else:
                    cond_ok = False
                    why = ("it has no delivery by the cutoff" if not counts else
                           "its outcome count is still pending, not settled at zero" if any(n is None for n in counts) else
                           f"its settled count is {sum(counts)}, not zero")
                    cond_note = f"No follow-up test is recommended for {cond['ad']}: {why}."
            if PROPOSE_ASK.search(case["question"]) and cond_ok:
                ad_rows = self.ev.db.q("SELECT * FROM ads WHERE ad_id=?", test_ad) if test_ad else []
                prop = proposed(case, test_ad, row.allocations, budget, ad_rows[0] if ad_rows else None)
                row.comparisons.append(prop)
                generic = not any(re.search(rx_, case["question"], re.I) for rx_, _ in ELEMENTS)
                if generic and ad_rows and ad_rows[0].get("media_path") and prop["varied"][0] in ("opening shot", "image"):
                    refs.append({"source_id": test_ad, "detail": f"Creative asset {ad_rows[0]['media_path']}."})
                crec, crefs2 = copy_recommendation(self.ev, test_ad, "creative element" if generic else prop["varied"][0], case["question"])
                row.creative_recommendations += crec
                refs += crefs2
            if COPY_CHANGE_ASK.search(case["question"]) and not PROPOSE_ASK.search(case["question"]) and cand_ads:
                crec, crefs3 = copy_recommendation(self.ev, cand_ads[0], "copy wording", case["question"])
                row.creative_recommendations += crec
                refs += crefs3
            for fn in (lambda: peer_recommendation(self.ev, case),
                       lambda: brief_recommendation(self.ev, case, cand_ads[0] if cand_ads else None)):
                r_, rr_ = fn()
                row.creative_recommendations += r_
                refs += rr_
            if plan:
                top = plan[0][0]
                ci = next((c for c in cell_info if c["ad"] == top["ad"] and c["scope"] == top["scope"]), None)
                if ci:
                    r_, rr_ = testable_sentence(case, top["ad"], top["scope"], ci, plan[0][1])
                    row.creative_recommendations += r_
                    refs += rr_
            recs, vrefs = video_recommendation(self.ev, case, cand_ads)
            row.creative_recommendations += recs
            refs += vrefs
            if os.environ.get("LETSCOOK_WORDING", "1") == "1":
                for c_ in row.creative_recommendations:
                    c_["reason"] = reword_reason(c_.get("reason"))
        tol = parse_tolerance(case) if not hard else None
        if tol and not tol["ok"]:  # worst case misses the limit: do not spend
            plan, row.allocations = [], []
            row.unallocated_budget_usd = P.num(budget)
        row.evidence_refs = list({(r["source_id"], r["detail"]): r for r in refs}.values())
        if not hard:
            row.claims = build_claims(case, row, cell_info)
            if mode == "quoted_block" and block_rows:
                row.rationale, row.decision_reason = B.render(case, block_rows, [dict(b) for b in block_rows
                    if any(i["ad"] == b["ad"] and i["scope"] == b["scope"] for i, _ in plan)], row.unallocated_budget_usd, incentive)
                row.rationale = " ".join([row.rationale] + [t for t in self._extra_sentences(row)])
            else:
                names = self._names(case)
                use_llm = bool(cell_info) and os.environ.get("LETSCOOK_WORDING", "1") == "1"
                row.rationale = (render(case, row, row.claims, cell_info, names, with_tests=not use_llm) if cell_info
                                 else self._rationale(case, row, plan, mode))
                if use_llm:
                    fcells = [c for c in cell_info if (c["ad"], c["scope"]) in {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in row.allocations}]
                    must_n = [a["allocation_usd"] for a in row.allocations] + [c["pv"] for c in fcells if c["pv"] is not None] \
                        + ([float(row.unallocated_budget_usd)] if float(row.unallocated_budget_usd) > 0 and row.allocations else [])
                    must_t = re.findall(r"\bad_\d+\b", row.rationale) + [names.get(a["scope"]["scope_id"], "") for a in row.allocations]
                    row.rationale = wording.refine_rationale(row.rationale, must_n, sorted({t for t in must_t if t}))
                    row.rationale = " ".join([row.rationale] + test_sentences(row))  # test sentences stay code-rendered
                if not plan:
                    row.decision_reason = "no_feasible_allocation:objective" if items else "no_feasible_allocation:gates"
            for g in shared_groups:
                if g["left"] <= 1e-9:
                    row.rationale += (f" The shared cap of ${P.num(g['cap'])} covers {' and '.join(sorted(g['ads']))} together "
                                      f"and is fully used.")
            if cond_note:
                row.rationale += " " + cond_note
            if tol:
                if not tol["ok"] and items:
                    names = ", ".join(f"{i['ad']} in {i['scope']}" for i in items)
                    row.rationale = row.rationale.replace(
                        "No ad passed the eligibility, confirmed-outcome and secondary-limit checks at the cutoff.",
                        f"{names} passes the individual checks, but the cohort's worst case misses the limit, so nothing is booked.")
                    row.decision_reason = "no_feasible_allocation:gates"
                row.rationale += " " + tolerance_sentence(tol)
        return row

    def _names(self, case) -> dict:
        return {s['scope_id']: (s.get('region') or s.get('country') or s['scope_id'])
                for s in self.db.q('SELECT scope_id, region, country FROM case_scopes WHERE case_id=? ORDER BY scope_id', case['case_id'])}

    @staticmethod
    def _extra_sentences(row) -> list[str]:
        out = []
        for cm in row.comparisons:
            if cm["status"] == "proposed":
                out.append(f"The proposed test varies only the {cm['varied'][0]}.")
        return out

    @staticmethod
    def _reason_code(reason: str, st: dict) -> str:
        if reason == "ad limit is $0":
            return "limit_zero"
        if reason == "primary not confirmed or zero":
            return "primary_pending" if st["outcomes"] is None else "primary_zero"
        if reason == "secondary limit not met or pending":
            return {"pending": "secondary_pending", "unavailable": "secondary_unavailable"}.get(st["sec_status"], "secondary_fail")
        return {"below minimum confirmed outcomes": "min_outcomes", "net value not positive": "net_not_positive",
                "no spend cap": "no_cap"}.get(reason, "no_cap")

    @staticmethod
    def _menu_row(case, row, res, budget) -> Row:
        best, allocs, metrics, refs, orders = res
        row.allocations = [{"ad_variant_id": a, "scope": {"scope_id": s}, "allocation_usd": P.num(v)}
                           for (a, s), v in sorted(allocs.items())]
        row.unallocated_budget_usd = P.num(budget - sum(allocs.values()))
        row.decision_metrics, row.evidence_refs = metrics, refs
        names = " + ".join(o.name for o in best) or "none"
        row.rationale = (f"Booked {names} for {orders} projected {case['success_event']} outcomes; combined "
                         f"{case['secondary_metric']} stays within the {case['secondary_limit_pct']}% limit. "
                         f"${row.unallocated_budget_usd} is left unallocated. Counts are the plan's own projections.")
        return row

    @staticmethod
    def _rationale(case, row, plan, mode) -> str:
        if not plan:
            return (f"No ad passed the eligibility, confirmed-outcome and {case['secondary_metric']} "
                    f"checks by {case['as_of']}, so the full ${row.unallocated_budget_usd} stays unallocated.")
        funded = "; ".join(f"{i['ad']} in {i['scope']} ${P.num(a)}" for i, a in plan)
        return (f"Funded {funded} for {case['objective']} within the {case['secondary_metric']} "
                f"{case['secondary_operator']} {case['secondary_limit_pct']}% limit using evidence "
                f"available by {case['as_of']}; ${row.unallocated_budget_usd} is left unallocated.")


def reword_reason(reason: str | None) -> str | None:
    """LLM rewords only the statistics sentence; the digest-quoted sentence stays verbatim (the verifier checks it)."""
    if not reason:
        return reason
    for marker in (" The frame at ", " It shows ", " What the shot"):
        i = reason.find(marker)
        if i > 0:
            return refine(reason[:i]) + reason[i:]
    return reason
