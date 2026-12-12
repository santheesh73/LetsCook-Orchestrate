"""Metric Engine: primary/secondary values per (ad, scope) cell from resolved evidence."""
from __future__ import annotations

from .evidence import Cell


def r2(x: float) -> float:
    return round(x, 2)


def cell_stats(cell: Cell) -> dict:
    spend = sum(d.spend for d in cell.deliveries)
    pending_out = any(d.outcome is None for d in cell.deliveries)
    outcomes = None if pending_out else sum(d.outcome for d in cell.deliveries)
    sec_pending = any(d.sec_status in ("pending", "missing") for d in cell.deliveries)
    sec_unavail = any(d.sec_status == "unavailable" for d in cell.deliveries)
    num = den = None
    if not sec_pending and not sec_unavail:
        num = sum(d.sec_num for d in cell.deliveries)
        den = sum(d.sec_den for d in cell.deliveries)
    rate = None if (num is None or not den) else num / den * 100
    return {"spend": spend, "outcomes": outcomes, "sec_num": num, "sec_den": den, "rate": rate,
            "sec_status": "pending" if sec_pending else ("unavailable" if sec_unavail or not den else "confirmed")}


def meets(rate: float | None, op: str, limit: float) -> bool | None:
    if rate is None:
        return None
    return rate <= limit if op == "<=" else rate >= limit


def primary(objective: str, st: dict, unit_value: float | None, incentive: float):
    """Return (value, unit, status)."""
    spend, out = st["spend"], st["outcomes"]
    if out is None:
        return None, ("count" if objective == "max_confirmed_outcomes" else "USD"), "pending"
    if objective == "cost_per_outcome":
        return (r2(spend / out) if out else None), "USD", ("confirmed" if out else "unavailable")
    if objective == "max_confirmed_outcomes":
        return out, "count", "confirmed"
    if unit_value is None:
        return None, "USD", "unavailable"
    return r2(out * (unit_value - incentive) - spend), "USD", "confirmed"
