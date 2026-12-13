"""Claim Ledger: every number in the rationale comes from a Claim built from computed facts."""
from __future__ import annotations

from .types import Claim

REASON_TEXT = {
    "secondary_fail": "its {metric} is {rate}%, outside the {op} {limit}% limit",
    "secondary_pending": "its {metric} is still pending at the cutoff",
    "secondary_unavailable": "its {metric} has no usable value at the cutoff",
    "limit_zero": "its approved spend limit is $0",
    "primary_pending": "its outcome count is still pending at the cutoff",
    "primary_zero": "it has no confirmed outcomes",
    "min_outcomes": "it has {outcomes} confirmed outcomes, below the required minimum",
    "net_not_positive": "its net value is not positive",
    "no_cap": "no approved spend cap or limit is on record for it at the cutoff",
    "creative_fit": "its creative does not fit the placement requirement",
}


def primary_text(objective: str, value, unit: str) -> str | None:
    if value is None:
        return None
    if objective == "cost_per_outcome":
        return f"${value:g} per outcome"
    if objective == "net_value":
        return f"net value ${value:,.2f}"
    return f"{value:g} confirmed outcomes"


def build_claims(case: dict, row, cell_info: list[dict]) -> list[Claim]:
    claims: list[Claim] = []
    funded = {(a["ad_variant_id"], a["scope"]["scope_id"]): a["allocation_usd"] for a in row.allocations}
    for ci in sorted(cell_info, key=lambda c: (c["scope"], c["ad"])):
        key = (ci["ad"], ci["scope"])
        status = "funded" if key in funded else ci["reason"] or "not_selected"
        text = ""
        if status == "funded":
            p = primary_text(case["objective"], ci["pv"], ci["pu"])
            rate = f"{ci['rate']:g}%" if ci["rate"] is not None else "n/a"
            text = (f"{ci['ad']} in {ci['scope']} gets ${funded[key]:g}: {p}, {case['secondary_metric'].replace('_', ' ')} "
                    f"{rate} against the {case['secondary_operator']} {f"{float(case['secondary_limit_pct']):g}"}% limit.")
        elif ci["reason"] in REASON_TEXT:
            text = (f"{ci['ad']} in {ci['scope']} is not funded: " + REASON_TEXT[ci["reason"]].format(
                metric=case["secondary_metric"].replace("_", " "), rate=ci["rate"], op=case["secondary_operator"],
                limit=f"{float(case['secondary_limit_pct']):g}", outcomes=ci["outcomes"]) + ".")
        claims.append(Claim("cell", f"{ci['ad']}/{ci['scope']}", ci["scope"], case["objective"], ci["pv"], ci["pu"],
                            ci["pstatus"], ci["sources"], f"{status}|{ci['pv']}|{text}"))
    return claims
