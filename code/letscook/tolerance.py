"""Worst-case tolerance for a cohort with unresolved items (each can add at most one failure)."""
from __future__ import annotations

import re

from . import calculators as C

WORDS = {"zero": 0, "no": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
RX_UNRESOLVED = re.compile(r"(\d+|\w+) are unresolved|(\d+|\w+) (?:remain|remains) unresolved", re.I)
RX_COHORT = re.compile(r"(\d+)[- ](?:checkout|order|item|sample|request|install)[\w ]*?cohort|denominator (?:stays|remains|is) (\d+)", re.I)
RX_FAIL = re.compile(r"records (\d+|\w+) [\w ]+? among the (\d+) adjudicated", re.I)


def _n(tok: str) -> int | None:
    return int(tok) if tok.isdigit() else WORDS.get(tok.lower())


def parse(case: dict) -> dict | None:
    q = case["question"]
    if not re.search(r"worst-case", q, re.I):
        return None
    um, fm, cm = RX_UNRESOLVED.search(q), RX_FAIL.search(q), RX_COHORT.search(q)
    if not (um and fm and cm):
        return None
    unresolved = _n(um.group(1) or um.group(2))
    failures = _n(fm.group(1))
    den = int(cm.group(1) or cm.group(2))
    if unresolved is None or failures is None:
        return None
    limit, op = float(case["secondary_limit_pct"]), case["secondary_operator"]
    best, worst = C.rate_bounds(failures, unresolved, den)
    tol = C.max_tolerable_failures(limit, den, op, failures)
    return {"best": best, "worst": worst, "den": den, "failures": failures, "unresolved": unresolved,
            "limit": limit, "additional": tol["additional"], "ok": worst <= limit + 1e-9 if op == "<=" else False}


def sentence(t: dict) -> str:
    verdict = "meets" if t["ok"] else "misses"
    return (f"Best-case rate is {t['best']:g}% and worst-case rate is {t['worst']:g}% of {t['den']}, which {verdict} the "
            f"{t['limit']:g}% limit; the option can tolerate {t['additional']} more failure{'s' if t['additional'] != 1 else ''}. New reports showing more "
            f"than that would change the decision.")
