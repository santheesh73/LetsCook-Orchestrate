"""WARN reason codes for evaluation.md, from the run's own trace and a data file of documented gaps (no letscook import, no model)."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

GAPS_PATH = Path(__file__).resolve().parent / "known_gaps.json"
LEGEND = {
    "W-FIT": "the funded creative rests on the model's placement-fit judgement (code verified each quote)",
    "W-FIT-NOSPEND": "nothing is booked because no candidate was verified to fit the placement requirement",
    "W-FIT-UNSTABLE": "the placement-fit runs disagreed with no safe majority, so the scope fails closed and nothing is booked",
    "W-CAP": "the investigate loop hit its step cap (the completeness guard opened what the decision needs)",
    "W-PARSE": "a parse dispute between the model and the scanner was settled by policy",
    "W-GAP": "a documented gap in code/docs/EXCEPTIONS.md applies",
}


def load_gaps(path: Path = GAPS_PATH) -> dict[str, dict]:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _agreement(runs: list) -> str:
    if len(runs) < 2:
        return ""
    top = max(runs.count(r) for r in runs)
    return f"; {top} of {len(runs)} runs agreed"


def codes(case_id: str, rec: dict, trace: dict | None, gaps: dict[str, dict]) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    if trace:
        fit = trace.get("fit") or {}
        runs = fit.get("votes") or []
        if fit.get("status") == "unstable":
            out.append(("W-FIT-UNSTABLE", f"placement fit not stable across {len(runs)} runs; nothing booked"))
        if fit.get("status") == "ok":
            fits = fit.get("fits") or {}
            n_fit = sum(1 for v in fits.values() if v.get("fits"))
            booked = json.loads(rec["allocations_json"])
            out.append(("W-FIT" if booked else "W-FIT-NOSPEND",
                        f"model judged {len(fits)} candidate ad(s) against the requirement, {n_fit} fit"
                        + _agreement(runs) + ("" if booked else "; no spend")))
        if (trace.get("investigation") or {}).get("cap_hit"):
            out.append(("W-CAP", "investigate loop reached its step cap"))
        if (trace.get("parse") or {}).get("status") == "resolved":
            out.append(("W-PARSE", "parse dispute settled by policy"))
    if case_id in gaps:
        out.append(("W-GAP", f"{gaps[case_id]['ex']}: {gaps[case_id]['why']}"))
    return out


def combine(verdict: str, notes: list[str], found: list[tuple[str, str]]) -> tuple[str, list[str]]:
    if verdict == "FAIL" or not found:
        return verdict, notes
    return "WARN", [f"{c}: {d}" for c, d in found] + notes


def summary(verdicts: list[tuple[str, str, list[str]]]) -> list[str]:
    n = Counter(c.split(":")[0] for _, v, notes in verdicts if v == "WARN" for c in notes if c.startswith("W-"))
    rows = [f"| {k} | {n[k]} | {LEGEND[k]} |" for k in LEGEND if n[k]]
    return ["Reason codes on WARN rows (a row can carry several): " + " · ".join(f"{k} {n[k]}" for k in LEGEND if n[k]), "", "| code | rows | meaning |", "|---|---|---|", *rows, "",
            "WARN means the row passes every code check (contract, budget, eligibility, caps, cutoff, citations, optimality, placement fit) "
            "but rests on model judgement or a documented gap, so it deserves a human look first. PASS means no such dependency. "
            "FAIL means a hard violation.", ""]
