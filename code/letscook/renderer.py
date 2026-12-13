"""Renderer: deterministic rationale text from the Claim ledger. An optional LLM may only rephrase qualitatively
(not wired: no key), and its output would have to pass evaluation/claims_check.py rules."""
from __future__ import annotations

import re

from .claims import REASON_TEXT, primary_text
from .planner import num


def render_legacy(case: dict, row, claims) -> str:
    funded = [c.text.split("|", 2)[2] for c in claims if c.text.startswith("funded|")]
    out: list[str] = []
    if funded:
        out += funded[:3]
        if len(funded) > 3:
            out.append(f"{len(funded) - 3} more placements are funded on the same basis.")
    else:
        out.append("No ad passed the eligibility, confirmed-outcome and secondary-limit checks at the cutoff.")
    why = [c for c in claims if c.text.split("|", 2)[0] in REASON_TEXT]
    why.sort(key=lambda c: (c.value is None, c.value if c.value is not None else 0))
    if case["objective"] != "cost_per_outcome":
        why.sort(key=lambda c: (c.value is None, -(c.value or 0)))
    for c in why[:2]:
        out.append(c.text.split("|", 2)[2])
    pending = [c for c in why if c.text.split("|", 2)[0].endswith("pending")]
    if pending:
        out.append("Results still pending at the cutoff cannot change today's booking.")
    out.append(f"${num(float(row.unallocated_budget_usd))} stays unallocated "
               + ("because no further passing placement has room." if funded else "because nothing is supported."))
    for cm in row.comparisons:
        if cm["status"] == "analyzed":
            out.append(f"The completed test {cm['comparison_id']} is reported with both arms in comparisons_json.")
        elif "estimated_cost_usd" in cm:
            fit = "fits within" if cm["fits_budget"] else "exceeds"
            out.append(f"The proposed test varies the {cm['varied'][0]}; its ${num(cm['estimated_cost_usd'])} cost "
                       f"{fit} the ${num(cm['available_for_test_usd'])} left after the rollout.")
        else:
            out.append(f"The proposed test varies only the {cm['varied'][0]}.")
    return " ".join(out)


def money(v: float) -> str:
    return f"${v:.0f}" if float(v).is_integer() else f"${v:.2f}"


OP_WORD = {"<=": "at most", ">=": "at least"}


def _place(names: dict, scope: str) -> str:
    return names.get(scope, scope)


def _funded_sentences(case: dict, fcells: list[dict], funded: dict, names: dict, cell_info: list[dict]) -> list[str]:
    """The answer first: what is funded and that each funded cell is within the secondary limit."""
    obj = case["objective"]
    metric = case["secondary_metric"].replace("_", " ")
    op = OP_WORD.get(case["secondary_operator"], case["secondary_operator"])
    lim = f"{float(case['secondary_limit_pct']):g}%"
    out: list[str] = []
    if fcells:
        parts = [f"{c['ad']} in {_place(names, c['scope'])} (${num(funded[(c['ad'], c['scope'])])})" for c in fcells[:3]]
        more = " and other placements on the same basis" if len(fcells) > 3 else ""
        out.append("Fund " + ", ".join(parts) + more + ".")
        bits = []
        for c in fcells[:2]:
            stat = primary_text(obj, c["pv"], c["pu"]).replace("$" + f"{c['pv']:g}", money(c["pv"]), 1) if obj == "cost_per_outcome" else primary_text(obj, c["pv"], c["pu"])
            rate = f" at a {c['rate']:g}% {metric}" if c["rate"] is not None else ""
            base = (f" ({money(c['spend'])} spend, {c['outcomes']:g} confirmed outcomes)"
                    if c.get("spend") is not None and c.get("outcomes") is not None and obj != "max_confirmed_outcomes" else "")
            bits.append(f"{c['ad']} in {_place(names, c['scope'])} has {stat}{base}{rate}")
        out.append("; ".join(bits) + f"; {'both are' if len(bits) > 1 else 'it is'} within the {op} {lim} {metric} limit.")
    else:
        out.append(_nothing_sentence(case, cell_info, names))
    return out


SPECIFIC = ("no_cap", "limit_zero", "secondary_fail", "secondary_pending", "secondary_unavailable", "primary_pending", "primary_zero", "min_outcomes")


def _nothing_sentence(case: dict, cell_info: list[dict], names: dict) -> str:
    """Nothing is booked: name each candidate's own reason when every candidate has one the code can state (at most three)."""
    generic = "Nothing is booked: no ad passed the eligibility, confirmed-outcome and secondary-limit checks at the cutoff."
    if not cell_info or any(c["reason"] not in SPECIFIC for c in cell_info):
        return generic
    metric = case["secondary_metric"].replace("_", " ")
    lim = f"{float(case['secondary_limit_pct']):g}"
    parts = [f"{c['ad']} in {_place(names, c['scope'])} is not bookable because "
             + REASON_TEXT[c["reason"]].format(metric=metric, rate=f"{c['rate']:g}" if c.get("rate") is not None else "",
                                               op=OP_WORD.get(case["secondary_operator"], case["secondary_operator"]), limit=lim,
                                               outcomes=f"{c['outcomes']:g}" if c.get("outcomes") is not None else "")
             for c in sorted(cell_info, key=lambda c: (c["ad"], c["scope"]))[:3]]
    more = "; the other candidates fail the same kind of check" if len(cell_info) > 3 else ""
    return "Nothing is booked: " + "; ".join(parts) + more + "."


