"""Direct-answer lead sentence: rendered by code from facts already in the row (no model call, no new number)."""
from __future__ import annotations

import re

from .comparisons import ANALYZED_ASK
from .creative import COPY_CHANGE_ASK, VIDEO_ASK

EDIT_ASK = re.compile(r"\b(?:edit|change|refresh|carry over|rewrite|reword)\b", re.I)


def _first_sentence(text: str) -> str:
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z])", (text or "").strip())
    return parts[0] if parts else ""


def creative_lead(question: str, recs: list[dict]) -> str:
    """The requested creative edit with its timestamp or quoted line and the measured reason for it."""
    if not (VIDEO_ASK.search(question) or COPY_CHANGE_ASK.search(question) or EDIT_ASK.search(question)):
        return ""
    rec = next((r for r in recs if r.get("reference") and r.get("proposed_change") and r.get("reason")), None)
    if rec is None:
        return ""
    change = rec["proposed_change"].rstrip(".")
    return f"Direct answer: for {rec['ad_variant_id']} ({rec['element']}, {rec['reference']}), {change[0].lower() + change[1:]}. {_first_sentence(rec['reason'])}"


def comparison_lead(question: str, comps: list[dict]) -> str:
    """The completed comparison's per-arm result and its evidence level."""
    if not ANALYZED_ASK.search(question):
        return ""
    c = next((x for x in comps if x.get("status") == "analyzed" and x.get("finding")), None)
    if c is None:
        return ""
    m = re.search(r"Evidence level: ([^.]+)\.", c["finding"])
    arms = c["finding"].split(". Evidence level")[0]
    return f"Direct answer: completed test {c['comparison_id']} found that {arms}" + (f" (evidence level: {m.group(1)})." if m else ".")


def lead(question: str, row) -> str:
    return creative_lead(question, row.creative_recommendations) or comparison_lead(question, row.comparisons)
