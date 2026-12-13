"""Block / reservation booking facts and their explanation, rendered by code from computed facts only."""
from __future__ import annotations

import math

from .claims import REASON_TEXT
from .planner import num


def money(x: float) -> str:
    s = f"${abs(x):,.2f}"
    return f"−{s}" if x < 0 else s


def facts(price: float, spend: float, outcomes: int | None, unit: float | None, incentive: float,
          objective: str) -> dict | None:
    """projected = floor(price x outcomes / spend); net = projected x (contribution - incentive) - price."""
    if not price or price <= 0 or outcomes is None or not spend:
        return None
    proj = math.floor(price * outcomes / spend + 1e-9)
    f = {"projected_outcomes": proj, "block_price_usd": num(price)}
    if objective == "net_value":
        if unit is None:
            return None
        f["unit_contribution_usd"] = num(unit)
        f["block_net_value_usd"] = round(proj * (unit - incentive) - price, 2)
    return f


def primary_of(objective: str, f: dict):
    if objective == "net_value":
        return f["block_net_value_usd"], "USD"
    if objective == "max_confirmed_outcomes":
        return f["projected_outcomes"], "count"
    return (round(f["block_price_usd"] / f["projected_outcomes"], 2) if f["projected_outcomes"] else None), "USD"


def _value_text(objective: str, f: dict) -> str:
    if objective == "net_value":
        return f"net value {money(f['block_net_value_usd'])}"
    if objective == "max_confirmed_outcomes":
        return f"{f['projected_outcomes']} projected outcomes"
    v = primary_of(objective, f)[0]
    return f"{money(v)} per projected outcome" if v is not None else "no projected outcomes"


def _block_sentence(case: dict, b: dict, incentive: float) -> str:
    """One sentence per feasible block: projection, objective value, and why it is not bookable if so."""
    obj = case["objective"]
    f = b["facts"]
    s = (f"{b['ad']} in {b['scope']}: its ${f['block_price_usd']:g} block projects {f['projected_outcomes']} outcomes "
         f"(floor({f['block_price_usd']:g} × {b['hist_outcomes']} ÷ {b['hist_spend']:g}))")
    if obj == "net_value":
        lim = f" (signed limit {b['limit_id']})" if b.get("limit_id") else ""
        s += (f", so net value{lim} is {f['projected_outcomes']} × ({money(f['unit_contribution_usd'])} − "
              f"{money(incentive)}) − ${f['block_price_usd']:g} = {money(f['block_net_value_usd'])}")
    elif obj == "cost_per_outcome":
        s += f", or {_value_text(obj, f)}"
    if b["reason"] in REASON_TEXT:
        s += "; not bookable because " + REASON_TEXT[b["reason"]].format(
            metric=case["secondary_metric"].replace("_", " "), rate=b.get("rate"), op=case["secondary_operator"],
            limit=f"{float(case['secondary_limit_pct']):g}", outcomes=b["hist_outcomes"])
    return s + "."


def _outcome_sentences(case: dict, blocks: list[dict], chosen: list[dict]) -> tuple[list[str], str]:
    """Which block is booked and why, or why nothing is; returns (sentences, decision status)."""
    obj = case["objective"]
    out: list[str] = []
    cand = [b for b in blocks if b["reason"] is None]
    if chosen:
        names = " and ".join(f"{b['ad']} in {b['scope']} (${b['facts']['block_price_usd']:g})" for b in chosen)
        why = {"max_confirmed_outcomes": "the most projected outcomes",
               "net_value": "the highest positive net value",
               "cost_per_outcome": "the lowest cost per projected outcome"}[obj]
        rest = [b for b in cand if b not in chosen]
        vs = ""
        if rest:
            vs = " ahead of " + ", ".join(f"{b['ad']} ({_value_text(obj, b['facts'])})" for b in
                                         sorted(rest, key=lambda b: (b["scope"], b["ad"])))
        out.append(f"Booked {names}: it gives {why} among the bookable blocks{vs}.")
        decision = ""
    elif cand:
        vals = ", ".join(f"{b['ad']} {money(b['facts']['block_net_value_usd'])}" for b in
                         sorted(cand, key=lambda b: (b["scope"], b["ad"]))) if obj == "net_value" else ""
        if obj == "net_value":
            word = "both reservations have" if len(cand) == 2 else "every reservation has"
            out.append(f"Nothing is booked because {word} negative net value: {vals}.")
        else:
            out.append("Nothing is booked because no bookable block has a positive projected outcome.")
        decision = "no_feasible_allocation:objective"
    else:
        out.append("Nothing is booked because no block passed the eligibility, confirmed-outcome and "
                   f"{case['secondary_metric'].replace('_', ' ')} checks at the cutoff.")
        decision = "no_feasible_allocation:gates"
    return out, decision


def render(case: dict, blocks: list[dict], chosen: list[dict], unallocated, incentive: float) -> tuple[str, str]:
    """blocks: one dict per (ad, scope) with a quoted block: ad, scope, hist_spend, hist_outcomes, facts, reason (gate
    code or None), score value.  Returns (rationale, decision_reason)."""
    out = [_block_sentence(case, b, incentive) for b in sorted(blocks, key=lambda b: (b["scope"], b["ad"]))]
    more, decision = _outcome_sentences(case, blocks, chosen)
    out += more
    out.append(f"${num(float(unallocated))} stays unallocated.")
    return " ".join(out), decision