def _runner_up_sentence(case: dict, cell_info: list[dict], fcells: list[dict], funded: dict, names: dict) -> list[str]:
    """The best cell that failed the secondary limit and why it lost."""
    obj = case["objective"]
    metric = case["secondary_metric"].replace("_", " ")
    op = OP_WORD.get(case["secondary_operator"], case["secondary_operator"])
    lim = f"{float(case['secondary_limit_pct']):g}%"
    out: list[str] = []
    best_funded = min((c["pv"] for c in fcells if c["pv"] is not None), default=None) if obj == "cost_per_outcome" else None
    fails = [c for c in cell_info if c["reason"] == "secondary_fail" and (c["ad"], c["scope"]) not in funded]
    if fails:
        fails.sort(key=lambda c: (c["pv"] is None, c["pv"] if (c["pv"] is not None and obj == "cost_per_outcome") else -(c["pv"] or 0)))
        c = fails[0]
        cheaper = best_funded is not None and c["pv"] is not None and c["pv"] < best_funded
        out.append(f"{c['ad']} in {_place(names, c['scope'])} " + (f"is cheaper at {money(c['pv'])} per outcome, but " if cheaper else "is not funded: ")
                   + f"its {metric} is {c['rate']:g}%, outside the {op} {lim} limit.")
    return out


def _pending_sentence(case: dict, cell_info: list[dict], fcells: list[dict], funded: dict, names: dict) -> list[str]:
    """The pending cell that matters most and what would change if it settles."""
    obj = case["objective"]
    metric = case["secondary_metric"].replace("_", " ")
    best_funded = min((c["pv"] for c in fcells if c["pv"] is not None), default=None) if obj == "cost_per_outcome" else None
    out: list[str] = []
    pend = [c for c in cell_info if c["reason"] in ("secondary_pending", "primary_pending") and (c["ad"], c["scope"]) not in funded]
    if pend:
        # the pending cell that matters most: one competing for a funded placement's room, then the best primary value
        same_scope = {c["scope"]: c["pv"] for c in fcells if c["pv"] is not None}
        c = min(pend, key=lambda x: (x["pv"] is None, x["scope"] not in same_scope,
                                     (x["pv"] if obj == "cost_per_outcome" else -x["pv"]) if x["pv"] is not None else 0, x["ad"], x["scope"]))
        ref = same_scope.get(c["scope"], best_funded)
        if c["reason"] == "secondary_pending" and c["pv"] is not None and ref is not None and obj == "cost_per_outcome":
            out.append(f"{c['ad']} in {_place(names, c['scope'])} still has its {metric} pending, so it is not booked today. "
                       f"Even if it clears, its {money(c['pv'])} per outcome " + ("is above" if c["pv"] >= ref else "would beat")
                       + f" the funded {money(ref)}.")
        else:
            what = "outcome count" if c["reason"] == "primary_pending" else metric
            out.append(f"{c['ad']} in {_place(names, c['scope'])} still has its {what} pending, so it cannot change today's booking.")
    return out


def render(case: dict, row, claims, cell_info: list[dict] | None = None, names: dict | None = None, with_tests: bool = True) -> str:
    """Answer first, then only what the decision needs: funded cells, the best runner-up and why it lost,
    what pending evidence would change, why money stays unallocated, and the test sentence. Every number comes from a claim."""
    if not cell_info:
        return render_legacy(case, row, claims)
    names = names or {}
    funded = {(a["ad_variant_id"], a["scope"]["scope_id"]): a["allocation_usd"] for a in row.allocations}
    fcells = [c for c in cell_info if (c["ad"], c["scope"]) in funded]
    out = _funded_sentences(case, fcells, funded, names, cell_info)
    if fcells or out[0].startswith("Nothing is booked: no ad passed"):  # a specific no-booking sentence already names each candidate
        out += _runner_up_sentence(case, cell_info, fcells, funded, names)
        out += _pending_sentence(case, cell_info, fcells, funded, names)
    un = float(row.unallocated_budget_usd)
    if un > 1e-9:
        out.append(f"${num(un)} stays unallocated " + ("because every passing placement is already at its cap." if fcells else "because nothing is supported."))
    if with_tests:
        out += test_sentences(row)
    return " ".join(out)


def test_sentences(row) -> list[str]:
    """Sentences about completed and proposed tests; always code-rendered (the model never rewrites them)."""
    out: list[str] = []
    for cm in row.comparisons:
        if cm["status"] == "analyzed":
            arms = re.findall(r"(arm_\d+): [^;]*?\((missed|met) the", cm.get("finding") or "")
            if len(arms) == 2:
                out.append(f"In the completed test {cm['comparison_id']}, {arms[0][0]} {arms[0][1]} the limit and {arms[1][0]} {arms[1][1]} it.")
            else:
                out.append(f"The completed test {cm['comparison_id']} is summarized in comparisons_json.")
        elif "estimated_cost_usd" in cm:
            fit = "fits within" if cm["fits_budget"] else "exceeds"
            out.append(f"The proposed test varies the {cm['varied'][0]}; its ${num(cm['estimated_cost_usd'])} cost "
                       f"{fit} the ${num(cm['available_for_test_usd'])} left after the rollout.")
        else:
            out.append(f"The proposed test varies only the {cm['varied'][0]}.")
    return out
