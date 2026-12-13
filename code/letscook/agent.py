"""Agent: request -> evidence -> metrics -> gates -> plan -> Row (numbers computed by code only)."""
from __future__ import annotations

import os
import re

from . import blocks as B
from . import fit, flags, investigate, llm, optimality, wording
from . import metrics as M
from . import planner as P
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
from .lead import lead
from .menu import solve_menu
from .ordering import canonicalize
from .parse import parse_case
from .renderer import render, test_sentences
from .tolerance import parse as parse_tolerance
from .tolerance import sentence as tolerance_sentence
from .tools import Tools
from .types import Row, check_handoff
from .wording import refine


def _contribution(cell, terms: dict) -> float | None:
    """Signed per-outcome contribution of the limit in force, as parsed (and cross-checked) into the contract."""
    return terms.get(cell.limit["limit_id"]) if cell.limit else None


def _brief_conflicts(case: dict, brief: dict | None, all_cells: list) -> list[dict]:
    """Hard clauses that make the request unsafe to plan: a budget above the client brief's total, or a limit in force whose
    contribution term states two different values (never guessed)."""
    out = []
    total = (brief or {}).get("total_budget_usd")
    if total is not None and float(case["budget_usd"]) > total:
        out.append({"span": f"the request budget ${P.num(float(case['budget_usd']))} exceeds the client brief's total budget ${P.num(total)}",
                    "severity": "hard"})
    for c in all_cells:
        if case["objective"] == "net_value" and c.eligible and c.limit and len(P.contribution_values(c.limit["reason"])) > 1:
            out.append({"span": f"limit {c.limit['limit_id']} states two different contribution values", "severity": "hard"})
            break
    return out


def _metric_entry(case, c, st, primary, ok, op, limit) -> dict:
    pv, pu, ps = primary
    return {"ad_variant_id": c.ad_id, "scope": {"scope_id": c.scope_id},
            "spend_usd": P.num(st["spend"]), "qualifying_outcomes": st["outcomes"],
            "primary": {"name": case["objective"], "value": pv, "unit": pu, "status": ps},
            "secondary": {"name": case["secondary_metric"],
                          "value": None if st["rate"] is None else M.r2(st["rate"]),
                          "unit": "percent", "status": st["sec_status"], "operator": op,
                          "limit": limit, "meets_limit": ok}}


def _cell_refs(case, c) -> list[dict]:
    refs = []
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
    return refs


def _gate_reason(c, st, ok, cap, min_out) -> str | None:
    """Gate cascade: the first failure is the reason."""
    if c.limit and c.limit["max_spend_usd"] == 0:
        return "ad limit is $0"
    if st["outcomes"] is None or not st["outcomes"]:
        return "primary not confirmed or zero"
    if ok is not True:
        return "secondary limit not met or pending"
    if min_out is not None and st["outcomes"] < min_out:
        return "below minimum confirmed outcomes"
    if cap <= 0:
        return "no spend cap"
    return None


def _net_gate(objective, unit, st, incentive, mode, reason):
    net = None
    if objective == "net_value" and unit is not None and st["outcomes"]:
        net = st["outcomes"] * (unit - incentive) - st["spend"]
        if mode != "quoted_block" and net <= 0 and reason is None:
            reason = "net value not positive"
    return net, reason


def _plan_item(c, st, cap, unit, net, objective, op, limit) -> dict:
    headroom = (limit - st["rate"]) if op == "<=" else (st["rate"] - limit)
    score = {"cost_per_outcome": st["spend"] / st["outcomes"],
             "net_value": -(net / st["spend"]) if net is not None and st["spend"] else 0,
             "max_confirmed_outcomes": -(st["outcomes"] / st["spend"])}[objective]
    return {"ad": c.ad_id, "scope": c.scope_id, "cap": cap, "score": score, "headroom": headroom,
            "outcomes": st["outcomes"], "spend": st["spend"], "price": cap, "contribution": unit, "cell": c,
            "proj": P.block_projection(cap, st["spend"], st["outcomes"])}


