"""Deterministic calculators (unit-tested). Every number that reaches output comes from here or metrics.py."""
from __future__ import annotations

import math
from datetime import date, timedelta


def max_tolerable_failures(limit_pct: float, denominator: int, operator: str = "<=",
                           current_failures: int = 0) -> dict:
    """Most failures allowed in total / additional while the rate stays within the limit (inclusive).
    operator '<=' caps a failure rate; '>=' floors a success rate (failures = denominator - successes)."""
    if operator == "<=":
        total = math.floor(limit_pct * denominator / 100 + 1e-9)
    else:
        total = denominator - math.ceil(limit_pct * denominator / 100 - 1e-9)
    return {"total": max(total, 0), "additional": max(total - current_failures, 0)}


def rate_bounds(failures: int, unresolved: int, denominator: int) -> tuple[float, float]:
    """Best/worst-case percent when each unresolved item can add at most one failure."""
    return failures / denominator * 100, (failures + unresolved) / denominator * 100


def test_cost(price_per_arm: float, arms: int = 2, fees: float = 0.0) -> float:
    return arms * price_per_arm + fees


def available_for_test(budget: float, rollout_allocations: list[float]) -> float:
    return budget - sum(rollout_allocations)


def fits_budget(cost: float, available: float) -> bool:
    return cost <= available + 1e-9


def shortfall(cost: float, available: float) -> float:
    return max(cost - available, 0.0)


def test_timing(start: str, delivery_days: int, reporting_days: int, deadline: str) -> dict:
    ready = date.fromisoformat(start) + timedelta(days=delivery_days + reporting_days)
    return {"result_ready_on": ready.isoformat(), "fits_deadline": ready <= date.fromisoformat(deadline)}


def projected_outcomes_per_arm(spend_per_arm: float, hist_spend: float, hist_outcomes: int) -> int:
    return math.floor(spend_per_arm * hist_outcomes / hist_spend + 1e-9) if hist_spend else 0


def share_reaching(reached: int, total: int) -> float | None:
    return None if not total else round(reached / total * 100, 2)


def expansion_room(scope_cap: float, allocated_in_scope: float) -> float:
    return max(scope_cap - allocated_in_scope, 0.0)


def stress(failures: int, denominator: int, extra_failures: int = 1, mode: str = "same_cohort") -> float:
    """+extra failures: same cohort keeps the denominator, a new observation adds one to it."""
    den = denominator if mode == "same_cohort" else denominator + extra_failures
    return (failures + extra_failures) / den * 100


def cushion_pp(rate: float, limit: float, operator: str = "<=") -> float:
    return round((limit - rate) if operator == "<=" else (rate - limit), 2)


def per_100(value: float, base: float) -> float | None:
    return None if not base else round(value / base * 100, 2)
