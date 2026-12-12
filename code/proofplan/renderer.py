"""Renderer: deterministic rationale text from the Claim ledger. An optional LLM may only rephrase qualitatively
(not wired: no key), and its output would have to pass evaluation/claims_check.py rules."""
from __future__ import annotations

from .claims import REASON_TEXT
from .planner import num


def render(case: dict, row, claims) -> str:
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
