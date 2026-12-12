"""Evidence Engine: cutoff-aware resolution of outcome reports, secondary reports and ad limits."""
from __future__ import annotations

from dataclasses import dataclass, field

from .db import DB

EXCLUDED_DEFS = ("operational dashboard export", "dashboard placeholder")
SIGNED_DEF_PREFIXES = ("signed", "final", "reconciled")
LIMIT_EXCLUDED = ("next allocation window", "next release for", "next-cycle",
                  "not approved for the current booking")


def outcome_tier(definition: str | None) -> int | None:
    """None = excluded; 2 = signed/final/reconciled; 1 = plain snapshot."""
    d = (definition or "").strip().lower()
    if d.startswith(EXCLUDED_DEFS):
        return None
    return 2 if d.startswith(SIGNED_DEF_PREFIXES) else 1


def limit_tier(reason: str) -> int | None:
    """None = excluded; 2 = provisional/earlier; 1 = signed/current/approved/updated/revised."""
    r = reason.lower()
    if any(x in r for x in LIMIT_EXCLUDED):
        return None
    if r.startswith(("earlier", "provisional")) or " provisional " in r[:40]:
        return 2
    return 1


@dataclass
class Delivery:
    delivery_id: str
    ad_id: str
    scope_id: str
    spend: float
    outcome: int | None            # None = pending
    outcome_source: str | None
    sec_num: int | None
    sec_den: int | None
    sec_source: str | None
    sec_status: str                 # confirmed | pending | unavailable | missing
    trace: list[dict] = field(default_factory=list)


@dataclass
class Cell:
    ad_id: str
    scope_id: str
    deliveries: list[Delivery]
    eligible: bool
    scope_cap: float | None
    limit: dict | None              # resolved ad limit row or None
    limit_trace: list[dict] = field(default_factory=list)


class Evidence:
    def __init__(self, db: DB):
        self.db = db

    def resolve_outcome(self, delivery_id: str, event: str, as_of: str):
        rows = self.db.q(
            "SELECT * FROM outcome_reports WHERE delivery_id=? AND event=? AND stage='outcome' "
            "AND reported_on<=? ORDER BY reported_on, report_id", delivery_id, event, as_of)
        usable, trace = [], []
        for r in rows:
            t = outcome_tier(r["measurement_definition"])
            if t is None:
                trace.append({"report": r["report_id"], "excluded": "dashboard definition"})
            else:
                usable.append((t, r["reported_on"], r["report_id"], r))
        if not usable:
            return None, None, "missing", trace
        usable.sort(key=lambda x: (x[0], x[1], x[2]))
        sel = usable[-1][3]
        trace.append({"report": sel["report_id"], "selected": True, "tier": usable[-1][0]})
        return sel["count"], sel["report_id"], ("pending" if sel["count"] is None else "confirmed"), trace

    def resolve_secondary(self, delivery_id: str, metric: str, as_of: str):
        rows = self.db.q(
            "SELECT * FROM secondary_reports WHERE delivery_id=? AND metric=? AND reported_on<=? "
            "ORDER BY reported_on, report_id", delivery_id, metric, as_of)
        if not rows:
            return None, None, None, "missing"
        r = rows[-1]
        if r["numerator"] is None:
            return None, r["denominator"], r["report_id"], "pending"
        if not r["denominator"]:
            return r["numerator"], r["denominator"], r["report_id"], "unavailable"
        return r["numerator"], r["denominator"], r["report_id"], "confirmed"

    def resolve_limit(self, scope_id: str, ad_id: str, as_of: str):
        rows = self.db.q("SELECT * FROM ad_limits WHERE scope_id=? AND ad_id=? ORDER BY reported_on, effective_on, limit_id", scope_id, ad_id)
        usable, trace = [], []
        for r in rows:
            if r["effective_on"] > as_of or r["reported_on"] > as_of:
                trace.append({"limit": r["limit_id"], "excluded": "not yet in force"})
                continue
            t = limit_tier(r["reason"])
            if t is None:
                trace.append({"limit": r["limit_id"], "excluded": "future/unapproved window"})
                continue
            usable.append((-t, r["effective_on"], r["reported_on"], r["limit_id"], r))
        if not usable:
            return None, trace
        usable.sort(key=lambda x: x[:4])
        sel = usable[-1][4]
        trace.append({"limit": sel["limit_id"], "selected": True})
        return sel, trace

    def cells(self, case: dict) -> list[Cell]:
        as_of, event, metric = case["as_of"], case["success_event"], case["secondary_metric"]
        scopes = self.db.q("SELECT * FROM case_scopes WHERE case_id=? ORDER BY scope_id", case["case_id"])
        out = []
        for sc in scopes:
            dels = self.db.q(
                "SELECT d.* FROM delivery_report d JOIN ads a ON a.ad_id=d.ad_id "
                "WHERE d.scope_id=? AND d.delivery_date<=? AND a.campaign_id=? AND a.ad_source='campaign' "
                "ORDER BY d.ad_id, d.delivery_id", sc["scope_id"], as_of, case["campaign_id"])
            by_ad: dict[str, list[Delivery]] = {}
            for d in dels:
                cnt, osrc, ost, otr = self.resolve_outcome(d["delivery_id"], event, as_of)
                num, den, ssrc, sst = self.resolve_secondary(d["delivery_id"], metric, as_of)
                by_ad.setdefault(d["ad_id"], []).append(Delivery(
                    d["delivery_id"], d["ad_id"], d["scope_id"], d["spend_usd"],
                    cnt if ost == "confirmed" else None, osrc, num, den, ssrc, sst, otr))
            for ad_id, ds in by_ad.items():
                lim, ltr = self.resolve_limit(sc["scope_id"], ad_id, as_of)
                out.append(Cell(ad_id, sc["scope_id"], ds, bool(sc["eligible"]),
                                sc["max_spend_usd"], lim, ltr))
        return out
