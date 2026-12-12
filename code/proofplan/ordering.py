"""Canonical, input-order-independent ordering of every list written to output.csv."""
from __future__ import annotations

import re

_GROUP = {"case": 0, "scope": 1, "ad": 2, "outcome-report": 3, "secondary-report": 3, "ad-limit": 4,
          "delivery": 5, "ab-test": 6, "video-segment": 7}


def natural(source_id: str) -> tuple:
    """(group, prefix, numeric suffix, full id): case -> scopes -> reports -> limits -> deliveries -> tests -> segments."""
    m = re.match(r"(.*?)[_]?(\d+)$", source_id or "")
    prefix, num = (m.group(1), int(m.group(2))) if m else (source_id or "", -1)
    prefix = prefix.rstrip("_")
    return (_GROUP.get(prefix.replace("_", "-"), 9), prefix, num, source_id or "")


def canonicalize(row) -> None:
    row.decision_metrics.sort(key=lambda m: (m["scope"]["scope_id"], m["ad_variant_id"]))
    row.evidence_refs.sort(key=lambda r: natural(r["source_id"]) + (r.get("detail", ""),))
    row.comparisons.sort(key=lambda c: (c.get("comparison_id") is None, c.get("comparison_id") or "",
                                        c.get("status", ""), str(c.get("arms", ""))))
    row.creative_recommendations.sort(key=lambda c: (c.get("ad_variant_id") is None, c.get("ad_variant_id") or "",
                                                     c.get("element", ""), c.get("reference", ""),
                                                     c.get("source_id", "")))