class Agent:
    def __init__(self, db: DB | None = None):
        self.db = db or DB()  # raw handle kept for the offline evaluators that mutate a copy; decisions read via self.tools only
        self.tools = Tools(self.db)
        self.ev = Evidence(self.tools)

    def solve(self, case: dict) -> Row:
        try:
            self.tools.begin(case)  # binds the cutoff and starts this case's opened-records ledger
            row = self._solve(case)
            row.opened_records = list(self.tools.ledger)
            canonicalize(row)
            return row
        except Exception as exc:  # technical failure, never a business decision
            row = Row(case["case_id"], unallocated_budget_usd=P.num(float(case["budget_usd"])),
                      rationale=f"Execution failed: {type(exc).__name__}.")
            row.execution_status, row.decision_status = "failed", "unresolved"
            return row

    def _parse(self, case: dict, all_cells: list) -> dict:
        """PARSE stage: model-first contract, checked by the scanner and ADAPT (parse.py)."""
        reasons = {c.limit["limit_id"]: c.limit["reason"] for c in all_cells
                   if case["objective"] == "net_value" and c.eligible and c.limit and "$" in c.limit["reason"]}
        with llm.context("parse", case["case_id"]):
            return parse_case(case, self.tools, reasons)

    def _investigate(self, case: dict, all_cells: list) -> dict:
        """INVESTIGATE stage: the model opens evidence through tools; a failed loop flags the row and code opens the records."""
        if not investigate.enabled():
            return {}
        try:
            with llm.context("investigate", case["case_id"]):
                return investigate.run(case, self.tools, self.ev, all_cells)
        except Exception as exc:  # noqa: BLE001 - findings are advisory: flag, let code open the records, decide as before
            flags.add(case["case_id"], "investigate", f"{type(exc).__name__}: {exc}")
            investigate.guard(self.tools, all_cells)
            return {"failed": type(exc).__name__}

    def _fit(self, case: dict, all_cells: list) -> dict:
        """FIT stage: the placement requirement (question clause or signed note in force) against each candidate creative."""
        try:
            with llm.context("fit", case["case_id"]):
                res = fit.assess(case, self.tools, [c for c in all_cells if c.eligible])
        except Exception as exc:  # noqa: BLE001 - fail closed: an unjudged requirement books nothing, and the row is flagged
            flags.add(case["case_id"], "fit", f"{type(exc).__name__}: {exc}")
            return {"status": "failed", "facets": [], "fits": {}}
        if res["status"] == "unverified":
            flags.add(case["case_id"], "fit", "placement requirement could not be verified; nothing is booked")
        return res

    def _solve(self, case: dict) -> Row:
        all_cells = self.ev.cells(case)  # evidence first: the parse reads the limit reasons in force
        contract = self._parse(case, all_cells)
        check_handoff("contract", contract)
        budget = float(case["budget_usd"])
        row = Row(case["case_id"], unallocated_budget_usd=P.num(budget))
        row.parse = {"status": contract["parse_status"], "readings": contract.get("readings", {}), "asks": contract.get("asks_readings", {})}
        row.investigation = self._investigate(case, all_cells)
        row.fit = self._fit(case, all_cells)
        if row.investigation and "failed" not in row.investigation:
            check_handoff("findings", row.investigation)
        hard = [c for c in contract["unresolved_clauses"] if c["severity"] == "hard"]
        brief = self.tools.brief(case["campaign_id"])  # the client's own record: total budget and testing allowance bind
        conflict = _brief_conflicts(case, brief, all_cells)
        hard += conflict
        if contract["allocation"]["mode"] == "menu" and not conflict:
            res = solve_menu(case, self.ev)
            if res is not None:
                done = self._menu_row(case, row, res, budget)
                done.evidence_refs = list({(r["source_id"], r["detail"]): r for r in done.evidence_refs + self._context_refs(case)}.values())
                return done
        cells = [c for c in all_cells if c.eligible]
        mode = contract["allocation"]["mode"]
        incentive = float(case["incentive_cost_usd"] or 0)
        items, refs, cell_info, block_rows = self._scan_cells(case, contract, cells, row, budget)
        plan, shared_groups = self._plan(case, contract, cells, row, items, hard, budget, incentive)
        cond_note = None
        if not hard:
            cond_note = self._enrich(case, contract, row, cells, plan, refs, cell_info)
        tol = parse_tolerance(case) if not hard else None
        if tol and not tol["ok"]:  # worst case misses the limit: do not spend
            plan, row.allocations = [], []
            row.unallocated_budget_usd = P.num(budget)
        refs += self._context_refs(case)
        row.evidence_refs = list({(r["source_id"], r["detail"]): r for r in refs}.values())
        if not hard:
            self._express(case, row, plan, items, cell_info, block_rows, mode, incentive, shared_groups, cond_note, tol)
            first = lead(case["question"], row)
            row.rationale = (first + " " + row.rationale).strip() if first else row.rationale
        return row

    def _scan_cells(self, case, contract, cells, row, budget):
        """Metrics, citations and gates for every eligible cell; returns the plannable items."""
        objective, mode = case["objective"], contract["allocation"]["mode"]
        op, limit = case["secondary_operator"], float(case["secondary_limit_pct"])
        incentive = float(case["incentive_cost_usd"] or 0)
        min_out = next((c["value"] for c in contract["constraints"] if c["type"] == "min_confirmed_outcomes"), None)
        per_ad = contract["financial_terms"]["per_ad_value"]
        fixed_value = float(case["outcome_value_usd"]) if case["outcome_value_usd"] else None
        items, refs, cell_info, block_rows = [], [], [], []
        for c in cells:
            st = M.cell_stats(c)
            unit = per_ad.get(c.ad_id, fixed_value if fixed_value is not None else _contribution(c, contract["limit_terms"]["contribution"]))
            pv, pu, ps = M.primary(objective, st, unit, incentive)
            ok = M.meets(st["rate"], op, limit)
            row.decision_metrics.append(_metric_entry(case, c, st, (pv, pu, ps), ok, op, limit))
            refs += _cell_refs(case, c)
            cap = P.cap_of(c, budget, mode == "quoted_block")
            reason = _gate_reason(c, st, ok, cap, min_out)
            net, reason = _net_gate(objective, unit, st, incentive, mode, reason)
            if reason is None and fit.blocks(row.fit, c.ad_id):
                reason = "creative does not fit the placement requirement"
            if mode == "quoted_block":
                self._block_row(row, block_rows, c, st, cap, unit, incentive, objective)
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
            items.append(_plan_item(c, st, cap, unit, net, objective, op, limit))
        return items, refs, cell_info, block_rows

    @staticmethod
    def _block_row(row, block_rows, c, st, cap, unit, incentive, objective):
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

    @staticmethod
    def _plan(case, contract, cells, row, items, hard, budget, incentive):
        """Choose the allocation: unresolved hard rule -> nothing; quoted block -> enumeration; else greedy."""
        caps = {}
        for c in cells:
            if c.scope_cap is not None:
                caps[c.scope_id] = c.scope_cap
        plan: list[tuple[dict, float]] = []
        shared_groups: list[dict] = []
        if hard:
            row.optimality = {"checked": False, "reason": "unresolved hard clause: nothing is allocated"}
            row.decision_status = "unresolved"
            row.rationale = ("No allocation: " + hard[0]["span"] + " cannot be evaluated reliably; "
                             "the full budget is left unallocated.")
        elif contract["allocation"]["mode"] == "quoted_block":
            best = P.quoted_block(items, budget, contract["allocation"]["max_bookings"], case["objective"],
                                  incentive, caps)
            plan = [(i, i["price"]) for i in best]
            row.optimality = {"checked": True, "ok": True, "method": "exhaustive enumeration"}
        else:
            groups = [{"ads": set(c["ads"]), "left": float(c["value"]), "cap": float(c["value"])}
                      for c in contract["constraints"] if c["type"] == "shared_cap"]
            plan = P.greedy(items, dict(caps), budget, groups)
            row.optimality = optimality.certify(items, plan, caps, [{"ads": g["ads"], "cap": g["cap"]} for g in groups], budget)
            if not row.optimality["ok"]:
                flags.add(case["case_id"], "optimality", row.optimality["why"])
            shared_groups = groups
        row.allocations = [{"ad_variant_id": i["ad"], "scope": {"scope_id": i["scope"]},
                            "allocation_usd": P.num(a)} for i, a in plan]
        row.unallocated_budget_usd = P.num(budget - sum(a for _, a in plan))
        return plan, shared_groups

    def _creative_extras(self, case, row, refs, cand_ads, plan, cell_info) -> None:
        """Copy change, peer, brief, testable-sentence and video recommendations, appended to the row."""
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

    def _reword(self, row) -> None:
        """Constrained rewording of reasons and findings, checked against the opened-records ledger."""
        if os.environ.get("LETSCOOK_WORDING", "1") == "1":
            for c_ in row.creative_recommendations:
                c_["reason"] = reword_reason(c_.get("reason"), self.tools.opened_ids())
            for cm in row.comparisons:
                if cm.get("status") == "analyzed" and cm.get("finding"):
                    cm["finding"] = wording.refine_text(cm["finding"], self.tools.opened_ids())

    def _enrich(self, case, contract, row, cells, plan, refs, cell_info):
        """Comparisons, test proposal, creative recommendations; returns the conditional-test note."""
        funded_ads = [a["ad_variant_id"] for a in row.allocations]
        cand_ads = funded_ads + [c.ad_id for c in cells if c.ad_id not in funded_ads]
        if ANALYZED_ASK.search(case["question"]):
            comps, crefs = analyzed(self.ev, case)
            row.comparisons += comps
            refs += crefs
        lead = max(row.allocations, key=lambda a: a["allocation_usd"])["ad_variant_id"] if row.allocations else None  # test the creative carrying the most spend
        test_ad = lead or (cand_ads[0] if cand_ads else None)
        cond = next((c for c in contract["constraints"] if c["type"] == "conditional_test"), None)
        cond_ok, cond_note = True, None
        if cond:
            cond_ok, cond_note, cond_ad = self._conditional(cond, cells)
            test_ad = cond_ad or test_ad
        if PROPOSE_ASK.search(case["question"]) and cond_ok:
            self._propose(case, row, refs, test_ad, contract.get("test"))
        self._creative_extras(case, row, refs, cand_ads, plan, cell_info)
        self._reword(row)
        return cond_note

    @staticmethod
    def _conditional(cond, cells):
        """"Recommend a follow-up test for ad_X only if its current cohort has a settled count of zero":
        settled means every delivery has a confirmed count; pending is not zero. Returns (ok, note, test ad or None)."""
        counts = [M.cell_stats(c)["outcomes"] for c in cells if c.ad_id == cond["ad"]]
        if counts and all(n is not None for n in counts) and sum(counts) == 0:
            return True, (f"{cond['ad']} has a settled count of zero, so a follow-up creative test is recommended "
                          f"for it."), cond["ad"]
        why = ("it has no delivery by the cutoff" if not counts else
               "its outcome count is still pending, not settled at zero" if any(n is None for n in counts) else
               f"its settled count is {sum(counts)}, not zero")
        return False, f"No follow-up test is recommended for {cond['ad']}: {why}.", None

    def _propose(self, case, row, refs, test_ad, terms=None):
        ad_rows = [a for a in [self.tools.ad(test_ad)] if a]
        allowance = (self.tools.brief(case["campaign_id"]) or {}).get("testing_allowance_usd")
        prop = proposed(case, test_ad, row.allocations, float(case["budget_usd"]), ad_rows[0] if ad_rows else None, terms, allowance)
        row.comparisons.append(prop)
        generic = not any(re.search(rx_, case["question"], re.I) for rx_, _ in ELEMENTS)
        if generic and ad_rows and ad_rows[0].get("media_path") and prop["varied"][0] in ("opening shot", "image"):
            refs.append({"source_id": test_ad, "detail": f"Creative asset {ad_rows[0]['media_path']}."})
        crec, crefs2 = copy_recommendation(self.ev, test_ad, "creative element" if generic else prop["varied"][0], case["question"])
        row.creative_recommendations += crec
        refs += crefs2

    def _express(self, case, row, plan, items, cell_info, block_rows, mode, incentive, shared_groups, cond_note, tol):
        """Claims and rationale text, then the shared-cap, conditional and worst-case sentences."""
        row.claims = build_claims(case, row, cell_info)
        if mode == "quoted_block" and block_rows:
            row.rationale, row.decision_reason = B.render(case, block_rows, [dict(b) for b in block_rows
                if any(i["ad"] == b["ad"] and i["scope"] == b["scope"] for i, _ in plan)], row.unallocated_budget_usd, incentive)
            row.rationale = " ".join([row.rationale] + [t for t in self._extra_sentences(row)])
        else:
            self._free_rationale(case, row, plan, items, cell_info, mode)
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
        self._fit_sentence(row)

    @staticmethod
    def _fit_sentence(row) -> None:
        """Say which creatives meet the placement requirement; when none does, replace the generic no-pass sentence."""
        text = fit.sentence(row.fit)
        generic = "Nothing is booked: no ad passed the eligibility, confirmed-outcome and secondary-limit checks at the cutoff."
        if not text:
            return
        if text.startswith("No candidate creative") and generic in row.rationale:
            row.rationale = row.rationale.replace(generic, "Nothing is booked: " + text[0].lower() + text[1:].replace(", so nothing is booked", "", 1))
        else:
            gen2 = re.compile(r"([Nn])o ad passed the eligibility, confirmed-outcome and secondary-limit checks at the cutoff\.")
            if not row.allocations and row.fit.get("status") == "ok" and gen2.search(row.rationale):  # fit kept a passing ad out
                row.rationale = gen2.sub(lambda m: f"{m.group(1)}o ad is bookable: each failed a check or does not fit the placement requirement.", row.rationale, 1)
            row.rationale += " " + text

    def _free_rationale(self, case, row, plan, items, cell_info, mode):
        names = self._names(case)
        use_llm = bool(cell_info) and os.environ.get("LETSCOOK_WORDING", "1") == "1"
        row.rationale = (render(case, row, row.claims, cell_info, names, with_tests=not use_llm) if cell_info
                         else self._rationale(case, row, plan, mode))
        if use_llm:
            fcells = [c for c in cell_info if (c["ad"], c["scope"]) in {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in row.allocations}]
            must_n = [a["allocation_usd"] for a in row.allocations] + [c["pv"] for c in fcells if c["pv"] is not None] \
                + ([float(row.unallocated_budget_usd)] if float(row.unallocated_budget_usd) > 0 and row.allocations else [])
            must_t = re.findall(r"\bad_\d+\b", row.rationale) + [names.get(a["scope"]["scope_id"], "") for a in row.allocations]
            row.rationale = wording.refine_rationale(row.rationale, must_n, sorted({t for t in must_t if t}), opened=self.tools.opened_ids())
            row.rationale = " ".join([row.rationale] + test_sentences(row))  # test sentences stay code-rendered
        if not plan:
            row.decision_reason = "no_feasible_allocation:objective" if items else "no_feasible_allocation:gates"

    def _context_refs(self, case: dict) -> list[dict]:
        """Cite the request itself and every eligible scope (the markets, audiences and channels the decision checked)."""
        refs = [{"source_id": case["case_id"], "detail":
                 f"{case['objective'].replace('_', ' ')} request: ${P.num(float(case['budget_usd']))} budget, evidence cutoff "
                 f"{case['as_of']}, {case['secondary_metric'].replace('_', ' ')} {case['secondary_operator']} {case['secondary_limit_pct']}%."}]
        for sc in self.tools.scopes(case["case_id"]):
            if sc["eligible"] == 1:
                cap = "no cap recorded" if sc["max_spend_usd"] is None else f"Spend cap ${P.num(sc['max_spend_usd'])}"
                refs.append({"source_id": sc["scope_id"], "detail":
                             f"Eligible placement in {sc.get('region') or sc.get('country')}. {cap}."})
        return refs

    def _names(self, case) -> dict:
        return {s['scope_id']: (s.get('region') or s.get('country') or s['scope_id'])
                for s in self.tools.scopes(case['case_id'])}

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
        return {"creative does not fit the placement requirement": "creative_fit", "below minimum confirmed outcomes": "min_outcomes", "net value not positive": "net_not_positive",
                "no spend cap": "no_cap"}.get(reason, "no_cap")

    @staticmethod
    def _menu_row(case, row, res, budget) -> Row:
        best, allocs, metrics, refs, orders = res
        row.optimality = {"checked": True, "ok": True, "method": "exhaustive enumeration"}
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


def reword_reason(reason: str | None, opened: set[str] | None = None) -> str | None:
    """LLM rewords only the statistics sentence; the digest-quoted sentence stays verbatim (the verifier checks it)."""
    if not reason:
        return reason
    for marker in (" The frame at ", " It shows ", " What the shot"):
        i = reason.find(marker)
        if i > 0:
            return refine(reason[:i], opened) + reason[i:]
    return reason
