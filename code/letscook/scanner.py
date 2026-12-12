"""Rule Scanner (regex). In M1 it is also the fallback contract builder (parse_status=fallback)."""
from __future__ import annotations

import re

BLOCK_RE = re.compile(r"complete block|no partial block|full-budget alternative|reservation price|"
                      r"indivisible|partial placement", re.I)
MENU_RE = re.compile(r"\bbundle\b|\bstandalone\b", re.I)
MIN_OUT_RE = re.compile(r"at least (\d+) confirmed outcomes? before funding", re.I)
AT_MOST_RE = re.compile(r"(?:at most|no more than|up to)\s+(one|two|three|\d+)\b[^.]{0,30}?(?:block|booking|reservation)", re.I)
PER_AD_VALUE_RE = re.compile(r"\$(\d+(?:\.\d+)?)(?:\s+per qualifying \w+)?\s+for\s+(ad_\d+)", re.I)
SHARED_ADS_RE = re.compile(r"shared cap covers ((?:ad_\d+(?:,\s*|\s+and\s+)?)+) together", re.I)
SHARED_AMT_RE = re.compile(r"shared cap published and effective on (\d{4}-\d{2}-\d{2}) (?:is|was) \$(\d[\d,]*(?:\.\d+)?)", re.I)
COND_TEST_RE = re.compile(r"recommend a follow-up creative test for (ad_\d+) only if the current cohort has a settled count of zero", re.I)
WORDS = {"one": 1, "two": 2, "three": 3}


def scan(case: dict) -> dict:
    q = case["question"]
    objective = case["objective"]
    block = bool(BLOCK_RE.search(q))
    menu = bool(MENU_RE.search(q)) and "$" in q and "option" in q.lower()
    mode = {"cost_per_outcome": "greedy", "net_value": "net_value",
            "max_confirmed_outcomes": "volume"}[objective]
    if block:
        mode = "quoted_block"
    if menu:
        mode = "menu"
    m = MIN_OUT_RE.search(q)
    mb = AT_MOST_RE.search(q) or (re.search(r"at most (one)\b", q, re.I) if block else None)
    max_bookings = None
    if mb:
        g = mb.group(1).lower()
        max_bookings = WORDS.get(g) or int(g)
    elif re.search(r"one (?:more |complete )?(?:\$\d+ )?block|one complete", q, re.I):
        max_bookings = 1
    unresolved = []
    extra = []
    sa = SHARED_ADS_RE.search(q)
    amts = [(d, float(v.replace(",", ""))) for d, v in SHARED_AMT_RE.findall(q) if d <= case["as_of"]]
    if sa and amts:
        eff, amount = max(amts)  # the latest cap published and effective at or before the cutoff binds
        extra.append({"type": "shared_cap", "operator": "<=", "value": amount, "scope": "portfolio",
                      "ads": re.findall(r"ad_\d+", sa.group(1)), "effective_on": eff, "applies_when": "always",
                      "span": sa.group(0), "source_type": "scanner"})
    mc = COND_TEST_RE.search(q)
    if mc:
        extra.append({"type": "conditional_test", "operator": "==", "value": 0, "scope": "candidate", "ad": mc.group(1),
                      "applies_when": "settled_count_zero", "span": mc.group(0), "source_type": "scanner"})
    return {
        "parse_status": "fallback",
        "unresolved_clauses": unresolved,
        "objective": objective,
        "allocation": {"mode": mode, "max_bookings": max_bookings, "allow_partial": not block},
        "options": [], "exclusions": [], "max_uses_per_option": None,
        "constraints": ([{"type": "min_confirmed_outcomes", "operator": ">=", "value": int(m.group(1)),
                          "scope": "candidate", "applies_when": "unproven", "span": m.group(0),
                          "source_type": "scanner"}] if m else []) + extra,
        "financial_terms": {"per_ad_value": {a: float(v) for v, a in PER_AD_VALUE_RE.findall(q)}},
        "test": None, "asks": [],
    }
