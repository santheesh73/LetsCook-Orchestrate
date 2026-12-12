"""Menu mode: booking options defined in the question text (general parser, no case IDs)."""
from __future__ import annotations

import itertools
import re
from dataclasses import dataclass

from .evidence import Evidence
from .planner import num


@dataclass
class Component:
    ad: str
    place: str
    spend: float
    orders: int
    installs: int
    uninstalls: int


@dataclass
class Option:
    name: str
    components: list[Component]


def parse_options(question: str, places: list[str]) -> list[Option]:
    pl = "|".join(re.escape(p) for p in sorted(places, key=len, reverse=True))
    opts: list[Option] = []
    single = re.compile(
        rf"(?P<name>[A-Z][\w\- ]*?):\s*spend \$(?P<spend>\d+(?:\.\d+)?) on (?P<ad>ad_\d+) in (?P<place>{pl}) "
        r"for (?P<orders>\d+) qualifying [\w ]+? from (?P<inst>\d+) installs with (?P<un>\d+) expected uninstalls?")
    for m in single.finditer(question):
        opts.append(Option(m["name"].strip(), [Component(m["ad"], m["place"], float(m["spend"]),
                                                         int(m["orders"]), int(m["inst"]), int(m["un"]))]))
    bundle = re.compile(
        rf"(?P<name>[A-Z][\w\- ]*?):\s*spend \$(?P<s1>\d+(?:\.\d+)?) on (?P<p1>{pl}) (?P<a1>ad_\d+) for (?P<o1>\d+)"
        rf"[\w ]*? and \$(?P<s2>\d+(?:\.\d+)?) on (?P<p2>{pl}) (?P<a2>ad_\d+) for (?P<o2>\d+)")
    proj = re.compile(
        rf"projects (?P<u1>\d+) uninstalls? from (?P<i1>\d+) (?P<q1>{pl}) installs and (?P<u2>\d+) from "
        rf"(?P<i2>\d+) (?P<q2>{pl}) installs")
    for m in bundle.finditer(question):
        pj = proj.search(question)
        if not pj:
            continue
        by = {pj["q1"]: (int(pj["i1"]), int(pj["u1"])), pj["q2"]: (int(pj["i2"]), int(pj["u2"]))}
        try:
            comps = [Component(m["a1"], m["p1"], float(m["s1"]), int(m["o1"]), *by[m["p1"]]),
                     Component(m["a2"], m["p2"], float(m["s2"]), int(m["o2"]), *by[m["p2"]])]
        except KeyError:
            continue
        opts.append(Option(m["name"].strip(), comps))
    return opts


def _combo_key(ev, case, comps, by_place, scopes, budget, limit, market_cap):
    """(orders, -spend) of a feasible set of components, or None if any rule (overlap, budget, scope cap,
    ad limit, combined rate limit, per-market cap) fails."""
    if len({(c.ad, c.place) for c in comps}) != len(comps):  # overlapping options
        return None
    if sum(c.spend for c in comps) > budget + 1e-9:
        return None
    per_scope: dict[str, float] = {}
    for c in comps:
        sc = by_place.get(c.place)
        if sc is None:
            return None
        per_scope[sc["scope_id"]] = per_scope.get(sc["scope_id"], 0) + c.spend
        lim, _ = ev.resolve_limit(sc["scope_id"], c.ad, case["as_of"])
        if lim and lim["max_spend_usd"] is not None and c.spend > lim["max_spend_usd"] + 1e-9:
            return None
    if any(sc["max_spend_usd"] is not None and per_scope.get(sc["scope_id"], 0) > sc["max_spend_usd"] + 1e-9 for sc in scopes):
        return None
    inst, un = sum(c.installs for c in comps), sum(c.uninstalls for c in comps)
    if un / inst * 100 > limit + 1e-9:
        return None
    if market_cap is not None:
        mk: dict[str, list[int]] = {}
        for c in comps:
            a = mk.setdefault(c.place, [0, 0])
            a[0] += c.installs
            a[1] += c.uninstalls
        if any(u / i * 100 > market_cap + 1e-9 for i, u in mk.values()):
            return None
    return (sum(c.orders for c in comps), -sum(c.spend for c in comps))


def solve_menu(case: dict, ev: Evidence):
    """Return (chosen options, allocations{(ad,scope):usd}, metrics rows, refs) or None if unparseable."""
    scopes = [s for s in ev.db.q("SELECT * FROM case_scopes WHERE case_id=? ORDER BY scope_id", case["case_id"]) if s["eligible"]]
    places = sorted({s["region"] for s in scopes if s["region"]})
    opts = parse_options(case["question"], places)
    if len(opts) < 2:
        return None
    by_place = {s["region"]: s for s in scopes}
    budget = float(case["budget_usd"])
    limit = float(case["secondary_limit_pct"])
    m = re.search(r"(\d+(?:\.\d+)?)% [\w ]*?cap in every funded market", case["question"])
    market_cap = float(m.group(1)) if m else None
    best, best_key = [], (0, 0.0)
    for k in range(1, len(opts) + 1):
        for combo in itertools.combinations(opts, k):
            key = _combo_key(ev, case, [c for o in combo for c in o.components], by_place, scopes, budget, limit, market_cap)
            if key is not None and key > best_key:
                best, best_key = list(combo), key
    allocs: dict[tuple[str, str], float] = {}
    metrics, refs = [], []
    for o in best:
        for c in o.components:
            sc = by_place[c.place]
            k = (c.ad, sc["scope_id"])
            allocs[k] = allocs.get(k, 0) + c.spend
            rate = round(c.uninstalls / c.installs * 100, 2)
            metrics.append({
                "ad_variant_id": c.ad, "scope": {"scope_id": sc["scope_id"]}, "spend_usd": num(c.spend),
                "qualifying_outcomes": c.orders,
                "primary": {"name": case["objective"], "value": c.orders, "unit": "count", "status": "projected"},
                "secondary": {"name": case["secondary_metric"], "value": rate, "unit": "percent",
                              "status": "projected", "operator": case["secondary_operator"], "limit": limit,
                              "meets_limit": rate <= limit if case["secondary_operator"] == "<=" else rate >= limit}})
            lim, _ = ev.resolve_limit(sc["scope_id"], c.ad, case["as_of"])
            if lim:
                refs.append({"source_id": lim["limit_id"], "detail":
                             f"Cap for {c.ad} in {sc['scope_id']}: ${num(lim['max_spend_usd'])}."})
    return best, allocs, metrics, refs, best_key[0]
