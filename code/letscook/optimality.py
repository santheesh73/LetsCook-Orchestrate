"""Optimality certificate for linear objectives (cells, scopes and shared caps form a laminar family):
no funded dollar can move to a better-ranked cell, and no budget is idle while a passing cell has room."""
from __future__ import annotations

from .planner import sort_key

EPS = 1e-9  # chosen: dollar amounts are integers or 2-dp, so anything smaller is float noise


def _rooms(items: list[dict], plan: list[tuple[dict, float]], caps: dict, groups: list[dict]):
    alloc = {(i["ad"], i["scope"]): a for i, a in plan}
    scope_used: dict[str, float] = {}
    for i, a in plan:
        scope_used[i["scope"]] = scope_used.get(i["scope"], 0) + a
    scope_left = {s: caps.get(s, float("inf")) - scope_used.get(s, 0) for s in {i["scope"] for i in items}}
    g_left = [g["cap"] - sum(a for i, a in plan if i["ad"] in g["ads"]) for g in groups]
    return alloc, scope_left, g_left


def _room(it, alloc, scope_left, groups, g_left, freed: dict | None = None) -> float:
    """Extra dollars this cell could take: own cap, scope room and shared-cap room (plus any funds freed from `freed`)."""
    fr_ad, fr_scope, fr_amt = (freed["ad"], freed["scope"], freed["amt"]) if freed else (None, None, 0.0)
    room = it["cap"] - alloc.get((it["ad"], it["scope"]), 0)
    room = min(room, scope_left[it["scope"]] + (fr_amt if it["scope"] == fr_scope else 0))
    for g, left in zip(groups, g_left):
        if it["ad"] in g["ads"]:
            room = min(room, left + (fr_amt if fr_ad in g["ads"] else 0))
    return room


def certify(items: list[dict], plan: list[tuple[dict, float]], caps: dict, groups: list[dict], budget: float) -> dict:
    """items: passing cells; plan: [(item, amount)]; caps: scope -> cap; groups: [{"ads": set, "cap": usd}]."""
    alloc, scope_left, g_left = _rooms(items, plan, caps, groups)
    left = budget - sum(a for _, a in plan)
    if left > EPS:
        for it in items:
            if _room(it, alloc, scope_left, groups, g_left) > EPS:
                return {"checked": True, "ok": False, "method": "greedy certificate",
                        "why": f"{it['ad']} in {it['scope']} still has room while ${left:g} is unallocated"}
    ranked = sorted(items, key=sort_key)
    for w, a in plan:
        for b in ranked:
            if sort_key(b) >= sort_key(w):
                break
            if _room(b, alloc, scope_left, groups, g_left, {"ad": w["ad"], "scope": w["scope"], "amt": a}) > EPS:
                return {"checked": True, "ok": False, "method": "greedy certificate",
                        "why": f"{b['ad']} in {b['scope']} ranks above funded {w['ad']} in {w['scope']} and has room"}
    return {"checked": True, "ok": True, "method": "greedy certificate"}
