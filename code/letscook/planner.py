"""Planner: greedy | net_value | volume | quoted_block. Menu cases are handled in M2b."""
from __future__ import annotations

import itertools
import math
import re

from .evidence import Cell

CONTRIB_RE = re.compile(r"Contribution is \$(\d+(?:\.\d+)?) per qualifying", re.I)


def num(x: float):
    return int(x) if float(x).is_integer() else round(x, 2)


def cap_of(cell: Cell, budget: float, block: bool = False) -> float:
    """min(scope cap, ad limit). With neither on record the cell is unbounded, so the budget is the cap
    (kickoff section 3.5). A signed block needs its own quoted price, so there a missing limit means no cap."""
    lim = cell.limit["max_spend_usd"] if cell.limit else None
    if block:
        return lim if lim is not None else 0.0
    caps = [c for c in (cell.scope_cap, lim) if c is not None]
    return min(caps) if caps else budget


def sort_key(item: dict):
    # objective score (lower better), headroom (higher better), outcomes (higher), ad, scope
    return (item["score"], -item["headroom"], -(item["outcomes"] or 0), item["ad"], item["scope"])


def greedy(items: list[dict], caps: dict, budget: float, groups: list[dict] | None = None) -> list[tuple[dict, float]]:
    """caps: scope_id -> remaining scope room. groups: [{"ads": set, "left": usd}] shared caps over several ads.
    Fill best cells first to their cap (cells, scopes and shared groups form a laminar family, so greedy is optimal)."""
    left, plan = budget, []
    groups = groups or []
    for it in sorted(items, key=sort_key):
        mine = [g for g in groups if it["ad"] in g["ads"]]
        amt = min([it["cap"], caps.get(it["scope"], it["cap"]), left] + [g["left"] for g in mine])
        if amt <= 0:
            continue
        plan.append((it, amt))
        caps[it["scope"]] = caps.get(it["scope"], it["cap"]) - amt
        for g in mine:
            g["left"] -= amt
        left -= amt
    return plan


def quoted_block(items: list[dict], budget: float, max_bookings: int | None, objective: str,
                 incentive: float, scope_caps: dict):
    """Enumerate feasible sets of full blocks; return (best_set, projections)."""
    best, best_key = [], None
    n = len(items)
    kmax = min(max_bookings or n, n)
    for k in range(1, kmax + 1):
        for combo in itertools.combinations(items, k):
            if sum(i["price"] for i in combo) > budget + 1e-9:
                continue
            per_scope: dict[str, float] = {}
            for i in combo:
                per_scope[i["scope"]] = per_scope.get(i["scope"], 0) + i["price"]
            if any(v > scope_caps.get(s, v) + 1e-9 for s, v in per_scope.items()):
                continue
            if objective == "max_confirmed_outcomes":
                val = sum(i["proj"] for i in combo)
            elif objective == "net_value":
                if any(i["contribution"] is None for i in combo):
                    continue
                val = sum(i["proj"] * (i["contribution"] - incentive) - i["price"] for i in combo)
                if val <= 0:
                    continue
            else:
                tot = sum(i["proj"] for i in combo)
                if tot <= 0:
                    continue
                val = -sum(i["price"] for i in combo) / tot
            cost = sum(i["price"] for i in combo)
            key = (val, -cost)
            if best_key is None or key > best_key:
                best, best_key = list(combo), key
    return best


def block_projection(price: float, spend: float, outcomes: int) -> int:
    return math.floor(price * outcomes / spend + 1e-9) if spend else 0


def contribution_values(reason: str) -> set[float]:
    return {float(v) for v in CONTRIB_RE.findall(reason or "")}


def contribution_of(reason: str) -> float | None:
    """Signed per-outcome contribution a limit reason states. None when it states none, or two different values:
    an ambiguous term is never guessed (fail closed)."""
    vals = contribution_values(reason)
    return next(iter(vals)) if len(vals) == 1 else None
